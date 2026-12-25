"""Click Bind: bind a character to its rig, also where Automatic Weights fails
("Bone Heat Weighting: failed to find solution for one or more bones")."""
import bpy

from . import controle, hulp, kern



def _meshes(context):
    return [o for o in context.selected_objects if o.type == "MESH"]


def _rig(context):
    """(armature, "") or (None, what to do). Only a selected rig counts: Blender keeps the last clicked object active
    after you deselect it, and that can be the rig of another character."""
    arms = [o for o in context.selected_objects if o.type == "ARMATURE"]
    a = context.active_object
    if a is not None and a.type == "ARMATURE":
        if a in arms:
            return a, ""
        if not arms:
            return None, f"Rig '{a.name}' is active but not selected. Shift+click the rig you want"
    if len(arms) > 1:
        return None, "More than one rig selected (" + ", ".join(f"'{o.name}'" for o in arms[:3]) + "). Shift+click the one you want"
    return (arms[0], "") if arms else (None, "Select your character and its rig")


def _armature(context):
    return _rig(context)[0]


def melding(r, n_meshes, fijn_aan=True):
    """Lines for the report and the panel, and whether it is a warning."""
    zonder = r["botten_zonder_gewicht_echt"]
    eind_met = r["botten_eind"] - (len(r["botten_zonder_gewicht"]) - len(zonder))  # tip bones that did get weight
    waarschuwing = bool(r["lege_punten"])
    regels = [f"Bound {n_meshes} mesh(es) in {r['tijd_totaal_s']} s",
              f"{r['lege_punten']} of {r['punten']} vertices without weight",
              f"{r['botten_met_gewicht'] - eind_met} of {r['botten_vervormend'] - r['botten_eind']} bones used"
              + (f" (+{r['botten_eind']} tip bones)" if r["botten_eind"] else "")]
    if r.get("kopieen"):
        k = r["kopieen"]
        regels.append("Old weights saved as mesh: " + ", ".join(f"'{n}'" for n in k[:2]) + (f" and {len(k) - 2} more" if len(k) > 2 else ""))
        regels.append("To go back, pick that mesh in the Data tab: the whole mesh as it was. The new one stays in the file too")
    if r.get("op_socket"):
        regels.append("Props left on their socket: " + ", ".join(r["op_socket"][:4]))
    if r.get("hulp_gewist"):
        h = r["hulp_gewist"]
        regels.append("Old weights taken off helper bones: " + ", ".join(h[:4]) + (" ..." if len(h) > 4 else ""))
    if r.get("rig_vervangen"):
        regels.append(f"Moved to rig '{r['rig']}' from " + ", ".join(f"'{n}'" for n in r["rig_vervangen"][:3]))
    for n in (r.get("rig_ook") or [])[:3]:
        regels.append(f"Still follows rig '{n}' too. If that is your old rig, remove its Armature modifier or the mesh moves twice")
        waarschuwing = True
    for soort, kop, hint in (("bot", "Taken off its bone: ", ". To keep a prop stiff, press Ctrl+Z and leave it out"),
                             ("ouder", "Parent is now the rig: ", "")):
        wie = [t for s, t in r.get("ouders") or [] if s == soort]
        if wie:
            regels.append(kop + ", ".join(wie[:3]) + (f" and {len(wie) - 3} more" if len(wie) > 3 else "") + hint)
            waarschuwing |= soort == "bot"
    if r.get("ernaast"):
        e = r["ernaast"]
        regels.append("Left alone, too far from the rig or too large: " + ", ".join(f"'{n}'" for n in e[:3]) + (f" and {len(e) - 3} more" if len(e) > 3 else ""))
        waarschuwing = True
    for soort, naam in (r.get("modifiers") or [])[:4]:
        if soort == "aan":
            regels.append(f"Armature modifier of '{naam}' was turned off, it is on now")
        elif soort == "masker":
            regels.append(f"'{naam}' only moves where its Armature modifier has a mask. Clear the vertex group there if parts stay behind")
            waarschuwing = True
        else:
            regels.append(f"'{naam}' has two Armature modifiers for this rig and moves twice. Remove one")
            waarschuwing = True
    if r.get("rustpose"):
        regels.append("The rig shows its Rest Position, so nothing moves yet. Switch to Pose Position in the Data tab of the rig")
        waarschuwing = True
    if r.get("in_pose"):
        regels.append("The rig is posed. Binding uses the rest pose, so the mesh can jump. Select all bones, Pose > Clear Transform > All")
        waarschuwing = True
    if zonder:
        regels.append("No weight: " + ", ".join(zonder[:4]) + (" ..." if len(zonder) > 4 else ""))
    if r.get("hulpbotten"):
        h = r["hulpbotten"]
        regels.append("Helper bones skipped: " + ", ".join(h[:4]) + (" ..." if len(h) > 4 else ""))
    if r.get("delen") == "on":
        regels.append("Separate parts: kept on their own bones")
    if r.get("delen_fout"):
        regels.append("Separate parts: skipped, weights come from the shared skin (" + r["delen_fout"][:80] + ")")
        waarschuwing = True
    if r.get("snel_fout"):
        regels.append("Fast method skipped, classic method used (" + r["snel_fout"][:80] + ")")
    for w in r.get("pose_waarschuwingen") or []:
        regels.append("Pose check: " + w)
        waarschuwing = True
    if r.get("pose_waarschuwingen"):
        regels.append("Ctrl+Z puts the old weights back. Then try Method: " + ("Classic" if r.get("methode") == "fast" else "Fast"))
    if r.get("methode") == "fast":
        return regels, waarschuwing  # fingers need no separate skin here
    if not fijn_aan:
        regels.append("Hands: fine skin turned off")
    elif not r["handen"]:
        regels.append("Hands: no fingers found in this rig")
    else:
        regels.append("Hands: " + ", ".join(f"{h['bot']} {h['status']}" for h in r["handen"]))
        waarschuwing |= any(h["status"] != "refined" for h in r["handen"])
    return regels, waarschuwing


