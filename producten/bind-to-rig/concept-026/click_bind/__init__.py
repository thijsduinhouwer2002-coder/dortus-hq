"""Click Bind: bind a character to its rig, also where Automatic Weights fails
("Bone Heat Weighting: failed to find solution for one or more bones")."""
import textwrap

import bpy

from . import controle, drie, hulp, kern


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
    andere = (r.get("drie") or {}).get("gekozen", drie.EIGEN) != drie.EIGEN
    if drie.regel(r.get("drie") or {}):
        regels.append(drie.regel(r["drie"]))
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
    if zonder:
        regels.append("No weight: " + ", ".join(zonder[:4]) + (" ..." if len(zonder) > 4 else ""))
    if r.get("hulpbotten"):
        h = r["hulpbotten"]
        regels.append("Helper bones skipped: " + ", ".join(h[:4]) + (" ..." if len(h) > 4 else ""))
    if r.get("delen") == "on" and not andere:
        regels.append("Separate parts: kept on their own bones")
    if r.get("delen_fout") and not andere:
        regels.append("Separate parts: skipped, weights come from the shared skin (" + r["delen_fout"][:80] + ")")
        waarschuwing = True
    for w in r.get("pose_waarschuwingen") or []:
        regels.append("Pose check: " + w)
        waarschuwing = True
    if r.get("pose_waarschuwingen"):
        regels.append("Ctrl+Z puts the old weights back")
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
DELEN_KEUZES = [("AUTO", "Auto", "On when the arms are separate parts from the body (modular and low-poly characters). Only for Click Bind's own way"),
                ("ON", "On", "Always keep separate parts on their own bones"),
                ("OFF", "Off", "Weights straight from the shared skin, as in version 0.1")]


WEG_UITLEG = "How Click Bind gets the weights"
WEGEN = [("THREE", "Try three ways", "Work out the weights in three ways on temporary copies. Of the ways that bend every joint, use the one that stretches least in two test poses. "
          "Takes longer, also when you change a setting afterwards. Smooth and Separate parts only change Click Bind's own way, so with those changed only that way is used"),
         ("OWN", "Click Bind only", "Only Click Bind's own way, the same weights as in version 0.2.5")]


class CLICKBIND_OT_bind(bpy.types.Operator):
    """Heat weighting on a clean voxel copy of all selected meshes, transferred back. Works where Ctrl+P fails. Old weights are saved in a copy of the mesh first"""
    bl_idname = "object.click_bind"
    bl_label = "Click Bind: bind to rig"
    bl_options = {"REGISTER", "UNDO"}

    smooth: bpy.props.IntProperty(name="Smooth", description="Smoothing passes on the weights of Click Bind's own way. Changed from 3: only that way is used", default=3, min=0, max=20)
    fine_hands: bpy.props.BoolProperty(name="Fine hands", description="Separate finer skin around each hand, so fingers bend on their own", default=True)
    keep_apart: bpy.props.BoolProperty(name="Keep left and right apart", description="Vertices clearly left of the middle get no weight from right-side bones, and the other way round (stops one leg pulling the other)", default=True)
    way: bpy.props.EnumProperty(name="Way", description=WEG_UITLEG, items=WEGEN, default="THREE")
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
        actief, gekozen, wm = context.active_object, list(context.selected_objects), context.window_manager
        klok = None if bpy.app.background else lambda deel: wm.progress_update(int(100 * deel))
        if klok:  # the number next to the mouse: Blender does not respond while it calculates
            wm.progress_begin(0, 100)
        try:
            r = kern.bind(meshes, arm, glad_keer=self.smooth, handen_fijn=self.fine_hands, los_houden=self.keep_apart,
                          delen=self.protect_parts, manier=self.way, melden=klok)
        except Exception as e:  # noqa: BLE001  show the user what went wrong
            kern._alleen(actief or arm, *gekozen)  # same selection as before
            if actief is not None and actief not in gekozen:
                actief.select_set(False)
            self.report({"ERROR"}, f"Click Bind failed: {e}")
            return {"CANCELLED"}
        finally:
            if klok:
                wm.progress_end()
        regels, waarschuwing = melding(r, len(meshes), self.fine_hands)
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
        punten = sum(len(o.data.vertices) for o in meshes)
        if punten >= drie.GROOT:
            col.label(text=f"Large mesh ({punten:,} vertices)", icon="TIME")
            col.label(text="Blender will not respond for a while")
        rij = col.row(align=True)
        rij.label(text="Way")
        rij.prop(context.window_manager, "click_bind_way", text="")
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
        op.way = context.window_manager.click_bind_way
        laatste = context.window_manager.get("click_bind_last")
        if laatste:
            box = col.box()
            breed = max(24, int(context.region.width / (7 * context.preferences.system.ui_scale)))
            for deel in laatste.split("|"):
                for r in textwrap.wrap(deel, breed):
                    box.label(text=r)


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
    bpy.types.WindowManager.click_bind_way = bpy.props.EnumProperty(name="Way", description=WEG_UITLEG, items=WEGEN, default="THREE")
    bpy.types.VIEW3D_MT_object_parent.append(_menu)


def unregister():
    del bpy.types.WindowManager.click_bind_parts
    del bpy.types.WindowManager.click_bind_way
    del bpy.types.Armature.click_bind_hulp
    del bpy.types.Armature.click_bind_hulp_open
    bpy.types.VIEW3D_MT_object_parent.remove(_menu)
    for k in reversed(KLASSEN):
        bpy.utils.unregister_class(k)
