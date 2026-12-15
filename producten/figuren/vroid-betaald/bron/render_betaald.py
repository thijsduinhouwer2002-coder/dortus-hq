"""Winkelrenders van het betaalde figuur G (15 dec 2026): de delen uit de release en de standaard, in kleur.

Draait ontwerp/pro-avatar-kit-d/bron/render_kit.py (zoals ontwerp/voorbeeldfiguur/bron/render.py) met drie wijzigingen:
1. De delen in het .blend krijgen het net van de STL's uit release voorbeeldfiguur-G (AV_STL=<map>), zodat het beeld
   precies de bestanden toont die de koper krijgt (het .blend is lokaal opnieuw gemaakt met Pro van nu). Het
   materiaal per vlak (goud bij een gewricht) komt van het dichtstbijzijnde vlak van het oude net.
2. De standaard (AV_STAND=<stl>) staat in beeld: bij de geposeerde figuur op zijn echte plek (klem om de taille), bij
   de uitgelegde delen ernaast.
3. Smooth shading in de render, scherpe randen boven 35 graden blijven (zoals render.py). Render, geen foto.

    blender -b --python render_betaald.py -- <pro-zip> <kit.blend> <uitmap> [samples] [schaal%]
"""
import os

HIER = os.path.dirname(os.path.abspath(__file__))
RK = os.path.abspath(os.path.join(HIER, "..", "..", "..", "..", "ontwerp", "pro-avatar-kit-d", "bron", "render_kit.py"))
bron = open(RK, encoding="utf-8").read()


def vervang(oud, nieuw):
    global bron
    assert oud in bron, f"render_kit.py veranderd: {oud[:50]!r} niet gevonden"
    bron = bron.replace(oud, nieuw, 1)


WISSEL = '''
import math as _m
from mathutils.bvhtree import BVHTree as _B
_stl = os.environ["AV_STL"]
_n = 0
for _o in list(bpy.context.scene.objects):
    if _o.type != "MESH":
        continue
    _p = os.path.join(_stl, bpy.path.clean_name(_o.name) + ".stl")
    if not os.path.exists(_p):
        continue
    _dg = bpy.context.evaluated_depsgraph_get()
    _oe = _o.evaluated_get(_dg)
    _om = _oe.to_mesh()
    _bv = _B.FromPolygons([v.co.copy() for v in _om.vertices], [list(p.vertices) for p in _om.polygons])
    _mi = [p.material_index for p in _om.polygons]
    _oe.to_mesh_clear()
    _vor = set(bpy.data.objects)
    bpy.ops.wm.stl_import(filepath=_p)
    _imp = [x for x in bpy.data.objects if x not in _vor][0]
    _inv = _o.matrix_world.inverted() @ _imp.matrix_world
    _imp.data.transform(_inv)
    _nieuw = _imp.data
    for _mat in _o.data.materials:
        _nieuw.materials.append(_mat)
    _idx = []
    for _f in _nieuw.polygons:
        _loc, _nn, _k, _d = _bv.find_nearest(_f.center)
        _idx.append(_mi[_k] if _k is not None else 0)
    _nieuw.polygons.foreach_set("material_index", _idx)
    for _md in list(_o.modifiers):
        _o.modifiers.remove(_md)
    _oud = _o.data
    _o.data = _nieuw
    bpy.data.objects.remove(_imp)
    _n += 1
print("[kit] net uit de release voor", _n, "delen", flush=True)
for _me in bpy.data.meshes:
    _me.shade_smooth()
    _me.set_sharp_from_angle(angle=_m.radians(35))
'''

vervang("bpy.ops.wm.open_mainfile(filepath=BLEND)\n", "bpy.ops.wm.open_mainfile(filepath=BLEND)\n" + WISSEL)

STAND_MAT = '''
def _stand(naam):
    _vor = set(bpy.data.objects)
    bpy.ops.wm.stl_import(filepath=os.environ["AV_STAND"])
    s = [x for x in bpy.data.objects if x not in _vor][0]
    s.name = naam
    mat = bpy.data.materials.get("av_stand") or bpy.data.materials.new("av_stand")
    mat.use_nodes = True
    b = next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = (0.045, 0.05, 0.07, 1)
    b.inputs["Roughness"].default_value = 0.45
    s.data.materials.clear()
    s.data.materials.append(mat)
    s.data.shade_smooth()
    s.data.set_sharp_from_angle(angle=math.radians(30))
    return s
'''

# 2a. standaard naast de uitgelegde delen (zelfde vloer, rechts van de delen in de rustpositie)
vervang("for o in objs:   # terug naar de rustplek",
        STAND_MAT + '''
_su = _stand("uit_standaard")
bpy.context.view_layer.update()
_xmax = max((c.matrix_world @ Vector(h)).x for c in uit for h in c.bound_box)
_lo = min((c.matrix_world @ Vector(h)).z for c in uit for h in c.bound_box)
_sb = [_su.matrix_world @ Vector(h) for h in _su.bound_box]
_su.matrix_world = Matrix.Translation(Vector((_xmax + 40 - min(p.x for p in _sb), 0, _lo - min(p.z for p in _sb)))) @ _su.matrix_world
uit.append(_su)
for o in objs:   # terug naar de rustplek''')

# 2b. standaard op zijn echte plek bij de geposeerde figuur, mee gedraaid
vervang("for o in objs:\n    o.matrix_world = _d @ o.matrix_world\nbpy.context.view_layer.update()\n",
        "for o in objs:\n    o.matrix_world = _d @ o.matrix_world\n"
        "_sf = _stand('standaard')\n_sf.matrix_world = _d @ _sf.matrix_world\nobjs.append(_sf)\n"
        "bpy.context.view_layer.update()\n")
vervang("bpy.context.scene.render.film_transparent = True\n",
        "bpy.context.scene.render.film_transparent = True\nbpy.context.scene.render.image_settings.color_mode = 'RGBA'\n")
vervang('"AvatarSample_D (VRoid sample avatar, CC0 volgens opengameart)"',
        '"AvatarSample_G (VRoid sample avatar, CC0 volgens opengameart), betaalde versie met standaard"')
exec(compile(bron, RK, "exec"), {"__name__": "__main__", "__file__": RK})  # noqa: S102
