"""Click Bind: bind a character to its rig, also where Automatic Weights fails
("Bone Heat Weighting: failed to find solution for one or more bones")."""
import bpy

from . import controle, hulp, kern



def _meshes(context):
    return [o for o in context.selected_objects if o.type == "MESH"]


def _armature(context):
    a = context.active_object
    if a is not None and a.type == "ARMATURE":
        return a
    arms = [o for o in context.selected_objects if o.type == "ARMATURE"]
    return arms[0] if len(arms) == 1 else None


def melding(r, n_meshes, fijn_aan=True):
    """Lines for the report and the panel, and whether it is a warning."""
    zonder = r["botten_zonder_gewicht_echt"]
    eind_met = r["botten_eind"] - (len(r["botten_zonder_gewicht"]) - len(zonder))  # tip bones that did get weight
    regels = [f"Bound {n_meshes} mesh(es) in {r['tijd_totaal_s']} s",
              f"{r['lege_punten']} of {r['punten']} vertices without weight",
              f"{r['botten_met_gewicht'] - eind_met} of {r['botten_vervormend'] - r['botten_eind']} bones used"
              + (f" (+{r['botten_eind']} tip bones)" if r["botten_eind"] else "")]
    if zonder:
        regels.append("No weight: " + ", ".join(zonder[:4]) + (" ..." if len(zonder) > 4 else ""))
    waarschuwing = bool(r["lege_punten"])
    if r.get("hulpbotten"):
        h = r["hulpbotten"]
        regels.append("Helper bones skipped: " + ", ".join(h[:4]) + (" ..." if len(h) > 4 else ""))
    if r.get("delen") == "on":
        regels.append("Separate parts: kept on their own bones")
    if r.get("delen_fout"):
        regels.append("Separate parts: skipped, weights come from the shared skin (" + r["delen_fout"][:80] + ")")
        waarschuwing = True
    for w in r.get("pose_waarschuwingen") or []:
        regels.append("Pose check: " + w)
        waarschuwing = True
    if r.get("pose_waarschuwingen"):
        regels.append("Ctrl+Z puts the old weights back")
    if r.get("snel_fout"):
        regels.append("Fast method skipped, classic method used (" + r["snel_fout"][:80] + ")")
    if r.get("methode") == "fast":
        return regels, waarschuwing  # fingers need no separate skin here
    if not fijn_aan:
        regels.append("Hands: fine skin turned off")
    elif not r["handen"]:
        regels.append("Hands: not found, fingers use the coarse skin")
        waarschuwing = True
    else:
        regels.append("Hands: " + ", ".join(f"{h['bot']} {h['status']}" for h in r["handen"]))
        waarschuwing |= any(h["status"] != "refined" for h in r["handen"])
    return regels, waarschuwing


DELEN_UITLEG = "A separate part (arm, helmet, tunic) only gets weight from the bones inside it, plus a narrow blend at its joints"
DELEN_KEUZES = [("AUTO", "Auto", "On when the arms are separate parts from the body (modular and low-poly characters)"),
                ("ON", "On", "Always keep separate parts on their own bones"),
                ("OFF", "Off", "Weights straight from the shared skin, as in version 0.1")]


METHODE_UITLEG = "How the weights are calculated"
METHODE_KEUZES = [("FAST", "Fast", "Weights from the distance between skin and bones. Uses Classic if a model does not fit"),
                  ("CLASSIC", "Classic", "Heat weighting on a clean voxel copy, as in version 0.2. Slower")]


class CLICKBIND_OT_bind(bpy.types.Operator):
    """Bind all selected meshes to the rig. Works where Automatic Weights (Ctrl+P) fails"""
    bl_idname = "object.click_bind"
    bl_label = "Click Bind: bind to rig"
    bl_options = {"REGISTER", "UNDO"}

    method: bpy.props.EnumProperty(name="Method", description=METHODE_UITLEG, items=METHODE_KEUZES, default="FAST")
    smooth: bpy.props.IntProperty(name="Smooth", description="Smoothing passes on the weights", default=3, min=0, max=20)
    fine_hands: bpy.props.BoolProperty(name="Fine hands", description="Classic method only: separate finer skin around each hand, so fingers bend on their own", default=True)
    keep_apart: bpy.props.BoolProperty(name="Keep left and right apart", description="Classic method only: vertices clearly left of the middle get no weight from right-side bones, and the other way round (stops one leg pulling the other)", default=True)
    protect_parts: bpy.props.EnumProperty(name="Separate parts", description=DELEN_UITLEG, items=DELEN_KEUZES, default="AUTO")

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
            r = kern.bind(meshes, arm, glad_keer=self.smooth, handen_fijn=self.fine_hands, los_houden=self.keep_apart,
                          delen=self.protect_parts, methode=self.method)
        except Exception as e:  # noqa: BLE001  show the user what went wrong
            self.report({"ERROR"}, f"Click Bind failed: {e}")
            return {"CANCELLED"}
        regels, waarschuwing = melding(r, len(meshes), self.fine_hands)
        self.report({"WARNING"} if waarschuwing else {"INFO"}, ". ".join(regels))
        context.window_manager["click_bind_last"] = "|".join(regels)
        kern._alleen(arm, *meshes)
        return {"FINISHED"}


