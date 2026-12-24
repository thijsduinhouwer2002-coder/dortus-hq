"""Tijdelijke proef: werkt Click Joints (gratis) op Windows en Mac net als op Linux?

blender -b --factory-startup -P proef.py -- <zip> <werkmap>
Installeert de zip als extensie, snijdt vijf figuren, bewaart, opent opnieuw, exporteert STL en 3MF en leest de STL terug.
Daarna een los blok met gewone Blender-stappen (botten, acht bewegingen, GLB en FBX heen en terug, geometry nodes).
Elke uitkomst is een regel die begint met UITSLAG. De werkmap mag een spatie en een bijzondere letter hebben.
"""
import glob
import json
import math
import os
import platform
import sys
import time
import traceback

import bpy  # isort: skip
import bmesh
from mathutils import Matrix, Vector

ZIP, MAP = sys.argv[sys.argv.index("--") + 1:][:2]
MAP = os.path.abspath(MAP)
uit = {"systeem": platform.system(), "machine": platform.machine(), "blender": bpy.app.version_string}
fout = []


def eis(naam, goed):
    if not goed:
        fout.append(naam)


def maten(ob):
    ev = ob.evaluated_get(bpy.context.evaluated_depsgraph_get())
    bm = bmesh.new()
    bm.from_mesh(ev.to_mesh())
    ev.to_mesh_clear()
    r = {"punten": len(bm.verts), "vlakken": len(bm.faces), "inhoud": round(abs(bm.calc_volume()), 3),
         "open": sum(len(e.link_faces) != 2 for e in bm.edges)}
    bm.free()
    return r


def nieuw(naam, bm):
    me = bpy.data.meshes.new(naam)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(naam, me)
    bpy.context.scene.collection.objects.link(ob)
    return ob


def buis(naam, r1, r2, lang, seg=64, stukken=20):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r1, radius2=r2, depth=lang)
    for i in range(1, stukken):
        geom = bm.verts[:] + bm.edges[:] + bm.faces[:]
        bmesh.ops.bisect_plane(bm, geom=geom, plane_co=(0, 0, -lang / 2 + lang * i / stukken + 0.13), plane_no=(0, 0, 1))
    bm.transform(Matrix.Rotation(math.pi / 2, 4, "Y"))
    return nieuw(naam, bm)


def ei(naam, gat=False):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=128, v_segments=64, radius=1)
    for v in bm.verts:
        golf = 1 + 0.03 * math.sin(9 * v.co.x) * math.cos(7 * math.atan2(v.co.z, v.co.y))
        v.co = Vector((v.co.x * 30, v.co.y * 9 * golf, v.co.z * 9 * golf))
    if gat:
        bm.faces.ensure_lookup_table()
        bmesh.ops.delete(bm, geom=[bm.faces[4000]], context="FACES_ONLY")
    return nieuw(naam, bm)


def balk(naam):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1)
    bm.transform(Matrix.Diagonal((60, 16, 14, 1)))
    bmesh.ops.bevel(bm, geom=bm.edges[:], offset=2, segments=3, profile=0.5, affect="EDGES")
    return nieuw(naam, bm)


def kies(ob):
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    ob.hide_set(False)
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob


def leeg():
    bpy.data.batch_remove(list(bpy.data.objects) + list(bpy.data.actions) + list(bpy.data.armatures) + list(bpy.data.meshes))


