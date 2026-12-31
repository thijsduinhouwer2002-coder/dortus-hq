"""Cuts moved by hand (review of 25 dec 2026): Split to fit keeps them on the same model, whatever happened to its name or
its watertight copy, and plans again (with a note) when the parts would no longer fit."""
import math
import os
import sys

import bmesh
import bpy
from mathutils import Matrix

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import modellen  # noqa: E402
from hulp import stap, stukken  # noqa: E402

VLAKKEN = "Click Cuts cut planes"
MELDINGEN = ("The size of the model changed", "With your cuts the parts would not fit")


def model(soort, draai=0.0, naam="Own"):
    """A 400 x 120 x 120 mm ball shape: closed, with loose seams (a GLB) or with a hole."""
    s = modellen.mm_scene()
    s.split_joints.printer = "A1"
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=16, radius=1.0)
    bmesh.ops.transform(bm, matrix=Matrix.Diagonal((200.0, 60.0, 60.0, 1.0)), verts=bm.verts)
    if soort == "naden":
        bmesh.ops.split_edges(bm, edges=bm.edges)
    if soort == "gat":
        bm.faces.ensure_lookup_table()
        bmesh.ops.delete(bm, geom=[bm.faces[40]], context="FACES_ONLY")
    ob = modellen._object(naam, bm)
    ob.rotation_euler = [math.radians(draai)] * 3
    klik(ob)
    return s, ob


def klik(ob):
    ob.hide_set(False)
    bpy.context.view_layer.update()
    modellen.actief(ob)


def snede():
    return bpy.data.collections[VLAKKEN].objects[0]


def schuif(mm):
    snede().sj_plek_mm += mm
    return snede().sj_plek_mm


def gemeld():
    return any(m in bpy.context.scene.split_joints.meldingen for m in MELDINGEN)


def blijft(naam, plek):
    r = bpy.ops.split_joints.split_to_fit()
    s = bpy.context.scene
    er = [o.sj_plek_mm for o in bpy.data.collections[VLAKKEN].objects]
    stap(f"eigen snede: {naam}", r == {"FINISHED"} and any(abs(x - plek) < 0.05 for x in er)
         and "kept your moved cuts" in s.get("sj_klik_stappen", "") and not gemeld(),
         f"verwacht {plek:.1f}, er {[round(x, 1) for x in er]}, stappen {s.get('sj_klik_stappen')}")


def opnieuw(naam, melding=True):
    r = bpy.ops.split_joints.split_to_fit()
    s = bpy.context.scene
    niet = [o["sj_stuk"] for o in stukken() if o["sj_status"] != "groen"]
    stap(f"opnieuw gepland: {naam}", r == {"FINISHED"} and not niet and gemeld() == melding
         and "kept your moved cuts" not in s.get("sj_klik_stappen", ""),
         f"niet groen {niet}, stappen {s.get('sj_klik_stappen')}, meldingen {s.split_joints.meldingen[:90]!r}")


def bewaren():
    for soort in ("dicht", "naden", "gat"):
        for draai in (0.0, 30.0):
            wat = f"{soort}, {draai:g} graden"
            s, ob = model(soort, draai)
            bpy.ops.split_joints.plan()
            plek = schuif(12.0)
            klik(ob)
            bpy.ops.split_joints.maak_gesloten()
            blijft(f"plan, schuif, Make watertight, Split to fit ({wat})", plek)
            plek = schuif(-9.0)
            klik(ob)
            blijft(f"na de split het eigen model weer aangeklikt ({wat})", plek)
    # a new name, a deleted copy, a copy of a copy
    s, ob = model("naden", 20.0)
    bpy.ops.split_joints.split_to_fit()
    plek = schuif(12.0)
    ob.name = "Other name"
    bpy.data.objects.remove(bpy.data.objects["Own_watertight"])
    klik(ob)
    blijft("nieuwe naam en kopie gewist", plek)
    klik(bpy.data.objects[s["sj_gesneden_model"]])
    plek = schuif(5.0)
    bpy.ops.split_joints.maak_gesloten()
    blijft("Make watertight op een kopie", plek)
    for soort in ("dicht", "naden"):
        for draai in (0.0, 30.0):
            wat = f"{soort}, {draai:g} graden"
            # model (or its copy) and cuts moved together
            s, ob = model(soort, draai)
            bpy.ops.split_joints.split_to_fit()
            schuif(12.0)
            wie = bpy.data.objects[s["sj_gesneden_model"]]
            wie.location.x += 100.0
            plek = schuif(100.0)
            klik(wie)
            blijft(f"model en sneden samen verplaatst ({wat})", plek)
            # a larger printer
            s.split_joints.printer = "H2D"
            blijft(f"grotere printer ({wat})", plek)
    # a small change of the model: flat bottom, a bit higher
    s, ob = model("dicht")
    bpy.ops.split_joints.split_to_fit()
    plek = schuif(12.0)
    for v in ob.data.vertices:
        v.co.z = max(v.co.z, -58.0) + 0.1
    klik(ob)
    blijft("onderkant 2 mm plat gemaakt", plek)
    # a cut added without Plan cuts
    s, ob = model("dicht")
    bpy.ops.split_joints.snede_erbij(as_=0)
    plek = schuif(15.0)
    klik(ob)
    blijft("Add cut zonder Plan cuts", plek)