LIJST_OPEN = 5  # the list starts open up to this many helper bones


class CLICKBIND_PG_hulp(bpy.types.PropertyGroup):
    skip: bpy.props.BoolProperty(name="Skip", description="Leave this bone out when binding (its old weights are removed)", default=True)
    reden: bpy.props.StringProperty()


class CLICKBIND_OT_hulp(bpy.types.Operator):
    """List the helper bones (IK targets, weapon sockets, a root on the floor) that Click Bind leaves out. Uncheck one to bind it after all"""
    bl_idname = "object.click_bind_helpers"
    bl_label = "Show helper bones"
    bl_options = {"REGISTER", "UNDO"}

    @classmethod
    def poll(cls, context):
        return _armature(context) is not None

    def execute(self, context):
        arm = _armature(context)
        lijst = arm.data.click_bind_hulp
        lijst.clear()
        for naam, reden in hulp.standaard(arm).items():
            i = lijst.add()
            i.name, i.reden, i.skip = naam, reden, True
        arm.data.click_bind_hulp_open = len(lijst) <= LIJST_OPEN  # a long list starts closed
        if not len(lijst):
            self.report({"INFO"}, "Click Bind: no helper bones found, all deform bones are used")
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
        rij = col.row(align=True)
        rij.label(text="Method")
        rij.prop(context.window_manager, "click_bind_method", text="")
        rij = col.row(align=True)
        rij.label(text="Separate parts")
        rij.prop(context.window_manager, "click_bind_parts", text="")
        if arm is not None:
            lijst = arm.data.click_bind_hulp
            if len(lijst):
                box = col.box()
                open_ = arm.data.click_bind_hulp_open
                uit = sum(1 for i in lijst if i.skip)
                box.prop(arm.data, "click_bind_hulp_open", emboss=False,
                         icon="DISCLOSURE_TRI_DOWN" if open_ else "DISCLOSURE_TRI_RIGHT",
                         text=f"Helper bones left out: {uit} of {len(lijst)}")
                if open_:
                    for i in lijst:
                        box.prop(i, "skip", text=f"{i.name} ({i.reden})")
                    box.operator(CLICKBIND_OT_hulp.bl_idname, text="Reset list", icon="FILE_REFRESH")
            else:
                n = len(hulp.standaard(arm))
                col.operator(CLICKBIND_OT_hulp.bl_idname, text=f"Helper bones: {n} left out", icon="BONE_DATA")
        col.separator()
        op = col.operator(CLICKBIND_OT_bind.bl_idname, text="Bind to rig", icon="BONE_DATA")
        op.smooth, op.fine_hands, op.keep_apart = 3, True, True
        op.protect_parts = context.window_manager.click_bind_parts
        op.method = context.window_manager.click_bind_method
        laatste = context.window_manager.get("click_bind_last")
        if laatste:
            box = col.box()
            for deel in laatste.split("|"):
                box.label(text=deel)


def _menu(self, context):
    self.layout.operator(CLICKBIND_OT_bind.bl_idname)


KLASSEN = (CLICKBIND_PG_hulp, CLICKBIND_OT_hulp, CLICKBIND_OT_bind, CLICKBIND_PT_panel)


def register():
    for k in KLASSEN:
        bpy.utils.register_class(k)
    bpy.types.Armature.click_bind_hulp = bpy.props.CollectionProperty(type=CLICKBIND_PG_hulp)
    bpy.types.Armature.click_bind_hulp_open = bpy.props.BoolProperty(
        name="Show helper bones", description="Show or hide the list of helper bones", default=True)
    bpy.types.WindowManager.click_bind_parts = bpy.props.EnumProperty(
        name="Separate parts", description=DELEN_UITLEG, items=DELEN_KEUZES, default="AUTO")
    bpy.types.WindowManager.click_bind_method = bpy.props.EnumProperty(
        name="Method", description=METHODE_UITLEG, items=METHODE_KEUZES, default="FAST")
    bpy.types.VIEW3D_MT_object_parent.append(_menu)


def unregister():
    del bpy.types.WindowManager.click_bind_parts
    del bpy.types.WindowManager.click_bind_method
    del bpy.types.Armature.click_bind_hulp
    del bpy.types.Armature.click_bind_hulp_open
    bpy.types.VIEW3D_MT_object_parent.remove(_menu)
    for k in reversed(KLASSEN):
        bpy.utils.unregister_class(k)
