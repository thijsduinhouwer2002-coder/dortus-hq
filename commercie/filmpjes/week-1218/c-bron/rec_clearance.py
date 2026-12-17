"""Short C3 slot (17 dec 2026): het echte Clearance-veld van Click Joints Pro 1.2.30 gaat van 0.20 naar 0.25,
naast de Fit test strip in de huisstijl (kleur per kop, gradiënt, geen menubalk of gereedschap).
blender --window-geometry 0 0 586 1042 beide.blend --python rec_clearance.py -- <uitmap>"""
import bpy, ctypes, json, math, os, sys
from ctypes import wintypes
from mathutils import Euler, Vector

UIT = sys.argv[sys.argv.index("--") + 1]
os.makedirs(UIT, exist_ok=True)
FPS, DUUR = 30, 4.0
N = int(DUUR * FPS)
WIN = (586, 1042)
bpy.context.preferences.view.ui_scale = 1.0
sc = bpy.context.scene
LOG = {"waarden": []}
if "testkaart" not in dir(bpy.ops.click_joints):
    try:
        bpy.ops.preferences.addon_enable(module="bl_ext.user_default.click_joints")
    except Exception as e:
        LOG["addon"] = str(e)
    if not hasattr(bpy.types.Scene, "click_joints") and os.environ.get("PRO_ZIP"):
        bpy.ops.extensions.package_install_files(filepath=os.environ["PRO_ZIP"], repo="user_default", enable_on_install=True)


def _srgb(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c) + (1.0,)


KOP = {"0.10": "FF6F91", "0.15": "FF8C42", "0.20": "FFD166", "0.25": "9B8CFF", "0.30": "2EC4B6"}
mats = {}
for w, hx in list(KOP.items()) + [("voet", "F2EFE9")]:
    m = bpy.data.materials.new(f"Filament {w}"); m.diffuse_color = _srgb(hx); mats[w] = m
for o in sc.objects:
    if o.type == "MESH":
        o.hide_viewport = o.name.endswith(".001")
for w in KOP:
    pa, pb = sc.objects[f"Fit {w} A"], sc.objects[f"Fit {w} B"]
    hz = lambda o: max((o.matrix_world @ Vector(c)).z for c in o.bound_box)
    top, voet = (pa, pb) if hz(pa) > hz(pb) else (pb, pa)
    for o, k in ((top, w), (voet, "voet")):
        o.data.materials.clear(); o.data.materials.append(mats[k])
KOG = [o for o in sc.objects if o.type == "MESH" and not o.name.endswith(".001")]
ps = [o.matrix_world @ Vector(c) for o in KOG for c in o.bound_box]
KM = sum(ps, Vector()) / len(ps)
th = bpy.context.preferences.themes[0].view_3d.space.gradients
th.background_type = "LINEAR"
th.high_gradient = (0.16, 0.10, 0.30)
th.gradient = (0.03, 0.05, 0.10)
sel = sc.objects["Fit 0.25 A"]
for o in sc.objects:
    o.select_set(False)


def ease(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)


def vensters():
    u, k = ctypes.windll.user32, ctypes.windll.kernel32
    pid, gev = k.GetCurrentProcessId(), []
    CB = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)

    def cb(h, _):
        p = wintypes.DWORD(); u.GetWindowThreadProcessId(h, ctypes.byref(p))
        if p.value == pid and u.IsWindowVisible(h):
            gev.append(h)
        return True
    u.EnumWindows(CB(cb), 0)
    return gev


def muis(x, y, klik=False):
    u = ctypes.windll.user32
    hs = vensters()
    if not hs:
        return
    p = wintypes.POINT(int(x), int(y)); u.ClientToScreen(hs[0], ctypes.byref(p))
    if klik:
        u.keybd_event(0x12, 0, 0, 0); u.SetForegroundWindow(hs[0]); u.keybd_event(0x12, 0, 2, 0)
    u.SetCursorPos(p.x, p.y); u.mouse_event(1, 0, 0, 0, 0)
    if klik:
        u.mouse_event(2, 0, 0, 0, 0); u.mouse_event(4, 0, 0, 0, 0)


