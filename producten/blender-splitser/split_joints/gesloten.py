"""Watertight check (every edge has exactly 2 faces) and Make watertight (voxel remesh on a copy).
Taken over from Click Joints (click_joints/gesloten.py), without the exploded view of the joints."""
import bmesh
import bpy
import numpy as np

from .eigenschappen import eenheid_per_mm
from .vertaal import t

MAX_VOXELS = 3000
DIKTE_MM = 2.0  # #923: an open surface (one layer, like a game helmet) gets this wall before the voxel copy
MEER_VOLUME = 1.25  # #935: the 2 mm wall is used only when it adds at least 25 % to the plain voxel copy


def open_randen(me):
    """Number of edges with only 1 face: a real opening, not a non-manifold spot inside a closed model."""
    if not me.edges:
        return 0
    idx = np.empty(len(me.loops), dtype=np.int32)
    me.loops.foreach_get("edge_index", idx)
    return int(np.count_nonzero(np.bincount(idx, minlength=len(me.edges)) == 1))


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


def gat_lussen(bm):
    """Loops of open edges (an edge with exactly 1 face). An edge with 3 or more faces is not a hole and is left
    alone. Where more than 2 open edges meet in one point, a loop never crosses over to another hole there
    (Fill Mesh goes wrong at such a point, #569): that hole is skipped and the voxel copy takes over."""
    rand = {e for e in bm.edges if e.is_boundary}
    lussen, gezien = [], set()
    for start in rand:
        if start in gezien:
            continue
        lus, e, v = [start], start, start.verts[1]
        gezien.add(start)
        kapot = False
        while v is not start.verts[0]:
            verder = [x for x in v.link_edges if x in rand and x is not e]
            if len(verder) != 1:  # a point where holes touch, or a loose end
                kapot = True
                break
            e = verder[0]
            if e in gezien:
                kapot = True
                break
            gezien.add(e)
            lus.append(e)
            v = e.other_vert(v)
        if not kapot and len(lus) >= 3:
            lussen.append(lus)
    return lussen, len(rand)


def vul_gaten(me):
    """Closes the holes of a mesh in place, like Fill Mesh (#569): per loop a triangle fill, else holes_fill.
    Returns the number of holes closed; the caller checks with is_gesloten whether the mesh is now watertight.
    The rest of the model keeps every vertex as it was (no voxel)."""
    bm = bmesh.new()
    bm.from_mesh(me)
    try:
        lussen, n_rand = gat_lussen(bm)
        if not n_rand or sum(len(lus) for lus in lussen) != n_rand:
            return 0  # no open edges, or holes that touch: leave it to the voxel copy
        for lus in lussen:
            uit = bmesh.ops.triangle_fill(bm, edges=lus, use_beauty=True, use_dissolve=False)
            if not uit["geom"]:
                vlakken = list(bmesh.ops.holes_fill(bm, edges=lus, sides=0)["faces"])
                if not vlakken:
                    return 0  # this hole will not fill: leave the mesh as it was, the voxel copy takes over
                bmesh.ops.triangulate(bm, faces=vlakken)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)  # the filled faces point outward like their neighbours
        bm.to_mesh(me)
        me.update()
        return len(lussen)
    finally:
        bm.free()


def naden_dicht(me):
    """#923: glTF, OBJ and FBX files split the mesh at every UV or normal seam: two points on the same spot, so
    the edge looks open although the model is closed (Lee Perry-Smith head: 858 open edges, 0 after this).
    Joins only points on open edges that sit on the same spot (1 millionth of the model size), nothing moves.
    Returns the number of points joined; 0 leaves the mesh untouched."""
    bm = bmesh.new()
    bm.from_mesh(me)
    try:
        rand = list({v for e in bm.edges if e.is_boundary for v in e.verts})
        if not rand:
            return 0
        lo = [min(v.co[i] for v in bm.verts) for i in range(3)]
        hi = [max(v.co[i] for v in bm.verts) for i in range(3)]
        afstand = max(hi[i] - lo[i] for i in range(3)) * 1e-6
        voor = len(bm.verts)
        bmesh.ops.remove_doubles(bm, verts=rand, dist=afstand)
        n = voor - len(bm.verts)
        if n:
            bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
            bm.to_mesh(me)
            me.update()
        return n
    finally:
        bm.free()


