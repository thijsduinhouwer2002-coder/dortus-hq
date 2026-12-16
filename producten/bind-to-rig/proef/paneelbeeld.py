# Proef v0.2.3: schermbeeld van het paneel met de hulpbottenlijst (dicht en open), met venster.
# Draaien: blender --factory-startup <leeg.blend> -P paneelbeeld.py -- <zip> <Knight.glb> <uitmap>
import os, sys, bpy
ZIP, GLB, UIT = sys.argv[sys.argv.index("--") + 1:][:3]
os.makedirs(UIT, exist_ok=True)
TAB_Y = 300.0
def ctx():
    win = bpy.context.window_manager.windows[0]
    area = max((a for a in win.screen.areas if a.type == "VIEW_3D"), key=lambda a: a.width * a.height)
    return dict(window=win, screen=win.screen, area=area, region=next(r for r in area.regions if r.type == "WINDOW"))
def op(f, *a, **k):
    with bpy.context.temp_override(**ctx()):
        return f(*a, **k)
def beweeg():
    import ctypes
    from ctypes import wintypes
    u = ctypes.windll.user32
    hwnd = u.GetActiveWindow() or u.GetForegroundWindow()
    u.ShowWindow(hwnd, 3); u.SetForegroundWindow(hwnd); u.BringWindowToTop(hwnd)
    for k in range(5):
        p = wintypes.POINT(400 + 20 * k, 500); u.ClientToScreen(hwnd, ctypes.byref(p)); u.SetCursorPos(p.x, p.y)
        u.mouse_event(1, 0, 0, 0, 0)
    for w in bpy.context.window_manager.windows:
        for a in w.screen.areas:
            a.tag_redraw()
def tab():
    for r in ctx()["area"].regions:
        if r.type == "UI":
            try:
                r.active_panel_category = "Click Bind"
            except Exception as e:
                print("TABFOUT", e, flush=True)
def shot(n):
    tab()
    r3d = ctx()["area"].spaces.active.region_3d
    r3d.view_distance = r3d.view_distance * 1.001 + 0.01
    op(bpy.ops.view3d.view_all)
    op(bpy.ops.wm.redraw_timer, type="DRAW_WIN_SWAP", iterations=1)
    op(bpy.ops.screen.screenshot, filepath=os.path.join(UIT, n + ".png")); print("BEELD", n, flush=True)
def klik(x, y):
    import ctypes
    from ctypes import wintypes
    u = ctypes.windll.user32
    hwnd = u.GetActiveWindow() or u.GetForegroundWindow()
    p = wintypes.POINT(int(x), int(y)); u.ClientToScreen(hwnd, ctypes.byref(p)); u.SetForegroundWindow(hwnd)
    u.SetCursorPos(p.x, p.y); u.mouse_event(2, 0, 0, 0, 0); u.mouse_event(4, 0, 0, 0, 0)
def esc():
    import ctypes
    from ctypes import wintypes
    u = ctypes.windll.user32
    hwnd = u.GetActiveWindow() or u.GetForegroundWindow()
    p = wintypes.POINT(200, 400); u.ClientToScreen(hwnd, ctypes.byref(p)); u.SetCursorPos(p.x, p.y)
    u.keybd_event(0x1B, 0, 0, 0); u.keybd_event(0x1B, 0, 2, 0)
def gen():
    for w in bpy.context.window_manager.windows:
        pass
    beweeg()
    esc()
    yield 1.0
    beweeg()
    yield 1.0
    try:
        bpy.context.preferences.view.show_splash = False
    except Exception: pass
    esc()
    yield 1.0
    bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    op(bpy.ops.import_scene.gltf, filepath=GLB, bone_heuristic="TEMPERANCE")
    arm = max((o for o in bpy.context.scene.objects if o.type == "ARMATURE"), key=lambda a: len(a.data.bones))
    for o in bpy.context.view_layer.objects: o.select_set(o.type == "MESH" or o == arm)
    bpy.context.view_layer.objects.active = arm
    c = ctx(); c["area"].spaces.active.show_region_ui = True
    yield 2.0
    c = ctx(); win, ui = c["window"], next(r for r in c["area"].regions if r.type == "UI")
    klik(ui.x + ui.width - 9, win.height - (ui.y + ui.height) + TAB_Y)
    yield 2.0
    if ctx()["area"].regions and next(r for r in ctx()["area"].regions if r.type == "UI").active_panel_category != "Click Bind":
        c = ctx(); win, ui = c["window"], next(r for r in c["area"].regions if r.type == "UI")
        klik(ui.x + ui.width - 9, win.height - (ui.y + ui.height) + TAB_Y)
        yield 2.0
    shot("1-voor-lijst")
    c = ctx(); ui = next(r for r in c["area"].regions if r.type == "UI"); print("TAB", ui.active_panel_category, flush=True)
    op(bpy.ops.object.click_bind_helpers)
    beweeg()
    yield 2.0
    shot("2-lijst-dicht")
    arm.data.click_bind_hulp_open = True
    beweeg()
    yield 2.0
    shot("3-lijst-open")
    bpy.ops.wm.quit_blender()
g = gen()
def stap():
    try:
        return next(g)
    except StopIteration:
        return None
bpy.app.timers.register(stap, first_interval=3.0)
