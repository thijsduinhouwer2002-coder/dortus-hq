"""Bind to rig (prototype): gewichten die niet mislukken.

Blender's Automatic Weights (bone heat) faalt op modellen met dubbele punten, losse of overlappende
schillen en open randen ("Bone Heat Weighting: failed to find solution for one or more bones").
Omweg in één knop:
  1. tijdelijke kopie, door een voxel-remesh (OpenVDB) tot één gesloten huid zonder dubbele punten;
  2. Automatic Weights op die schone kopie (daar slaagt heat weighting wel);
  3. gewichten terug op het origineel met Data Transfer (nearest face interpolated);
  4. normaliseren, hooguit 4 botten per punt, kopie weg, Armature-modifier erop.
Prototype: niet uitbrengen.
"""
import time

import bmesh
import bpy
from mathutils import Vector

bl_info = {
    "name": "Bind to rig (prototype)",
    "author": "Dortus",
    "version": (0, 0, 1),
    "blender": (4, 2, 0),
    "location": "Object > Parent > Bind to rig",
    "category": "Rigging",
}

DOEL_VLAKKEN = 120000  # bovengrens voor de schone kopie (tijd en geheugen van heat weighting)
FIJNHEID = 150  # voxelmaat = langste zijde / FIJNHEID


def _wereld_bmesh(objs):
    """Alle meshes samen in één bmesh, in wereldruimte (vervormd door hun modifiers niet: rustvorm)."""
    bm = bmesh.new()
    for o in objs:
        me = o.data.copy()
        me.transform(o.matrix_world)
        bm.from_mesh(me)
        bpy.data.meshes.remove(me)
    return bm


def voxelmaat(bm):
    """1/FIJNHEID van de langste zijde, grover als de huid boven het vlakkenbudget zou komen."""
    lo = Vector((min(v.co[i] for v in bm.verts) for i in range(3)))
    hi = Vector((max(v.co[i] for v in bm.verts) for i in range(3)))
    v = max(hi - lo) / FIJNHEID
    opp = sum(f.calc_area() for f in bm.faces) * 0.5  # dubbele schillen tellen mee, dus ruim
    while opp / (v * v) > DOEL_VLAKKEN:
        v *= 1.25
    return v


def _grootste_eiland(me):
    """Houd alleen het grootste aaneengesloten stuk. Losse binnenbellen (ogen, mondholte) zien geen bot,
    en één zo'n eiland laat de hele heat-oplossing mislukken."""
    n = len(me.vertices)
    ouder = list(range(n))

    def wortel(i):
        while ouder[i] != i:
            ouder[i] = ouder[ouder[i]]
            i = ouder[i]
        return i
    for e in me.edges:
        a, b = wortel(e.vertices[0]), wortel(e.vertices[1])
        if a != b:
            ouder[a] = b
    tel = {}
    for i in range(n):
        r = wortel(i)
        tel[r] = tel.get(r, 0) + 1
    if len(tel) <= 1:
        return 1
    groot = max(tel, key=tel.get)
    bm = bmesh.new()
    bm.from_mesh(me)
    bm.verts.ensure_lookup_table()
    bmesh.ops.delete(bm, geom=[bm.verts[i] for i in range(n) if wortel(i) != groot], context="VERTS")
    bm.to_mesh(me)
    bm.free()
    return len(tel)


def schone_kopie(objs, v=None):
    """Nieuw object in wereldruimte: alle objs samen door een voxel-remesh, alleen het grootste eiland."""
    bm = _wereld_bmesh(objs)
    v = v or voxelmaat(bm)
    me = bpy.data.meshes.new("btr_bron")
    bm.to_mesh(me)
    bm.free()
    tmp = bpy.data.objects.new("btr_huid", me)
    bpy.context.scene.collection.objects.link(tmp)
    mod = tmp.modifiers.new("btr_voxel", "REMESH")
    mod.mode, mod.voxel_size, mod.adaptivity = "VOXEL", v, 0.0
    dg = bpy.context.evaluated_depsgraph_get()
    nm = bpy.data.meshes.new_from_object(tmp.evaluated_get(dg))
    tmp.modifiers.clear()
    tmp.data = nm
    bpy.data.meshes.remove(me)
    eilanden = _grootste_eiland(nm)
    return tmp, v, eilanden


def _alleen(actief, *ook):
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    for o in ook:
        o.select_set(True)
    actief.select_set(True)
    bpy.context.view_layer.objects.active = actief


