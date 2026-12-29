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
import math
import os
import random
import sys
import time

import bmesh
import bpy
from mathutils import Matrix, Vector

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


def losse_vormen(zaad):
    """A beam with boxes, cones, balls and a ring pushed through it at every angle, 400 mm, as loose shells."""
    r = random.Random(f"mech{zaad}")
    u = r.uniform
    bm = bmesh.new()

    def draai(a, b, c):
        return Matrix.Rotation(a, 4, "X") @ Matrix.Rotation(b, 4, "Y") @ Matrix.Rotation(c, 4, "Z")

    def doos(c, m, d):
        g = bmesh.ops.create_cube(bm, size=1.0)["verts"]
        bmesh.ops.transform(bm, verts=g, matrix=Matrix.Translation(c) @ draai(*d) @ Matrix.Diagonal((*m, 1.0)))

    doos((0, 0, 0), (u(140, 220), 30, 30), (0, u(-0.2, 0.2), 0))
    for _ in range(r.randint(8, 18)):
        c, soort = (u(-90, 90), u(-18, 18), u(-20, 20)), r.random()
        if soort < 0.4:
            doos(c, (u(20, 60), u(20, 60), u(20, 90)), (u(0, 1), u(0, 1), u(0, 1)))
        elif soort < 0.7:
            bmesh.ops.create_cone(bm, cap_ends=True, segments=24, radius1=u(8, 22), radius2=u(8, 22), depth=u(50, 130),
                                  matrix=Matrix.Translation(c) @ draai(u(0, 3), u(0, 3), 0))
        else:
            bmesh.ops.create_icosphere(bm, subdivisions=2, radius=u(12, 32), matrix=Matrix.Translation(c))
    ob = modellen._object("Machine", bm)
    ob.data.transform(Matrix.Scale(400.0 / max(maat(ob)), 4))
    return ob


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

        # keuring 25 dec M1: a cut placed by hand near an end is never undone, also not with long rods
        for as_, plek, n, soort in ((2, 5.0, 2, "PIN"), (2, 6.0, 5, "PIN"), (0, 20.0, 2, "ROD")):
            s, ob = nieuw("Edge", *(TAFEL if n == 5 else (((0, 0, 0), (170, 80, 60)),)))
            s.split_joints.verbinder = soort
            bpy.ops.split_joints.snede_erbij(as_=as_)
            bpy.data.collections["Click Cuts cut planes"].objects[0].sj_plek_mm = plek
            modellen.actief(ob)
            bpy.ops.split_joints.split()
            stap(f"rand: eigen snede op {plek:g} mm blijft ({soort})", len(stukken()) == n, f"{len(stukken())} delen, verwacht {n}")
            s.split_joints.verbinder = "PIN"

        # Plan cuts, move a cut, Split to fit: the moved cut stays
        s, ob = nieuw("Moved", ((0, 0, 0), (250, 80, 60)))
        bpy.ops.split_joints.plan()
        bpy.data.collections["Click Cuts cut planes"].objects[0].sj_plek_mm = 110.0
        modellen.actief(ob)
        bpy.ops.split_joints.split_to_fit()
        stap("verschoven na Plan cuts: Split to fit houdt de snede", abs(snijvlakken()[0][1] - 110.0) < 0.1, str(snijvlakken()))

        # nakeuring 25 dec: the same on a model with loose seams (every GLB) or an open bottom, also after a split
        for soort in ("naden", "bodem"):
            s, ob = nieuw("Seams", ((0, 0, 0), (400, 100, 60)))
            bm = bmesh.new()
            bm.from_mesh(ob.data)
            if soort == "naden":
                bmesh.ops.split_edges(bm, edges=bm.edges)
            else:
                bm.normal_update()
                bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.normal.z < -0.5], context="FACES_ONLY")
            bm.to_mesh(ob.data)
            bm.free()
            modellen.actief(ob)
            bpy.ops.split_joints.plan()
            for plek in (150.0, 170.0):  # first between Plan cuts and Split to fit, then after the split
                bpy.data.collections["Click Cuts cut planes"].objects[0].sj_plek_mm = plek
                ob.hide_set(False)
                modellen.actief(ob)
                bpy.ops.split_joints.split_to_fit()
                stap(f"open model ({soort}): Split to fit houdt de snede op {plek:g}",
                     len(stukken()) == 3 and abs(snijvlakken()[0][1] - plek) < 0.1, str(snijvlakken()))  # A1 mini: 2 cuts

        # nakeuring: no number through a thin slab between two own cuts
        s, ob = nieuw("Slab", ((0, 0, 0), (100, 80, 60)))
        for plek in (30.0, 30.8):
            bpy.ops.split_joints.snede_erbij(as_=2)
            c = [o for o in bpy.data.collections["Click Cuts cut planes"].objects if o.sj_plek_mm not in (30.0,)]
            c[-1].sj_plek_mm = plek
        modellen.actief(ob)
        bpy.ops.split_joints.split()
        stap("dun plaatje tussen twee sneden: geen nummer erdoor", len(stukken()) == 3
             and all(o["sj_labels"] == "[]" for o in stukken()), str([(len(stukken()), o["sj_labels"]) for o in stukken()]))

        # laatste keuring 25 dec M1: a figure of loose shapes keeps its pins, also with Clean cuts on
        for naam, bollen in (("Snowman", ((0, 60), (85, 45), (148, 32))), ("Doll", ((0, 90), (110, 60)))):
            for soort in ("PIN", "MAGNET"):
                s = modellen.mm_scene()
                s.split_joints.printer, s.split_joints.verbinder = "A1MINI", soort
                bm = bmesh.new()
                for z, r in bollen:
                    bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=24, radius=r, matrix=Matrix.Translation((0, 0, z)))
                ob = modellen._object(naam, bm)
                modellen.actief(ob)
                bpy.ops.split_joints.split_to_fit()
                zonder = [o["sj_stuk"] for o in stukken() if not gaten(o)]
                stap(f"losse vormen {naam} ({soort}): elk deel een verbinding", len(stukken()) > 1 and not zonder
                     and all(o["sj_status"] == "groen" for o in stukken()), f"{len(stukken())} delen, zonder {zonder}")
                s.split_joints.verbinder = "PIN"
        # keuring 25 dec: a hollow ball with a head pushed through its wall came out solid now and then: only the first
        # point of the hollow was looked at, and it could lie in the head. So also a head right on that point
        for wand in (3.0, 20.0):
            for kant in ("eerste punt", "overkant", "schuin"):
                s = modellen.mm_scene()
                s.split_joints.printer = "A1MINI"
                bm = bmesh.new()
                bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=16, radius=120.0)
                g = bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=16, radius=120.0 - wand)["verts"]
                binnen = [f for f in bm.faces if f.verts[0] in set(g)]
                bmesh.ops.reverse_faces(bm, faces=binnen)
                punt = binnen[0].verts[0].co.normalized()
                richting = {"eerste punt": punt, "overkant": -punt, "schuin": Vector((0.6, 0.5, 0.62)).normalized()}[kant]
                bmesh.ops.create_uvsphere(bm, u_segments=24, v_segments=12, radius=55.0,
                                          matrix=Matrix.Translation(richting * 150.0))
                ob = modellen._object("Hollow", bm)
                modellen.actief(ob)
                bpy.ops.split_joints.split_to_fit()
                # the hollow is at least this much air; a filled one would hold the whole ball
                bol = 4.0 / 3.0 * math.pi * 120.0 ** 3
                hoofd = 4.0 / 3.0 * math.pi * 55.0 ** 3
                schaal = bol - 4.0 / 3.0 * math.pi * (120.0 - wand) ** 3
                samen = sum(dicht(o)[2] for o in stukken())
                stap(f"holle bol, wand {wand:g}, hoofd {kant}: blijft hol",
                     len(stukken()) > 1 and schaal * 0.9 < samen < schaal + hoofd * 1.05, f"{samen / 1000:.0f} cm3, schaal {schaal / 1000:.0f}")

        # last review of 25 dec: a hollow box with a slanted solid tube through its wall turned red and lost material, and
        # with a thick block through the wall it became a filled voxel copy. hol: what the box holds without its hollow
        for naam, aanzet in (("buis", None), ("blok", (70.0, 60.0, 90.0))):
            s = modellen.mm_scene()
            s.split_joints.printer = "A1MINI"
            bm = bmesh.new()
            for m, om in (((180, 170, 240), False), ((164, 154, 224), True)):
                g = bmesh.ops.create_cube(bm, size=1.0, matrix=Matrix.Diagonal((*m, 1.0)))["verts"]
                if om:
                    bmesh.ops.reverse_faces(bm, faces=list({f for v in g for f in v.link_faces}))
            plek = Matrix.Translation((90, 10, 20)) @ Matrix.Rotation(1.1, 4, "Y")
            if aanzet:
                bmesh.ops.create_cube(bm, size=1.0, matrix=plek @ Matrix.Diagonal((*aanzet, 1.0)))
                bij = aanzet[0] * aanzet[1] * aanzet[2]
            else:
                bmesh.ops.create_cone(bm, cap_ends=True, segments=24, radius1=20.0, radius2=20.0, depth=120.0, matrix=plek)
                bij = math.pi * 20.0 ** 2 * 120.0
            ob = modellen._object("Hollow box", bm)
            modellen.actief(ob)
            bpy.ops.split_joints.split_to_fit()
            wand = 180.0 * 170.0 * 240.0 - 164.0 * 154.0 * 224.0
            samen = sum(dicht(o)[2] for o in stukken())
            stap(f"holle doos met {naam} door de wand: hol, compleet en groen", len(stukken()) > 1
                 and 0.97 * wand < samen < 1.02 * (wand + bij) and all(o["sj_status"] == "groen" for o in stukken()),
                 f"{samen / 1000:.0f} cm3, wand {wand / 1000:.0f}, {[(o['sj_stuk'], o['sj_status']) for o in stukken()]}")

        # keuring 25 dec: figures from many loose shapes took minutes with Exact (4.2) and lost their detail
        for zaad in (11, 12, 15):
            s = modellen.mm_scene()
            s.split_joints.printer = "A1MINI"
            ob = losse_vormen(zaad)
            modellen.actief(ob)
            t0 = time.time()
            bpy.ops.split_joints.split_to_fit()
            duur = time.time() - t0
            vlakken = sum(len(o.data.polygons) for o in stukken())
            stap(f"machine uit losse vormen {zaad}: binnen een minuut, zonder voxelkopie", len(stukken()) > 1 and duur < 60.0
                 and vlakken < 100_000 and all(dicht(o)[0] for o in stukken()), f"{duur:.1f} s, {vlakken} vlakken, {len(stukken())} delen")

        # two blocks with a gap on the cut: nothing joins them, so say it
        s = modellen.mm_scene()
        s.split_joints.printer = "A1MINI"
        bm = bmesh.new()
        for z in (75.0, 229.0):
            g = bmesh.ops.create_cube(bm, size=1.0)["verts"]
            bmesh.ops.transform(bm, verts=g, matrix=Matrix.Translation((0, 0, z)) @ Matrix.Diagonal((80.0, 80.0, 150.0, 1.0)))
        ob = modellen._object("Blocks", bm)
        modellen.actief(ob)
        bpy.ops.split_joints.split_to_fit()
        stap("twee losse blokken: melding dat ze niets raken", len(stukken()) == 2
             and s.split_joints.meldingen.count("touches no other piece") == 2, s.split_joints.meldingen)

        # two legs 0.6 mm apart under one body: each leg its own pin
        s = modellen.mm_scene()
        s.split_joints.printer = "A1MINI"
        bm = bmesh.new()
        for mn, mx in (((-60, 0, 170), (60, 50, 220)), ((-40, 5, 0), (-0.3, 45, 190)), ((0.3, 5, 0), (40, 45, 190))):
            g = bmesh.ops.create_cube(bm, size=1.0)["verts"]
            bmesh.ops.transform(bm, verts=g, matrix=Matrix.Translation([(a + b) / 2 for a, b in zip(mn, mx)])
                                @ Matrix.Diagonal([b - a for a, b in zip(mn, mx)] + [1.0]))
        ob = modellen._object("Legs", bm)
        modellen.actief(ob)
        bpy.ops.split_joints.snede_erbij(as_=2)
        bpy.data.collections["Click Cuts cut planes"].objects[0].sj_plek_mm = 100.0
        modellen.actief(ob)
        bpy.ops.split_joints.split()
        stap("twee benen vlak naast elkaar: elk been een pen", len(stukken()) == 3 and all(gaten(o) for o in stukken()),
             str([(o["sj_stuk"], len(gaten(o))) for o in stukken()]))

        # keuring M2: small eyes pushed into a head, no voxel copy. Exact (4.2) dropped them without a word
        for r_oog in (6.0, 12.0, 24.0):
            s = modellen.mm_scene()
            s.split_joints.printer = "A1MINI"
            bm = bmesh.new()
            bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=32, radius=110.0)
            for x in (-35.0, 35.0):
                g = bmesh.ops.create_uvsphere(bm, u_segments=24, v_segments=16, radius=r_oog)["verts"]
                bmesh.ops.translate(bm, verts=g, vec=(x, -101.0, 25.0))
            ob = modellen._object("Head", bm)
            modellen.actief(ob)
            bpy.ops.split_joints.split_to_fit()
            # each eye sticks out of the head to |its middle| + its radius from the middle of the head
            ver = Vector((35.0, -101.0, 25.0)).length + r_oog
            for kant in (-1.0, 1.0):
                r = max((v.co.length for o in stukken() for v in o.data.vertices if v.co.x * kant > 0.0), default=0.0)
                stap(f"oog van {r_oog:g} mm links of rechts ({kant:g}) zit nog in de delen", abs(r - ver) < 0.05 * r_oog,
                     f"verste punt {r:.2f}, verwacht {ver:.2f}")

        s, ob = nieuw("Horns", *HOORNS)
        bpy.ops.split_joints.split_to_fit()
        lijst = stukken()
        stap("hoorns: elke hoorn een eigen deel", len(lijst) == 3, f"{len(lijst)} delen, snedes {snijvlakken()}")
        heel_goed("hoorns", ob, lijst)

        # out of the head (uit_hoofd.py) with a trial cut (proefsplitsing.py): real parts, real pins
        s, ob = nieuw("Doll", ((110, 0, 0), (190, 60, 200)), ((135, 15, 190), (165, 45, 215)), ((120, 0, 210), (180, 60, 270)),
                      ((0, 10, 150), (115, 50, 190)), ((185, 10, 150), (300, 50, 190)))
        t0 = time.time()
        bpy.ops.split_joints.split_to_fit()
        lijst, sn = stukken(), snijvlakken()
        stap("pop: geen snede door het hoofd", len(lijst) > 1 and not any(a == 0 and 118.0 < x < 182.0 or a == 2 and x > 216.0 for a, x in sn), str(sn))
        heel_goed("pop", ob, lijst)
        stap("pop: de proefsnede laat niets achter", "sj_proef" not in bpy.data.collections, f"{time.time() - t0:.0f} s")
        ps = importlib.import_module("bl_ext.user_default.click_cuts.proefsplitsing")
        goed = {"los": 0.0, "kruimels": 0}
        stap("proefsnede: een onderarm op lijm mag, een groot stuk of een kruimel niet", not ps.slechter({"los": 0.04, "kruimels": 0}, goed)
             and ps.slechter({"los": 0.08, "kruimels": 0}, goed) and ps.slechter({"los": 0.0, "kruimels": 1}, goed))
        # and Split listens to it: when no trial cut is good enough, the cut through the head stays
        echt, ps.slechter = ps.slechter, lambda a, b: True
        try:
            nieuw("Doll", ((110, 0, 0), (190, 60, 200)), ((135, 15, 190), (165, 45, 215)), ((120, 0, 210), (180, 60, 270)),
                  ((0, 10, 150), (115, 50, 190)), ((185, 10, 150), (300, 50, 190)))
            bpy.ops.split_joints.split_to_fit()
            sn = snijvlakken()
            stap("pop: valt elke proefsnede tegen, dan blijft het oude plan",
                 any(a == 0 and 118.0 < x < 182.0 or a == 2 and x > 216.0 for a, x in sn), str(sn))
        finally:
            ps.slechter = echt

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
