"""Toets (Pro 1.2.13, issue #549, Regisseur 29 nov): Figure from rig met Axis op View direction (de standaard).

In een venster sneed Figure from rig elke kogel langs de kijkrichting in plaats van langs het bot: in vooraanzicht
4 scharnieren en geen kogel ("no room on this 48 mm bone for a ball joint next to the elbow"). Zonder venster (alle
andere toetsen) valt View direction vanzelf terug op de 3D cursor, dus daar was het niet te zien. Deze toets zet een
nep-vooraanzicht in de plaats van het venster (kijk_regio), laat Axis op View direction staan en draait de knop op
de studio-robot (rig met Mixamo-namen).

Eisen vanaf Blender 4.5: kogels in beide schouders en heupen, scharnieren in beide ellebogen en knieën; Axis staat na
afloop weer op View direction. In 4.2 (alleen Exact): minstens één kogel, elk overgeslagen gewricht met reden, Axis
terug. Gemeten lokaal 5.3.0: vóór de fix 4 gewrichten (alleen scharnieren), na de fix 9.

Gebruik: blender -b --factory-startup --python e2e/toetsen_rig_kijk.py -- <betaalde zip>
Uitslag: regels [cj-rig-kijk], laatste regel "KLAAR n FOUT".
"""
import importlib
import math
import os
import sys

import bpy
import mathutils

os.environ["CJ_HOOGTE"] = "220"
HIER = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(HIER, "proef_mens.py"), encoding="utf-8").read().replace("\nmain()\n", "\n")
M = {"__name__": "proef_mens", "__file__": os.path.join(HIER, "proef_mens.py")}
exec(compile(_src, "proef_mens.py", "exec"), M)
A = M["A"]
STUDIO = os.path.abspath(os.path.join(HIER, "..", "..", "..", "commercie", "filmpjes", "studio"))
FOUT = []


def log(t):
    print(f"[cj-rig-kijk] {t}", flush=True)


def check(ok, t):
    log(("OK   " if ok else "FOUT ") + t)
    if not ok:
        FOUT.append(t)


class NepVooraanzicht:
    """Zoals region_3d in vooraanzicht (Numpad 1): kijken langs +Y."""
    view_rotation = mathutils.Euler((math.radians(90), 0, 0)).to_quaternion()


def main():
    args = sys.argv[sys.argv.index("--") + 1:]
    A["installeer"](args[0])
    for naam in ("gewricht", "betaald.scharnier"):
        mod = importlib.import_module("bl_ext.user_default.click_joints." + naam)
        mod.kijk_regio = lambda context: NepVooraanzicht()
    sys.path.insert(0, STUDIO)
    import figuur_laden as FL
    _rig, ob, _p = FL.laad_figuur("robot", 220.0)
    naam = ob.name
    inst = bpy.context.scene.click_joints
    inst.speling_mm, inst.uit_elkaar, inst.kogel_auto = 0.2, False, True
    inst.as_bron = "KIJK"
    A["actief"](ob)
    try:
        r = bpy.ops.click_joints.figuur_uit_rig()
    except RuntimeError as e:
        r = f"fout {str(e).strip()[:300]}"
    fig = importlib.import_module("bl_ext.user_default.click_joints.betaald.figuur")
    alle = fig.figuur_gewrichten(bpy.context.scene.objects, naam)
    per = {x["naam"]: x for x in alle}
    delen = [o for o in bpy.context.scene.objects if o.get("cj_figuur") == naam and o.visible_get() and o.type == "MESH"]
    over = next((o.get("cj_rig_overgeslagen") for o in delen if o.get("cj_rig_overgeslagen")), "") or ""
    log(f"uitslag={r} gewrichten={len(alle)}: {[fig.regel(x) for x in alle]}")
    log(f"overgeslagen: {over}")
    check(inst.as_bron == "KIJK", f"Axis na afloop weer View direction ({inst.as_bron})")
    kogels = [n for n, x in per.items() if x.get("soort") == "BALL"]
    if bpy.app.version >= (4, 5, 0):
        for n in ("Left shoulder", "Right shoulder", "Left hip", "Right hip"):
            check(per.get(n, {}).get("soort") == "BALL", f"{n} is een kogel ({over[:300]})")
        for n in ("Left elbow", "Right elbow", "Left knee", "Right knee"):
            check(per.get(n, {}).get("soort") == "HINGE", f"{n} is een scharnier")
    else:
        check(len(kogels) >= 1, f"minstens één kogel ({kogels}; {over[:300]})")
    standaard = [f"{k} {w}" for k in ("Left", "Right") for w in ("knee", "elbow", "hip", "shoulder")] + ["Neck"]
    mis = [n for n in standaard if n not in per]
    check(all(f"{n} (" in over for n in mis), f"elk overgeslagen gewricht met reden ({mis})")
    log(f"KLAAR {len(FOUT)} FOUT")


main()
