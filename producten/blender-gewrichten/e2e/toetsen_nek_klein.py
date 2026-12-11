"""Toets (11 dec, Pro 1.2.23, MakeHuman-mens van een koper): de knop Neck (Figure joints) plaatst met de hand geen
piepkleine kogel met alleen een waarschuwing "Tight".

Bij de koper (Pro 1.2.21, Blender 5.2.5) gaf de knop Neck met de 3D-cursor langs het nekbot een kogel van 2 mm op een
steel van 1 mm in een nek van 20 mm ("Joint placed. Tight: wall 0.91 mm ... Auto: no size gives a good fit here").
Figure from rig weigert zo'n kogel al ("only a tiny ball fits here", `rig.kogel_te_klein`). Hier hetzelfde met eigen
materiaal: de MakeHuman-basis (CC0) op 300 mm, cursor op een kwart van het nekbot, gedraaid langs het bot. Daar kiest
de automatische maat een kogel van 3 mm met Tight in een nek van ±16 mm (GEZIEN 11 dec, 1.2.22 in 5.3.0).

Eisen:
- (a) langs het bot: de knop weigert (CANCELLED), er komen geen delen bij, de mens is weer zichtbaar, heel, actief en
  geselecteerd, en de melding zegt in gewone woorden dat de kogel te klein is ("too small");
- (a2) daarna meteen rechtop drukken zonder opnieuw te kiezen werkt (keuring 1.2.23 M1: eerst was er geen actief object);
- (b) controle, geen terugval: cursor rechtop op het begin van het nekbot geeft nog steeds een nek met Good fit.

Gebruik: blender -b --factory-startup --python e2e/toetsen_nek_klein.py -- <betaalde zip> <base.obj>
Uitslag: regels [cj-nek-toets], laatste regel "KLAAR n FOUT".
"""
import os
import sys

import bpy

os.environ["CJ_HOOGTE"] = "300"
HIER = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(HIER, "proef_mens.py"), encoding="utf-8").read().replace("\nmain()\n", "\n")
M = {"__name__": "proef_mens", "__file__": os.path.join(HIER, "proef_mens.py")}
exec(compile(_src, "proef_mens.py", "exec"), M)
A = M["A"]

FOUT = []
MELDINGEN = []


def log(t):
    print(f"[cj-nek-toets] {t}", flush=True)


def check(ok, t):
    log(("OK   " if ok else "FOUT ") + t)
    if not ok:
        FOUT.append(t)


def figuur(pad):
    A["leeg"]()
    ob, p = M["laad_mens"](pad)
    M["maak_rig"](p)
    inst = bpy.context.scene.click_joints
    inst.as_bron, inst.kogel_auto, inst.speling_mm = "CURSOR", True, 0.2
    return ob, p


def druk(ob, plek, draai, kies=True):
    c = bpy.context.scene.cursor
    c.location = plek
    c.rotation_mode = "QUATERNION"
    c.rotation_quaternion = draai
    voor = {o.name for o in bpy.data.objects}
    vlakken = len(ob.data.polygons)
    if kies:
        A["actief"](ob)
    try:
        uit = bpy.ops.click_joints.plaats_preset(deel="NECK")
    except RuntimeError as e:  # een ERROR-melding komt in de achtergrond als RuntimeError binnen
        uit = {"CANCELLED"}
        MELDINGEN.append(str(e))
    nieuw = [o for o in bpy.data.objects if o.name not in voor and o.get("cj_deel") in ("A", "B")]
    return uit, nieuw, vlakken


def main():
    args = sys.argv[sys.argv.index("--") + 1:]
    zip_pad, pad = args[0], args[1]
    A["installeer"](zip_pad)

    # (a) langs het bot, een kwart erin: Tight met een kogel van ±3 mm.
    ob, p = figuur(pad)
    nek, kop = p["neck"], p["head"]
    uit, nieuw, vlakken = druk(ob, nek + (kop - nek) * 0.25, (kop - nek).to_track_quat("Z", "Y"))
    maat = [(o.get("cj_kogel_r"), o.get("cj_breedte_mm"), o.get("cj_passing")) for o in nieuw[:1]]  # kogel_r in scene-eenheden
    log(f"(a) uitslag {uit}, nieuwe delen {len(nieuw)} {maat}, melding {MELDINGEN[-1:] }")
    check("FINISHED" not in uit and not nieuw, "(a) langs het bot: geweigerd, geen nieuwe delen")
    mens = bpy.data.objects.get("mens")
    check(mens is not None and mens.visible_get() and len(mens.data.polygons) == vlakken,
          "(a) de mens is weer zichtbaar en ongewijzigd")
    check(any("too small" in m for m in MELDINGEN), "(a) melding zegt 'too small'")
    ctx = bpy.context
    check(ctx.view_layer.objects.active == mens and mens.select_get(), "(a) de mens is weer actief en geselecteerd")
    # (a2) meteen nog een keer, rechtop op het begin van het nekbot, zonder de mens opnieuw te kiezen
    uit, nieuw, _v = druk(mens, nek, (1.0, 0.0, 0.0, 0.0), kies=False)
    log(f"(a2) uitslag {uit}, nieuwe delen {len(nieuw)}")
    check("FINISHED" in uit and len(nieuw) == 2, "(a2) zonder opnieuw kiezen: de knop werkt meteen weer")

    # (b) controle: rechtop op het begin van het nekbot blijft een nek met Good fit.
    ob, p = figuur(pad)
    uit, nieuw, _v = druk(ob, p["neck"], (1.0, 0.0, 0.0, 0.0))
    passing = [o.get("cj_passing") for o in nieuw]
    log(f"(b) uitslag {uit}, nieuwe delen {len(nieuw)}, passing {passing}")
    check("FINISHED" in uit and len(nieuw) == 2 and "groen" in passing, "(b) rechtop: nek geplaatst met Good fit")
    log(f"KLAAR {len(FOUT)} FOUT")


main()
