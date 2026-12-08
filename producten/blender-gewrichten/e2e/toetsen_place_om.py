"""Toets 8 dec (melding koper, scharnier_om.py): Place hinge met as-bron View direction en een cursor vlak bij het
eind van een lid, met de cursor-Z naar het lange stuk. Deel A (onder H, langs -L) is dan maar 6 mm lang en de
sleuf past er niet in: voor de reparatie "Tight: too little limb past this joint". Het lid gaat aan de andere kant
nog 34 mm door, dus het gespiegelde scharnier (A en B gewisseld, zelfde as en buigkant) moet lukken.
Eisen: (a) View direction: FINISHED, twee gesloten delen, L van de delen omgedraaid (-X), H langs dezelfde lijn
(wereld-Y), buigkant gelijk aan die zonder spiegelen; (b) as-bron Cursor op dezelfde plek: nog steeds geweigerd
met TIGHT_KORT (daar verandert niets). Regels met [cj-betaald]."""
import sys

import bpy
from mathutils import Vector

import figuren
from hulp_scharnier import cursor as _cursor


def _plaats(as_bron):
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)
    figuren.mm_scene()
    inst = bpy.context.scene.click_joints
    inst.speling_mm, inst.as_bron, inst.uit_elkaar = 0.2, as_bron, False
    staaf = figuren.staaf("staaf", 5.0)  # langs X van -20 tot 20
    figuren.maak_actief(staaf)
    # Cursor 6 mm van het eind op -X; Z van de cursor (lidas) naar +X, X van de cursor langs Y (voor as-bron Cursor).
    _cursor((-14.0, 0, 0), Vector((0, 1, 0)), Vector((0, 0, 1)), Vector((1, 0, 0)))
    try:
        r = bpy.ops.click_joints.plaats_scharnier(stand="115", kijk_richting=(0.0, 1.0, 0.0), kijk_omhoog=(0.0, 0.0, 1.0))
    except RuntimeError as e:
        r = f"fout {str(e).strip()[:200]}"
    return r, staaf


def toets(stap, eigen):
    neus = sys.modules[eigen + ".betaald.scharnier_neus"]
    gesloten = sys.modules[eigen + ".gesloten"]
    r, staaf = _plaats("KIJK")
    a, b = bpy.data.objects.get("staaf_A"), bpy.data.objects.get("staaf_B")
    stap("Place hinge vlak bij het eind (View direction): geplaatst", r == {"FINISHED"} and a is not None and b is not None,
         f"{r} weigering {staaf.get('cj_weigering')}")
    if a is not None and b is not None:
        ga, gb = gesloten.is_gesloten(a), gesloten.is_gesloten(b)
        lid, h, buig = Vector(a["cj_as"]), Vector(a["cj_scharnier_as"]), Vector(a["cj_buigkant"])
        stap("  twee gesloten delen", ga[0] and gb[0], f"A {ga[1]} B {gb[1]}")
        stap("  gespiegeld: L naar -X, H langs Y, buigkant loodrecht op beide",
             lid.dot(Vector((-1, 0, 0))) > 0.999 and abs(abs(h.y) - 1) < 1e-6 and abs(buig.dot(lid)) < 1e-6
             and abs(buig.dot(h)) < 1e-6, f"L {tuple(round(c, 3) for c in lid)} H {tuple(round(c, 3) for c in h)}")
        vorm = sys.modules[eigen + ".betaald.scharnier_vorm"]
        om = sys.modules[eigen + ".betaald.scharnier_om"]
        buig0 = vorm.scharnier_assen(Vector((1, 0, 0)), kijk=Vector((0, 1, 0)), omhoog=Vector((0, 0, 1)))[1]
        stap("  1.2.19: buigkant gelijk aan die zonder spiegelen", (buig - buig0).length < 1e-6,
             f"{tuple(round(c, 3) for c in buig)} tegen {tuple(round(c, 3) for c in buig0)}")
        stap("  1.2.19: melding zegt dat het gespiegeld is", om.MELDING in (a.get("cj_melding") or ""),
             str(a.get("cj_melding")))
    r2, staaf2 = _plaats("CURSOR")
    stap("Place hinge vlak bij het eind (as-bron Cursor): blijft TIGHT_KORT",
         r2 == {"CANCELLED"} and staaf2.get("cj_weigering") == neus.TIGHT_KORT, f"{r2} {staaf2.get('cj_weigering')}")
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)
