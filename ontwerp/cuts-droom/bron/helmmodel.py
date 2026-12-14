"""Click Cuts droombeelden (14 dec 2026): de helm als echte holle schaal, voor hb_helm.py en paneel_helm.py.

Wordt met exec() geladen (geen import), in een scene met 1 eenheid = 1 mm.
maak_helm(map_) importeert SciFiHelmet.gltf (KhronosGroup glTF-Sample-Assets, CC0 1.0, Michael Pavlovic 2017,
glTF Norbert Nopper; metadata.json in de repo van Khronos), schaalt hem naar HELM_HOOGTE mm en maakt hem eerlijk hol
met een wand van HELM_WAND mm, open aan de onderkant zoals een helm die je opzet. Zelfde stappen als
ontwerp/cuts-helm/bron/helm.py (voxel remesh, onderkant eraf, solidify naar binnen, remesh, decimate).
meet_wand() meet de wand met stralen, zodat niemand "3 mm" hoeft te geloven.
"""
import os
import random

import bmesh
import bpy
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

H_HOOGTE = float(os.environ.get("HELM_HOOGTE", "300"))
H_WAND = float(os.environ.get("HELM_WAND", "3.0"))
H_VOXEL2 = float(os.environ.get("HELM_VOXEL2", "0.75"))
H_OPEN = float(os.environ.get("HELM_OPEN", "0.12"))
H_VLAKKEN = int(os.environ.get("HELM_VLAKKEN", "120000"))
H_GLAD = int(os.environ.get("HELM_GLAD", "0"))
H_DRAAI = float(os.environ.get("HELM_DRAAI_Z", "0"))  # graden om z, als de voorkant niet naar -Y kijkt
H_NAAM = "Helmet"
H_BRON = "Sci-Fi Helmet, KhronosGroup glTF-Sample-Assets, CC0 1.0 (Michael Pavlovic 2017; glTF Norbert Nopper)"


def _hlog(t):
    print(f"[helm] {t}", flush=True)


def _actief(ob):
    bpy.context.view_layer.update()
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob


def _pas_toe(ob, mod):
    _actief(ob)
    bpy.ops.object.modifier_apply(modifier=mod.name)


def _remesh(ob, voxel):
    m = ob.modifiers.new("remesh", "REMESH")
    m.mode = "VOXEL"
    m.voxel_size = voxel
    m.adaptivity = 0.0
    _pas_toe(ob, m)
    _hlog(f"voxel remesh {voxel} mm: {len(ob.data.polygons)} vlakken")


def _importeer(map_):
    pad = os.path.join(map_, "SciFiHelmet.gltf")
    if not os.path.exists(pad):
        raise RuntimeError(f"geen {pad}")
    voor = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=pad)
    nieuw = [o for o in bpy.data.objects if o not in voor]
    meshes = [o for o in nieuw if o.type == "MESH"]
    for o in meshes:
        mw = o.matrix_world.copy()
        o.parent = None
        o.matrix_world = mw
    for o in nieuw:
        if o not in meshes:
            bpy.data.objects.remove(o)
    if len(meshes) > 1:
        _actief(meshes[0])
        for o in meshes[1:]:
            o.select_set(True)
        bpy.ops.object.join()
        ob = bpy.context.view_layer.objects.active
    else:
        ob = meshes[0]
    ob.name = H_NAAM
    me = ob.data
    me.transform(ob.matrix_world)
    ob.matrix_world = Matrix.Identity(4)
    me.materials.clear()
    if H_DRAAI:
        import math
        me.transform(Matrix.Rotation(math.radians(H_DRAAI), 4, "Z"))
    xs = [v.co for v in me.vertices]
    lo = Vector([min(p[i] for p in xs) for i in range(3)])
    hi = Vector([max(p[i] for p in xs) for i in range(3)])
    f = H_HOOGTE / (hi.z - lo.z)
    mid = (lo + hi) / 2
    me.transform(Matrix.Translation((0, 0, -lo.z * f)) @ Matrix.Scale(f, 4) @ Matrix.Translation((-mid.x, -mid.y, 0)))
    me.update()
    _hlog(f"geimporteerd: {len(me.vertices)} punten, maat {[round(v * f, 1) for v in (hi - lo)]} mm")
    return ob


