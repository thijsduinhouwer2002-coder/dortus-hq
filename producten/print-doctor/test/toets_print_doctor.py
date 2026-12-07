"""Print Doctor toetsen met pip-bpy: python3 test/toets_print_doctor.py (vanuit producten/print-doctor).
Maakt kapotte modellen, draait Check, Fix in one click en Lay flat, en meldt GOED of FOUT per toets."""
import math
import os
import sys

import bpy  # noqa: F811  (bpy first, then bmesh)
import bmesh

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import print_doctor  # noqa: E402
from print_doctor import dokter  # noqa: E402

print_doctor.register()
fouten = 0


def toets(naam, ok, extra=""):
    global fouten
    print(("GOED " if ok else "FOUT ") + naam + (" " + extra if extra else ""))
    if not ok:
        fouten += 1


def leeg():
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)


def nieuw(naam, maak):
    me = bpy.data.meshes.new(naam)
    bm = bmesh.new()
    maak(bm)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(naam, me)
    bpy.context.scene.collection.objects.link(ob)
    for o in [x for x in bpy.context.view_layer.objects if x is not None]:
        o.select_set(False)
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob
    return ob


def check_fix(ob, naam, verwacht_kapot=True):
    bpy.ops.print_doctor.check()
    voor = dict(ob["pd_uitslag"])
    toets(naam + ": Check ziet het probleem", bool(not voor["gesloten"] or voor["klein"] or voor["omgedraaid"]) == verwacht_kapot,
          "open={open} fout={fout} om={omgedraaid} klein={klein} los={los}".format(**voor))
    bpy.ops.print_doctor.fix()
    na = dict(ob["pd_uitslag"])
    toets(naam + ": na Fix waterdicht", na["gesloten"] and na["fout"] == 0 and na["volume_cm3"] > 0,
          "fout={fout} vol={volume_cm3:.2f} stappen={}".format(dict(ob["pd_stappen"]), **na))
    toets(naam + ": na Fix geen eilandjes of omgedraaide vlakken", not na["klein"] and not na["omgedraaid"])
    return voor, na


bpy.context.scene.unit_settings.scale_length = 0.001  # model in mm

# 1. Bol met drie gaten plus een klein los eilandje (kruimel)
leeg()


def bol_gaten(bm):
    bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=16, radius=20.0)
    bm.faces.ensure_lookup_table()
    bmesh.ops.delete(bm, geom=[bm.faces[40], bm.faces[200], bm.faces[333]], context="FACES_ONLY")
    r = bmesh.ops.create_cube(bm, size=0.5)
    bmesh.ops.translate(bm, verts=r["verts"], vec=(40.0, 0.0, 0.0))


ob = nieuw("bol_gaten", bol_gaten)
voor, na = check_fix(ob, "bol met gaten en kruimel")
toets("bol: 3 gaten dicht en 1 eilandje weg", ob["pd_stappen"]["gaten"] == 3 and ob["pd_stappen"]["eilandjes"] == 1)
toets("bol: volume klopt (bol r=20 mm is ongeveer 33 cm3)", 31.0 < na["volume_cm3"] < 33.6, "{:.2f}".format(na["volume_cm3"]))

# 2. Kubus met alle randen los (dubbele punten zoals na een OBJ- of STL-import)
leeg()


def kubus_los(bm):
    bmesh.ops.create_cube(bm, size=20.0)
    bmesh.ops.split_edges(bm, edges=bm.edges[:])


ob = nieuw("kubus_los", kubus_los)
voor, na = check_fix(ob, "kubus met dubbele punten")
toets("kubus: punten samengevoegd", ob["pd_stappen"]["samengevoegd"] > 0 and len(ob.data.vertices) == 8,
      "{} punten".format(len(ob.data.vertices)))
toets("kubus: volume 8 cm3", abs(na["volume_cm3"] - 8.0) < 1e-3, "{:.3f}".format(na["volume_cm3"]))

# 3. Kubus met de helft van de vlakken binnenstebuiten
leeg()


def kubus_om(bm):
    bmesh.ops.create_cube(bm, size=20.0)
    bm.faces.ensure_lookup_table()
    bmesh.ops.reverse_faces(bm, faces=bm.faces[:2])


