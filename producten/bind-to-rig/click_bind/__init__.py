"""Click Bind: bind a character to its rig, also where Automatic Weights fails
("Bone Heat Weighting: failed to find solution for one or more bones")."""
import bpy

from . import controle, kern

bl_info = {
    "name": "Click Bind",
    "author": "Dortus",
    "version": (0, 1, 0),
    "blender": (4, 2, 0),
    "location": "View3D > Sidebar > Click Bind, and Object > Parent",
    "description": "Fixes Bone Heat Weighting: failed to find solution. Weights for messy models in one click",
    "category": "Rigging",
}


def _meshes(context):
    return [o for o in context.selected_objects if o.type == "MESH"]


def _armature(context):
    a = context.active_object
    if a is not None and a.type == "ARMATURE":
        return a
    arms = [o for o in context.selected_objects if o.type == "ARMATURE"]
    return arms[0] if len(arms) == 1 else None


def melding(r, n_meshes, fijn_aan=True):
    """Regels voor de melding en het paneel, en of het een waarschuwing is."""
    zonder = r["botten_zonder_gewicht_echt"]
    eind_met = r["botten_eind"] - (len(r["botten_zonder_gewicht"]) - len(zonder))  # eindbotjes die toch gewicht kregen
    regels = [f"Bound {n_meshes} mesh(es) in {r['tijd_totaal_s']} s",
              f"{r['lege_punten']} of {r['punten']} vertices without weight",
              f"{r['botten_met_gewicht'] - eind_met} of {r['botten_vervormend'] - r['botten_eind']} bones used"
              + (f" (+{r['botten_eind']} tip bones)" if r["botten_eind"] else "")]
    if zonder:
        regels.append("No weight: " + ", ".join(zonder[:4]) + (" ..." if len(zonder) > 4 else ""))
    waarschuwing = bool(r["lege_punten"])
    if not fijn_aan:
        regels.append("Hands: fine skin turned off")
    elif not r["handen"]:
        regels.append("Hands: not found, fingers use the coarse skin")
        waarschuwing = True
    else:
        regels.append("Hands: " + ", ".join(f"{h['bot']} {h['status']}" for h in r["handen"]))
        waarschuwing |= any(h["status"] != "refined" for h in r["handen"])
    return regels, waarschuwing


class CLICKBIND_OT_bind(bpy.types.Operator):
    """Heat weighting on a clean voxel copy of all selected meshes, transferred back. Works where Ctrl+P fails"""
    bl_idname = "object.click_bind"
    bl_label = "Click Bind: bind to rig"
    bl_options = {"REGISTER", "UNDO"}

    smooth: bpy.props.IntProperty(name="Smooth", description="Smoothing passes on the weights", default=3, min=0, max=20)
    fine_hands: bpy.props.BoolProperty(name="Fine hands", description="Separate finer skin around each hand, so fingers bend on their own", default=True)
    keep_apart: bpy.props.BoolProperty(name="Keep left and right apart", description="Vertices clearly left of the middle get no weight from right-side bones, and the other way round (stops one leg pulling the other)", default=True)

    @classmethod
    def poll(cls, context):
        return context.mode == "OBJECT" and _armature(context) is not None and bool(_meshes(context))

    def execute(self, context):
        arm = _armature(context)
        meshes = _meshes(context)
        p = controle.problemen(meshes, arm)
        if p:
            self.report({"ERROR"}, "Click Bind: nothing changed. " + "; ".join(p))
            return {"CANCELLED"}
        try:
            r = kern.bind(meshes, arm, glad_keer=self.smooth, handen_fijn=self.fine_hands, los_houden=self.keep_apart)
        except Exception as e:  # noqa: BLE001  laat de gebruiker zien wat er misging, niets half achterlaten
            self.report({"ERROR"}, f"Click Bind failed: {e}")
            return {"CANCELLED"}
        regels, waarschuwing = melding(r, len(meshes), self.fine_hands)
        self.report({"WARNING"} if waarschuwing else {"INFO"}, ". ".join(regels))
        context.window_manager["click_bind_last"] = "|".join(regels)
        kern._alleen(arm, *meshes)
        return {"FINISHED"}


class CLICKBIND_PT_panel(bpy.types.Panel):
    bl_label = "Click Bind"
    bl_idname = "CLICKBIND_PT_panel"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Click Bind"

    def draw(self, context):
        col = self.layout.column()
        arm, meshes = _armature(context), _meshes(context)
        col.label(text=f"Rig: {arm.name}" if arm else "Rig: select one armature", icon="ARMATURE_DATA")
        col.label(text=f"Meshes: {len(meshes)} selected", icon="MESH_DATA")
        col.separator()
        op = col.operator(CLICKBIND_OT_bind.bl_idname, text="Bind to rig", icon="BONE_DATA")
        op.smooth, op.fine_hands, op.keep_apart = 3, True, True
        laatste = context.window_manager.get("click_bind_last")
        if laatste:
            box = col.box()
            for deel in laatste.split("|"):
                box.label(text=deel)


def _menu(self, context):
    self.layout.operator(CLICKBIND_OT_bind.bl_idname)


KLASSEN = (CLICKBIND_OT_bind, CLICKBIND_PT_panel)


def register():
    for k in KLASSEN:
        bpy.utils.register_class(k)
    bpy.types.VIEW3D_MT_object_parent.append(_menu)


def unregister():
    bpy.types.VIEW3D_MT_object_parent.remove(_menu)
    for k in reversed(KLASSEN):
        bpy.utils.unregister_class(k)
