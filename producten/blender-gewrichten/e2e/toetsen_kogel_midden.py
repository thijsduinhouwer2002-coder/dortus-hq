"""Pro 1.2.28 (R13, MakeHuman-koper 12 dec), aangeroepen vanuit test_betaald.

Op zijn figuur weigerde de knop Hip met de 3D-cursor op het dijbot ("Too thin here for a ball joint") op een hoogte
waar Figure from rig wel lukte: riggers zetten het dijbot dicht bij de huid, en Figure from rig zet het kogelmidden
eerst in het midden van de doorsnede, de knop niet. Nagespeeld op een staaf (straal 18 mm, lengte 100, langs X),
as-bron 3D cursor, cursor-Z langs de staaf, de cursor 12 mm uit het midden (6 mm onder de huid):
(a) Hip: geplaatst, snijpunt in het midden (< 0,5 mm van de as), uitleg "Ball moved ... to the middle of the limb"
    zonder "Cursor on the surface";
(b) Shoulder: zelfde;
(c) Place joint (geen preset) met dezelfde cursor: punt blijft waar de cursor staat (kern ongemoeid)."""
import math
import sys

import bpy
from mathutils import Vector

import figuren
from hulp_scharnier import cursor as _cursor

PUNT = Vector((20.0, -12.0, 0.0))
LANGS = (Vector((0, 1, 0)), Vector((0, 0, 1)), Vector((1, 0, 0)))  # cursor-Z langs de staaf (+X)


def _staaf():
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)
    figuren.mm_scene()
    inst = bpy.context.scene.click_joints
    inst.speling_mm, inst.as_bron, inst.kogel_auto, inst.uit_elkaar = 0.2, "CURSOR", True, False
    staaf = figuren.staaf("arm", 18.0, 100.0)
    figuren.maak_actief(staaf)
    _cursor(PUNT, *LANGS)
    return staaf


def _deel_b():
    return bpy.data.objects.get("arm_B")


def _run(op):
    try:
        return op()
    except RuntimeError as fout:
        print(f"[cj-betaald] melding: {fout}")
        return {"CANCELLED"}


def toets(stap, eigen):
    kh = sys.modules[eigen + ".betaald.kogel_huid"]
    for deel in ("HIP", "SHOULDER"):
        _staaf()
        uitslag = _run(lambda: bpy.ops.click_joints.plaats_preset(deel=deel))
        b = _deel_b()
        sp = Vector(b["cj_snijpunt"]) if b is not None and "cj_snijpunt" in b else Vector((0, 1e9, 0))
        wat = str(b.get("cj_bijgesteld", "")) if b is not None else ""
        stap(f"{deel} met de cursor 12 mm uit het midden: geplaatst, snijpunt in het midden (< 0.5 mm)",
             uitslag == {"FINISHED"} and math.hypot(sp.y, sp.z) < 0.5,
             f"{uitslag} snijpunt {tuple(round(c, 2) for c in sp)} uitleg '{wat}'")
        stap(f"{deel}: uitleg noemt het verschuiven, zonder 'Cursor on the surface'",
             wat.startswith(kh.MIDDEN_BEGIN) and "middle of the limb" in wat, wat)
    stap("na de knop staat het midden-vlag weer uit", kh.MIDDEN[0] is False)
    _staaf()
    uitslag = _run(lambda: bpy.ops.click_joints.plaats())
    b = _deel_b() or next((o for o in bpy.data.objects if o.name.endswith("_joint_too_thin")), None)
    sp = Vector(b["cj_snijpunt"]) if b is not None and "cj_snijpunt" in b else Vector((1e9, 0, 0))
    stap("Place joint (geen preset): punt blijft bij de cursor",
         b is not None and (sp - PUNT).length < 0.1 and not str(b.get("cj_bijgesteld", "")).startswith(kh.MIDDEN_BEGIN),
         f"{uitslag} snijpunt {tuple(round(c, 2) for c in sp)}")
