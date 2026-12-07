"""Print Doctor: check a model for 3D printing and fix it in one click."""
import bpy
import numpy as np
from mathutils import Matrix

from . import dokter


def mm_per_eenheid(scene):
    return scene.unit_settings.scale_length * 1000.0


def _wereld_mesh(context, ob):
    """Mesh of ob with its modifiers, in world space (a new mesh, the caller removes it)."""
    dg = context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    me.transform(ob.matrix_world)
    return me


def _bewaar(ob, uitslag):
    ob["pd_uitslag"] = {k: (list(v) if isinstance(v, tuple) else v) for k, v in uitslag.items()}


class PRINTDOCTOR_OT_check(bpy.types.Operator):
    bl_idname = "print_doctor.check"
    bl_label = "Check"
    bl_description = "Find holes, inside-out faces, loose debris and other things a slicer chokes on"

    @classmethod
    def poll(cls, context):
        return context.active_object is not None and context.active_object.type == "MESH"

    def execute(self, context):
        ob = context.active_object
        me = _wereld_mesh(context, ob)
        try:
            u = dokter.meet(me, mm_per_eenheid(context.scene))
        finally:
            bpy.data.meshes.remove(me)
        _bewaar(ob, u)
        if u["gesloten"] and not u["klein"] and not u["omgedraaid"]:
            self.report({"INFO"}, "Ready to print: watertight, {:.1f} cm3".format(u["volume_cm3"]))
        else:
            self.report({"WARNING"}, "{} open edges, {} bad edges, {} inside-out faces, {} loose bits".format(
                u["open"], u["fout"], u["omgedraaid"], u["klein"] + u["los"]))
        return {"FINISHED"}


class PRINTDOCTOR_OT_fix(bpy.types.Operator):
    bl_idname = "print_doctor.fix"
    bl_label = "Fix in one click"
    bl_description = ("Join doubled points, remove loose debris and tiny islands, close holes and turn all faces "
                      "outward. No remesh: the model keeps its detail. Ctrl+Z undoes it")
    bl_options = {"REGISTER", "UNDO"}

    islands: bpy.props.BoolProperty(name="Remove tiny islands", default=True)
    holes: bpy.props.BoolProperty(name="Close holes", default=True)

    @classmethod
    def poll(cls, context):
        return (context.active_object is not None and context.active_object.type == "MESH"
                and context.mode == "OBJECT")

    def execute(self, context):
        ob = context.active_object
        if ob.data.users > 1:
            ob.data = ob.data.copy()  # never change other objects that share this mesh
        stappen = dokter.herstel(ob.data, self.islands, self.holes)
        me = _wereld_mesh(context, ob)
        try:
            u = dokter.meet(me, mm_per_eenheid(context.scene))
        finally:
            bpy.data.meshes.remove(me)
        _bewaar(ob, u)
        ob["pd_stappen"] = stappen
        delen = []
        for sleutel, een, meer, rest in (("samengevoegd", "point", "points", "joined"),
                                         ("rommel", "loose bit", "loose bits", "removed"),
                                         ("eilandjes", "tiny island", "tiny islands", "removed"),
                                         ("gaten", "hole", "holes", "closed"),
                                         ("omgedraaid", "face", "faces", "turned outward")):
            n = stappen[sleutel]
            if n:
                delen.append("{} {} {}".format(n, een if n == 1 else meer, rest))
        wat = ", ".join(delen) if delen else "nothing to fix"
        if u["gesloten"]:
            self.report({"INFO"}, "{}. Watertight, {:.1f} cm3".format(wat, u["volume_cm3"]))
        else:
            self.report({"WARNING"}, "{}. Still {} bad edges: parts that cross or touch need a remesh".format(
                wat, u["fout"]))
        return {"FINISHED"}


