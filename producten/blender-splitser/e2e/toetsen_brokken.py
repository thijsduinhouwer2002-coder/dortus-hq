"""Clean cuts (schoon.py) and one solid part per number (brokken.py), called from test_kern.py; also alone:
blender -b --factory-startup --python e2e/toetsen_brokken.py -- <zip>

Measured on the meshes (hulp.py), not on what the add-on says:
- a frame that gives 4 cells but needs only one cut becomes 2 parts; with the option off it stays 4 pieces;
- a table with a cut placed by hand through its legs: 5 parts, every leg its own number and its own pin, no cut undone;
  with the option off 2 pieces, the lower one 4 loose legs (as up to 1.1.21);
- a block with two long horns: the horns come off as parts, no part holds two loose chunks;
- a barbell with a thin middle: Clean cuts goes through the thin bar, even cuts through the thick end;
- every part together is the whole model, watertight, on the bed, and every neighbor has a pin or a note;
- te_monteren: a ring of four parts with pins in two directions can be built, three parts that hold
  each other in three directions not."""
import importlib
import os
import sys

import bmesh
import bpy
from mathutils import Matrix

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import modellen  # noqa: E402
from hulp import buren_gemeten, dicht, gaten, log, losse_brokken, maat, past, snijvlakken, stap, stukken  # noqa: E402

BED = (176.0, 176.0, 178.0)  # A1 mini minus the margin


def blokken(naam, *dozen):
    """One closed solid from overlapping boxes ((x0, y0, z0), (x1, y1, z1)) in mm, joined by the 1 mm voxel copy."""
    bm = bmesh.new()
    for mn, mx in dozen:
        g = bmesh.ops.create_cube(bm, size=1.0)["verts"]
        midden = [(a + b) / 2.0 for a, b in zip(mn, mx)]
        bmesh.ops.transform(bm, verts=g, matrix=Matrix.Translation(midden) @ Matrix.Diagonal(
            [b - a for a, b in zip(mn, mx)] + [1.0]))
    return modellen.waterdicht(modellen._object(naam, bm), 1.0)


def heel_goed(naam, ob, lijst):
    for o in lijst:
        nr = int(o["sj_stuk"])
        stap(f"{naam} stuk {nr}: één heel deel", len(losse_brokken(o)) == 1, str([round(v) for v in losse_brokken(o)]))
        stap(f"{naam} stuk {nr}: dicht en past", dicht(o)[0] and past(maat(o), BED), str([round(v, 1) for v in maat(o)]))
        buren = buren_gemeten(o, lijst)
        met_pen = {int(g["buur"]) for g in gaten(o)}
        stap(f"{naam} stuk {nr}: een pen naar elke buur", met_pen == buren and buren, f"buren {buren}, pennen {met_pen}")
    heel, samen = dicht(ob)[2], sum(dicht(o)[2] for o in lijst)
    stap(f"{naam}: samen het hele model", 0.98 * heel < samen <= 1.0005 * heel, f"{samen / heel:.4f}")


def nieuw(naam, *dozen, schone=True, hele=True):
    s = modellen.mm_scene()
    inst = s.split_joints
    inst.printer, inst.schone_snedes, inst.hele_delen = "A1MINI", schone, hele
    ob = blokken(naam, *dozen)
    modellen.actief(ob)
    return s, ob


RAAM = (((0, 0, 0), (120, 40, 40)), ((40, 0, 0), (80, 40, 240)), ((40, 0, 200), (200, 40, 240)))
TAFEL = (((0, 0, 120), (160, 160, 150)),) + tuple(((x, y, 0), (x + 30, y + 30, 130)) for x in (0, 130) for y in (0, 130))
HOORNS = (((0, 0, 0), (150, 80, 100)), ((10, 25, 90), (40, 55, 300)), ((110, 25, 90), (140, 55, 300)))
HALTER = (((0, 0, 0), (160, 100, 100)), ((150, 40, 40), (180, 60, 60)), ((170, 0, 0), (250, 100, 100)))


def alles(uitmap=None):
    try:
        for hele, n in ((True, 2), (False, 4)):
            s, ob = nieuw("Frame", *RAAM, schone=False, hele=hele)
            bpy.ops.split_joints.split_to_fit()
            lijst = stukken()
            stap(f"raam: 4 cellen geven {n} delen (hele delen {hele})", len(lijst) == n, str(len(lijst)))
            if hele:
                heel_goed("raam", ob, lijst)

        for hele, n in ((True, 5), (False, 2)):
            s, ob = nieuw("Table", *TAFEL, hele=hele)
            bpy.ops.split_joints.snede_erbij(as_=2)
            snede = next(o for o in bpy.data.collections["Click Cuts cut planes"].objects)
            snede.sj_plek_mm = 60.0
            modellen.actief(ob)
            bpy.ops.split_joints.split()
            lijst = stukken()
            stap(f"tafel: snede met de hand geeft {n} delen (hele delen {hele})", len(lijst) == n, str(len(lijst)))
            if hele:
                heel_goed("tafel", ob, lijst)
                stap("tafel: de snede met de hand bleef staan", abs(snijvlakken()[0][1] - 60.0) < 0.05, str(snijvlakken()))
                stap("tafel: per poot precies één gat", sorted(len(gaten(o)) for o in lijst) == [1, 1, 1, 1, 4],
                     str([len(gaten(o)) for o in lijst]))
            else:
                stap("tafel: optie uit, 4 losse poten onder één nummer zoals voorheen",
                     sorted(len(losse_brokken(o)) for o in lijst) == [1, 4], str([len(losse_brokken(o)) for o in lijst]))

        s, ob = nieuw("Horns", *HOORNS)
        bpy.ops.split_joints.split_to_fit()
        lijst = stukken()
        stap("hoorns: elke hoorn een eigen deel", len(lijst) == 3, f"{len(lijst)} delen, snedes {snijvlakken()}")
        heel_goed("hoorns", ob, lijst)

        for schone in (True, False):
            s, ob = nieuw("Barbell", *HALTER, schone=schone)
            bpy.ops.split_joints.split_to_fit()
            x = snijvlakken()[0][1]
            stap(f"halter: snede {'door de dunne stang' if schone else 'in het midden'} (schone snedes {schone})",
                 (160.0 < x < 170.0) if schone else abs(x - 125.0) < 1.0, f"x {x:.1f}")
            heel_goed(f"halter {schone}", ob, stukken())

        br = importlib.import_module("bl_ext.user_default.click_cuts.brokken")
        ring = [("a", "b", 0), ("c", "d", 0), ("a", "c", 2), ("b", "d", 2)]
        stap("te_monteren: vier delen in een ring kan", br.te_monteren("abcd", ring))
        stap("te_monteren: twee delen met pennen in twee richtingen kan niet",
             not br.te_monteren("ab", [("a", "b", 0), ("a", "b", 2)]))
        stap("te_monteren: drie delen die elkaar in drie richtingen vasthouden kan niet",
             not br.te_monteren("acd", [("a", "c", 2), ("a", "d", 0), ("c", "d", 1)]))
        stap("te_monteren: losse delen kunnen altijd", br.te_monteren("abc", []))
    finally:
        inst = bpy.context.scene.split_joints
        inst.schone_snedes = inst.hele_delen = True
        log("brokken klaar")


if __name__ == "__main__":
    from hulp import fouten
    bpy.ops.extensions.package_install_files(filepath=sys.argv[sys.argv.index("--") + 1], repo="user_default",
                                             enable_on_install=True)
    alles()
    log(f"KLAAR {len(fouten)} FOUT {fouten}")
