"""Manifold-check (elke rand precies 2 vlakken) en Maak gesloten (voxel-remesh op een kopie)."""
import bmesh
import bpy
import numpy as np

from .eigenschappen import eenheid_per_mm
from .uit_elkaar import echte_matrix


def foute_randen(me):
    """Aantal randen dat niet precies 2 vlakken heeft (open of niet-manifold)."""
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


def gespiegeld(ob):
    """True als het object een negatieve schaal heeft (een oneven aantal assen gespiegeld)."""
    return ob.matrix_world.to_3x3().determinant() < 0


def is_gesloten(bron, depsgraph=None):
    """(gesloten, foute randen) van een mesh of van een object.

    Bij een object telt de geëvalueerde mesh, dus met alle niet toegepaste modifiers. Het volume
    rekenen we in de eigen coördinaten van het object: een negatieve schaal (spiegeling) keert in
    wereldcoördinaten de normalen om, maar het object is daar niet minder gesloten door."""
    if not isinstance(bron, bpy.types.Object):
        fout = foute_randen(bron)
        return fout == 0 and len(bron.polygons) > 0 and volume(bron) > 0, fout
    dg = depsgraph or bpy.context.evaluated_depsgraph_get()
    ob_e = bron.evaluated_get(dg)
    me = ob_e.to_mesh()
    try:
        fout = foute_randen(me)
        return fout == 0 and len(me.polygons) > 0 and volume(me) > 0, fout
    finally:
        ob_e.to_mesh_clear()


class CLICK_JOINTS_OT_controleer(bpy.types.Operator):
    bl_idname = "click_joints.controleer"
    bl_label = "Check mesh"
    bl_description = "Check if the mesh is watertight (every edge has exactly 2 faces)"

    @classmethod
    def poll(cls, context):
        return context.active_object is not None and context.active_object.type == "MESH"

    def execute(self, context):
        ob = context.active_object
        ok, fout = is_gesloten(ob)
        ob["cj_gesloten"] = ok
        if ok:
            self.report({"INFO"}, f"{ob.name} is watertight")
        else:
            self.report({"WARNING"}, f"{ob.name} is not watertight: {fout} edges without exactly 2 faces. "
                                     "Use Make watertight.")
        return {"FINISHED"}


class CLICK_JOINTS_OT_maak_gesloten(bpy.types.Operator):
    bl_idname = "click_joints.maak_gesloten"
    bl_label = "Make watertight"
    bl_description = "Make a watertight copy with a voxel remesh. The original is kept, hidden"
    bl_options = {"REGISTER", "UNDO"}

    @classmethod
    def poll(cls, context):
        return context.active_object is not None and context.active_object.type == "MESH"

    def execute(self, context):
        bron = context.active_object
        inst = context.scene.click_joints
        dg = context.evaluated_depsgraph_get()
        basis = bpy.data.meshes.new_from_object(bron.evaluated_get(dg))  # met de modifiers van het figuur
        tijdelijk = bpy.data.objects.new(bron.name + "_cj_tmp", basis)
        context.scene.collection.objects.link(tijdelijk)
        tijdelijk.matrix_world = echte_matrix(bron)  # zonder Exploded view
        mod = tijdelijk.modifiers.new("cj_remesh", "REMESH")
        mod.mode = "VOXEL"
        # #1182 (0.1.7): de remesh rekent in de eigen eenheden van het object. Een Mixamo-FBX staat onder een rig met
        # schaal 0,01, dus zonder deze deling werd de voxel 100 keer te fijn.
        schaal_obj = max(abs(x) for x in tijdelijk.matrix_world.to_scale()) or 1.0
        mod.voxel_size = inst.voxel_mm * eenheid_per_mm(context.scene) / schaal_obj
        dg = context.evaluated_depsgraph_get()  # opnieuw, want er is een object bij gekomen
        me = bpy.data.meshes.new_from_object(tijdelijk.evaluated_get(dg))
        bpy.data.objects.remove(tijdelijk)
        bpy.data.meshes.remove(basis)
        me.name = bron.name + "_gesloten"
        kopie = bpy.data.objects.new(bron.name + "_gesloten", me)
        for c in bron.users_collection:
            c.objects.link(kopie)
        kopie.matrix_world = echte_matrix(bron)
        ok, fout = is_gesloten(me)
        if not ok:
            bpy.data.objects.remove(kopie)
            bpy.data.meshes.remove(me)
            self.report({"ERROR"}, f"Make watertight failed ({fout} bad edges). Try a larger voxel size.")
            return {"CANCELLED"}
        kopie["cj_gesloten"] = True
        kopie["cj_bron"] = bron.name
        bron.hide_set(True)
        context.view_layer.update()
        for o in context.view_layer.objects:
            if o is not None:
                o.select_set(False)
        kopie.select_set(True)
        context.view_layer.objects.active = kopie
        self.report({"INFO"}, f"Watertight copy {kopie.name} made ({len(me.polygons)} faces)")
        return {"FINISHED"}


KLASSEN = (CLICK_JOINTS_OT_controleer, CLICK_JOINTS_OT_maak_gesloten)
