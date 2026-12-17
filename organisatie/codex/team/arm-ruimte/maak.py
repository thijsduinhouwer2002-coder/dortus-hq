"""D-ARM-RUIMTE: lokale uitsparing in een KOPIE van de bovenarm van Avatar D, buiten het scharnier.

blender -b --factory-startup --python-exit-code 1 -P maak.py -- <map parts origineel> <map parts na> [hoek_snijder] [r_vrij]

Snijder = onderarm gedraaid naar hoek_snijder (standaard 137 graden), beperkt tot een buis rond de scharnieras
met binnenstraal r_vrij (standaard 19 mm), zodat alles binnen 19 mm van de as (tong, knokkel, aanslag) onaangeroerd blijft.
Bovenarm_na = bovenarm - snijder. Schrijft alleen de twee bovenarmen naar <map na>; de rest wordt gekopieerd.
"""
import math, shutil, sys
from pathlib import Path
import bpy, bmesh
from mathutils import Matrix, Vector

a = sys.argv[sys.argv.index('--') + 1:]
SRC, DST = Path(a[0]), Path(a[1])
HOEK = float(a[2]) if len(a) > 2 else 137.0
RV = float(a[3]) if len(a) > 3 else 19.0
VORM = a[4] if len(a) > 4 else 'prisma'   # 'onderarm' = onderarm zelf als snijder (geeft een groef met dunne randen), 'prisma' = omhullende in XY over de hele breedte
ROUT = 34.0
DST.mkdir(parents=True, exist_ok=True)
for f in SRC.glob('*.stl'):
    shutil.copyfile(f, DST / f.name)

G = [('links', 'left_upper_arm', 'left_forearm', (-61.476417541503906, -2.3288172600951977, 237.1263), -1),
     ('rechts', 'right_upper_arm', 'right_forearm', (61.57621764873301, -2.3282276723248585, 237.1269), 1)]


def laad(naam):
    bpy.ops.wm.stl_import(filepath=str(SRC / f'Body_{naam}.stl'))
    o = bpy.context.selected_objects[0]
    o.name = naam
    bm = bmesh.new(); bm.from_mesh(o.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bm.to_mesh(o.data); bm.free()
    return o


def stats(o):
    bm = bmesh.new(); bm.from_mesh(o.data)
    nm = sum(1 for e in bm.edges if not e.is_manifold)
    vol = bm.calc_volume(signed=True)
    r = (len(bm.faces), nm, vol)
    bm.free(); return r


def omhulsel(pts):
    pts = sorted(set(map(tuple, pts)))
    def kruis(o, a, b): return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, hi = [], []
    for q in pts:
        while len(lo) >= 2 and kruis(lo[-2], lo[-1], q) <= 0: lo.pop()
        lo.append(q)
    for q in reversed(pts):
        while len(hi) >= 2 and kruis(hi[-2], hi[-1], q) <= 0: hi.pop()
        hi.append(q)
    return lo[:-1] + hi[:-1]


def prisma(F, piv, h=50.0):
    """Convex omhulsel van de gedraaide onderarm in het vlak loodrecht op de as, uitgerekt over de hele breedte langs de as."""
    ring = omhulsel([(round(v.co.x, 5), round(v.co.y, 5)) for v in F.data.vertices])
    bm = bmesh.new()
    vs = [bm.verts.new((x, y, piv[2] - h / 2)) for x, y in ring]
    f = bm.faces.new(vs)
    r = bmesh.ops.extrude_face_region(bm, geom=[f])
    nv = [e for e in r['geom'] if isinstance(e, bmesh.types.BMVert)]
    bmesh.ops.translate(bm, verts=nv, vec=(0, 0, h))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new('prisma'); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new('prisma', me); bpy.context.collection.objects.link(o)
    return o


def buis(piv, rin, rout=ROUT, h=60.0):
    bm_o = bmesh.new(); bmesh.ops.create_cone(bm_o, cap_ends=True, segments=256, radius1=rout, radius2=rout, depth=h)
    bm_i = bmesh.new(); bmesh.ops.create_cone(bm_i, cap_ends=True, segments=256, radius1=rin, radius2=rin, depth=h + 10)
    mo = bpy.data.meshes.new('uit'); bm_o.to_mesh(mo); oo = bpy.data.objects.new('uit', mo)
    mi = bpy.data.meshes.new('in'); bm_i.to_mesh(mi); oi = bpy.data.objects.new('in', mi)
    for o in (oo, oi):
        bpy.context.collection.objects.link(o); o.location = piv
    boolean(oo, oi, 'DIFFERENCE')
    bpy.data.objects.remove(oi)
    return oo


def boolean(doel, gereedschap, op):
    bpy.context.view_layer.objects.active = doel
    m = doel.modifiers.new('b', 'BOOLEAN'); m.operation = op; m.object = gereedschap; m.solver = 'EXACT'
    bpy.ops.object.select_all(action='DESELECT'); doel.select_set(True)
    bpy.ops.object.modifier_apply(modifier=m.name)


for kant, boven, onder, piv, rich in G:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    U, F = laad(boven), laad(onder)
    print(f'[{kant}] voor: bovenarm vlakken/niet-manifold randen/volume', stats(U), ' onderarm', stats(F), flush=True)
    F.data.transform(Matrix.Translation(piv) @ Matrix.Rotation(math.radians(rich * HOEK), 4, 'Z') @ Matrix.Translation(-Vector(piv)))
    B = buis(Vector(piv), RV)
    if VORM.startswith('breed'):  # onderarm langs de as uitgerekt rond het draaipunt, zodat de groef flauwe zijkanten krijgt
        k = float(VORM[5:] or 2.5)
        F.data.transform(Matrix.Translation(piv) @ Matrix.Diagonal((1, 1, k, 1)) @ Matrix.Translation(-Vector(piv)))
    if VORM == 'prisma':
        P = prisma(F, piv); bpy.data.objects.remove(F); F = P
    boolean(F, B, 'INTERSECT')
    print(f'[{kant}] snijder {VORM} (onderarm op {HOEK} graden, {RV} <= r <= {ROUT} mm):', stats(F), flush=True)
    boolean(U, F, 'DIFFERENCE')
    print(f'[{kant}] na: bovenarm', stats(U), flush=True)
    bpy.ops.object.select_all(action='DESELECT'); U.select_set(True)
    bpy.ops.wm.stl_export(filepath=str(DST / f'Body_{boven}.stl'), export_selected_objects=True, ascii_format=False, apply_modifiers=True)
print('KLAAR')
