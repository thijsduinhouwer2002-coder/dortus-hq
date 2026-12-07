"""Galerijbeeld Pro (#1074): echte schermafbeelding van Blender met Click Joints Pro 1.2.16 na Figure from rig op
AvatarSample_D (CC0, opengameart). Opent de .blend uit toetsen_vroid_haar.py (zelfde knop, niets nagemaakt), zet de
bogen van alle gewrichten aan (Labels: All, de schakelaar van Pro zelf) en klapt het hoofdpaneel in, zodat het paneel
Figure joints met de lijst van alle gewrichten en hun bereik in beeld staat. Drie kijkhoeken, hele X-scherm.
Schrijft per beeld wat Pro tekende en de lijst (graden zoals het paneel ze toont) naar graden.json.
    xvfb-run blender --gpu-backend opengl <figuur.blend> --python scherm_graden.py -- <uitmap> <pro-zip>
"""
import importlib
import json
import math
import os
import subprocess
import sys
import time

import bpy
from mathutils import Euler, Vector

args = sys.argv[sys.argv.index("--") + 1:]
UIT, ZIP = args[0], args[1]
os.makedirs(UIT, exist_ok=True)
PAK = "bl_ext.user_default.click_joints"
toestand = {"n": 0, "pog": 0, "shot": 0}
data = {"beelden": []}
# naam, draaiing om Z (graden; 180 = recht van voren, de avatar kijkt naar +Y)
KIJK = [("c-120-72", 120.0, 72.0), ("c-135-75", 135.0, 75.0), ("c-150-78", 150.0, 78.0), ("c-225-75", 225.0, 75.0), ("c-240-72", 240.0, 72.0), ("c-140-95", 140.0, 95.0)]


def log(t):
    print(f"[cj-galerij] {t}", flush=True)


def xdo(*a):
    subprocess.run(["xdotool", *a], capture_output=True, text=True)


def zijbalk():
    for v in bpy.context.window_manager.windows:
        for g in v.screen.areas:
            if g.type == "VIEW_3D":
                for r in g.regions:
                    if r.type == "UI":
                        return v, g, r
    return None, None, None


def vak(v, r):
    """Regio in X-schermpixels (x, y van boven, breedte, hoogte)."""
    return [v.x + r.x, v.y + v.height - (r.y + r.height), r.width, r.height]


def klaarzetten():
    sc = bpy.context.scene
    wm = bpy.context.window_manager
    if hasattr(wm, "cj_labels"):
        wm.cj_labels = "ALL"
    if hasattr(wm, "cj_scharnier_boog"):
        wm.cj_scharnier_boog = True
    sc.click_joints.toon_bereik = True
    for o in sc.objects:
        if o.type in ("ARMATURE", "EMPTY"):
            o.hide_set(True)
    delen = [o for o in sc.objects if o.get("cj_figuur") and o.get("cj_deel") and o.visible_get() and o.type == "MESH"]
    for o in sc.objects:
        try:
            o.select_set(False)
        except RuntimeError:
            pass
    # actief deel: de romp (meeste vlakken), zodat de lijst Figure joints gevuld is; niets geselecteerd (geen rand)
    if delen:
        bpy.context.view_layer.objects.active = max(delen, key=lambda o: len(o.data.polygons))
    data["delen"] = len(delen)
    fig = importlib.import_module(PAK + ".betaald.figuur")
    act = bpy.context.view_layer.objects.active
    lijst = fig.figuur_gewrichten(sc.objects, fig.figuur_naam(act)) if act else []
    data["samenvatting"] = fig.samenvatting(lijst) if lijst else ""
    data["lijst"] = [fig.regel(r) for r in lijst]
    log(f"delen {len(delen)}, actief {act.name if act else None}, {data['samenvatting']}")
    for r in data["lijst"]:
        log(f"  {r}")
    v, g, _ = zijbalk()
    sp = g.spaces.active
    sp.show_region_ui = True
    sp.shading.type = "SOLID"
    sp.shading.color_type = "MATERIAL"
    sp.clip_start, sp.clip_end = 0.1, 10000
    sp.overlay.show_floor = True
    sp.overlay.show_axis_x = sp.overlay.show_axis_y = False
    g.tag_redraw()