def gewrichten():
    bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
    eis("staat aan", any(a.module.endswith("click_joints") for a in bpy.context.preferences.addons))
    us = bpy.context.scene.unit_settings
    us.system, us.scale_length, us.length_unit = "METRIC", 0.001, "MILLIMETERS"
    inst = bpy.context.scene.click_joints
    inst.as_bron = "CURSOR"
    cursor = bpy.context.scene.cursor
    cursor.rotation_mode = "QUATERNION"

    bpy.ops.click_joints.voorbeeld()
    figuren = [("figuur", bpy.context.view_layer.objects.active, "KOGEL"), ("arm", ei("arm"), "KOGEL"),
               ("open arm", ei("open arm", True), "KOGEL"), ("been é", buis("been é", 9, 7, 60), "PEN"),
               ("balk", balk("balk"), "KOGEL")]
    stand = {}
    for naam, ob, soort in figuren:
        t = time.perf_counter()
        kies(ob)
        if naam == "open arm":
            bpy.ops.click_joints.maak_gesloten()
            ob = bpy.context.view_layer.objects.active
        inst.soort, inst.kogel_auto = soort, True
        plek = Vector((0, 0, 0))
        if naam == "figuur":  # midden in de bovenarm: een kwart van de breedte uit het midden
            xs = [v.co for v in ob.data.vertices]
            buiten = max(c.x for c in xs)
            ring = [c for c in xs if abs(c.x - buiten * 0.55) < buiten * 0.06]
            plek = ob.matrix_world @ (sum(ring, Vector()) / len(ring))
        cursor.location = plek
        cursor.rotation_quaternion = Vector((1, 0, 0)).to_track_quat("Z", "Y")
        kies(ob)
        voor = set(bpy.data.objects)
        r = bpy.ops.click_joints.plaats()
        delen = sorted((o for o in set(bpy.data.objects) - voor if o.get("cj_deel")), key=lambda o: o.name)
        for o in bpy.data.objects:
            if o.get("cj_deel") or o == ob:
                o.hide_set(not o.get("cj_deel"))
        stand[naam] = {"uitslag": sorted(r), "delen": [maten(o) for o in delen],
                       "kogel_mm": round(inst.kogel_mm, 2), "tijd": round(time.perf_counter() - t, 1)}
        eis(f"{naam}: twee dichte delen", len(delen) == 2 and not any(d["open"] for d in stand[naam]["delen"]))
    uit["figuren"] = stand

    blend = os.path.join(MAP, "proef é.blend")
    bpy.ops.wm.save_as_mainfile(filepath=blend)
    bpy.ops.wm.open_mainfile(filepath=blend)
    alle = [o for o in bpy.data.objects if o.get("cj_deel")]
    uit["na openen"] = len(alle)
    eis("na openen tien delen", len(alle) == 10)
    for soort in ("STL", "3MF"):
        bpy.context.scene.click_joints.formaat = soort
        bpy.ops.click_joints.exporteer()
        lijst = sorted(glob.glob(os.path.join(MAP, "**", "*." + soort.lower()), recursive=True))
        uit[soort] = {"aantal": len(lijst), "grootte": sum(os.path.getsize(p) for p in lijst)}
        eis(f"{soort}: tien bestanden", len(lijst) == 10)
        if soort == "STL":
            totaal = 0
            for p in lijst:
                bpy.ops.wm.stl_import(filepath=p)
                totaal += maten(bpy.context.view_layer.objects.active)["inhoud"]
            uit["STL"]["inhoud"] = round(totaal, 1)


def bouwstenen():
    """Botten, acht bewegingen, GLB en FBX heen en terug, en geometry nodes: gewone Blender-stappen, geen add-on."""
    leeg()
    ob = buis("lijf", 0.5, 0.4, 2)
    bpy.ops.object.armature_add()
    rig = bpy.context.object
    kies(ob)
    rig.select_set(True)
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.parent_set(type="ARMATURE_AUTO")
    rig.animation_data_create()
    bot = rig.pose.bones[0]
    bot.rotation_mode = "XYZ"
    for i in range(8):
        actie = bpy.data.actions.new(f"Clip {i}")
        rig.animation_data.action = actie
        for f, h in ((1, 0), (10 + i, 0.2 + i / 10), (20 + 2 * i, 0)):
            bot.rotation_euler.x = h
            bot.keyframe_insert("rotation_euler", frame=f)
        spoor = rig.animation_data.nla_tracks.new()
        spoor.name = actie.name
        spoor.strips.new(actie.name, 1, actie)
    rig.animation_data.action = None
    r = {}
    glb, fbx = (os.path.join(MAP, "clips é." + s) for s in ("glb", "fbx"))
    bpy.ops.export_scene.gltf(filepath=glb, export_format="GLB", use_selection=True, export_animations=True)
    bpy.ops.export_scene.fbx(filepath=fbx, use_selection=True, bake_anim=True, bake_anim_use_nla_strips=True,
                             bake_anim_use_all_actions=False)
    for naam, pad, lees in (("GLB", glb, bpy.ops.import_scene.gltf), ("FBX", fbx, bpy.ops.import_scene.fbx)):
        leeg()
        lees(filepath=pad)
        r[naam] = {"clips": len(bpy.data.actions), "duur": round(sum(a.frame_range[1] - a.frame_range[0] for a in bpy.data.actions), 1)}
        eis(f"{naam}: acht bewegingen", r[naam]["clips"] == 8)

    leeg()
    ob = buis("nodes", 1, 1, 4)
    boom = bpy.data.node_groups.new("proef", "GeometryNodeTree")
    boom.interface.new_socket("Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    boom.interface.new_socket("Open", in_out="INPUT", socket_type="NodeSocketFloat")
    boom.interface.new_socket("Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    begin, eind = boom.nodes.new("NodeGroupInput"), boom.nodes.new("NodeGroupOutput")
    zet, los = boom.nodes.new("GeometryNodeSetPosition"), boom.nodes.new("ShaderNodeCombineXYZ")
    boom.links.new(begin.outputs[0], zet.inputs["Geometry"])
    boom.links.new(begin.outputs[1], los.inputs["Z"])
    boom.links.new(los.outputs[0], zet.inputs["Offset"])
    boom.links.new(zet.outputs[0], eind.inputs[0])
    mod = ob.modifiers.new("proef", "NODES")
    mod.node_group = boom
    uit["bouwstenen"] = r
    ob.update_tag()
    uit["bouwstenen"]["nodes"] = maten(ob)


for stap in (gewrichten, bouwstenen):
    try:
        stap()
    except Exception as e:
        traceback.print_exc()
        fout.append(f"{stap.__name__}: {type(e).__name__}: {e}")
uit["fout"] = fout
print("UITSLAG " + json.dumps(uit, ensure_ascii=True, sort_keys=True), flush=True)
os._exit(0)
