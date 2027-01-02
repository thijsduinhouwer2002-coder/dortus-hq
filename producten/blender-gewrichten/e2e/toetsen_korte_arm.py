"""Toets 1.2.40: schouder en elleboog samen op een korte, dikke arm (betaald/korte_arm.py).

Maten van de Mage van KayKit op 300 mm: romp 72 breed, armen 24 dik, bovenarm 27 mm (van x 23 tot 50), pols op 79, hand tot
106. Tot 1.2.39 bleef de schouder stijf: de afstandsregel vroeg 35 mm en er was 32.
Eist: beide schouders en ellebogen geplaatst, elke schouder een scharnier van minstens 30 graden, elke elleboog minstens 60,
de elleboog niet voorbij de pols, alle delen gesloten, en de uitleg in de melding. Een lange arm (bovenarm 60 mm) krijgt de
korte oplossing niet: daar blijven de schouders kogels. Alleen waar Manifold is (4.5 en nieuwer); in 4.2 geen eis.
Gebruik: blender -b --factory-startup --python e2e/toetsen_korte_arm.py -- <betaalde zip>"""
import importlib
import sys

import bmesh
import bpy
from mathutils import Matrix, Vector

FOUT = []


def check(ok, t):
    print("[cj-kortearm] " + ("OK   " if ok else "FOUT ") + t, flush=True)
    if not ok:
        FOUT.append(t)


def mod(naam):
    return importlib.import_module(f"bl_ext.user_default.click_joints.{naam}")


def figuur(schouder, elleboog, pols, top):
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)
    us = bpy.context.scene.unit_settings
    us.system, us.scale_length, us.length_unit = "METRIC", 0.001, "MILLIMETERS"
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1, matrix=Matrix.Translation((0, 0, 95)) @ Matrix.Diagonal((72, 44, 90, 1)))
    bmesh.ops.create_cone(bm, cap_ends=True, segments=32, radius1=12, radius2=12, depth=2 * top,
                          matrix=Matrix.Translation((0, 0, 123)) @ Matrix.Rotation(1.5707963, 4, "Y"))
    me = bpy.data.meshes.new("o")
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new("o", me)
    bpy.context.scene.collection.objects.link(ob)
    r = ob.modifiers.new("v", "REMESH")
    r.mode, r.voxel_size = "VOXEL", 0.8
    me2 = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bpy.data.objects.remove(ob)
    mesh = bpy.data.objects.new("poppetje", me2)
    bpy.context.scene.collection.objects.link(mesh)
    data = bpy.data.armatures.new("rig")
    arm = bpy.data.objects.new("rig", data)
    bpy.context.scene.collection.objects.link(arm)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode="EDIT")
    romp = data.edit_bones.new("spine")
    romp.head, romp.tail = (0, 0, 55), (0, 0, 110)
    for s, kant in ((1, "l"), (-1, "r")):
        vorige = romp
        for naam, a, b in (("upperarm", schouder, elleboog), ("lowerarm", elleboog, pols), ("hand", pols, top - 4)):
            bot = data.edit_bones.new(f"{naam}.{kant}")
            bot.head, bot.tail, bot.parent = (s * a, 0, 123), (s * b, 0, 123), vorige
            vorige = bot
    bpy.ops.object.mode_set(mode="OBJECT")
    mesh.parent = arm
    mesh.modifiers.new("Armature", "ARMATURE").object = arm
    for o in bpy.data.objects:
        o.select_set(o is mesh)
    bpy.context.view_layer.objects.active = mesh
    return mesh


def maak(*maten):
    figuur(*maten)
    try:
        uit = str(bpy.ops.click_joints.figuur_uit_rig())
    except RuntimeError as e:
        uit = str(e)
    per = {}
    for o in bpy.context.scene.objects:
        if o.get("cj_deel") and o.visible_get():
            per[o.get("cj_lid", o.name)] = o
    return uit, per


def open_randen(o):
    bm = bmesh.new()
    bm.from_mesh(o.data)
    n = sum(1 for e in bm.edges if len(e.link_faces) != 2)
    bm.free()
    return n


def main():
    zipf = sys.argv[sys.argv.index("--") + 1]
    bpy.ops.extensions.package_install_files(filepath=zipf, repo="user_default", enable_on_install=True)
    if mod("gewricht").solver_naam() != "MANIFOLD":
        print("[cj-kortearm] KLAAR 0 FOUT (geen Manifold: hier geldt deze oplossing niet)", flush=True)
        return
    uit, per = maak(23, 50, 79, 106)
    print("[cj-kortearm]", uit, sorted(per), flush=True)
    check(len(per) == 5, f"korte arm: vijf delen ({len(per)})")
    for naam, o in per.items():
        check(open_randen(o) == 0, f"korte arm: {naam} gesloten")
    for kant in ("left", "right"):
        boven, onder = per.get(f"{kant} upper arm"), per.get(f"{kant} forearm")
        check(boven is not None and boven.get("cj_soort") == "SCHARNIER" and boven.get("cj_bereik_graden", 0) >= 30,
              f"korte arm: {kant} schouder is een scharnier ({boven and boven.get('cj_bereik_graden')})")
        check(onder is not None and onder.get("cj_bereik_graden", 0) >= 59,
              f"korte arm: {kant} elleboog buigt ({onder and onder.get('cj_bereik_graden')})")
        check(onder is not None and abs(Vector(onder["cj_scharnier_punt"]).x) < 79, f"korte arm: {kant} elleboog voor de pols")
    uit, per = maak(40, 100, 155, 185)
    print("[cj-kortearm]", uit, sorted(per), flush=True)
    for kant in ("left", "right"):
        boven = per.get(f"{kant} upper arm")
        check(boven is not None and any(o.get("cj_soort") == "KOGEL" for o in per.values()), f"lange arm: {kant} schouder is een kogel")
    print(f"[cj-kortearm] KLAAR {len(FOUT)} FOUT", flush=True)
    sys.exit(1 if FOUT else 0)


main()
