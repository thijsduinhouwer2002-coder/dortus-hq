"""Toets 1.2.41: de nek van een poppetje met een groot hoofd (betaald/nek_taille.py).

Een bol hoofd van 110 mm op een romp van 200 mm hoog, met de kop van het nekbot in de taille. Tot 1.2.40 lag de snede midden
in het gezicht. Eist: de nek wordt gesneden, beide delen gesloten, het hoofd beweegt minstens MIN_GRADEN, en het hoofd houdt
zijn kin: hooguit 4% van het hoofd boven de taille is weg. Een figuur met een gewoon hoofd gaat niet langs deze weg.
Gebruik: blender -b --factory-startup --python e2e/toetsen_nek_taille.py -- <betaalde zip>"""
import importlib
import sys

import bmesh
import bpy
from mathutils import Matrix

FOUT = []
TAILLE_Z = 105.0
KAAK_Z = TAILLE_Z - 9


def check(ok, t):
    print("[cj-taille] " + ("OK   " if ok else "FOUT ") + t, flush=True)
    if not ok:
        FOUT.append(t)


def mod(naam):
    return importlib.import_module(f"bl_ext.user_default.click_joints.{naam}")


def figuur(hoofd_r, kaak=False):
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)
    us = bpy.context.scene.unit_settings
    us.system, us.scale_length, us.length_unit = "METRIC", 0.001, "MILLIMETERS"
    top = TAILLE_Z - 8 + hoofd_r
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=48, radius1=34, radius2=18, depth=TAILLE_Z, matrix=Matrix.Translation((0, 0, TAILLE_Z / 2)))
    bmesh.ops.create_cone(bm, cap_ends=True, segments=48, radius1=16, radius2=16, depth=30, matrix=Matrix.Translation((0, 0, TAILLE_Z)))
    bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=24, radius=hoofd_r, matrix=Matrix.Translation((0, 0, top)))
    if kaak:  # een onderkaak die aan de hals zit en vrij voor de borst hangt (Wendigo, ronde 2)
        bmesh.ops.create_cube(bm, size=1, matrix=Matrix.Translation((0, -32, KAAK_Z)) @ Matrix.Diagonal((34, 52, 6, 1)))
    me = bpy.data.meshes.new("o")
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new("o", me)
    bpy.context.scene.collection.objects.link(ob)
    r = ob.modifiers.new("v", "REMESH")
    r.mode, r.voxel_size = "VOXEL", 0.9
    me2 = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bpy.data.objects.remove(ob)
    mesh = bpy.data.objects.new("pop", me2)
    data = bpy.data.armatures.new("rig")
    arm = bpy.data.objects.new("rig", data)
    for o in (mesh, arm):
        bpy.context.scene.collection.objects.link(o)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode="EDIT")
    ouder = None
    for naam, a, b in (("spine", 30, 95), ("neck", TAILLE_Z - 3, TAILLE_Z + 12), ("head", TAILLE_Z + 12, top + hoofd_r)):
        x = data.edit_bones.new(naam)
        x.head, x.tail, x.parent = (0, 0, a), (0, 0, b), ouder
        ouder = x
    bpy.ops.object.mode_set(mode="OBJECT")
    if kaak:
        hoofd, romp = mesh.vertex_groups.new(name="head"), mesh.vertex_groups.new(name="spine")
        for v in mesh.data.vertices:
            bij_hoofd = v.co.z > TAILLE_Z or (v.co.y < -24 and abs(v.co.z - KAAK_Z) < 5)
            (hoofd if bij_hoofd else romp).add([v.index], 1.0, "REPLACE")
    mesh.parent = arm
    mesh.modifiers.new("Armature", "ARMATURE").object = arm
    for o in bpy.data.objects:
        o.select_set(o is mesh)
    bpy.context.view_layer.objects.active = mesh
    return mesh


def volume(me, boven):
    bm = bmesh.new()
    bm.from_mesh(me)
    bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, boven), plane_no=(0, 0, 1), clear_inner=True)
    bmesh.ops.holes_fill(bm, edges=[e for e in bm.edges if e.is_boundary], sides=0)
    uit = abs(bm.calc_volume())
    bm.free()
    return uit


def knop():
    try:
        return str(bpy.ops.click_joints.figuur_uit_rig())
    except RuntimeError as e:
        return str(e)


bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.extensions.package_install_files(filepath=sys.argv[sys.argv.index("--") + 1], repo="user_default", enable_on_install=True)
if mod("gewricht").solver_naam() == "MANIFOLD":
    mesh = figuur(55)
    boven = TAILLE_Z + 12  # hierboven is alles hoofd, ruim buiten de bol van het gewricht
    was = volume(mesh.data, boven)
    uit = knop()
    delen = {o["cj_deel"]: o for o in bpy.context.scene.objects if o.get("cj_deel") in ("A", "B") and o.visible_get()}
    print("[cj-taille]", uit[:160], sorted(delen), flush=True)
    check(set(delen) == {"A", "B"}, "de nek is gesneden")
    if set(delen) == {"A", "B"}:
        check(all(mod("gesloten").is_gesloten(o.data)[0] for o in delen.values()), "beide delen gesloten")
        graden = mod("betaald.rig").kogel_graden(list(delen.values()))
        check(graden >= 5, f"het hoofd beweegt {graden:.0f} graden")
        me = delen["B"].data.copy()
        me.transform(mod("uit_elkaar").echte_matrix(delen["B"]))
        nu = volume(me, boven)
        check(nu > 0.96 * was, f"het hoofd houdt zijn kin: {100 * nu / was:.1f}% van het volume boven z {boven:.0f}")
    mesh = figuur(55, kaak=True)
    # Heeft het skelet voeten, dan rekent de knop met een rechtgezette kopie (recht_bot.py): ook dan de huid vinden.
    kopie = type("Rig", (), {"data": mesh.parent.data})()
    check(len(mod("betaald.nek_kaak").huid(bpy.context, kopie)) > 100, "de huid van het hoofd is ook met een rechtgezet skelet te vinden")
    print("[cj-taille] kaak:", knop()[:160], flush=True)
    romp = [o for o in bpy.context.scene.objects if o.get("cj_deel") == "A" and o.visible_get()]
    aan_romp = sum(1 for o in romp for v in o.data.vertices if (o.matrix_world @ v.co).y < -40 and abs((o.matrix_world @ v.co).z - KAAK_Z) < 5)
    check(aan_romp == 0, f"een onderkaak blijft nooit aan de romp: {aan_romp} punten, nek {'wel' if romp else 'niet'} gesneden")
    from mathutils import Vector
    for r, groot in ((55, True), (22, False)):
        mesh = figuur(r)
        rig = mod("betaald.rig")
        bvh = rig.bvh_van(mesh, bpy.context.evaluated_depsgraph_get())
        m = Matrix.Translation(Vector((0, 0, TAILLE_Z - 3)))
        gevonden = mod("betaald.nek_taille").taille(bvh, m, max(mesh.dimensions))
        check((gevonden is not None) == groot, f"hoofd van {2 * r} mm: {'wel' if groot else 'niet'} langs deze weg")
print(f"[cj-taille] KLAAR {len(FOUT)} FOUT", flush=True)
sys.exit(1 if FOUT else 0)
