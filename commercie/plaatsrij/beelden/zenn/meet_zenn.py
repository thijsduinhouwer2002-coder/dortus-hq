"""Eén echte meting voor het Zenn-artikel: pop uit de e2e-figuren, kogel met Auto, bereik uitlezen, twee renders."""
import math
import os
import sys
import time

import bpy
from mathutils import Vector

E2E = sys.argv[sys.argv.index("--") + 1]
ZIP = sys.argv[sys.argv.index("--") + 2]
UIT = sys.argv[sys.argv.index("--") + 3]
sys.path.insert(0, E2E)
import figuren  # noqa: E402


def log(t):
    print(f"[zenn] {t}", flush=True)


bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
naam = next(a.module for a in bpy.context.preferences.addons if a.module.endswith("click_joints"))
import importlib  # noqa: E402
gewricht = importlib.import_module(naam + ".gewricht")
log(f"Blender {bpy.app.version_string}, add-on {naam}")

for ob in list(bpy.data.objects):
    bpy.data.objects.remove(ob)
figuren.mm_scene()
pop = figuren.pop(gewricht.solver_naam(), arm_r=4.0, arm_lengte=40.0)
pop.color = (0.8, 0.8, 0.8, 1.0)
log(f"pop: {len(pop.data.polygons)} vlakken")
figuren.zet_cursor((11, 0, 3), (1, 0, 0))
figuren.maak_actief(pop)
inst = bpy.context.scene.click_joints
inst.speling_mm, inst.as_bron, inst.kogel_auto, inst.uit_elkaar = 0.2, "CURSOR", True, False
t0 = time.perf_counter()
uitslag = bpy.ops.click_joints.plaats()
log(f"plaats {uitslag} in {time.perf_counter() - t0:.2f} s, kogel {inst.kogel_mm} mm")
for o in bpy.context.scene.objects:
    if not o.get("cj_deel"):
        o.hide_render = True  # bronfiguur: in de viewport verborgen door de add-on, niet in de render
a = next(o for o in bpy.context.scene.objects if o.get("cj_deel") == "A")
b = next(o for o in bpy.context.scene.objects if o.get("cj_deel") == "B")
for k in ("cj_passing", "cj_hoek", "cj_grens_graden", "cj_buig_graden", "cj_buig_duur_s", "cj_buig_toetsen",
          "cj_buig_vlakken", "cj_buig_opnieuw", "cj_buig_tijden", "cj_kogel_r", "cj_speling_mm"):
    v = a.get(k)
    log(f"{k} = {list(v) if hasattr(v, '__len__') and not isinstance(v, str) else v}")
log(f"delen A {len(a.data.polygons)} vlakken, B {len(b.data.polygons)} vlakken")

# Camera loodrecht op het buigvlak van richting 2 (zoals scherm_beweeg.waaier).
as_ = Vector(a["cj_as"]).normalized()
u = as_.orthogonal().normalized()
w = as_.cross(u).normalized()
kijk = as_.cross(w).normalized()
c = Vector(a["cj_centrum"])
r = a["cj_kogel_r"]
cam_data = bpy.data.cameras.new("cam")
cam_data.type = "ORTHO"
cam_data.ortho_scale = 14.0 * r
cam = bpy.data.objects.new("cam", cam_data)
bpy.context.scene.collection.objects.link(cam)
doel = c + as_ * (1.0 * r)
cam.location = doel - kijk * 200.0
cam.rotation_mode = "QUATERNION"
cam.rotation_quaternion = kijk.to_track_quat("-Z", "Y")
sc = bpy.context.scene
sc.camera = cam
sc.render.engine = "BLENDER_WORKBENCH"
sc.display.shading.light = "STUDIO"
sc.display.shading.color_type = "MATERIAL"
sc.display.shading.show_cavity = True
sc.render.resolution_x, sc.render.resolution_y = 1200, 800
sc.render.film_transparent = False
sc.world = sc.world or bpy.data.worlds.new("w")

grenzen = list(a["cj_buig_graden"])
for naam_beeld, graden in (("binnen", 15.0), ("voorbij", grenzen[2] + 10.0)):
    inst.pose_richting = "2"
    inst.pose_graden = graden
    bpy.context.view_layer.update()
    rood = len(a.get("cj_rood_vlakken", [])) // 2
    log(f"render {naam_beeld}: pose {graden} graden richting 2 (grens {grenzen[2]}), rode vlakken {rood}")
    sc.render.filepath = os.path.join(UIT, f"zenn-{naam_beeld}.png")
    bpy.ops.render.render(write_still=True)
# Zelfde pose, deel B niet in de render: de rode vlakken van deel A (botsing) worden zichtbaar.
b.hide_render = True
cam_data.ortho_scale = 8.0 * r
cam.location = c - kijk * 200.0
sc.render.filepath = os.path.join(UIT, "zenn-voorbij-rood.png")
bpy.ops.render.render(write_still=True)
b.hide_render = False
inst.uit_elkaar = True
inst.pose_graden = 0.0
bpy.context.view_layer.update()
cam_data.type = "PERSP"
cam_data.lens = 50
schuin = (kijk + 0.45 * w + 0.6 * as_).normalized()
cam.location = c + as_ * (2.5 * r) - schuin * 16.0 * r
cam.rotation_quaternion = schuin.to_track_quat("-Z", "Y")
sc.render.filepath = os.path.join(UIT, "zenn-delen.png")
bpy.ops.render.render(write_still=True)
log(f"as {tuple(round(x,2) for x in as_)} delta B {tuple(round(x,2) for x in b.delta_location)}")
log("KLAAR")