def _maak_hol(ob):
    """De glTF-helm is een open huid van losse dunne platen (geen volume). Voxel remesh alleen laat platen dunner dan
    de voxel vallen. Daarom: punten samenvoegen, de nekplaat eraf, Solidify geeft elke plaat een wand van H_WAND mm
    naar binnen, en pas dan een voxel remesh: die smelt alles tot één dichte holle schaal, open aan de onderkant."""
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.02)
    z_open = H_OPEN * H_HOOGTE
    geom = bm.verts[:] + bm.edges[:] + bm.faces[:]
    bmesh.ops.bisect_plane(bm, geom=geom, plane_co=(0, 0, z_open), plane_no=(0, 0, 1), clear_inner=True)
    bm.to_mesh(ob.data)
    bm.free()
    ob.data.update()
    _hlog(f"nekplaat eraf onder z = {z_open:.1f} mm, {len(ob.data.polygons)} vlakken")
    m = ob.modifiers.new("wand", "SOLIDIFY")
    m.thickness = H_WAND
    m.offset = -1.0
    m.use_even_offset = False
    m.use_quality_normals = True
    _pas_toe(ob, m)
    _remesh(ob, H_VOXEL2)
    if H_GLAD > 0:  # voxelruis glad, de vorm blijft
        g = ob.modifiers.new("glad", "SMOOTH")
        g.factor, g.iterations = 0.5, H_GLAD
        _pas_toe(ob, g)
        _hlog(f"glad: {H_GLAD} keer")
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    bm.verts.ensure_lookup_table()
    gezien, delen = set(), []
    for v in bm.verts:
        if v.index in gezien:
            continue
        stapel, deel = [v], []
        gezien.add(v.index)
        while stapel:
            w = stapel.pop()
            deel.append(w)
            for e in w.link_edges:
                u = e.other_vert(w)
                if u.index not in gezien:
                    gezien.add(u.index)
                    stapel.append(u)
        delen.append(deel)
    delen.sort(key=len, reverse=True)
    weg = [v for d in delen[1:] for v in d]
    if weg:
        bmesh.ops.delete(bm, geom=weg, context="VERTS")
    bm.to_mesh(ob.data)
    bm.free()
    ob.data.update()
    _hlog(f"{len(delen) - 1} losse snippers weg, over {len(ob.data.polygons)} vlakken")
    n = len(ob.data.polygons) * 2
    if n > H_VLAKKEN:
        d = ob.modifiers.new("minder", "DECIMATE")
        d.ratio = H_VLAKKEN / n
        _pas_toe(ob, d)
        _hlog(f"decimate naar {len(ob.data.polygons)} vlakken")
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    slecht = sum(1 for e in bm.edges if len(e.link_faces) != 2)
    vol = bm.calc_volume(signed=True)
    bm.free()
    _hlog(f"holle schaal: slechte randen {slecht}, volume {vol:.0f} mm3")
    for p in ob.data.polygons:
        p.use_smooth = True
    return slecht, vol


