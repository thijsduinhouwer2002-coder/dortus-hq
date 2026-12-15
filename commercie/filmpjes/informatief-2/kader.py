"""Gedeeld kader voor de opnames van informatief-2 tot -5 (zelfde werkwijze als informatief-1b/opname.py).
Echt Blender 5.3-venster, staand; per beeld de stand van de scène op tijd t (30 bps), venster tekenen, schermafdruk.
Gebruik in een opname.py:  import kader;  kader.draai(bouw, stand)
  bouw()            maakt de scène (na het leegmaken, eenheden in mm)
  stand(t, k)       zet de scène op tijd t; k heeft sp, r3, w(i, j), zin(t), van(i), tot(i), modus(m), duur
"""
import bpy, json, math, os, sys

argv = sys.argv[sys.argv.index("--") + 1:]
TL = json.load(open(argv[0], encoding="utf8"))
UIT = argv[1]
STAP = int(argv[2]) if len(argv) > 2 else 1
os.makedirs(UIT, exist_ok=True)
FPS = 30
Z = TL["zinnen"]
N = int(math.ceil(TL["duur"] * FPS))

bpy.context.preferences.view.ui_scale = 0.85
bpy.context.preferences.view.show_splash = False
try:   # randen en punten iets dikker, zodat ze op een telefoon te zien zijn
    bpy.context.preferences.themes[0].view_3d.edge_width = 3
    bpy.context.preferences.themes[0].view_3d.vertex_size = 5
except Exception as e:
    print("thema:", e)


def ease(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)


def pop(t0, t):  # verschijnen zoals na Shift A: in 0,12 s
    return 1.0 if t >= t0 + 0.12 else (0.0 if t < t0 else 0.6 + 0.4 * ease((t - t0) / 0.12))


def leeg(schaal=0.01):
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    us = bpy.context.scene.unit_settings
    us.system = "METRIC"; us.length_unit = "MILLIMETERS"; us.scale_length = schaal


def kies(alle, obs):
    for o in alle:
        o.select_set(False)
    for o in obs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = obs[-1] if obs else None


class K:
    duur = TL["duur"]

    def zin(self, t):
        for i, z in enumerate(Z):
            if t < z["tot"] or i == len(Z) - 1:
                return i
        return len(Z) - 1

    def van(self, i):
        return Z[i]["van"]

    def tot(self, i):
        return Z[i]["tot"]

    def w(self, i, j):
        ws = [x for x in TL["woorden"] if x["zin"] == i]
        return ws[min(j, len(ws) - 1)]["t"]

    def modus(self, m):
        ob = bpy.context.view_layer.objects.active
        if ob is None or ob.mode == m:
            return
        with bpy.context.temp_override(window=self.win, area=self.area, region=self.reg):
            bpy.ops.object.mode_set(mode=m)


def zoek():
    w = bpy.context.window_manager.windows[0]
    for a in w.screen.areas:
        if a.type == "VIEW_3D":
            return w, a
    return w, None


def draai(bouw, stand, voor=None):
    bouw()
    bpy.context.scene.frame_set(1)
    k = K()
    state = {"n": 0, "fase": 0}

    def tik():
        w, a = zoek()
        if state["fase"] == 0:
            with bpy.context.temp_override(window=w, area=a, region=[r for r in a.regions if r.type == "WINDOW"][0]):
                bpy.ops.screen.screen_full_area()
            state["fase"] = 1
            return 0.5
        if state["fase"] == 1:
            sp = a.spaces.active
            sp.show_region_ui = False
            sp.shading.type = "SOLID"
            sp.overlay.show_stats = False
            k.sp, k.r3 = sp, sp.region_3d
            k.r3.view_perspective = "PERSP"
            k.win, k.area = w, a
            k.reg = [r for r in a.regions if r.type == "WINDOW"][0]
            if voor:
                voor(k)
            state["fase"] = 2
            return 0.3
        n = state["n"]
        if n >= N:
            bpy.ops.wm.quit_blender(); return None
        stand(n / FPS, k)
        with bpy.context.temp_override(window=w):
            bpy.ops.wm.redraw_timer(type="DRAW_WIN_SWAP", iterations=1)
            bpy.ops.screen.screenshot(filepath=os.path.join(UIT, "b%04d.png" % n), check_existing=False)
        state["n"] = n + STAP
        return 0.0

    bpy.app.timers.register(tik, first_interval=2.0)
