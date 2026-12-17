"""Shorts reeks C: opname Fit test strip (Pro 1.2.30) in het echte Blender 5.3-venster, per beeld een schermafdruk.
blender --window-geometry 0 0 586 1042 beide.blend --python rec_fit.py -- <uitmap>"""
import bpy, json, math, os, sys, ctypes
from ctypes import wintypes
from mathutils import Euler, Vector

UIT = sys.argv[sys.argv.index("--") + 1]
os.makedirs(UIT, exist_ok=True)
FPS, DUUR = 30, 18.0
N = int(DUUR * FPS)
WIN = (586, 1042)
bpy.context.preferences.view.ui_scale = 0.85
sc = bpy.context.scene
KOG = [o for o in sc.objects if o.type == "MESH" and not o.name.endswith(".001")]
SCH = [o for o in sc.objects if o.type == "MESH" and o.name.endswith(".001")]
LOG = {"kogel": [o.name for o in KOG], "scharnier": [o.name for o in SCH]}


def bb(obs):
    ps = [o.matrix_world @ Vector(c) for o in obs for c in o.bound_box]
    lo = Vector((min(p.x for p in ps), min(p.y for p in ps), min(p.z for p in ps)))
    hi = Vector((max(p.x for p in ps), max(p.y for p in ps), max(p.z for p in ps)))
    return lo, hi


KLO, KHI = bb(KOG); SLO, SHI = bb(SCH)
KM, SM = (KLO + KHI) / 2, (SLO + SHI) / 2
ALLM = (KM + SM) / 2
LOG["kogel_bb"] = [list(KLO), list(KHI)]; LOG["scharnier_bb"] = [list(SLO), list(SHI)]


def ease(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)


def pop(t0, t):
    return 1.0 if t >= t0 + 0.15 else (0.0 if t < t0 else 0.5 + 0.5 * ease((t - t0) / 0.15))


def kies(obs):
    for o in sc.objects:
        o.select_set(o in obs)
    bpy.context.view_layer.objects.active = obs[0] if obs else None


def kijk(r3, doel, afstand, az, el):
    r3.view_location = doel
    r3.view_rotation = Euler((math.radians(el), 0, math.radians(az))).to_quaternion()
    r3.view_distance = afstand


def stand(t, sp, r3):
    for o in SCH:
        o.hide_viewport = t < 11.0
        s = pop(11.0, t)
        o.scale = (s, s, s)
    sp.show_region_ui = t < 4.0
    sp.shading.show_xray = 8.0 <= t < 11.0
    sp.shading.xray_alpha = 0.3
    if t < 4.0:
        kies([])
        d = (KM + Vector((18, 0, 0)))
        kijk(r3, d, 260 - 15 * ease(t / 4), 20 + 6 * t, 62)
    elif t < 8.0:
        x = KLO.x + 10 + (KHI.x - KLO.x - 20) * ease((t - 4.0) / 4.0)
        kijk(r3, Vector((x, KM.y, KHI.z - 4)), 75, 15, 35)
    elif t < 11.0:
        kies([o for o in KOG if o.name.startswith("Fit 0.20")])
        kijk(r3, Vector((KM.x, KM.y, KM.z)), 90 - 10 * ease((t - 8) / 3), 10 + 4 * (t - 8), 75)
    elif t < 15.0:
        kies([])
        kijk(r3, ALLM, 230 - 10 * ease((t - 11) / 4), 25 + 4 * (t - 11), 55)
    else:
        x = SLO.x + 10 + (SHI.x - SLO.x - 20) * ease((t - 15.0) / 3.0)
        kijk(r3, Vector((x, SM.y, SHI.z - 4)), 75, 20, 38)


def vensters():
    u, k = ctypes.windll.user32, ctypes.windll.kernel32
    pid, gevonden = k.GetCurrentProcessId(), []
    CB = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)
    def cb(h, _):
        p = wintypes.DWORD(); u.GetWindowThreadProcessId(h, ctypes.byref(p))
        if p.value == pid and u.IsWindowVisible(h):
            gevonden.append(h)
        return True
    u.EnumWindows(CB(cb), 0)
    return gevonden


def zoek():
    w = bpy.context.window_manager.windows[0]
    for a in w.screen.areas:
        if a.type == "VIEW_3D":
            return w, a
    return w, None


state = {"n": 0, "fase": -1}


def tik():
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
        sp.shading.type = "SOLID"; sp.shading.light = "STUDIO"
        sp.overlay.show_stats = False
        sp.clip_start, sp.clip_end = 0.5, 20000
        sp.show_region_ui = True
        for r in ar.regions:
            if r.type == "UI":
                try:
                    r.active_panel_category = "Click Joints"
                except Exception as e:
                    LOG["tab_fout"] = str(e)
        sp.region_3d.view_perspective = "PERSP"
        state.update(fase=2, sp=sp, r3=sp.region_3d); return 0.8
    n = state["n"]
    if n >= N:
        ui = next((r for r in ar.regions if r.type == "UI"), None)
        LOG["tab"] = getattr(ui, "active_panel_category", None)
        json.dump(LOG, open(os.path.join(UIT, "opname.json"), "w"), indent=1)
        bpy.ops.wm.quit_blender(); return None
    stand(n / FPS, state["sp"], state["r3"])
    with bpy.context.temp_override(window=w):
        bpy.ops.wm.redraw_timer(type="DRAW_WIN_SWAP", iterations=1)
        bpy.ops.screen.screenshot(filepath=os.path.join(UIT, "b%04d.png" % n), check_existing=False)
    state["n"] = n + 1
    return 0.0


bpy.app.timers.register(tik, first_interval=2.5)