def meet_wand(ob, n=1500):
    me = ob.data
    bvh = BVHTree.FromPolygons([v.co.copy() for v in me.vertices], [tuple(p.vertices) for p in me.polygons])
    random.seed(1)
    polys = list(me.polygons)
    uit = []
    for p in random.sample(polys, min(n, len(polys))):
        c, nr = p.center, p.normal
        if bvh.ray_cast(c + nr * 0.05, nr, 500.0)[0] is not None:
            continue
        hit = bvh.ray_cast(c - nr * 0.05, -nr, 30.0)
        if hit[0] is not None:
            uit.append(hit[3] + 0.05)
    uit.sort()
    if not uit:
        return None
    return {"metingen": len(uit), "mediaan_mm": round(uit[len(uit) // 2], 2),
            "p5_mm": round(uit[int(len(uit) * 0.05)], 2), "p95_mm": round(uit[int(len(uit) * 0.95)], 2)}


def _schild(map_):
    """Kite Shield van Poly Haven (CC0, https://polyhaven.com/a/kite_shield, Ulan Cabanilla), op ware grootte.
    Alle meshes samen (bord en beslag), materialen en UV blijven (voor het hele schild links in beeld)."""
    import math
    voor = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=os.path.join(map_, "kite_shield_1k.gltf"))
    nieuw = [o for o in bpy.data.objects if o not in voor]
    meshes = [o for o in nieuw if o.type == "MESH"]
    for o in meshes:
        mw = o.matrix_world.copy()
        o.parent = None
        o.matrix_world = mw
    for o in nieuw:
        if o not in meshes:
            bpy.data.objects.remove(o)
    _actief(meshes[0])
    for o in meshes[1:]:
        o.select_set(True)
    if len(meshes) > 1:
        bpy.ops.object.join()
    ob = bpy.context.view_layer.objects.active
    ob.name = "Shield"
    me = ob.data
    me.transform(ob.matrix_world)
    ob.matrix_world = Matrix.Identity(4)
    if H_DRAAI:
        me.transform(Matrix.Rotation(math.radians(H_DRAAI), 4, "Z"))
    zs = [v.co.z for v in me.vertices]
    me.transform(Matrix.Scale(H_HOOGTE / (max(zs) - min(zs)), 4))
    bm = bmesh.new()
    bm.from_mesh(me)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.05)
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = True
    ps = [v.co for v in me.vertices]
    mn = Vector([min(p[i] for p in ps) for i in range(3)])
    mx = Vector([max(p[i] for p in ps) for i in range(3)])
    me.transform(Matrix.Translation(Vector((-(mn.x + mx.x) / 2, -(mn.y + mx.y) / 2, -mn.z))))
    # kopie met de echte textuur voor het hele schild links in beeld; het origineel wordt één dichte vorm,
    # want bord en beslag zijn losse overlappende schillen en dan snijden de booleans maar een paar vakken
    echt = ob.copy()
    echt.data = ob.data.copy()
    echt.name = "Shield (textured)"
    bpy.context.scene.collection.objects.link(echt)
    echt.hide_set(True)
    echt["droom_echt"] = 1
    ob.data.materials.clear()
    _remesh(ob, H_VOXEL2)
    n = len(ob.data.polygons) * 2
    if n > H_VLAKKEN:
        d = ob.modifiers.new("minder", "DECIMATE")
        d.ratio = H_VLAKKEN / n
        _pas_toe(ob, d)
        _hlog(f"decimate naar {len(ob.data.polygons)} vlakken")
    for p in ob.data.polygons:
        p.use_smooth = True
    info = {"model": "Kite Shield, Poly Haven (Ulan Cabanilla), CC0, https://polyhaven.com/a/kite_shield",
            "voxel_mm": H_VOXEL2}
    _hlog(f"schild klaar {[round(v, 1) for v in (mx - mn)]} mm, {len(me.polygons)} vlakken")
    return ob, mx - mn, info


def maak_helm(map_):
    """Model in de huidige scene (DROOM_MODEL=schild: het schild; anders de holle helm); geeft (object, maat, info)."""
    if os.environ.get("DROOM_MODEL") == "schild":
        global H_BRON, H_NAAM
        ob, maat, info = _schild(map_)
        H_BRON, H_NAAM = info["model"], "Shield"
        return ob, maat, info
    ob = _importeer(map_)
    slecht, vol = _maak_hol(ob)
    ps = [v.co for v in ob.data.vertices]
    mn = Vector([min(p[i] for p in ps) for i in range(3)])
    mx = Vector([max(p[i] for p in ps) for i in range(3)])
    ob.data.transform(Matrix.Translation(Vector((-(mn.x + mx.x) / 2, -(mn.y + mx.y) / 2, -mn.z))))
    info = {"model": H_BRON, "wand_doel_mm": H_WAND, "slechte_randen": slecht, "volume_mm3": round(vol),
            "wand_gemeten": meet_wand(ob), "open_onder_mm": round(H_OPEN * H_HOOGTE, 1)}
    _hlog(f"helm klaar {[round(v, 1) for v in (mx - mn)]} mm, wand {info['wand_gemeten']}")
    return ob, mx - mn, info