def maat(me):
    """Size of a mesh along x, y and z (scene units)."""
    if not me.vertices:
        return (0.0, 0.0, 0.0)
    co = np.empty(len(me.vertices) * 3)
    me.vertices.foreach_get("co", co)
    co = co.reshape(-1, 3)
    return tuple(float(x) for x in co.max(axis=0) - co.min(axis=0))


def voxel_kopie(context, naam, me_in, voxel, dikte=0.0, even=True, grens=0.0):
    """Voxel remesh of a copy of me_in (world space); dikte > 0 first gives the surface a wall inward (#923).
    Returns a new mesh, or None when nothing came out or when the wall made it bigger than grens (#935: Solidify can
    throw long spikes on a scan with broken triangles, a 140 m skull); that is checked before the slow voxel step.
    me_in is left as it was."""
    me = me_in.copy()
    if dikte:
        bm = bmesh.new()
        bm.from_mesh(me)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bm.to_mesh(me)
        bm.free()
    tijdelijk = bpy.data.objects.new(naam + "_sj_tmp", me)
    context.scene.collection.objects.link(tijdelijk)
    if dikte:
        sol = tijdelijk.modifiers.new("sj_dikte", "SOLIDIFY")
        sol.thickness = dikte
        sol.offset = -1.0
        sol.use_even_offset = even
        if grens:
            dg = context.evaluated_depsgraph_get()
            proef = bpy.data.meshes.new_from_object(tijdelijk.evaluated_get(dg))
            te_groot = max(maat(proef)) > grens
            bpy.data.meshes.remove(proef)
            if te_groot:
                bpy.data.objects.remove(tijdelijk)
                bpy.data.meshes.remove(me)
                return None
    mod = tijdelijk.modifiers.new("sj_remesh", "REMESH")
    mod.mode = "VOXEL"
    mod.voxel_size = voxel
    dg = context.evaluated_depsgraph_get()
    uit = bpy.data.meshes.new_from_object(tijdelijk.evaluated_get(dg))
    bpy.data.objects.remove(tijdelijk)
    bpy.data.meshes.remove(me)
    if not uit.polygons:
        bpy.data.meshes.remove(uit)
        return None
    return uit


def stap_tekst_weg(weg):
    from .in_een_klik import stap_tekst
    return stap_tekst(weg[0].upper() + weg[1:])


