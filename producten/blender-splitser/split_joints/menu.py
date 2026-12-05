"""Split to fit from the right-click menu of an object and from the Object menu (issue #496).

Gap from the lat (organisatie/lat/click-cuts.md, Paneel; broncode/cell-fracture.md): Cell Fracture puts one line
in Object > Quick Effects and is found without a guide. Click Cuts only had the N sidebar. This line runs the same
Split to fit on the selected model and opens the sidebar on the Click Cuts tab, so the buyer sees the pieces and
the buttons at once."""
import bpy

from . import in_een_klik
from .vertaal import t

TAB = "Click Cuts"
GEEN_KEUZE = "Select your model first: click it in the viewport, then right-click it"


def _zet_tab(gebied):
    """Click Cuts tab in the sidebar of this 3D view; False when the tab list is not drawn yet."""
    for regio in gebied.regions:
        if regio.type == "UI":
            try:
                regio.active_panel_category = TAB
                return regio.active_panel_category == TAB
            except (AttributeError, TypeError, ValueError):
                return False
    return False


def _gebied_bij(wijzer):
    for venster in bpy.context.window_manager.windows:
        for gebied in venster.screen.areas:
            if gebied.as_pointer() == wijzer:
                return gebied
    return None


def open_tab(context):
    """Show the N sidebar with the Click Cuts tab in the 3D view of the click (else the first 3D view).
    A sidebar that was closed has no tab list until it is drawn, so then the tab is set right after the
    next redraw (a few short tries)."""
    gebied = context.area if context.area is not None and context.area.type == "VIEW_3D" else None
    if gebied is None and context.screen is not None:
        gebied = next((a for a in context.screen.areas if a.type == "VIEW_3D"), None)
    if gebied is None:
        return False
    gebied.spaces.active.show_region_ui = True
    gebied.tag_redraw()
    if _zet_tab(gebied):
        return True
    wijzer, pogingen = gebied.as_pointer(), [0]

    def later():
        g = _gebied_bij(wijzer)
        pogingen[0] += 1
        if g is None or _zet_tab(g):
            if g is not None:
                g.tag_redraw()
            return None
        if pogingen[0] >= 10:
            return None
        g.tag_redraw()
        return 0.1

    bpy.app.timers.register(later, first_interval=0.05)
    return False


class SPLIT_JOINTS_OT_split_to_fit_menu(bpy.types.Operator):
    """Own class, not a subclass: a subclass of a registered operator broke the poll of the button."""
    bl_idname = "split_joints.split_to_fit_menu"
    bl_label = "Split to fit (Click Cuts)"
    bl_description = ("Cut the selected model into pieces that fit your printer, with pins, holes and numbers, "
                      "and open the Click Cuts tab in the sidebar")
    bl_options = {"REGISTER", "UNDO"}

    @classmethod
    def poll(cls, context):
        if not context.selected_objects:
            cls.poll_message_set(GEEN_KEUZE)
            return False
        if in_een_klik.kies_model(context) is None:
            geen_mesh = in_een_klik.geen_mesh_tekst(context)  # #529: say what is wrong with what they clicked
            cls.poll_message_set(t("{}: use Object > Convert > Mesh first", geen_mesh) if geen_mesh else GEEN_KEUZE)
            return False
        return True

    def execute(self, context):
        uit = in_een_klik.SPLIT_JOINTS_OT_split_to_fit.execute(self, context)  # the same steps as the button
        open_tab(context)  # also after an error: the panel shows the reason and the way out
        return uit


def teken_regel(self, context):
    self.layout.separator()
    self.layout.operator(SPLIT_JOINTS_OT_split_to_fit_menu.bl_idname, icon="MOD_EXPLODE")


MENUS = ("VIEW3D_MT_object_context_menu", "VIEW3D_MT_object")


def koppel():
    for naam in MENUS:
        getattr(bpy.types, naam).append(teken_regel)


def ontkoppel():
    for naam in MENUS:
        try:
            getattr(bpy.types, naam).remove(teken_regel)
        except (AttributeError, ValueError):
            pass


KLASSEN = (SPLIT_JOINTS_OT_split_to_fit_menu,)
