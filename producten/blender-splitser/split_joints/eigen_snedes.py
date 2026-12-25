"""Which cuts belong to which model: may Split to fit keep the cuts the user moved, or must it plan again?

Every model gets a number (sj_id) that its watertight copies share, so a new name, a deleted copy or a copy of a copy
does not matter. Plan cuts, Split and Add cut write down for which model, size, place and bed the cuts were meant."""
import json
import uuid

import bpy

from . import plan, snedes
from .eigenschappen import bed
from .printers import past

SLEUTEL = "sj_snedes_van"


def model_id(ob):
    """The number of the model; a watertight copy made in an older version gets the one of its own model."""
    if not ob.get("sj_id"):
        bron = bpy.data.objects.get(ob.get("sj_bron", ""))
        ob["sj_id"] = model_id(bron) if bron is not None and bron is not ob else uuid.uuid4().hex
    return ob["sj_id"]


def _kader(ob, scene):
    lo, hi = snedes.wereld_kader_mm(ob, scene)
    return [round(x, 3) for x in lo + hi]


def _gelijk(a, b, vanaf=0):
    """Same box; vanaf=None compares only the size."""
    if vanaf is None:
        a, b = ([k[i + 3] - k[i] for i in range(3)] for k in (a, b))
    ruimte = max(0.01, 1e-4 * max(abs(x) for x in b))
    return all(abs(x - y) <= ruimte for x, y in zip(a, b))


def kader(ob, scene):
    """Box of the model in mm. A watertight copy answers with the box of its own model as long as the copy itself was
    not scaled or moved: a turned model and its voxel copy never have exactly the same box."""
    nu = _kader(ob, scene)
    if "sj_kader_kopie" in ob and _gelijk(json.loads(ob["sj_kader_kopie"]), nu):
        return json.loads(ob["sj_kader_eigen"])
    return nu


def merk_kopie(kopie, bron, scene):
    """Called for a new watertight copy: same number as the own model, and both boxes."""
    kopie["sj_id"] = model_id(bron)
    kopie["sj_kader_eigen"] = json.dumps(kader(bron, scene))
    kopie["sj_kader_kopie"] = json.dumps(_kader(kopie, scene))


def onthoud(ob, scene, met_bed=True):
    """Write down what the cuts in the scene were meant for. met_bed=False: only added by hand, never checked."""
    scene[SLEUTEL] = json.dumps({"id": model_id(ob), "kader": kader(ob, scene),
                                 "bed": [round(x, 2) for x in bed(scene)] if met_bed else None})


def _past(ob, scene):
    """True when every cell between the cuts fits the bed that is set now."""
    lo, hi = snedes.wereld_kader_mm(ob, scene)
    sn = snedes.lees(scene)
    if plan.aantal_cellen(lo, hi, sn) > plan.MAX_CELLEN:
        return False
    b = bed(scene)
    return all(past(tuple(y - x for x, y in zip(mn, mx)), b) for _ijk, mn, mx in plan.cellen(lo, hi, sn)[0])


def oordeel(scene, ob):
    """"houd": keep the cuts, the user moved, added or removed one on this model. "opnieuw": those cuts were for this
    model, but its size changed, or it moved or got another printer and the parts would not fit. "": just plan."""
    if not snedes.snede_objecten(scene):
        return ""
    if SLEUTEL not in scene:  # split in an older version
        from .in_een_klik import maat_anders
        zelfde = snedes.verschoven(scene) and scene.get("sj_gesneden_model") == ob.name
        return ("opnieuw" if maat_anders(scene, ob) else "houd") if zelfde else ""
    oud = json.loads(scene[SLEUTEL])
    if snedes.eigen_plan(scene) or oud["id"] != ob.get("sj_id"):
        return ""
    nu = kader(ob, scene)
    if not _gelijk(oud["kader"], nu, None):
        return "opnieuw"
    if _gelijk(oud["kader"], nu) and oud["bed"] == [round(x, 2) for x in bed(scene)]:
        return "houd"
    return "houd" if _past(ob, scene) else "opnieuw"
