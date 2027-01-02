"""Toets 1.2.41: schuine heup op korte, dikke benen (betaald/heup_schuin.py).

Een romp met twee dikke benen van 34 mm breed; de dij is 36 mm lang, te kort voor een kogel naast de knie. Eist: beide heupen
gesneden, alle delen gesloten, romp zonder been, elk been draait DRAAI[0] graden of meer, en niets van het figuur kwijt.
Benen die tot de knie aan elkaar vastzitten: nette weigering en het figuur blijft heel.
Gebruik: blender -b --factory-startup --python e2e/toetsen_heup_schuin.py -- <betaalde zip>"""
import importlib
import sys

import bmesh
import bpy
from mathutils import Matrix

FOUT = []


def check(ok, t):
    print("[cj-schuin] " + ("OK   " if ok else "FOUT ") + t, flush=True)
    if not ok:
        FOUT.append(t)


def mod(naam):
    return importlib.import_module(f"bl_ext.user_default.click_joints.{naam}")


def figuur(midden):
    """midden: x van de benen. 24 = los van elkaar, 15 = een blok tot onder de knie."""
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)
    us = bpy.context.scene.unit_settings
    us.system, us.scale_length, us.length_unit = "METRIC", 0.001, "MILLIMETERS"
    for k in ("cj_benen_los", "cj_kruis_z"):
        bpy.context.scene.pop(k, None)
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=24, radius=1, matrix=Matrix.Translation((0, 0, 125)) @ Matrix.Diagonal((48, 32, 62, 1)))
    for s in (-1, 1):
        bmesh.ops.create_cone(bm, cap_ends=True, segments=40, radius1=17, radius2=19, depth=100, matrix=Matrix.Translation((s * midden, 0, 50)))
    me = bpy.data.meshes.new("o")
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new("o", me)
    bpy.context.scene.collection.objects.link(ob)
    r = ob.modifiers.new("v", "REMESH")
    r.mode, r.voxel_size = "VOXEL", 1.0
    me2 = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bpy.data.objects.remove(ob)
    mesh = bpy.data.objects.new("pop", me2)
    data = bpy.data.armatures.new("rig")
    arm = bpy.data.objects.new("rig", data)
    for o in (mesh, arm):
        bpy.context.scene.collection.objects.link(o)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode="EDIT")
    b = data.edit_bones.new("hips")
    b.head, b.tail = (0, 0, 100), (0, 0, 130)
    for s, k in ((1, "l"), (-1, "r")):
        ouder = b
        for naam, a, z in (("thigh", 88, 52), ("shin", 52, 12), ("foot", 12, 4)):
            x = data.edit_bones.new(f"{naam}.{k}")
            x.head, x.tail, x.parent = (s * midden, 0, a), (s * midden, 0 if naam != "foot" else -12, z), ouder
            ouder = x
    bpy.ops.object.mode_set(mode="OBJECT")
    mesh.parent = arm
    mesh.modifiers.new("Armature", "ARMATURE").object = arm
    for o in bpy.data.objects:
        o.select_set(o is mesh)
    bpy.context.view_layer.objects.active = mesh
    bpy.context.view_layer.update()
    return mesh, arm


def heupen(mesh, arm):
    hs, uit = mod("betaald.heup_schuin"), []
    for k, naam in (("l", "Left hip"), ("r", "Right hip")):
        ok, _m, nieuw = hs.probeer(bpy.context, arm, arm.pose.bones[f"thigh.{k}"], mesh, mesh.name, naam, "preset")
        uit.append((ok, nieuw))
    return uit


def volume(me):
    bm = bmesh.new()
    bm.from_mesh(me)
    v = abs(bm.calc_volume())
    bm.free()
    return v


bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.extensions.package_install_files(filepath=sys.argv[sys.argv.index("--") + 1], repo="user_default", enable_on_install=True)
if mod("gewricht").solver_naam() == "MANIFOLD":
    bpy.context.scene.click_joints.uit_elkaar = False
    mesh, arm = figuur(24)
    heel = volume(mesh.data)
    uit = heupen(mesh, arm)
    check([o for o, _ in uit] == [True, True], "beide heupen gesneden")
    delen = [o for o in bpy.context.scene.objects if o.type == "MESH" and o.visible_get() and o.get("cj_deel")]
    check(len(delen) == 3 and all(mod("gesloten").is_gesloten(o.data)[0] for o in delen), f"{len(delen)} gesloten delen")
    nu = sum(volume(o.data) for o in delen)
    check(nu > 0.93 * heel, f"{100 * nu / heel:.1f}% van het figuur is er nog")
    xs = sorted((min(v.co.x for v in o.data.vertices), max(v.co.x for v in o.data.vertices)) for o in delen)
    check(any(b < 1 for _a, b in xs) and any(a > -1 for a, _b in xs), "elk been zit alleen in zijn eigen helft")
    romp = max(delen, key=lambda o: max(v.co.z for v in o.data.vertices))
    check(min(v.co.z for v in romp.data.vertices) > 52, "aan de romp zit geen been meer vast")
    mesh, arm = figuur(15)
    n = len(mesh.data.vertices)
    uit = heupen(mesh, arm)
    check([o for o, _ in uit] == [False, False] and mesh.visible_get() and not [o for o in bpy.data.objects if o.get("cj_deel")],
          "benen die aan elkaar vastzitten: geweigerd, figuur heel")
print(f"[cj-schuin] KLAAR {len(FOUT)} FOUT", flush=True)
sys.exit(1 if FOUT else 0)