class SPLIT_JOINTS_OT_maak_gesloten(bpy.types.Operator):
    bl_idname = "split_joints.maak_gesloten"
    bl_label = "Make watertight"
    bl_description = ("Make a watertight copy: first only the holes are closed, the model keeps its detail. If that "
                      "is not enough, a voxel remesh. The original is kept, hidden")
    bl_options = {"REGISTER", "UNDO"}

    @classmethod
    def poll(cls, context):
        return context.active_object is not None and context.active_object.type == "MESH"

    def execute(self, context):
        bron = context.active_object
        inst = context.scene.split_joints
        stappen = max(bron.dimensions) / (inst.voxel_mm * eenheid_per_mm(context.scene))
        if stappen > MAX_VOXELS:  # a model in mm in a scene in meters would hang Blender here
            self.report({"ERROR"}, t("{} would need {:.0f} voxels across (limit {}). Check the unit of the scene (Convert to mm) or use a bigger voxel size", bron.name, stappen, MAX_VOXELS))
            return {"CANCELLED"}
        dg = context.evaluated_depsgraph_get()
        basis = bpy.data.meshes.new_from_object(bron.evaluated_get(dg))
        # #529: remesh in world space. With an unapplied scale (S 0.5 in Object Mode) the voxel size was
        # taken in the object's own units and the copy came out as a coarse lump (2 pieces, no pins).
        basis.transform(bron.matrix_world)
        # #569: first only close the holes (Fill Mesh). Watertight: use that copy, the detail stays.
        # #923: before that, join the seams a glTF/OBJ/FBX import splits (same spot, no real hole).
        gevuld = basis.copy()
        n_naad = naden_dicht(gevuld)
        n_gaten = 0 if (n_naad and is_gesloten(gevuld)[0]) else vul_gaten(gevuld)
        if (n_gaten or n_naad) and is_gesloten(gevuld)[0]:
            bpy.data.meshes.remove(basis)
            return self._klaar(context, bron, gevuld, n_gaten, n_naad)
        bpy.data.meshes.remove(gevuld)
        u = eenheid_per_mm(context.scene)
        me = voxel_kopie(context, bron.name, basis, inst.voxel_mm * u)
        # #923: a helmet that is one layer of faces became a skin of about 1 voxel (0.9 mm on DamagedHelmet) that
        # Check called green. When the model still has open edges after joining its seams (counted after joining,
        # Daan #935 M2), also make a copy with a wall of DIKTE_MM inward, and use it only when that wall really
        # added material (volume at least MEER_VOLUME times the plain copy: DamagedHelmet 8.5 times). A nearly
        # closed scan gains almost nothing (ScatteringSkull: 0.4 % more) and keeps the plain copy as before (#935 M1).
        dik = False
        naad = basis.copy()
        naden_dicht(naad)
        if me is not None and open_randen(naad) > 0:
            # Even thickness keeps the wall at sharp corners (DamagedHelmet: 4 magnets fit), but throws long spikes
            # on a scan with broken triangles (140 m skull, #935). A thick copy that grew beyond the model itself
            # plus its wall is never used: then without even thickness, and if that grows too, the plain copy.
            grens = max(maat(basis)) + 2 * DIKTE_MM * u + 2 * inst.voxel_mm * u
            for even in (True, False):
                dik_me = voxel_kopie(context, bron.name, naad, inst.voxel_mm * u, DIKTE_MM * u, even, grens)
                if dik_me is None:
                    continue
                if abs(volume(dik_me)) >= MEER_VOLUME * abs(volume(me)):
                    bpy.data.meshes.remove(me)
                    me, dik = dik_me, True
                else:
                    bpy.data.meshes.remove(dik_me)
                break
        bpy.data.meshes.remove(naad)
        bpy.data.meshes.remove(basis)
        ok, fout = is_gesloten(me) if me is not None else (False, 0)
        if not ok:
            if me is not None:
                bpy.data.meshes.remove(me)
            self.report({"ERROR"}, t("Make watertight failed ({} bad edges). Try a larger voxel size.", fout))
            return {"CANCELLED"}
        return self._klaar(context, bron, me, 0, dik=dik)

    def _klaar(self, context, bron, me, n_gaten, n_naad=0, dik=False):
        """Links the watertight mesh as bron_watertight, hides the original and says which way it went (#569)."""
        from . import eigen_snedes
        me.name = bron.name + "_watertight"
        kopie = bpy.data.objects.new(bron.name + "_watertight", me)
        for c in bron.users_collection:
            c.objects.link(kopie)
        kopie["sj_bron"] = bron.name  # keuring K2 (oranje-k5-k6): the own model comes back, not this copy
        weg = gesloten_weg(n_gaten, n_naad, dik)
        kopie["sj_dicht_weg"] = weg
        context.scene["sj_dicht_weg"] = weg
        if context.scene.split_joints.bron == bron.name:  # the cuts now belong to the copy: Split takes that one
            context.scene.split_joints.bron = kopie.name
        bron.hide_set(True)
        context.view_layer.update()
        eigen_snedes.merk_kopie(kopie, bron, context.scene)
        for o in context.view_layer.objects:
            if o is not None:
                o.select_set(False)
        kopie.select_set(True)
        context.view_layer.objects.active = kopie
        self.report({"INFO"}, t("{}: {}, {:,} faces", stap_tekst_weg(weg), kopie.name, len(me.polygons)))
        return {"FINISHED"}


def gesloten_weg(n_gaten, n_naad=0, dik=False):
    """Plain words for the way the copy was made (#569); #923: seams joined first when the import split them,
    and an open surface made 2 mm thick before the voxel copy."""
    if dik:
        return "open surface made 2 mm thick, closed copy made (voxel)"
    if n_naad:
        return "seams joined, " + (gesloten_weg(n_gaten)[0].lower() + gesloten_weg(n_gaten)[1:] if n_gaten
                                   else "the model keeps its detail")
    if n_gaten == 1:
        return "1 hole closed, the model keeps its detail"
    if n_gaten:
        return f"{n_gaten} holes closed, the model keeps its detail"
    return "closed copy made (voxel)"


KLASSEN = (SPLIT_JOINTS_OT_maak_gesloten,)