def zoek():
    w = bpy.context.window_manager.windows[0]
    return w, next((a for a in w.screen.areas if a.type == "VIEW_3D"), None)


state = {"n": 0, "fase": -1}


def waarde(t):
    # stapjes van 0.01, zoals slepen in het veld; daarna blijft 0.25 staan
    stap = int(max(0.0, min(5.0, (t - 0.9) / 0.22)))
    return round(0.20 + 0.01 * stap, 2)


def _tik():
    w, ar = zoek()
    if state["fase"] == -1:
        if (w.width, w.height) == WIN or state.get("poging", 0) > 6:
            state["fase"] = 0; return 0.1
        u = ctypes.windll.user32
        for h in vensters():
            u.SetWindowPos(h, 0, -9, 0, WIN[0] + 18, WIN[1] + 47, 0x0004 | 0x0010)
        state["poging"] = state.get("poging", 0) + 1
        return 1.0
    if state["fase"] == 0:
        LOG["venster"] = [w.width, w.height]
        with bpy.context.temp_override(window=w, area=ar, region=[r for r in ar.regions if r.type == "WINDOW"][0]):
            bpy.ops.screen.screen_full_area()
        state["fase"] = 1; return 0.6
    if state["fase"] == 1:
        sp = ar.spaces.active
        sp.shading.type = "SOLID"; sp.shading.light = "MATCAP"; sp.shading.studio_light = "basic_side.exr"
        sp.shading.color_type = "MATERIAL"; sp.shading.background_type = "THEME"; sp.shading.show_cavity = True
        ov = sp.overlay
        for k in ("show_floor", "show_axis_x", "show_axis_y", "show_axis_z", "show_cursor", "show_text", "show_stats",
                  "show_object_origins", "show_outline_selected", "show_extras", "show_ortho_grid"):
            if hasattr(ov, k):
                setattr(ov, k, False)
        for k in ("show_region_toolbar", "show_region_header", "show_region_tool_header", "show_gizmo"):
            if hasattr(sp, k):
                setattr(sp, k, False)
        sp.show_region_ui = True
        w.screen.show_statusbar = False
        sp.clip_start, sp.clip_end = 0.5, 20000
        sp.region_3d.view_perspective = "PERSP"
        sel.select_set(True); bpy.context.view_layer.objects.active = sel
        sc.click_joints.speling_mm = 0.20
        state.update(fase=1.5, sp=sp, r3=sp.region_3d); return 0.5
    if state["fase"] == 1.5:
        ui = next(r for r in ar.regions if r.type == "UI")
        try:
            ui.active_panel_category = "Click Joints"
        except Exception:
            pass
        if ui.active_panel_category == "Click Joints" or state.get("tabpoging", 0) > 16:
            LOG["tab"] = ui.active_panel_category
            state["fase"] = 2; return 0.5
        k = state.get("tabpoging", 0); state["tabpoging"] = k + 1
        muis(WIN[0] - 13, 260 + 22 * k, klik=True)
        return 0.6
    n = state["n"]
    if n >= N:
        json.dump(LOG, open(os.path.join(UIT, "opname.json"), "w"), indent=1)
        bpy.ops.wm.quit_blender(); return None
    t = n / FPS
    v = waarde(t)
    sc.click_joints.speling_mm = v
    LOG["waarden"].append(v)
    r3 = state["r3"]
    r3.view_location = KM + Vector((14, 0, 0))
    r3.view_rotation = Euler((math.radians(58), 0, math.radians(12 + 10 * ease(t / DUUR)))).to_quaternion()
    r3.view_distance = 170 - 20 * ease(t / DUUR)
    with bpy.context.temp_override(window=w):
        bpy.ops.wm.redraw_timer(type="DRAW_WIN_SWAP", iterations=1)
        bpy.ops.screen.screenshot(filepath=os.path.join(UIT, "b%04d.png" % n), check_existing=False)
    state["n"] = n + 1
    return 0.0


def tik():
    try:
        return _tik()
    except Exception:
        import traceback; traceback.print_exc()
        bpy.ops.wm.quit_blender(); return None


bpy.app.timers.register(tik, first_interval=2.5)
