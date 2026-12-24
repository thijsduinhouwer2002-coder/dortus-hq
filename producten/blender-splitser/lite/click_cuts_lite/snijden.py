"""Cutting helpers taken over from Click Cuts (split_joints/splitsen.py and gesloten.py), unchanged.

Watertight check, Boolean with the Manifold solver on Blender 4.5+ (else Exact) and the repair tries
that keep every piece closed. The e2e test checks that these functions stay the same as in Click Cuts."""
import bmesh
import bpy
import numpy as np
from mathutils import Vector

from . import verbinders, vormen

def foute_randen(me):
    """Number of edges that do not have exactly 2 faces (open or non-manifold)."""
    if not me.edges:
        return 0
    idx = np.empty(len(me.loops), dtype=np.int32)
    me.loops.foreach_get("edge_index", idx)
    telling = np.bincount(idx, minlength=len(me.edges))
    return int(np.count_nonzero(telling != 2))


def volume(me):
    bm = bmesh.new()
    bm.from_mesh(me)
    v = bm.calc_volume(signed=True)
    bm.free()
    return v


def is_gesloten(bron):
    """(watertight, bad edges) of a mesh or of an object (evaluated, with its modifiers)."""
    if not isinstance(bron, bpy.types.Object):
        fout = foute_randen(bron)
        return fout == 0 and len(bron.polygons) > 0 and volume(bron) > 0, fout
    ob_e = bron.evaluated_get(bpy.context.evaluated_depsgraph_get())
    me = ob_e.to_mesh()
    try:
        fout = foute_randen(me)
        return fout == 0 and len(me.polygons) > 0 and volume(me) > 0, fout
    finally:
        ob_e.to_mesh_clear()


_manifold_ok = [None]  # result of the trial cut, once per session


def manifold_werkt():
    """One trial cut: a cube minus a cube must give 14 points. Blender 5.0.1 from Ubuntu's own packages lists the
    Manifold solver but was built without it: the modifier does nothing, every piece stays the whole model."""
    if _manifold_ok[0] is not None:
        return _manifold_ok[0]
    try:
        obs = [bpy.data.objects.new(n, bpy.data.meshes.new(n)) for n in ("sj_trial_a", "sj_trial_b")]
    except (AttributeError, RuntimeError):
        return True  # drawing the panel may not add data; the first real cut runs the trial
    for ob, plek in zip(obs, (0.0, 0.5)):
        bm = bmesh.new()
        bmesh.ops.create_cube(bm, size=1.0)
        bmesh.ops.translate(bm, verts=bm.verts, vec=(plek, plek, plek))
        bm.to_mesh(ob.data)
        bm.free()
        bpy.context.scene.collection.objects.link(ob)
    m = obs[0].modifiers.new("sj_trial", "BOOLEAN")
    m.operation, m.object, m.solver = "DIFFERENCE", obs[1], "MANIFOLD"
    _manifold_ok[0] = len(obs[0].evaluated_get(bpy.context.evaluated_depsgraph_get()).data.vertices) == 14
    for ob in obs:
        me = ob.data
        bpy.data.objects.remove(ob)
        bpy.data.meshes.remove(me)
    return _manifold_ok[0]


def solver_naam():
    solvers = {s.identifier for s in bpy.types.BooleanModifier.bl_rna.properties["solver"].enum_items}
    if bpy.app.version >= (4, 5, 0) and "MANIFOLD" in solvers and manifold_werkt():
        return "MANIFOLD"
    return "EXACT"


def boolean(doel, gereedschap, actie, solver):
    m = doel.modifiers.new(f"sj_{actie}", "BOOLEAN")
    m.operation = actie
    m.object = gereedschap
    m.solver = solver
    if solver == "EXACT":
        m.use_self = False
        m.use_hole_tolerant = False
    gereedschap.hide_set(True)


def bak(ob, naam, collectie):
    """New object with the evaluated mesh of ob in world coordinates (identity matrix)."""
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    me.transform(ob.matrix_world)
    if ob.matrix_world.determinant() < 0:  # #529: mirrored (S X -1) would come out inside out
        bm = bmesh.new()
        bm.from_mesh(me)
        bmesh.ops.reverse_faces(bm, faces=bm.faces)
        bm.to_mesh(me)
        bm.free()
    me.name = naam
    uit = bpy.data.objects.new(naam, me)
    collectie.objects.link(uit)
    return uit


def splits_vierkant(bm):
    """Edges with 4 (or 6, ...) faces: two parts of the model touch each other exactly on a line in the cut
    plane (seen with Exact in 4.2 on the 1M face skull scan, ontwerp 14b). Not a hole, so merging points does
    not help. Every point of such an edge gets one copy per fan of faces around it (faces that are joined by
    an edge with exactly 2 faces), so each part gets its own edge with 2 faces. The shape does not change.
    Returns the number of points that were split."""
    bm.edges.ensure_lookup_table()
    punten = {v for e in bm.edges if len(e.link_faces) >= 4 and len(e.link_faces) % 2 == 0 for v in e.verts}
    vervang = {}  # face -> {old vert: new vert}
    gesplitst = 0
    for v in punten:
        vlakken = list(v.link_faces)
        ouder = {f: f for f in vlakken}

        def wortel(f):
            while ouder[f] is not f:
                ouder[f] = ouder[ouder[f]]
                f = ouder[f]
            return f

        for e in v.link_edges:
            if len(e.link_faces) == 2:
                a, b = (wortel(f) for f in e.link_faces)
                if a is not b:
                    ouder[a] = b
        groepen = {}
        for f in vlakken:
            groepen.setdefault(wortel(f), []).append(f)
        if len(groepen) < 2:
            continue
        for groep in list(groepen.values())[1:]:
            kopie = bm.verts.new(v.co)
            gesplitst += 1
            for f in groep:
                vervang.setdefault(f, {})[v] = kopie
    if not vervang:
        return 0
    oud = []
    for f, kaart in vervang.items():
        punten_f = [kaart.get(l.vert, l.vert) for l in f.loops]
        try:
            bm.faces.new(punten_f, f)
        except ValueError:
            continue
        oud.append(f)
    bmesh.ops.delete(bm, geom=oud, context="FACES_ONLY")
    los = [e for e in bm.edges if not e.link_faces]
    if los:
        bmesh.ops.delete(bm, geom=los, context="EDGES")
    los = [v for v in bm.verts if not v.link_edges]
    if los:
        bmesh.ops.delete(bm, geom=los, context="VERTS")
    return gesplitst


