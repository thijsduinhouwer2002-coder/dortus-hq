"""Load web tool settings (#1094), called from test_kern.py; also alone:
blender -b --factory-startup --python e2e/toetsen_web.py -- <zip of the add-on>

Input is real output of the free split tool (dortus.com/tools/split/, repo dortus, branch webtool-cuts-instellingen),
made with producten/blender-splitser/webtool/test/zip_instellingen.mjs on the example sword (1030 mm):
- web/knipper_zwaard_A1.zip: the whole zip for a Bambu Lab A1 (the web tool made 5 parts);
- web/knipper_zwaard_A1MINI.json: only the settings file for an A1 mini (7 parts);
- web/zwaard.stl: the same sword, imported as the buyer would.
Checked: the fields of Split to fit after loading (printer, clearance, pin, margin, print size of the model), the
count of Split to fit next to the count of the web tool (A1: equal; A1 mini: 12 against 7, the grid, see CHANGELOG), a custom bed, and refusals."""
import json
import os
import sys
import tempfile
import zipfile

import bpy

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import modellen  # noqa: E402
from hulp import log, maat, stap, stukken  # noqa: E402

WEB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "web")


def zwaard():
    s = modellen.mm_scene()
    bpy.ops.wm.stl_import(filepath=os.path.join(WEB, "zwaard.stl"))
    ob = bpy.context.selected_objects[0]
    modellen.actief(ob)
    return s, ob


def knipper_delen(pad):
    with zipfile.ZipFile(pad) as z:
        return len([n for n in z.namelist() if n.startswith("piece_") and n.endswith(".stl")])


def laad(pad):
    try:
        return bpy.ops.split_joints.laad_web(filepath=pad)
    except RuntimeError as e:  # an ERROR report becomes a RuntimeError in bpy.ops
        return str(e)


def een(naam, pad, printer, delen_web):
    s, ob = zwaard()
    inst = s.split_joints
    inst.printer = "MK4"  # something else first, so the load must change it
    inst.speling_mm = 0.35
    inst.pen_mm = 6.0
    inst.verbinder = "MAGNET"
    uit = laad(pad)
    stap(f"web {naam}: laden lukt", uit == {"FINISHED"}, str(uit))
    stap(f"web {naam}: printer {printer}", inst.printer == printer, inst.printer)
    stap(f"web {naam}: speling 0.20", abs(inst.speling_mm - 0.2) < 1e-6, f"{inst.speling_mm:.3f}")
    stap(f"web {naam}: pen 5 mm, 12 mm lang, pennen", abs(inst.pen_mm - 5) < 1e-6 and abs(inst.pen_lengte_mm - 12) < 1e-6
         and inst.verbinder == "PIN", f"{inst.pen_mm} {inst.pen_lengte_mm} {inst.verbinder}")
    stap(f"web {naam}: marge 2 mm", abs(inst.marge_mm - 2) < 1e-6)
    lang = max(maat(ob))
    stap(f"web {naam}: model 1030 mm lang", abs(lang - 1030) < 0.5, f"{lang:.1f}")
    stap(f"web {naam}: delen van de webtool onthouden", s.get("sj_web_delen") == delen_web, str(s.get("sj_web_delen")))
    stap(f"web {naam}: vinkje in het paneel", bool(s.get("sj_web_geladen")))
    bpy.ops.split_joints.split_to_fit()
    n = len(stukken())
    goed = [o for o in stukken() if o.get("sj_status") == "groen"]
    log(f"web {naam}: Click Cuts {n} delen, webtool {delen_web} delen")
    stap(f"web {naam}: alle stukken groen", n > 1 and len(goed) == n, f"{len(goed)}/{n}")
    return n


def alles(uitmap=None):
    stap("web: operator split_joints.laad_web bestaat", "laad_web" in dir(bpy.ops.split_joints))
    zip_a1 = os.path.join(WEB, "knipper_zwaard_A1.zip")
    web_a1 = knipper_delen(zip_a1)
    stap("web: knipper-zip heeft het json-bestand en 5 delen",
         "click_cuts_settings.json" in zipfile.ZipFile(zip_a1).namelist() and web_a1 == 5, str(web_a1))
    a1 = een("A1 zip", zip_a1, "A1", web_a1)
    mini = een("A1 mini json", os.path.join(WEB, "knipper_zwaard_A1MINI.json"), "A1MINI", 7)
    log(f"web: zwaard A1 {a1} tegen 5, A1 mini {mini} tegen 7")
    stap("web: zwaard op een A1 zelfde aantal als de webtool (5)", a1 == 5, str(a1))
    # A1 mini: Click Cuts plans one grid through the whole model, the web tool cuts part by part. The cross guard
    # (237 mm) needs a cut along X; in the grid that cut also runs down the blade, so 2 x 6 = 12 parts, against 7
    # in the web tool (only the guard part is cut). Explained in CHANGELOG 1.1.18; logged, not a failure.
    stap("web: zwaard op een A1 mini 12 delen (raster 2 x 6, zie CHANGELOG)", mini == 12, str(mini))

    tmp = tempfile.mkdtemp()
    # an unknown printer with a bed: Custom size with that bed
    eigen = os.path.join(tmp, "eigen.json")
    with open(eigen, "w") as f:
        json.dump({"format": "click_cuts_settings", "version": 1, "printer": "CUSTOM", "bed_mm": [300, 250, 200],
                   "margin_mm": 3, "clearance_mm": 0.15, "parts": 4}, f)
    s, ob = zwaard()
    uit = laad(eigen)
    inst = s.split_joints
    stap("web eigen: Custom size 300 x 250 x 200, marge 3, speling 0.15",
         uit == {"FINISHED"} and inst.printer == "CUSTOM" and (inst.eigen_x, inst.eigen_y, inst.eigen_z) == (300, 250, 200)
         and abs(inst.marge_mm - 3) < 1e-6 and abs(inst.speling_mm - 0.15) < 1e-6,
         f"{uit} {inst.printer} {inst.eigen_x} {inst.eigen_y} {inst.eigen_z}")
    stap("web eigen: zonder size_mm blijft het model gelijk", abs(max(maat(ob)) - 1030) < 0.5)

    # refusals: a zip without the file, a file that is something else
    leeg = os.path.join(tmp, "leeg.zip")
    with zipfile.ZipFile(leeg, "w") as z:
        z.writestr("piece_01.stl", "solid x\nendsolid x\n")
    vreemd = os.path.join(tmp, "vreemd.json")
    with open(vreemd, "w") as f:
        f.write('{"hello": 1}')
    s, ob = zwaard()
    s.split_joints.printer = "MK4"
    for naam, pad, woord in (("zip zonder json", leeg, "No click_cuts_settings.json"),
                             ("ander json", vreemd, "not a web tool settings file")):
        uit = laad(pad)
        stap(f"web weigert {naam}", isinstance(uit, str) and woord in uit and s.split_joints.printer == "MK4", str(uit)[:120])


if __name__ == "__main__":
    zip_pad = sys.argv[sys.argv.index("--") + 1]
    bpy.ops.extensions.package_install_files(filepath=zip_pad, repo="user_default", enable_on_install=True)
    alles()
    from hulp import fouten
    log(f"KLAAR, {len(fouten)} fouten: {fouten}")
    sys.exit(1 if fouten else 0)
