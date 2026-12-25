"""Pro 1.2.31: gladder gezicht en heel haar bij Make watertight (per eiland voxelen, proef vroid-glad 15 dec).

GEZIEN 15 dec (5.3.0, AvatarSample_D op 300 mm, proeven/vroid-glad): één voxel remesh van alle delen samen gaf ringen om
de ogen, gescheurd haar en gaten in kraag en strik. Niet de voxel (0,51 mm) is de oorzaak: ook met 0,3 mm bleven de
ringen. De oorzaak is dat dunne delen vlak bij elkaar (oogvlies op het gezicht, haarlokken over elkaar) in één grid
elkaars binnen en buiten verstoren. Nu krijgt elk klein eiland (haar, gezicht, ogen, strik) een eigen remesh met
dezelfde voxel, de grote delen samen zoals voorheen, en daarna alles samen met een Manifold-union. Zonder lijm vallen
haar en hoofd dan los van het lijf (2 grote stukken, GEZIEN); daarom gaat ook de oude remesh van alles mee, 1,5 voxel
naar binnen (SDF-grid), zodat hij alleen vanbinnen verbindt en nergens door het oppervlak komt.

Alleen met de Manifold-solver en de SDF-nodes (Blender 5); anders, of als er iets misgaat, de oude remesh.
Vervangt `gesloten._remesh` (het gratis deel blijft gelijk); `gesloten.dichte_kopie` zoekt die naam pas bij het aanroepen op.
"""
import bmesh
import bpy
import numpy as np

from .. import gesloten as _g

_oud = [None]

# Een eiland is klein als zijn langste maat onder dit deel van de langste zijde ligt (300 mm: 75 mm, dus hoofd en haar
# wel, romp, rok en benen niet).
KLEIN = 0.25
# Lijm: de oude remesh zoveel voxels naar binnen. Met 1,5 komt hij nergens door het gezicht of de strik (GEZIEN).
KERN_VOXELS = 1.5
# Meer kleine eilanden dan dit: oude remesh (elke remesh en elk object kost tijd).
MAX_EILANDEN = 2000
# Keuring 15 dec (nee): haar, strik en kraag apart voxelen gaf schilfers, een gat in het haar en 429 weggegooide
# stukjes. Daarom apart alleen kleine eilanden die dik zijn (gemiddelde dikte 2V/A minstens zoveel voxels): op D het
# gezicht. Dunne delen (lokken, oogvlies, strik) gaan mee in de oude remesh, zonder het gezicht in hetzelfde grid.
DIK_VOXELS = 4.0


def kan():
    from ..gewricht import solver_naam
    return solver_naam() == "MANIFOLD" and hasattr(bpy.types, "GeometryNodeSDFGridOffset")


def eilanden(me):
    """(label per punt, aantal) via de randen."""
    n_v = len(me.vertices)
    ed = np.empty(len(me.edges) * 2, dtype=np.int64)
    me.edges.foreach_get("vertices", ed)
    ouder = np.arange(n_v)

    def wortel(x):
        while ouder[x] != x:
            ouder[x] = ouder[ouder[x]]
            x = ouder[x]
        return x
    for a, b in ed.reshape(-1, 2):
        ra, rb = wortel(a), wortel(b)
        if ra != rb:
            ouder[max(ra, rb)] = min(ra, rb)
    lab = np.array([wortel(i) for i in range(n_v)])
    uniek, lab = np.unique(lab, return_inverse=True)
    return lab, len(uniek)


def dikte(me, lab, n):
    """Gemiddelde dikte per eiland: 2 * |volume| / oppervlak (een plaat van dikte d heeft V = A/2 * d)."""
    me.calc_loop_triangles()
    t = np.empty(len(me.loop_triangles) * 3, dtype=np.int64)
    me.loop_triangles.foreach_get("vertices", t)
    t = t.reshape(-1, 3)
    co = np.empty(len(me.vertices) * 3)
    me.vertices.foreach_get("co", co)
    co = co.reshape(-1, 3)
    a, b, c = co[t[:, 0]], co[t[:, 1]], co[t[:, 2]]
    kruis = np.cross(b - a, c - a)
    eil = lab[t[:, 0]]
    vol = np.bincount(eil, np.einsum("ij,ij->i", a, np.cross(b, c)) / 6.0, minlength=n)
    opp = np.bincount(eil, np.linalg.norm(kruis, axis=1) / 2.0, minlength=n)
    return 2.0 * np.abs(vol) / np.maximum(opp, 1e-12)


def _stuk(me, houden):
    """Nieuwe mesh met alleen de punten waar houden True is (en hun vlakken)."""
    bm = bmesh.new()
    bm.from_mesh(me)
    bm.verts.ensure_lookup_table()
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not houden[v.index]], context="VERTS")
    uit = bpy.data.meshes.new("cj_stuk")
    bm.to_mesh(uit)
    bm.free()
    return uit


def _eval(context, me, mod_maak):
    o = bpy.data.objects.new("cj_glad_tmp", me)
    context.scene.collection.objects.link(o)
    mod_maak(o)
    uit = bpy.data.meshes.new_from_object(o.evaluated_get(context.evaluated_depsgraph_get()))
    bpy.data.objects.remove(o)
    return uit


