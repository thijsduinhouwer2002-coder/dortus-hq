"""Load sample character (0.1.8): zet een klein, gesloten voorbeeldfiguur in de scene, zodat iemand zonder eigen
model meteen Place joint kan proberen.

Het figuur wordt hier in code gebouwd (bollen, ellipsoïden en cilinders, samen door een voxel-remesh tot één gesloten
mesh), dus er zit geen modelbestand in de zip en het valt onder dezelfde licentie als de add-on (GPL-3.0-or-later).
Maat: 136 mm breed (armen gespreid) en 117 mm hoog, in elke eenheidschaal van de scene even groot in mm, dus binnen
5 tot 500 mm en zonder "Convert to mm". Het komt op de 3D-cursor, wordt geselecteerd en actief; verder verandert
er niets aan de scene (geen eenheden, geen cursor, geen instellingen)."""
import bmesh
import bpy
from mathutils import Matrix, Vector

from . import gewricht
from .eigenschappen import eenheid_per_mm

NAAM = "Sample character"
VOXEL_MM = 0.9  # fijn genoeg voor ronde ledematen, klein genoeg voor een snelle Place joint (±40.000 driehoeken)

# (middelpunt, stralen x y z) in mm; voeten op z = 0, gezicht naar -Y
BOLLEN = (
    ((0, 0, 104), (13, 12, 13)),      # hoofd
    ((0, 0, 70), (17, 11, 20)),       # borst
    ((0, 0, 50), (14, 10, 10)),       # heup
    ((16, 0, 80), (7, 7, 7)), ((-16, 0, 80), (7, 7, 7)),            # schouders
    ((36, 0, 80), (5.5, 5.5, 5.5)), ((-36, 0, 80), (5.5, 5.5, 5.5)),  # ellebogen
    ((62, 0, 80), (6, 5, 6)), ((-62, 0, 80), (6, 5, 6)),            # handen
    ((11, 0, 26), (7.5, 7.5, 7.5)), ((-11, 0, 26), (7.5, 7.5, 7.5)),  # knieën, 7 mm uit elkaar
    ((11, -3, 4), (6, 11, 4)), ((-11, -3, 4), (6, 11, 4)),          # voeten
)
# (van, naar, straal) in mm
STAVEN = (
    ((0, 0, 86), (0, 0, 95), 5.5),                                    # nek
    ((16, 0, 80), (36, 0, 80), 5.5), ((-16, 0, 80), (-36, 0, 80), 5.5),  # bovenarmen
    ((36, 0, 80), (60, 0, 80), 5.0), ((-36, 0, 80), (-60, 0, 80), 5.0),  # onderarmen
    ((10, 0, 50), (11, 0, 26), 7.5), ((-10, 0, 50), (-11, 0, 26), 7.5),  # bovenbenen
    ((11, 0, 26), (11, 0, 5), 6.5), ((-11, 0, 26), (-11, 0, 5), 6.5),    # onderbenen
)


def _bouw_ruw(bm):
    """Alle vormen los in één bmesh (overlappend, nog niet gesloten als geheel)."""
    for c, (rx, ry, rz) in BOLLEN:
        geom = bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=16, radius=1.0)
        bmesh.ops.transform(bm, verts=geom["verts"], matrix=Matrix.Translation(c) @ Matrix.Diagonal((rx, ry, rz, 1.0)))
    for van, naar, r in STAVEN:
        a, b = Vector(van), Vector(naar)
        geom = bmesh.ops.create_cone(bm, cap_ends=True, segments=32, radius1=r, radius2=r, depth=(b - a).length)
        rot = (b - a).normalized().to_track_quat("Z", "Y").to_matrix().to_4x4()
        bmesh.ops.transform(bm, verts=geom["verts"], matrix=Matrix.Translation((a + b) / 2) @ rot)


def maak_figuur(context):
    """Bouwt het figuur, zet het op de 3D-cursor in de actieve collectie en geeft het object terug."""
    bm = bmesh.new()
    _bouw_ruw(bm)
    ruw = bpy.data.meshes.new(NAAM + " (raw)")
    bm.to_mesh(ruw)
    bm.free()
    hulp = bpy.data.objects.new(NAAM + " (raw)", ruw)
    collectie = context.scene.collection
    laag = context.view_layer.active_layer_collection
    if laag is not None and not (laag.exclude or laag.hide_viewport or laag.collection.hide_viewport):
        collectie = laag.collection  # anders (uitgesloten of verborgen) de scene zelf, zodat de remesh telt en het figuur te zien is
    collectie.objects.link(hulp)
    try:
        rm = hulp.modifiers.new("remesh", "REMESH")
        rm.mode = "VOXEL"
        rm.voxel_size = VOXEL_MM
        glad = hulp.modifiers.new("smooth", "SMOOTH")
        glad.factor, glad.iterations = 0.5, 4
        dg = context.evaluated_depsgraph_get()
        me = bpy.data.meshes.new_from_object(hulp.evaluated_get(dg))
    finally:
        bpy.data.objects.remove(hulp)
        bpy.data.meshes.remove(ruw)
    me.name = NAAM
    me.transform(Matrix.Scale(eenheid_per_mm(context.scene), 4))
    for p in me.polygons:
        p.use_smooth = True
    ob = bpy.data.objects.new(NAAM, me)
    ob.location = context.scene.cursor.location
    ob["cj_voorbeeld"] = True
    collectie.objects.link(ob)
    context.view_layer.update()
    for o in context.view_layer.objects:
        if o is not None:  # na het verwijderen van objecten kan de lijst nog een lege plek geven
            o.select_set(False)
    ob.select_set(True)
    context.view_layer.objects.active = ob
    return ob


def breng_in_beeld(context):
    """View > Frame Selected in het 3D-beeld van de knop. Het figuur is 12 cm en staat anders als een stipje in de startkubus."""
    gebied = context.area
    if gebied is None or gebied.type != "VIEW_3D":
        return
    regio = next((r for r in gebied.regions if r.type == "WINDOW"), None)
    if regio is not None:
        with context.temp_override(area=gebied, region=regio):
            if bpy.ops.view3d.view_selected.poll():
                bpy.ops.view3d.view_selected()


class CLICK_JOINTS_OT_voorbeeld(bpy.types.Operator):
    bl_idname = "click_joints.voorbeeld"
    bl_label = "Load sample character"
    bl_description = ("Add a small sample character (117 mm tall, watertight) at the 3D cursor, "
                      "so you can try Place joint right away. Works in Object Mode")
    bl_options = {"REGISTER", "UNDO"}

    @classmethod
    def poll(cls, context):
        return context.mode == "OBJECT"

    def invoke(self, context, event):  # alleen via de knop, niet vanuit een script
        uit = self.execute(context)
        if gewricht.EERSTE_HULP[0]:
            breng_in_beeld(context)
        return uit

    def execute(self, context):
        ob = maak_figuur(context)
        self.report({"INFO"}, f"{ob.name} added: Shift + right click on an arm or leg, then click Place joint")
        return {"FINISHED"}


KLASSEN = (CLICK_JOINTS_OT_voorbeeld,)