class PRINTDOCTOR_OT_lay_flat(bpy.types.Operator):
    bl_idname = "print_doctor.lay_flat"
    bl_label = "Lay flat"
    bl_description = "Turn the largest flat side down and put the model on the bed (z = 0)"
    bl_options = {"REGISTER", "UNDO"}

    @classmethod
    def poll(cls, context):
        return context.active_object is not None and context.active_object.type == "MESH"

    def execute(self, context):
        ob = context.active_object
        me = _wereld_mesh(context, ob)
        try:
            n_v = len(me.vertices)
            co = np.empty(n_v * 3)
            me.vertices.foreach_get("co", co)
            co = co.reshape(-1, 3)
            n_f = len(me.polygons)
            nrm = np.empty(n_f * 3)
            me.polygons.foreach_get("normal", nrm)
            mid = np.empty(n_f * 3)
            me.polygons.foreach_get("center", mid)
            opp = np.empty(n_f)
            me.polygons.foreach_get("area", opp)
        finally:
            bpy.data.meshes.remove(me)
        if not n_v:
            self.report({"ERROR"}, "The model is empty")
            return {"CANCELLED"}
        n = dokter.grootste_vlak(nrm, mid, opp, afstand=0.02 / mm_per_eenheid(context.scene))
        gedraaid = False
        if n is not None:
            vlak_d = float(np.max(co @ n))
            # only a plane that nothing sticks out past can be the bottom
            punten_vlak = mid.reshape(-1, 3)[np.abs(nrm.reshape(-1, 3) @ n - 1.0) < 1e-3] @ n
            if punten_vlak.size and vlak_d <= float(punten_vlak.max()) + 0.05 / mm_per_eenheid(context.scene):
                r = Matrix(dokter.draai_naar_beneden(n).tolist()).to_4x4()
                midden = Matrix.Translation(co.mean(axis=0).tolist())
                ob.matrix_world = midden @ r @ midden.inverted() @ ob.matrix_world
                co = (co - co.mean(axis=0)) @ np.array(r.to_3x3()).T + co.mean(axis=0)
                gedraaid = True
        ob.matrix_world = Matrix.Translation((0.0, 0.0, -float(co[:, 2].min()))) @ ob.matrix_world
        self.report({"INFO"}, "Largest flat side down, on the bed" if gedraaid
                    else "No flat side to stand on: kept its way up, put on the bed")
        return {"FINISHED"}


class PRINTDOCTOR_PT_paneel(bpy.types.Panel):
    bl_label = "Print Doctor"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Print Doctor"

    def draw(self, context):
        lay = self.layout
        ob = context.active_object
        if ob is None or ob.type != "MESH":
            lay.label(text="Select a mesh")
            return
        lay.operator("print_doctor.check", icon="VIEWZOOM")
        lay.operator("print_doctor.fix", icon="MODIFIER")
        lay.operator("print_doctor.lay_flat", icon="TRIA_DOWN_BAR")
        u = ob.get("pd_uitslag")
        if not u:
            return
        box = lay.box()
        if u["gesloten"] and not u["klein"] and not u["omgedraaid"]:
            box.label(text="Ready to print", icon="CHECKMARK")
        else:
            box.label(text="Needs a fix", icon="ERROR")
        for woord, waarde in (("Open edges", u["open"]), ("Bad edges", u["fout"]),
                              ("Inside-out faces", u["omgedraaid"]), ("Tiny islands", u["klein"]),
                              ("Loose bits", u["los"])):
            box.label(text="{}: {}".format(woord, waarde), icon="CHECKMARK" if not waarde else "X")
        m = u["maat_mm"]
        box.label(text="Size: {:.1f} x {:.1f} x {:.1f} mm".format(m[0], m[1], m[2]))
        if u["gesloten"]:
            box.label(text="Volume: {:.1f} cm3".format(u["volume_cm3"]))


KLASSEN = (PRINTDOCTOR_OT_check, PRINTDOCTOR_OT_fix, PRINTDOCTOR_OT_lay_flat, PRINTDOCTOR_PT_paneel)


def register():
    for k in KLASSEN:
        bpy.utils.register_class(k)


def unregister():
    for k in reversed(KLASSEN):
        bpy.utils.unregister_class(k)