def kijk(rz, rx):
    v, g, _ = zijbalk()
    sp = g.spaces.active
    rv = sp.region_3d
    rv.view_perspective = "ORTHO"
    rv.view_rotation = Euler((math.radians(rx), 0.0, math.radians(rz)), "XYZ").to_quaternion()
    sc = bpy.context.scene
    delen = [o for o in sc.objects if o.get("cj_figuur") and o.type == "MESH" and o.visible_get()]
    lo = Vector([min((o.matrix_world @ Vector(c))[i] for o in delen for c in o.bound_box) for i in range(3)])
    hi = Vector([max((o.matrix_world @ Vector(c))[i] for o in delen for c in o.bound_box) for i in range(3)])
    regio = next(r for r in g.regions if r.type == "WINDOW")
    with bpy.context.temp_override(window=v, area=g, region=regio):
        bpy.ops.view3d.view_all()
    rv.view_location = (lo + hi) / 2
    rv.view_distance *= float(os.environ.get("CJ_ZOOM", "0.88"))
    data["bbox"] = [list(lo), list(hi)]
    data["view_distance"] = rv.view_distance
    g.tag_redraw()


def tabblad():
    v, g, r = zijbalk()
    if r.active_panel_category == "Click Joints":
        return True
    x = v.x + r.x + r.width - 8
    y = v.y + v.height - (r.y + r.height // 2)
    xdo("mousemove", str(x), str(y))
    xdo("keydown", "ctrl")
    xdo("click", "5" if toestand["pog"] < 6 else "4")
    xdo("keyup", "ctrl")
    toestand["pog"] += 1
    return False


def klap_hoofdpaneel():
    v, g, r = zijbalk()
    x = v.x + r.x + 60
    y = v.y + v.height - (r.y + r.height) + int(12 * bpy.context.preferences.view.ui_scale)
    xdo("mousemove", str(x), str(y))
    time.sleep(0.2)
    xdo("click", "1")
    g.tag_redraw()


def schiet(naam):
    pad = os.path.join(UIT, f"{naam}.png")
    subprocess.run(["import", "-window", "root", pad], capture_output=True, text=True)
    v, g, r = zijbalk()
    win = next(x for x in g.regions if x.type == "WINDOW")
    boog = importlib.import_module(PAK + ".betaald.scharnier_boog")
    try:
        wt = importlib.import_module(PAK + ".betaald.figuur_teken")
        kogels = wt.laatst.get("getallen", wt.laatst)
    except Exception as e:  # noqa: BLE001
        kogels = str(e)
    rec = {"naam": naam, "pad": os.path.basename(pad), "bestaat": os.path.exists(pad),
           "zijbalk": vak(v, r), "beeld3d": vak(v, win),
           "bogen": [{k: b.get(k) for k in ("naam", "getal", "label_tekst", "figuur")} for b in boog.laatst.get("bogen", [])],
           "kogels": json.loads(json.dumps(kogels, default=str)), "boog_fout": boog.laatst.get("fout")}
    data["beelden"].append(rec)
    log(f"BEELD {naam} bestaat={rec['bestaat']} bogen={[(b['naam'], b['getal']) for b in rec['bogen']]} zijbalk={rec['zijbalk']}")


def stap():
    toestand["n"] += 1
    n = toestand["n"]
    if n == 1:
        log(f"Blender {bpy.app.version_string}, zip {ZIP}")
        bpy.context.preferences.view.ui_scale = float(os.environ.get("CJ_UI", "1.25"))
        bpy.context.preferences.view.smooth_view = 0
        bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
        return 1.5
    if n == 2:
        klaarzetten()
        kijk(*KIJK[0][1:])
        return 1.5
    if "tab" not in toestand:
        if n < 25 and not tabblad():
            return 0.6
        toestand["tab"] = True
        klap_hoofdpaneel()
        return 1.5
    if "rol" not in toestand:
        toestand["rol"] = True
        v, g, r = zijbalk()
        xdo("mousemove", str(v.x + r.x + r.width // 2), str(v.y + v.height - (r.y + r.height // 2)))
        for _ in range(30):
            xdo("click", "5")
        g.tag_redraw()
        return 1.5
    i = toestand["shot"]
    if i < len(KIJK):
        if toestand.get("klaar_voor") != i:
            toestand["klaar_voor"] = i
            kijk(*KIJK[i][1:])
            return 2.5
        schiet(KIJK[i][0])
        toestand["shot"] += 1
        return 0.5
    data["blender"] = bpy.app.version_string
    with open(os.path.join(UIT, "graden.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1, default=str)
    log(f"GALERIJ OK {len(data['beelden'])} beelden, {len(data['lijst'])} gewrichten")
    bpy.ops.wm.quit_blender()
    return None


bpy.app.timers.register(stap, first_interval=3.0)
