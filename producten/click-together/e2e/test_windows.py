"""Klik-test van de geinstalleerde add-on. Na --: <zip> <uitvoermap>. Eindigt met KLAAR <n> FOUT."""
import hashlib
import math
import os
import sys
import time
import urllib.request

import bpy
import numpy as np
from mathutils import Vector

uit = sys.argv[sys.argv.index('--') + 2]
# Mannequin F, Quaternius, CC0. Vaste som, zodat we altijd hetzelfde figuur testen.
URL = ('https://raw.githubusercontent.com/tilakpatell/tilakverse-assets/HEAD/quaternius/'
       'universal-animation-library-2/Female%20Mannequin/Unreal-Godot/Mannequin_F.glb')
SOM = '2ee6cc3fe888d9b144afa8cc4b2ab7bfc5d13a0d5b7548df777f61f64ad65fa6'
fouten = 0


def eis(ok, tekst):
    global fouten
    fouten += not ok
    print('GOED' if ok else 'FOUT', tekst, flush=True)


bestand = os.path.join(uit, 'figuur.glb')
data = urllib.request.urlopen(URL, timeout=60).read()
assert hashlib.sha256(data).hexdigest() == SOM
with open(bestand, 'wb') as f:
    f.write(data)
eis(hasattr(bpy.types.Scene, 'click_together'), 'add-on staat aan')
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o)
arms = []
for k in range(2):
    oud = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=bestand)
    nieuw = [o for o in bpy.data.objects if o not in oud]
    for o in nieuw:     # het importhulpje van glTF en losse bolletjes niet meenemen
        if o.type == 'MESH' and not any(m.type == 'ARMATURE' for m in o.modifiers):
            o.hide_set(True)
    arms.append(next(o for o in nieuw if o.type == 'ARMATURE'))
arms[1].location.x += 1.5
bpy.context.view_layer.update()
os.remove(bestand)


def punten(a):
    dg = bpy.context.evaluated_depsgraph_get()
    out = []
    for o in bpy.context.view_layer.objects:
        if o.type == 'MESH' and any(m.type == 'ARMATURE' and m.object == a for m in o.modifiers):
            e = o.evaluated_get(dg)
            me = e.to_mesh()
            c = np.empty(len(me.vertices) * 3)
            me.vertices.foreach_get('co', c)
            w = np.array(e.matrix_world)
            out.append(c.reshape(-1, 3) @ w[:3, :3].T + w[:3, 3])
            e.to_mesh_clear()
    return np.vstack(out)


def kortste(P, Q):
    from mathutils.kdtree import KDTree
    t = KDTree(len(Q))
    for i, q in enumerate(Q):
        t.insert(q, i)
    t.balance()
    return min(t.find(p)[2] for p in P)


s = bpy.context.scene.click_together
bpy.ops.object.select_all(action='DESELECT')
for a in arms:
    a.select_set(True)
bpy.context.view_layer.objects.active = arms[0]
eis(bpy.ops.click_together.use_selected() == {'FINISHED'} and s.first == arms[0] and s.second == arms[1], 'Use Selected')
sc = bpy.context.scene
sc.render.engine = 'CYCLES'
sc.cycles.samples = 8
sc.render.resolution_x = sc.render.resolution_y = 480
licht = bpy.data.objects.new('zon', bpy.data.lights.new('zon', 'SUN'))
licht.data.energy = 3
licht.rotation_euler = (.7, .3, .5)
sc.collection.objects.link(licht)
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam'))
sc.collection.objects.link(cam)
sc.camera = cam
for pose in [i.identifier for i in s.bl_rna.properties['pose'].enum_items if i.identifier != 'shoulder']:
    s.pose = pose
    n = (len(bpy.data.objects), len(bpy.data.meshes))
    t = time.time()
    r = bpy.ops.click_together.touch()
    A, B = punten(arms[0]), punten(arms[1])
    d = kortste(A, B)
    print(pose, s.result, 'afstand %.4f' % d, 'tijd %.0f s' % (time.time() - t), flush=True)
    eis(r == {'FINISHED'} and (s.good or pose == 'hug'), pose + ' klaar en goed volgens de add-on')
    eis(d < .03, pose + ' raakt echt, gemeten op het model in Blender')
    eis(n == (len(bpy.data.objects), len(bpy.data.meshes)), pose + ' laat niets achter')
    V = np.vstack([A, B])
    m, R = (V.min(0) + V.max(0)) / 2, np.linalg.norm(V.max(0) - V.min(0)) / 2
    ab = B.mean(0) - A.mean(0)
    az = math.atan2(ab[1], ab[0]) - math.pi / 2
    h = np.array([math.cos(az), math.sin(az), .15])
    cam.location = m + h * R * 3.4
    cam.rotation_euler = Vector(-h).to_track_quat('-Z', 'Y').to_euler()
    sc.render.filepath = os.path.join(uit, pose + '.png')
    bpy.ops.render.render(write_still=True)
s.second = s.first
try:
    bpy.ops.click_together.touch()
    eis(False, 'twee keer hetzelfde figuur geeft een fout')
except RuntimeError as e:
    eis('two different' in str(e), 'twee keer hetzelfde figuur geeft een fout')
print('KLAAR %d FOUT' % fouten)
