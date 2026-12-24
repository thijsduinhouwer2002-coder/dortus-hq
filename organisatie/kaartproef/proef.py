"""Tijdelijk: startkaarten naklikken in een echt Blender-venster. proef.py <film.py> <uit.py> bouwt het script."""
import sys

NIEUW = '''
def zet_klaar(tab):
    global TAB
    TAB = tab
    yield 0.5
    bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
    kijk()
    pr = bpy.context.preferences
    pr.view.filebrowser_display_type = "SCREEN"
    pr.inputs.use_mouse_continuous = False
    sp = gebied_3d()[1].spaces.active
    sp.show_region_ui = False
    sp.overlay.show_cursor = True
    yield 0.8


def open_tab():
    w = rect("WINDOW")
    yield from naar(w[0] + w[2] // 2 + 330, w[1] + int(w[3] * 0.7), 0.4)
    yield 0.2
    xtoets("n")
    yield 0.7
    teken()
    deel("N gedrukt")
    t = tab_click_cuts()
    if t:
        yield from naar(t[0], t[1], 0.4)
        yield 0.2
        klik()
        yield 0.6
    teken()
    ui = next(r for r in gebied_3d()[1].regions if r.type == "UI")
    film["metingen"]["tab"] = ui.active_panel_category
    if ui.active_panel_category != TAB:
        film["vangnet"].append("tab " + ui.active_panel_category)
    deel("tab open")
    yield 0.4


def lijst(map_):
    p = os.path.join(os.path.dirname(bpy.data.filepath), map_)
    return sorted(os.listdir(p)) if os.path.isdir(p) else None


def knopje(t, **kw):
    q = yield from druk(t, vak=rect("UI"), **kw)
    if not q:
        film["vangnet"].append("niet gevonden: " + t)
    yield 1.0
    deel("na " + t)


def v_fit():
    yield from zet_klaar("Click Joints")
    begin_opname()
    yield 0.4
    yield from open_tab()
    voor = len(bpy.data.objects)
    yield from knopje("Fit test: ball", scrol=-40, niet="opening")
    film["metingen"]["nieuw"] = [o.name for o in bpy.data.objects][voor:]
    yield from knopje("Export STL", scrol=-40)
    film["metingen"]["stl"] = lijst("click_joints")
    yield 0.5


def v_knie():
    yield from zet_klaar("Click Joints")
    sp = gebied_3d()[1].spaces.active
    sp.clip_start, sp.clip_end = 1, 10000
    sp.shading.color_type = "MATERIAL"
    sp.overlay.show_bones = False
    robot = bpy.data.objects["Robot"]
    rig = bpy.data.objects["Rig"]
    zijkant = Quaternion((0, 0, 1), math.radians(90)) @ Quaternion((1, 0, 0), math.radians(90))
    knie = next(b for b in rig.data.bones if b.name.lower().endswith("leftleg"))
    p = rig.matrix_world @ knie.head_local
    zet_weergave(zijkant, Vector((0, 0, 150)), 520)
    yield 0.4
    begin_opname()
    yield 0.4
    yield from open_tab()
    yield from kies(robot)
    yield 0.5
    q = scherm_punt(tuple(p))
    yield from naar(q[0], q[1], 0.5)
    yield 0.2
    yield from shift_rechts()
    c = bpy.context.scene.cursor.location
    film["metingen"]["cursor"] = [round(v) for v in c]
    film["metingen"]["knie"] = [round(v) for v in p]
    deel("cursor gezet")
    yield 0.4
    voor = {o.name for o in bpy.data.objects}
    yield from knopje("Knee", scrol=-40)
    film["metingen"]["nieuw"] = sorted({o.name for o in bpy.data.objects} - voor)
    yield 0.5


def v_cuts():
    yield from zet_klaar("Click Cuts")
    kubus = bpy.data.objects["Cube"]
    begin_opname()
    yield 0.4
    yield from kies(kubus)
    w = rect("WINDOW")
    yield from naar(w[0] + w[2] // 2 + 120, w[1] + w[3] // 2 + 60, 0.3)
    xtoets("s")
    yield 0.5
    yield from typ("0.2")
    yield 0.4
    xtoets("Return")
    yield 0.4
    film["metingen"]["kubus_mm"] = [round(v * 1000) for v in kubus.dimensions]
    deel("geschaald")
    yield from open_tab()
    yield from knopje("Split to fit", scrol=-20)
    yield from knopje("Export parts", scrol=-40)
    film["metingen"]["delen"] = lijst("click_cuts")
    yield from knopje("More settings", scrol=-40)
    yield from knopje("Make fit test", scrol=-60)
    yield from knopje("Export fit test", scrol=-60)
    film["metingen"]["na_fittest"] = lijst("click_cuts")
    yield 0.5


def v_bind():
    yield from zet_klaar("Click Bind")
    sp = gebied_3d()[1].spaces.active
    sp.clip_start, sp.clip_end = 1, 10000
    robot, rig = bpy.data.objects["Robot"], bpy.data.objects["Rig"]
    rig.show_in_front = True
    for m in list(robot.modifiers):
        if m.type == "ARMATURE":
            robot.modifiers.remove(m)
    robot.vertex_groups.clear()
    zet_weergave(Quaternion((1, 0, 0), math.radians(90)), Vector((0, 0, 150)), 520)
    yield 0.4
    begin_opname()
    yield 0.4
    yield from open_tab()
    yield from kies(robot)
    arm = next(b for b in rig.data.bones if b.name.lower().endswith("leftarm"))
    mid = rig.matrix_world @ ((arm.head_local + arm.tail_local) / 2)
    q = scherm_punt(tuple(mid))
    yield from naar(q[0], q[1], 0.5)
    yield 0.2
    m = D.keysym_to_keycode(XK.string_to_keysym("Shift_L"))
    xtest.fake_input(D, X.KeyPress, m); D.sync()
    yield 0.1
    klik()
    yield 0.1
    xtest.fake_input(D, X.KeyRelease, m); D.sync()
    yield 0.5
    film["metingen"]["gekozen"] = sorted(o.name for o in bpy.context.selected_objects)
    film["metingen"]["actief"] = bpy.context.view_layer.objects.active.name
    deel("body en rig gekozen")
    yield from knopje("Bind to rig", scrol=-20)
    film["metingen"]["zonder_gewicht"] = sum(1 for v in robot.data.vertices if not any(g.weight > 0 for g in v.groups))
    film["metingen"]["punten"] = len(robot.data.vertices)
    w = rect("WINDOW")
    yield from naar(q[0], q[1], 0.5)
    klik()
    yield 0.5
    film["metingen"]["actief_na_klik"] = bpy.context.view_layer.objects.active.name
    toets_combi("Control_L", "Tab")
    yield 0.8
    film["metingen"]["mode"] = bpy.context.mode
    deel("ctrl tab")
    klik()
    yield 0.4
    b = getattr(bpy.context, "active_pose_bone", None)
    film["metingen"]["bot"] = b.name if b else None
    deel("bot")
    dg = bpy.context.evaluated_depsgraph_get()
    import numpy as np
    def punten():
        me = robot.evaluated_get(bpy.context.evaluated_depsgraph_get()).data
        a = np.empty(len(me.vertices) * 3); me.vertices.foreach_get("co", a); return a.reshape(-1, 3)
    p0 = punten()
    xtoets("r")
    yield 0.3
    yield from naar(q[0] + 60, q[1] - 160, 0.8)
    yield 0.3
    deel("arm gedraaid")
    d = np.linalg.norm(punten() - p0, axis=1)
    film["metingen"]["bewogen"] = [int((d > 1).sum()), round(float(d.max()), 1)]
    yield 0.4
    xtoets("Escape")
    yield 0.4
    film["metingen"]["na_esc"] = round(float(np.linalg.norm(punten() - p0, axis=1).max()), 2)


gang = {"fit": v_fit, "knie": v_knie, "cuts": v_cuts, "bind": v_bind}[os.environ["KAART"]]()
'''
t = open(sys.argv[1]).read()
regels = t.split("\n")
i = next(n for n, r in enumerate(regels) if r.startswith("gang = "))
regels[i] = NIEUW
open(sys.argv[2], "w").write("\n".join(regels))