def opnieuw_plannen():
    for soort in ("dicht", "naden"):
        s, ob = model(soort)
        bpy.ops.split_joints.split_to_fit()
        schuif(12.0)
        bpy.ops.split_joints.split_to_fit()
        s.split_joints.printer = "A1MINI"
        opnieuw(f"kleinere printer ({soort})")
        s, ob = model(soort)
        bpy.ops.split_joints.split_to_fit()
        schuif(12.0)
        ob.scale = (1.5, 1.5, 1.5)
        klik(ob)
        opnieuw(f"model groter gemaakt ({soort})")
        s, ob = model(soort)
        bpy.ops.split_joints.split_to_fit()
        schuif(12.0)
        ob.location.x += 500.0
        klik(ob)
        opnieuw(f"alleen het model ver verplaatst ({soort})")
    s, ob = model("dicht")
    bpy.ops.split_joints.split_to_fit()
    schuif(12.0)
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0, matrix=Matrix.Diagonal((400.0, 120.0, 120.0, 1.0)))
    klik(modellen._object("Second model", bm))
    opnieuw("ander model op dezelfde plek", melding=False)
    # Shift D: the duplicate is another model, its own first plan, no note about moved cuts
    s, ob = model("dicht")
    bpy.ops.split_joints.split_to_fit()
    schuif(12.0)
    dubbel = ob.copy()
    dubbel.data = ob.data.copy()
    s.collection.objects.link(dubbel)
    dubbel.location.y += 300.0
    klik(dubbel)
    opnieuw("Shift D kopie ernaast", melding=False)
    s, ob = model("dicht")
    bpy.ops.split_joints.snede_erbij(as_=1)
    klik(ob)
    opnieuw("losse Add cut die niet genoeg is voor het bed")
    # Make watertight, then the Split button takes the copy
    s, ob = model("naden")
    bpy.ops.split_joints.plan()
    klik(ob)
    bpy.ops.split_joints.maak_gesloten()
    r = bpy.ops.split_joints.split()
    stap("Make watertight en dan de knop Split werkt", r == {"FINISHED"} and len(stukken()) == 2, f"{r} {len(stukken())}")


def andere_sneden():
    """31 dec 2026: one moved cut left loose slices at the cuts nobody touched (a slice of the trunk of an elephant).
    A 400 mm beam with a fin to the left and one to the right: 270 mm wide, but each half fits the bed."""
    s = modellen.mm_scene()
    s.split_joints.printer = "A1"
    bm = bmesh.new()
    rand = [(-200, -50), (110, -50), (110, -135), (150, -135), (150, -50), (200, -50),
            (200, 50), (-110, 50), (-110, 135), (-150, 135), (-150, 50), (-200, 50)]
    onder = bm.faces.new([bm.verts.new((x, y, 0.0)) for x, y in rand])
    op = bmesh.ops.extrude_face_region(bm, geom=[onder])["geom"]
    bmesh.ops.translate(bm, vec=(0.0, 0.0, 60.0), verts=[v for v in op if isinstance(v, bmesh.types.BMVert)])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    ob = modellen._object("Fins", bm)
    klik(ob)
    bpy.ops.split_joints.split_to_fit()
    per_as = {o["sj_as"]: o for o in bpy.data.collections[VLAKKEN].objects}
    stap("vinnen: twee sneden, twee delen", sorted(per_as) == [0, 1] and len(stukken()) == 2, f"{sorted(per_as)} {len(stukken())}")
    per_as[0].sj_plek_mm += 7.0
    klik(ob)
    blijft("vinnen, de snede in X verschoven", per_as[0].sj_plek_mm)
    stap("vinnen: de snede in Y is niet aangeraakt, dus geen losse plakken", len(stukken()) == 2
         and all(o["sj_status"] == "groen" for o in stukken()), f"{len(stukken())} delen")
    y = next(o for o in bpy.data.collections[VLAKKEN].objects if o["sj_as"] == 1)
    y.sj_plek_mm = 100.0
    klik(ob)
    blijft("vinnen, ook de snede in Y verschoven", 100.0)
    stap("vinnen: door een zelf verschoven snede wordt niets vastgeplakt", len(stukken()) == 3, f"{len(stukken())} delen")


def zelfde_plek():
    """Review of 31 dec 2026: a cut of the user at the place of an old planned cut is a cut of the user."""
    def balk(naam):
        bm = bmesh.new()
        bmesh.ops.create_cube(bm, size=1.0, matrix=Matrix.Diagonal((400.0, 100.0, 60.0, 1.0)))
        ob = modellen._object(naam, bm)
        klik(ob)
        return ob

    def zet(ob, plekken):
        for x in plekken:
            klik(ob)
            col = bpy.data.collections.get(VLAKKEN)
            eerst = set(col.objects) if col else set()
            bpy.ops.split_joints.snede_erbij(as_=0)
            (set(bpy.data.collections[VLAKKEN].objects) - eerst).pop().sj_plek_mm = x
        klik(ob)

    for naam, tweede, weg in (("gewist en zelf teruggezet", False, True), ("op een ander model", True, True),
                              ("de snede van het plan blijft ook", False, False)):
        s = modellen.mm_scene()
        s.split_joints.printer = "A1"
        ob = balk("Beam")
        bpy.ops.split_joints.split_to_fit()
        if weg:
            for o in list(bpy.data.collections[VLAKKEN].objects):
                bpy.data.objects.remove(o)
        if tweede:  # the first model is gone, its old plan is still in the scene
            for o in [ob, *stukken()]:
                bpy.data.objects.remove(o)
            ob = balk("Beam two")
        zet(ob, (0.0, -100.0, 100.0) if weg else (-100.0, 100.0))
        bpy.ops.split_joints.split_to_fit()
        er = sorted(round(o.sj_plek_mm) for o in bpy.data.collections[VLAKKEN].objects)
        stap(f"eigen snede op de plek van het plan: {naam}", er == [-100, 0, 100] and len(stukken()) == 4, f"{er} {len(stukken())} delen")


def alles(_uitmap=None):
    zelfde_plek()
    andere_sneden()
    bewaren()
    opnieuw_plannen()