def kern(context, me, diep, voxel):
    """Nieuwe mesh: me (gesloten) diep naar binnen, via een SDF-grid."""
    ng = bpy.data.node_groups.new("cj_kern", "GeometryNodeTree")
    ng.interface.new_socket("Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    ng.interface.new_socket("Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    gi, go = ng.nodes.new("NodeGroupInput"), ng.nodes.new("NodeGroupOutput")
    sdf = ng.nodes.new("GeometryNodeMeshToSDFGrid")
    sdf.inputs["Voxel Size"].default_value = voxel
    sdf.inputs["Band Width"].default_value = int(diep / voxel) + 3
    off = ng.nodes.new("GeometryNodeSDFGridOffset")
    off.inputs["Distance"].default_value = -diep
    gm = ng.nodes.new("GeometryNodeGridToMesh")
    ng.links.new(gi.outputs[0], sdf.inputs["Mesh"])
    ng.links.new(sdf.outputs[0], off.inputs["Grid"])
    ng.links.new(off.outputs[0], gm.inputs["Grid"])
    ng.links.new(gm.outputs[0], go.inputs[0])
    try:
        return _eval(context, me, lambda o: setattr(o.modifiers.new("k", "NODES"), "node_group", ng))
    finally:
        bpy.data.node_groups.remove(ng)


def per_eiland(context, basis, naar, naam, voxel):
    """De gladde remesh, of None als het niet kan of niets oplevert (dan de oude)."""
    if not basis.vertices or not kan():
        return None
    lab, n = eilanden(basis)
    if n < 2:
        return None
    co = np.empty(len(basis.vertices) * 3)
    basis.vertices.foreach_get("co", co)
    co = co.reshape(-1, 3)
    lang = float((co.max(0) - co.min(0)).max())
    lo = np.full((n, 3), np.inf)
    hi = np.full((n, 3), -np.inf)
    np.minimum.at(lo, lab, co)
    np.maximum.at(hi, lab, co)
    klein = ((hi - lo).max(axis=1) < KLEIN * lang) & (dikte(basis, lab, n) >= DIK_VOXELS * voxel)
    if not klein.any() or klein.all() or klein.sum() > MAX_EILANDEN:
        return None
    oud = _oud[0]
    meshes, objecten, col = [], [], None
    try:
        rest = _stuk(basis, ~klein[lab])
        meshes.append(rest)
        groot = oud(context, rest, naar, naam, voxel)
        meshes.append(groot)
        alles = oud(context, basis, naar, naam, voxel)
        meshes.append(alles)
        lijm = kern(context, alles, KERN_VOXELS * voxel, voxel)
        meshes.append(lijm)
        stukken = [lijm]
        for i in np.flatnonzero(klein):
            m1 = _stuk(basis, lab == i)
            meshes.append(m1)
            r1 = oud(context, m1, naar, naam, voxel)
            meshes.append(r1)
            if len(r1.polygons):
                stukken.append(r1)
        col = bpy.data.collections.new("cj_glad")
        context.scene.collection.children.link(col)
        for m in stukken:
            o = bpy.data.objects.new("cj_glad_stuk", m)
            col.objects.link(o)
            o.matrix_world = naar  # zelfde ruimte als a: de boolean rekent operanden om met inv(a) @ o
            objecten.append(o)
        a = bpy.data.objects.new(naam + "_cj_glad", groot)
        context.scene.collection.objects.link(a)
        objecten.append(a)
        a.matrix_world = naar
        mod = a.modifiers.new("cj_glad", "BOOLEAN")
        mod.operation, mod.solver, mod.operand_type, mod.collection = "UNION", "MANIFOLD", "COLLECTION", col
        col.hide_viewport = col.hide_render = True
        uit = bpy.data.meshes.new_from_object(a.evaluated_get(context.evaluated_depsgraph_get()))
    except Exception as e:
        print(f"[click_joints] glad: terug naar de gewone remesh ({type(e).__name__}: {e})", flush=True)
        uit = None
    finally:
        for o in objecten:
            bpy.data.objects.remove(o)
        if col is not None:
            bpy.data.collections.remove(col)
        for m in meshes:
            if m.users == 0:
                bpy.data.meshes.remove(m)
    if uit is None:
        return None
    if not uit.polygons or _g.foute_randen(uit):
        print(f"[click_joints] glad: terug naar de gewone remesh ({_g.foute_randen(uit)} foute randen)", flush=True)
        bpy.data.meshes.remove(uit)
        return None
    print(f"[click_joints] glad: {int(klein.sum())} eiland(en) apart", flush=True)
    return uit


def remesh(context, basis, naar, naam, voxel):
    """Vervangt `gesloten._remesh`: per eiland als het kan, anders de oude."""
    me = per_eiland(context, basis, naar, naam, voxel)
    return me if me is not None else _oud[0](context, basis, naar, naam, voxel)


def register():
    if _oud[0] is None:
        _oud[0] = _g._remesh
        _g._remesh = remesh


def unregister():
    if _oud[0] is not None:
        if _g._remesh is remesh:
            _g._remesh = _oud[0]
        _oud[0] = None
