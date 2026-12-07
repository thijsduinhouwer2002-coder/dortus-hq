"""Rating question after the 3rd good export (#598), called from test_kern.py as the last part.

Measured on the real operators and the file in the user folder of the extension, not on what the add-on says:
- export 1 and 2 without a red piece: no question; export 3: the question is due;
- an export with a red piece does not count;
- Later: no question at 4 and 5, again at 6;
- Don't ask again: no question at 7 to 12, and the choice is in the file (so also in another .blend);
- the module is the same file as in Click Cuts Lite;
- the window itself (invoke_popup) is photographed in the Lite screen test, background mode has no window."""
import importlib
import json
import os
import tempfile

import bpy

from hulp import log, stap
from toetsen_klik import doos_scene

HIER = os.path.dirname(os.path.abspath(__file__))


def schoon(b):
    pad = b._pad()
    if pad and os.path.exists(pad):
        os.remove(pad)
    b._GEHEUGEN.clear()
    b.GEPLAND.clear()


def export(s):
    s.split_joints.exportmap = tempfile.mkdtemp(prefix="cc_rating_") + os.sep
    return bpy.ops.split_joints.exporteer()


def alles(uitmap=None):
    b = importlib.import_module("bl_ext.user_default.click_cuts.beoordeel")
    lite = os.path.join(HIER, "..", "lite", "click_cuts_lite", "beoordeel.py")
    if os.path.exists(lite):  # Lite has no beoordeel.py (yet): then there is nothing to compare
        stap("beoordeel: zelfde bestand als in Lite", open(b.__file__).read() == open(lite).read())
    else:
        log("beoordeel: Lite heeft geen beoordeel.py, vergelijken overgeslagen")
    stap("beoordeel: operators bestaan", "rate_prompt" in dir(bpy.ops.click_cuts) and "rate_choice" in dir(bpy.ops.click_cuts))
    stap("beoordeel: link naar Gumroad", b.WINKEL == ("Gumroad", "https://duinhouwer8.gumroad.com/l/click-cuts"),
         repr(b.WINKEL))
    stap("beoordeel: titel", bpy.types.CLICK_CUTS_OT_rate_prompt.bl_label == "Enjoying Click Cuts?")
    # #637: a Superhive buyer can only rate on Superhive; the Superhive zip carries winkel.txt
    stap("beoordeel: Superhive-zip linkt naar Superhive",
         b.winkel("click_cuts", "superhive") == ("Superhive", "https://superhivemarket.com/products/click-cuts"))
    stap("beoordeel: zonder winkel.txt Gumroad", b.winkel("click_cuts", "") == b.WINKEL)
    stap("beoordeel: Lite blijft Extensions", b.winkel("click_cuts_lite", "superhive")[0] == "Blender Extensions")
    sh = os.environ.get("CC_SUPERHIVE_ZIP", "/tmp/click_cuts_superhive.zip")
    if os.path.exists(sh):
        import zipfile
        with zipfile.ZipFile(sh) as z:
            stap("beoordeel: winkel.txt in de Superhive-zip", z.read("winkel.txt").decode().strip() == "superhive")
    # #637 kan: a broken rating.json never breaks a button
    schoon(b)
    pad = b._pad(maak=True)
    if pad:
        with open(pad, "w") as f:
            f.write("[1, 2]")
        fout = None
        try:
            bpy.ops.click_cuts.rate_choice(keuze="later")
        except Exception as e:  # noqa: BLE001
            fout = e
        stap("beoordeel: kapot rating.json breekt de knop niet", fout is None, repr(fout))
    schoon(b)
    s, ob = doos_scene()
    bpy.ops.split_joints.split_to_fit()
    for i in (1, 2):
        r = export(s)
        stap(f"beoordeel: export {i} geen vraag", r == {"FINISHED"} and not b.GEPLAND and s.get("sj_export_rood") == "",
             f"{r} {b.GEPLAND}")
    pad = b._pad()
    stap("beoordeel: teller in de gebruikersmap", bool(pad) and os.path.exists(pad) and json.load(open(pad))["aantal"] == 2,
         repr(pad))

    # a red piece does not count (one cut too few: one piece no longer fits the bed)
    s2, ob2 = doos_scene()
    bpy.ops.split_joints.plan()
    snedes = sorted((o for o in s2.objects if "sj_as" in o), key=lambda o: o.name)
    bpy.ops.split_joints.snede_weg(naam=snedes[0].name)
    bpy.ops.split_joints.split()
    r = export(s2)
    stap("beoordeel: export met rood stuk telt niet", r == {"FINISHED"} and bool(s2.get("sj_export_rood"))
         and not b.GEPLAND and b.stand()["aantal"] == 2, f"{b.GEPLAND} {b.stand()}")

    s, ob = doos_scene()
    bpy.ops.split_joints.split_to_fit()
    export(s)
    stap("beoordeel: export 3 geeft de vraag", b.GEPLAND == [3], repr(b.GEPLAND))
    bpy.ops.click_cuts.rate_choice(keuze="later")
    export(s)
    export(s)
    stap("beoordeel: na Later geen vraag bij 4 en 5", b.GEPLAND == [3], repr(b.GEPLAND))
    export(s)
    stap("beoordeel: na Later weer bij 6", b.GEPLAND == [3, 6], repr(b.GEPLAND))
    bpy.ops.click_cuts.rate_choice(keuze="never")
    for _ in range(6):
        export(s)
    stap("beoordeel: na Don't ask again nooit meer", b.GEPLAND == [3, 6], repr(b.GEPLAND))
    b._GEHEUGEN.clear()  # as in a new Blender session: only the file is left
    stap("beoordeel: keuze staat in het bestand", b.stand()["klaar"] is True, repr(b.stand()))
    log(f"beoordeel: stand {b.stand()}")
    schoon(b)
    s.split_joints.exportmap = ""
