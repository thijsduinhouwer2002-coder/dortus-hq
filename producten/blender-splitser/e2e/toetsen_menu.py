"""Split to fit from the right-click menu and the Object menu (issue #496), called from test_kern.py as the last part.

Measured on the meshes, not on what the add-on says:
- the line "Split to fit (Click Cuts)" is drawn in VIEW3D_MT_object_context_menu and VIEW3D_MT_object;
- with nothing selected the line is grey (poll False) and the tooltip says what to do;
- on a bare box 500 x 150 x 120 mm it gives the same pieces (number, size, volume, holes) and pins as the
  Split to fit button in the panel;
- right-click > Online Manual on the line leads to the same part of the guide as the button;
- after switching the add-on off the line is gone from both menus, and back after switching it on."""
import bpy

from hulp import log, stap
from toetsen_klik import beschrijf, doos_scene

MENUS = ("VIEW3D_MT_object_context_menu", "VIEW3D_MT_object")
IDNAME = "split_joints.split_to_fit_menu"


def regels(menu):
    """Functions drawn in a menu, appended by add-ons (Blender keeps them in _dyn_ui_initialize)."""
    try:
        return list(getattr(bpy.types, menu)._dyn_ui_initialize())
    except AttributeError:
        return []


def van_ons(menu):
    return [f for f in regels(menu) if getattr(f, "__module__", "").endswith("click_cuts.menu")]


def alles(uitmap=None):
    for menu in MENUS:
        stap(f"menu: regel in {menu}", len(van_ons(menu)) == 1, f"{[f.__module__ for f in regels(menu)]}")
    op = getattr(bpy.types, "SPLIT_JOINTS_OT_split_to_fit_menu", None)
    stap("menu: operator met de goede naam", op is not None and op.bl_label == "Split to fit (Click Cuts)",
         repr(getattr(op, "bl_label", None)))

    # nothing selected: grey
    s, ob = doos_scene()
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    stap("menu: grijs zonder keuze", not bpy.ops.split_joints.split_to_fit_menu.poll())
    from importlib import import_module
    basis = next(m.module for m in bpy.context.preferences.addons if m.module.endswith("click_cuts"))
    menumod = import_module(basis + ".menu")
    stap("menu: tooltip zegt wat je moet doen", "Select your model" in menumod.GEEN_KEUZE, menumod.GEEN_KEUZE)

    # the button in the panel
    s, ob = doos_scene()
    r1 = bpy.ops.split_joints.split_to_fit()
    knop, knop_pins = beschrijf()
    # the menu line
    s, ob = doos_scene()
    stap("menu: niet grijs met het model gekozen", bpy.ops.split_joints.split_to_fit_menu.poll())
    r2 = bpy.ops.split_joints.split_to_fit_menu()
    regel, regel_pins = beschrijf()
    log(f"menu: knop {r1} {knop} pennen {knop_pins}; regel {r2} {regel} pennen {regel_pins}")
    stap("menu: regel lukt", r2 == {"FINISHED"}, f"{r2}")
    stap("menu: zelfde stukken als de knop", len(knop) == 3 and regel == knop, f"{regel} tegen {knop}")
    stap("menu: zelfde pennen", regel_pins == knop_pins and regel_pins > 0, f"{regel_pins} tegen {knop_pins}")

    from bl_operators.wm import WM_OT_doc_view_manual as Handboek
    url = Handboek._lookup_rna_url("bpy.ops." + IDNAME, verbose=False)
    stap("menu: handboek wijst naar de eerste split", url == "https://dortus.com/click-cuts/#first-split", f"{url}")

    # switch off and on
    bpy.ops.preferences.addon_disable(module=basis)
    weg = all(not van_ons(m) for m in MENUS) and not hasattr(bpy.types, "SPLIT_JOINTS_OT_split_to_fit_menu")
    stap("menu: na uitzetten weg uit beide menu's", weg, f"{[len(van_ons(m)) for m in MENUS]}")
    bpy.ops.preferences.addon_enable(module=basis)
    terug = all(len(van_ons(m)) == 1 for m in MENUS)
    stap("menu: na aanzetten weer precies één regel", terug, f"{[len(van_ons(m)) for m in MENUS]}")