def lege_punten(obj):
    """Aantal punten met gewichtsom 0 (beweegt niet mee met de armature)."""
    n = 0
    for vtx in obj.data.vertices:
        if sum(g.weight for g in vtx.groups) <= 1e-6:
            n += 1
    return n


def bind(objs, arm, v=None):
    """Bindt de meshes objs samen aan arm (één gedeelde schone huid). Geeft een rapport (dict) terug."""
    if not isinstance(objs, (list, tuple)):
        objs = [objs]
    t0 = time.perf_counter()
    if bpy.context.mode != "OBJECT":
        bpy.ops.object.mode_set(mode="OBJECT")
    huid, v, eilanden = schone_kopie(objs, v)
    t_remesh = time.perf_counter() - t0

    # 2. heat weighting op de schone huid
    _alleen(arm, huid)
    bpy.ops.object.parent_set(type="ARMATURE_AUTO")
    t_heat = time.perf_counter() - t0 - t_remesh
    huid_leeg = lege_punten(huid)

    vervormend = [b.name for b in arm.data.bones if b.use_deform]
    gebruikt_huid = {huid.vertex_groups[g.group].name for vt in huid.data.vertices for g in vt.groups if g.weight > 1e-4}
    for obj in objs:
        # 3. gewichten terug; botgroepen eerst aanmaken
        for naam in vervormend:
            if naam not in obj.vertex_groups:
                obj.vertex_groups.new(name=naam)
        _alleen(huid, obj)
        bpy.ops.object.data_transfer(
            use_reverse_transfer=False,
            data_type="VGROUP_WEIGHTS",
            vert_mapping="POLYINTERP_NEAREST",
            layers_select_src="ALL",
            layers_select_dst="NAME",
            mix_mode="REPLACE",
        )
        mw = obj.matrix_world.copy()
        obj.parent = arm
        obj.matrix_parent_inverse = arm.matrix_world.inverted()
        obj.matrix_world = mw
        mod = next((m for m in obj.modifiers if m.type == "ARMATURE"), None) or obj.modifiers.new("Armature", "ARMATURE")
        mod.object = arm
        # 4. opschonen (na het koppelen: BONE_DEFORM kent alleen botten van een gekoppelde armature)
        _alleen(obj)
        bpy.ops.object.vertex_group_limit_total(group_select_mode="BONE_DEFORM", limit=4)
        bpy.ops.object.vertex_group_normalize_all(group_select_mode="BONE_DEFORM", lock_active=False)

    me_huid = huid.data
    huid_vlakken = len(me_huid.polygons)
    bpy.data.objects.remove(huid)
    bpy.data.meshes.remove(me_huid)
    return {
        "voxel_m": round(v, 4),
        "huid_vlakken": huid_vlakken,
        "huid_eilanden_voor": eilanden,
        "huid_lege_punten": huid_leeg,
        "lege_punten": sum(lege_punten(o) for o in objs),
        "botten_met_gewicht": len(gebruikt_huid),
        "botten_vervormend": len(vervormend),
        "tijd_remesh_s": round(t_remesh, 2),
        "tijd_heat_s": round(t_heat, 2),
        "tijd_totaal_s": round(time.perf_counter() - t0, 2),
    }


class OBJECT_OT_bind_to_rig(bpy.types.Operator):
    """Weights that do not fail: heat weighting on a clean voxel copy, transferred back to the model"""
    bl_idname = "object.bind_to_rig"
    bl_label = "Bind to rig"
    bl_options = {"REGISTER", "UNDO"}

    @classmethod
    def poll(cls, context):
        a = context.active_object
        return (a is not None and a.type == "ARMATURE"
                and any(o.type == "MESH" for o in context.selected_objects))

    def execute(self, context):
        arm = context.active_object
        meshes = [o for o in context.selected_objects if o.type == "MESH"]
        r = bind(meshes, arm)
        msg = f"Bound {len(meshes)} mesh(es): {r['lege_punten']} vertices without weight, {r['tijd_totaal_s']} s"
        self.report({"WARNING"} if r["lege_punten"] else {"INFO"}, msg)
        _alleen(arm, *meshes)
        return {"FINISHED"}


def _menu(self, context):
    self.layout.operator(OBJECT_OT_bind_to_rig.bl_idname)


def register():
    bpy.utils.register_class(OBJECT_OT_bind_to_rig)
    bpy.types.VIEW3D_MT_object_parent.append(_menu)


def unregister():
    bpy.types.VIEW3D_MT_object_parent.remove(_menu)
    bpy.utils.unregister_class(OBJECT_OT_bind_to_rig)
