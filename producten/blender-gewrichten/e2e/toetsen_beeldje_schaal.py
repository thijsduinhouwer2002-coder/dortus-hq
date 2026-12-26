"""Toets Make figurine met een schaal die niet is vastgezet (24 dec: de voet viel dan zonder melding weg).

Een staande figuur (romp met twee benen) in de standaardscene in meters, op vier manieren even groot: schaal
vastgezet, 0,002 en 40 op het object, en gespiegeld. Eis: overal dezelfde voet onderaan en dezelfde maat.
Gebruik: blender -b --factory-startup --python e2e/toetsen_beeldje_schaal.py -- <betaalde zip>"""
import os
import sys
import tempfile
from importlib import import_module

import bpy
import bmesh  # na bpy: los als module bestaat bmesh pas daarna
import numpy as np
from mathutils import Matrix

fouten = []


def stap(naam, ok):
    print(f"[cj-schaal] {'OK  ' if ok else 'FOUT'} {naam}", flush=True)
    if not ok:
        fouten.append(naam)


def figuur(schaal):
    """150 mm hoog in een scene in meters, met de maat in de mesh gedeeld door schaal."""
    bm = bmesh.new()
    for x, z, r, lang in ((0, 0.105, 0.025, 0.09), (-0.012, 0.04, 0.01, 0.08), (0.012, 0.04, 0.01, 0.08)):
        bmesh.ops.create_cone(bm, cap_ends=True, segments=32, radius1=r, radius2=r, depth=lang,
                              matrix=Matrix.Translation((x, 0, z)))
    bmesh.ops.transform(bm, matrix=Matrix.Diagonal([1 / s for s in schaal] + [1]), verts=bm.verts)
    if schaal[0] * schaal[1] * schaal[2] < 0:
        bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
    me = bpy.data.meshes.new("pop")
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new("pop", me)
    bpy.context.scene.collection.objects.link(ob)
    ob.scale = schaal
    bpy.context.view_layer.objects.active = ob
    ob.select_set(True)
    return ob


def alles():
    sc = bpy.context.scene
    sc.unit_settings.scale_length = 1.0
    sc.click_joints.exportmap = tempfile.mkdtemp()
    eerste = None
    for naam, s in (("vastgezet", (1, 1, 1)), ("0,002", (0.002,) * 3), ("40", (40,) * 3), ("gespiegeld", (-1, 1, 1))):
        for o in list(bpy.data.objects):
            bpy.data.objects.remove(o)
        figuur(s)
        bpy.ops.click_joints.maak_beeldje()
        ob = bpy.context.view_layer.objects.active
        co = np.array([ob.matrix_world @ v.co for v in ob.data.vertices]) * 1000
        onder = co[co[:, 2] < co[:, 2].min() + 0.05]
        breed = np.ptp(onder[:, 0])
        stap(f"schaal {naam}: voet onderaan ({breed:.1f} van {ob['cj_voet_mm']} mm)", breed > 0.95 * ob["cj_voet_mm"])
        maat = np.array(ob["cj_maat_mm"])
        eerste = maat if eerste is None else eerste
        stap(f"schaal {naam}: maat gelijk aan vastgezet ({maat} mm)", np.abs(maat - eerste).max() < 0.5)


if __name__ == "__main__":
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.extensions.package_install_files(filepath=os.path.abspath(sys.argv[-1]), repo="user_default", enable_on_install=True)
    import_module(next(a.module for a in bpy.context.preferences.addons if a.module.endswith("click_joints")))
    try:
        alles()
    except Exception as e:  # een geweigerd beeldje is ook een fout
        stap(f"Make figurine: {e}", False)
    print(f"KLAAR {len(fouten)} FOUT", flush=True)
    os._exit(1 if fouten else 0)