def herstel(ob, u):
    """Repair after a Boolean that left a few bad edges (seen with Exact in 4.2): merge points that lie on top
    of each other and dissolve slivers. Returns the number of bad edges after the repair."""
    fout = foute_randen(ob.data)
    if fout == 0:
        return 0
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.0005 * u)
    bmesh.ops.dissolve_degenerate(bm, edges=bm.edges, dist=0.0005 * u)
    bm.to_mesh(ob.data)
    ob.data.update()
    fout = foute_randen(ob.data)
    if fout and splits_vierkant(bm):
        # only keep the split when it leaves fewer bad edges (a sliver can turn into open edges instead)
        me = bpy.data.meshes.new("sj_herstel")
        bm.to_mesh(me)
        if foute_randen(me) < fout:
            ob.data.clear_geometry()
            bm.to_mesh(ob.data)
            ob.data.update()
            fout = foute_randen(ob.data)
        bpy.data.meshes.remove(me)
    bm.free()
    return fout


POGINGEN = ("gewoon", "driehoeken", "zelf", "gaten", "schuif")


def verschil(doel, gereedschap, solver, naam, collectie, u, voxel_mm=None, actie="DIFFERENCE"):
    """Boolean (Difference unless told otherwise), baked. Exact (4.2) sometimes leaves a few open edges around small shapes such as
    the numbers (every "4" of the built-in font gave 4 open edges, run 45212458120); then we try again: the
    tool as a fine voxel copy (voxel_mm, only for the numbers), target in triangles, Self Intersection on,
    Hole Tolerant on, and the tool shifted 0.002 mm. Returns (new object, bad edges per try); the first try
    without bad edges wins."""
    telling, beste = [], None
    pogingen = POGINGEN if solver == "EXACT" else POGINGEN[:1]
    if solver == "EXACT" and voxel_mm:
        pogingen = ("gewoon", "voxel") + POGINGEN[1:]
    for poging in pogingen:
        remesh = None
        if poging == "voxel":
            remesh = gereedschap.modifiers.new("sj_voxel", "REMESH")
            remesh.mode = "VOXEL"
            remesh.voxel_size = voxel_mm * u
        werk = bak(doel, naam, collectie)
        if poging == "driehoeken":
            bm = bmesh.new()
            bm.from_mesh(werk.data)
            bmesh.ops.triangulate(bm, faces=bm.faces)
            bm.to_mesh(werk.data)
            bm.free()
        oud = gereedschap.location.copy()
        if poging == "schuif":
            gereedschap.location = oud + Vector((0.0013, 0.0017, 0.0011)) * u
        boolean(werk, gereedschap, actie, solver)
        m = werk.modifiers[-1]
        if poging == "zelf":
            m.use_self = True
        if poging == "gaten":
            m.use_hole_tolerant = True
        uit = bak(werk, naam, collectie)
        gereedschap.location = oud
        if remesh is not None:
            gereedschap.modifiers.remove(remesh)
        weg(werk)
        fout = herstel(uit, u)
        telling.append(fout)
        if beste is None or fout < beste[0]:
            if beste is not None:
                weg(beste[1])
            beste = (fout, uit)
        else:
            weg(uit)
        if fout == 0:
            break
    return beste[1], telling


def weg(ob):
    me = ob.data
    bpy.data.objects.remove(ob)
    if me is not None and me.users == 0:
        bpy.data.meshes.remove(me)


def gat_object(naam, gaten, u, col):
    bm = bmesh.new()
    for g in gaten:
        vormen.gat_bmesh(bm, g["p"], g["as"], g["r_gat"], g["diepte"], u, g.get("vlak"), g.get("vlak_as"))
    me = bpy.data.meshes.new(naam)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(naam, me)
    col.objects.link(ob)
    return ob


def pen_naam(d, aantal, vorm="rond"):
    """Name of a pin plate: "Pins 5 mm x6", or "D-pins 5 mm x2" for pins with a flat side."""
    return f"{'D-pins' if vorm == 'D' else 'Pins'} {d:g} mm x{aantal}"


def pennen_object(naam, d, aantal, lengte, voet_mm, u, col, vorm="rond"):
    """All pins of one diameter (and shape) standing on a small grid, ready to print in one go."""
    vlak = verbinders.d_vlak_pen(d) if vorm == "D" else None
    bm = bmesh.new()
    kol = max(1, int(aantal ** 0.5 + 0.999))
    stap = d + 4.0
    for k in range(aantal):
        x = voet_mm[0] + (k % kol) * stap
        y = voet_mm[1] + (k // kol) * stap
        vormen.pen_bmesh(bm, (x, y, voet_mm[2]), d, lengte, u, vlak)
    me = bpy.data.meshes.new(naam)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(naam, me)
    col.objects.link(ob)
    return ob, kol * stap