ob = nieuw("kubus_om", kubus_om)
voor, na = check_fix(ob, "kubus binnenstebuiten")
toets("kubus om: Check telt 2 omgedraaide vlakken", voor["omgedraaid"] == 2, str(voor["omgedraaid"]))

# 4. Helemaal binnenstebuiten (alle normalen naar binnen: negatief volume)
leeg()


def kubus_alles_om(bm):
    bmesh.ops.create_cube(bm, size=20.0)
    bmesh.ops.reverse_faces(bm, faces=bm.faces[:])


ob = nieuw("kubus_alles_om", kubus_alles_om)
voor, na = check_fix(ob, "kubus helemaal binnenstebuiten")
toets("alles om: Check telt 6 omgedraaide vlakken", voor["omgedraaid"] == 6, str(voor["omgedraaid"]))
toets("alles om: volume eerst negatief, daarna 8 cm3", voor["volume_cm3"] < 0 and abs(na["volume_cm3"] - 8.0) < 1e-3)

# 5. Donut met losse punten en randen en een gat
leeg()


def donut(bm):
    bmesh.ops.create_cone(bm, cap_ends=True, segments=24, radius1=15.0, radius2=15.0, depth=10.0)
    bm.faces.ensure_lookup_table()
    bmesh.ops.delete(bm, geom=[bm.faces[5]], context="FACES_ONLY")
    a = bm.verts.new((50.0, 0.0, 0.0))
    b = bm.verts.new((55.0, 0.0, 0.0))
    bm.edges.new((a, b))
    bm.verts.new((-50.0, 0.0, 0.0))


ob = nieuw("cilinder", donut)
voor, na = check_fix(ob, "cilinder met gat en losse rommel")
toets("cilinder: rommel weg", ob["pd_stappen"]["rommel"] >= 3, str(dict(ob["pd_stappen"])))

# 6. Heel model: Check zegt klaar, Fix verandert niets
leeg()
ob = nieuw("goed", lambda bm: bmesh.ops.create_icosphere(bm, subdivisions=3, radius=10.0))
bpy.ops.print_doctor.check()
toets("goed model: Check zegt klaar", ob["pd_uitslag"]["gesloten"] and not ob["pd_uitslag"]["omgedraaid"])
n_voor = len(ob.data.vertices)
bpy.ops.print_doctor.fix()
toets("goed model: Fix laat het zoals het was", len(ob.data.vertices) == n_voor and
      not any(ob["pd_stappen"].values()), str(dict(ob["pd_stappen"])))

# 7. Lay flat: scheve kubus komt met een vlak plat op z=0
leeg()
ob = nieuw("scheef", lambda bm: bmesh.ops.create_cube(bm, size=20.0))
ob.rotation_euler = (math.radians(30), math.radians(20), math.radians(10))
ob.location = (5.0, 5.0, 40.0)
bpy.context.view_layer.update()
bpy.ops.print_doctor.lay_flat()
bpy.context.view_layer.update()
zs = [(ob.matrix_world @ v.co).z for v in ob.data.vertices]
toets("lay flat: laagste punt op z=0", abs(min(zs)) < 1e-4, "{:.5f}".format(min(zs)))
toets("lay flat: 4 punten plat op het bed", sum(1 for z in zs if abs(z) < 1e-3) == 4, str(sorted(round(z, 3) for z in zs)))

# 8. Lay flat op een bol (geen plat vlak dat onderkant kan zijn): blijft staan, wel op het bed
leeg()
ob = nieuw("bol", lambda bm: bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=16, radius=10.0))
ob.location = (0.0, 0.0, 30.0)
bpy.context.view_layer.update()
bpy.ops.print_doctor.lay_flat()
bpy.context.view_layer.update()
zs = [(ob.matrix_world @ v.co).z for v in ob.data.vertices]
toets("lay flat bol: op het bed", abs(min(zs)) < 1e-4)

print_doctor.unregister()
print("KLAAR: {} FOUT".format(fouten))
sys.exit(1 if fouten else 0)
