"""Which cuts belong to which model: may Split to fit keep the cuts the user moved, or must it plan again?

Every model gets a number (sj_id) that its watertight copies share, so a new name, a deleted copy or a copy of a copy
does not matter. Plan cuts, Split and Add cut write down for which model, size, place and bed the cuts were meant."""
import json
import uuid

import bpy
import numpy as np

from . import plan, snedes
from .eigenschappen import bed, eenheid_per_mm
from .printers import past

SLEUTEL = "sj_snedes_van"
MAAT_ANDERS = 0.01  # longest side more than 1% different: another Print size, the cuts sit in the wrong place


def model_id(ob):
    """The number of the model; a watertight copy made in an older version gets the one of its own model."""
    if not ob.get("sj_id"):
        bron = bpy.data.objects.get(ob.get("sj_bron", ""))
        ob["sj_id"] = model_id(bron) if bron is not None and bron is not ob else uuid.uuid4().hex
    return ob["sj_id"]


def _kader(ob, scene):
    """Real box of the model in the world in mm (min x, y, z, max x, y, z), from its points: ob.bound_box turned along
    with a turned model is too large."""
    ev = ob.evaluated_get(bpy.context.evaluated_depsgraph_get())
    me = ev.to_mesh()
    try:
        co = np.empty(len(me.vertices) * 3, dtype=np.float32)
        me.vertices.foreach_get("co", co)
    finally:
        ev.to_mesh_clear()
    m = np.array(ob.matrix_world)
    p = (co.reshape(-1, 3) @ m[:3, :3].T + m[:3, 3]) / eenheid_per_mm(scene)
    return [round(float(x), 3) for x in (*p.min(axis=0), *p.max(axis=0))] if len(p) else [0.0] * 6


def _maat(k):
    return [k[i + 3] - k[i] for i in range(3)]


def _gelijk(a, b):
    ruimte = max(0.02, 1e-4 * max(abs(x) for x in b))
    return all(abs(x - y) <= ruimte for x, y in zip(a, b))


def kader(ob, scene):
    """Box of the model in mm. A watertight copy answers with the box of its own model, moved along with the copy, as
    long as the copy itself was not scaled or turned: a voxel copy never has exactly the same box as its model."""
    nu = _kader(ob, scene)
    if "sj_kader_kopie" in ob:
        toen, eigen = json.loads(ob["sj_kader_kopie"]), json.loads(ob["sj_kader_eigen"])
        if _gelijk(_maat(toen), _maat(nu)):
            return [e + n - k for e, n, k in zip(eigen, nu, toen)]
    return nu


def merk_kopie(kopie, bron, scene):
    """Called for a new watertight copy: same number as the own model, and both boxes."""
    kopie["sj_id"] = model_id(bron)
    kopie["sj_kader_eigen"] = json.dumps(kader(bron, scene))
    kopie["sj_kader_kopie"] = json.dumps(_kader(kopie, scene))


def onthoud(ob, scene, met_bed=True):
    """Write down what the cuts in the scene were meant for. met_bed=False: only added by hand, never checked."""
    if SLEUTEL not in scene and "sj_plan_snedes" not in scene and snedes.snede_objecten(scene) \
            and scene.get("sj_snedes_bij_split") == json.dumps(snedes.handtekening(scene)):
        # a file from an older version, split again with the same cuts: nobody moved them
        scene["sj_plan_snedes"] = scene["sj_snedes_bij_split"]
    scene[SLEUTEL] = json.dumps({"id": model_id(ob), "kader": kader(ob, scene),
                                 "bed": [round(x, 2) for x in bed(scene)] if met_bed else None})


def _past(ob, scene):
    """True when every cell between the cuts fits the bed that is set now."""
    k = _kader(ob, scene)
    lo, hi = k[:3], k[3:]
    sn = snedes.lees(scene)
    if plan.aantal_cellen(lo, hi, sn) > plan.MAX_CELLEN:
        return False
    b = bed(scene)
    return all(past(tuple(y - x for x, y in zip(mn, mx)), b) for _ijk, mn, mx in plan.cellen(lo, hi, sn)[0])


def _dubbel(ob, oud, scene):
    """True when ob is a Shift D duplicate: the model of the cuts itself still stands where it stood."""
    return "sj_kader_kopie" not in ob and any(
        o is not ob and o.type == "MESH" and o.get("sj_id") == oud["id"] and "sj_kader_kopie" not in o
        and _gelijk(oud["kader"], _kader(o, scene)) for o in scene.objects)


def oordeel(scene, ob):
    """What Split to fit does with the cuts in the scene:
    "houd": keep them. The user moved, added or removed one on this model, and nothing changed or the parts still fit.
    "maat": they were for this model, but it got another size (Print size): plan again and say so.
    "bed": they were for this model, but the parts would not fit the printer: plan again and say so.
    "": just plan, there is nothing of the user in them."""
    if not snedes.snede_objecten(scene):
        return ""
    if SLEUTEL not in scene:  # split in an older version
        from .in_een_klik import maat_anders
        zelfde = snedes.verschoven(scene) and scene.get("sj_gesneden_model") == ob.name
        return ("maat" if maat_anders(scene, ob) else "houd") if zelfde else ""
    oud = json.loads(scene[SLEUTEL])
    if snedes.eigen_plan(scene) or oud["id"] != ob.get("sj_id"):
        return ""
    nu = kader(ob, scene)
    zelfde = _gelijk(oud["kader"], nu)
    if zelfde and oud["bed"] == [round(x, 2) for x in bed(scene)]:
        return "houd"
    if not zelfde and _dubbel(ob, oud, scene):
        return ""
    voor, na = max(_maat(oud["kader"])), max(_maat(nu))
    if abs(voor - na) > MAAT_ANDERS * voor:
        return "maat"
    return "houd" if _past(ob, scene) else "bed"
