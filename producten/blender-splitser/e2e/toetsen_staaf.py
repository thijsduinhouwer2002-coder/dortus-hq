"""Rods instead of pins (issue #1166, lat: Split 3D Print has drill holes, Cleave rods), called from test_kern.py.

A sword-like bar 400 x 30 x 20 mm on an A1 mini (176 mm after the margin), Joint = Rods, 6 mm x 40 mm:
measured on the meshes, not read from the add-on: every hole is found with rays, radius = rod/2 + clearance/2
(clearance on the diameter), depth = half the rod + 0.3 mm, each hole in exactly two pieces, no pin plates,
the panel count is one rod per pair of holes, the result line and README name the rods, export writes no pin
files. Then a 10 mm rod in a 12 mm arm: no hole (wall under 1.2 mm) and the message says why."""
import importlib
import os

import bpy

import modellen
from hulp import dicht, gat_maten, gaten, log, maat, past, pen_objecten, stap, stukken
from toetsen_magneet import figuur

BED = (176.0, 176.0, 178.0)
SPELING = 0.2


def splits(naam, ob, d, lengte):
    inst = bpy.context.scene.split_joints
    inst.printer = "A1MINI"
    inst.speling_mm = SPELING
    inst.verbinder = "ROD"
    inst.staaf_mm = d
    inst.staaf_lengte_mm = lengte
    modellen.actief(ob)
    bpy.ops.split_joints.plan()
    r = bpy.ops.split_joints.split()
    log(f"staaf {naam} {d}x{lengte}: split {r}, meldingen {inst.meldingen!r}")
    return stukken()


def toets(naam, d, lengte, uitmap):
    sleutel = f"{d:g}x{lengte:g}"
    lijst = stukken()
    stap(f"staaf {naam}: meer dan 1 stuk", len(lijst) >= 2, f"{len(lijst)}")
    for ob in lijst:
        ok, slecht, _vol = dicht(ob)
        stap(f"staaf {naam} stuk {ob['sj_stuk']}: waterdicht", ok, f"slechte randen {slecht}")
        stap(f"staaf {naam} stuk {ob['sj_stuk']}: past en groen", past(maat(ob), BED) and ob.get("sj_status") == "groen",
             f"{ob.get('sj_status')}, wand {ob.get('sj_wand_mm')}")
    stap(f"staaf {naam}: geen penplaatjes", not pen_objecten(), str([o.name for o in pen_objecten()]))
    alle = [(ob, g) for ob in lijst for g in gaten(ob)]
    stap(f"staaf {naam}: er zijn staafgaten", len(alle) >= 2, f"{len(alle)} gaten")
    plekken = {}
    for ob, g in alle:
        stap(f"staaf {naam}: gat is een staafgat van {sleutel}", g.get("soort") == "staaf" and g.get("staaf") == sleutel,
             f"{g.get('soort')} {g.get('staaf')}")
        stap(f"staaf {naam}: geen D-vorm", g.get("vorm") != "D", str(g.get("vorm")))
        straal, diepte = gat_maten(ob, g)
        if not stap(f"staaf {naam} stuk {ob['sj_stuk']}: gat gevonden", straal is not None):
            continue
        speling_d = 2.0 * (straal - d / 2.0)
        stap(f"staaf {naam} stuk {ob['sj_stuk']}: speling op de diameter {speling_d:.3f} mm",
             SPELING - 0.01 <= speling_d <= SPELING + 0.04, f"gat r {straal:.3f}, staaf {d:g} mm")
        stap(f"staaf {naam} stuk {ob['sj_stuk']}: diepte {diepte} mm (half {lengte:g} + 0.3)",
             diepte is not None and abs(diepte - (lengte / 2.0 + 0.3)) <= 0.05)
        plekken.setdefault(tuple(round(c, 3) for c in g["p"]), []).append(ob["sj_stuk"])
    for p, wie in plekken.items():
        stap(f"staaf {naam}: gat {p} in twee verschillende stukken", len(wie) == 2 and wie[0] != wie[1], str(wie))
    eig = importlib.import_module("bl_ext.user_default.click_cuts.eigenschappen")
    klik = importlib.import_module("bl_ext.user_default.click_cuts.in_een_klik")
    tel = eig.staven(bpy.context.scene)
    stap(f"staaf {naam}: paneeltelling is een staaf per paar gaten", tel == {sleutel: len(alle) // 2}, str(tel))
    regel = klik.uitslag_tekst(bpy.context.scene)
    stap(f"staaf {naam}: uitslagregel noemt de staven", regel is not None and f"{len(alle) // 2} rods {sleutel} mm" in regel[1],
         str(regel))
    inst = bpy.context.scene.split_joints
    inst.formaat = "STL"
    inst.exportmap = os.path.join(uitmap, f"staaf_{naam}") + os.sep
    r = bpy.ops.split_joints.exporteer()
    bestanden = sorted(os.listdir(inst.exportmap)) if os.path.isdir(inst.exportmap) else []
    stap(f"staaf {naam}: export alleen de stukken, geen pennen",
         r == {"FINISHED"} and len([b for b in bestanden if b.startswith("piece_")]) == len(lijst)
         and not any(b.startswith("pins_") for b in bestanden), str(bestanden))
    leesmij = [b for b in bestanden if b.startswith("README")]
    tekst = open(os.path.join(inst.exportmap, leesmij[0]), encoding="utf-8").read() if leesmij else ""
    stap(f"staaf {naam}: README noemt de staven", f"{len(alle) // 2} rods of {d:g} mm across, {lengte:g} mm long" in tekst,
         repr(tekst[-400:]))


def alles(uitmap):
    inst = bpy.context.scene.split_joints
    try:
        modellen.mm_scene()
        staf = modellen.doos(400.0, 30.0, 20.0)
        splits("staf", staf, 6.0, 40.0)
        toets("staf", 6.0, 40.0, uitmap)
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(uitmap, "staaf.blend"))

        # a 10 mm rod needs 10.1 mm + 2 x 1.2 mm wall = 12.5 mm: the 12 mm arm is too thin, refused with a message
        modellen.mm_scene()
        arm = figuur()
        lijst = splits("arm-dun", arm, 10.0, 30.0)
        m = inst.meldingen
        stap("staaf arm 10 mm: geen gaten in de te dunne arm", sum(len(gaten(o)) for o in lijst) == 0,
             str([len(gaten(o)) for o in lijst]))
        stap("staaf arm 10 mm: melding zegt waarom", "rod" in m and "Glue this joint" in m, repr(m[:300]))
        stap("staaf arm 10 mm: stukken passen en zijn dicht", len(lijst) >= 2 and all(past(maat(o), BED) and dicht(o)[0] for o in lijst))
    finally:
        inst.verbinder = "PIN"
