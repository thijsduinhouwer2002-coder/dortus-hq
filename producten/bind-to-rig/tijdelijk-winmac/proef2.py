"""Tijdelijke proef: vijf modellen door een add-on, opslaan, openen, exporteren. blender -b -P proef2.py -- <zip> <map> <rits|bek>"""
import bpy  # isort: skip
import json
import os
import platform
import sys
import time

import bmesh
import numpy as np

ZIP, MAP, SOORT = sys.argv[sys.argv.index("--") + 1:][:3]
MAP, ZIP = os.path.abspath(MAP), os.path.abspath(ZIP)
uit = {"soort": SOORT, "zip": os.path.basename(ZIP), "systeem": platform.system(), "blender": bpy.app.version_string, "numpy": np.__version__, "modellen": {}}
fout = []


def maten(ob):
    ev = ob.evaluated_get(bpy.context.evaluated_depsgraph_get())
    bm = bmesh.new()
    bm.from_mesh(ev.to_mesh())
    ev.to_mesh_clear()
    r = [len(bm.verts), len(bm.faces), round(sum(f.calc_area() for f in bm.faces), 3)]
    bm.free()
    return r


def leeg():
    bpy.data.batch_remove(list(bpy.data.objects) + list(bpy.data.actions) + list(bpy.data.armatures) + list(bpy.data.meshes))


def kies(ob):
    bpy.context.view_layer.update()
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    ob.hide_set(False)
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob


def model(naam):
    m = bpy.ops.mesh
    if naam == "kubus":
        m.primitive_cube_add()
    elif naam == "ton é":
        m.primitive_cylinder_add(vertices=48, radius=0.8, depth=2.2)
    elif naam == "bol":
        m.primitive_uv_sphere_add(segments=64, ring_count=32)
    elif naam == "aap":
        m.primitive_monkey_add()
        bpy.ops.object.modifier_add(type="SUBSURF")
        bpy.context.object.modifiers[0].levels = 2
        bpy.ops.object.modifier_apply(modifier=bpy.context.object.modifiers[0].name)
    else:
        m.primitive_cube_add()
        bpy.context.object.scale = (1.4, 0.7, 0.9)
        bpy.ops.object.transform_apply(scale=True)
        bpy.ops.object.modifier_add(type="BEVEL")
        bpy.context.object.modifiers[0].segments = 3
        bpy.ops.object.modifier_apply(modifier=bpy.context.object.modifiers[0].name)
    ob = bpy.context.object
    ob.name = naam
    return ob


def nieuw(voor):
    return sorted((o for o in bpy.data.objects if o.name not in voor), key=lambda o: o.name)


def een(naam):
    leeg()
    ob = model(naam)
    kies(ob)
    voor = {o.name for o in bpy.data.objects}
    t = time.perf_counter()
    if SOORT == "rits":
        r = sorted(bpy.ops.zipper.add())
        res = [o for o in nieuw(voor) if o.type == "MESH" and o.name in bpy.context.view_layer.objects]
        x = {"dicht": [maten(o) for o in res]}
        nodes = next(m for n, m in sys.modules.items() if n.endswith("zipper_anything.nodes"))
        for o in res:
            if nodes.modifier(o):
                nodes.put(nodes.modifier(o), "Open", 1.0)
        for o in res:
            o.update_tag()
        bpy.context.view_layer.update()
        x["open"] = [maten(o) for o in res]
    else:
        r = sorted(bpy.ops.mimic.make())
        res = nieuw(voor)
        x = {"delen": [maten(o) for o in res if o.type == "MESH"], "clips": len(bpy.data.actions)}
    x["tijd"] = round(time.perf_counter() - t, 1)
    x["uitslag"] = r
    blend = os.path.join(MAP, naam + ".blend")
    bpy.ops.wm.save_as_mainfile(filepath=blend)
    namen = [o.name for o in res]
    bpy.ops.wm.open_mainfile(filepath=blend)
    res = [bpy.data.objects[n] for n in namen]
    x["na openen gelijk"] = [maten(o) for o in res if o.type == "MESH"] == x["open" if SOORT == "rits" else "delen"]
    x["export"] = {}
    if SOORT == "rits":
        kies(res[0])
        voor = {o.name for o in bpy.data.objects}
        bpy.ops.zipper.freeze()
        for o in bpy.context.view_layer.objects:
            o.select_set(o.name not in voor)
        paden = [("glb", os.path.join(MAP, naam + ".glb"))]
        bpy.ops.export_scene.gltf(filepath=paden[0][1], use_selection=True)
    else:
        rig = next(o for o in res if o.type == "ARMATURE")
        paden = []
        for soort in ("GLB", "FBX"):
            sub = os.path.join(MAP, naam + soort)
            os.makedirs(sub, exist_ok=True)
            bpy.context.scene.mimic.folder, bpy.context.scene.mimic.kind = sub, soort
            kies(rig)
            bpy.ops.mimic.export()
            paden.append((soort.lower(), os.path.join(sub, os.listdir(sub)[0])))
    for soort, pad in paden:
        leeg()
        (bpy.ops.import_scene.gltf if soort == "glb" else bpy.ops.import_scene.fbx)(filepath=pad)
        x["export"][soort] = {"vlak": round(sum(maten(o)[2] for o in bpy.data.objects if o.type == "MESH"), 1), "clips": len(bpy.data.actions)}
    return x


try:
    bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
    uit["staat aan"] = [a.module.split(".")[-1] for a in bpy.context.preferences.addons if a.module.startswith("bl_ext")]
except Exception as e:
    fout.append("installeren: " + type(e).__name__)
for naam in ("kubus", "doos", "ton é", "bol", "aap"):
    try:
        uit["modellen"][naam] = een(naam)
    except Exception as e:
        fout.append(f"{naam}: {type(e).__name__}: {str(e)[:120]} regel {e.__traceback__.tb_lineno}")
uit["fout"] = fout
print("UITSLAG " + json.dumps(uit, sort_keys=True), flush=True)
os._exit(0)