DELEN_UITLEG = "A separate part (arm, helmet, tunic) only gets weight from the bones inside it, plus a narrow blend at its joints"
DELEN_KEUZES = [("AUTO", "Auto", "On for characters built from separate parts, such as robots, toys and modular characters"),
                ("ON", "On", "Always keep separate parts on their own bones"),
                ("OFF", "Off", "Parts are not kept on their own bones. Use this for one body with loose pieces on it, such as scales")]


METHODE_UITLEG = "How the weights are calculated"
METHODE_KEUZES = [("FAST", "Fast", "Weights from the distance between skin and bones. Uses Classic if a model does not fit"),
                  ("CLASSIC", "Classic", "Heat weighting on a clean voxel copy, as in version 0.2. Slower. Try it if Fast does not look right")]


class CLICKBIND_OT_bind(bpy.types.Operator):
    """Bind all selected meshes to the rig. Works where Automatic Weights (Ctrl+P) fails. Old weights are saved in a copy of the mesh first"""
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
        if context.mode != "OBJECT":
            cls.poll_message_set("Switch to Object Mode first")
            return False
        arm, uitleg = _rig(context)
        if arm is None or not _meshes(context):
            cls.poll_message_set(uitleg or "Select your character too")
            return False
        return True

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
        regels, waarschuwing = melding(r, len(meshes) - len(r["ernaast"]), self.fine_hands)
        self.report({"WARNING"} if waarschuwing else {"INFO"}, ". ".join(regels))
        context.window_manager["click_bind_last"] = "|".join(regels)
        kern._alleen(arm, *meshes)
        return {"FINISHED"}


LIJST_OPEN = 5  # the list starts open up to this many helper bones


class CLICKBIND_PG_hulp(bpy.types.PropertyGroup):
    skip: bpy.props.BoolProperty(name="Skip", description="Leave this bone out when binding (its old weights are taken off the skin, a prop on a socket stays)", default=True)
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
        (arm, uitleg), meshes = _rig(context), _meshes(context)
        col.label(text=f"Rig: {arm.name}" if arm else "Rig: select one armature", icon="ARMATURE_DATA")
        if arm is None and "'" in uitleg:  # doubt about the rig: say which one
            for deel in uitleg.split(". "):
                col.label(text=deel)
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
        op.method = context.window_manager.click_bind_method
        op.protect_parts = context.window_manager.click_bind_parts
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
