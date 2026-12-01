"""Renders of an Assemble clip (issue #722). Workbench needs a display: run under xvfb-run.
blender -b --factory-startup <clip.blend> --python e2e/scherm_clip.py -- <out dir> <name> [video]
Uses the camera, frames and 9:16 size that the button Assemble clip set; only the look is ours (Workbench,
color per piece, night background from merk/LEESMIJ.md). Writes <name>-1.png, <name>-midden.png and
<name>-eind.png at half size (540 x 960); with "video" also <name>.mp4 at 1080 x 1920 (frames via ffmpeg).
Logs SCHERM OK <name>-1 and so on."""
import os
import shutil
import subprocess
import sys

import bpy

args = sys.argv[sys.argv.index("--") + 1:]
uitmap, naam = args[0], args[1]
video = len(args) > 2 and args[2] == "video"
os.makedirs(uitmap, exist_ok=True)


def log(t):
    print(f"[sj-scherm] {t}", flush=True)


def lineair(h):
    c = [int(h[i:i + 2], 16) / 255.0 for i in (1, 3, 5)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]


scene = bpy.context.scene
scene.render.engine = "BLENDER_WORKBENCH"
sh = scene.display.shading
sh.light = "STUDIO"
sh.color_type = "MATERIAL"
sh.show_shadows = True
sh.shadow_intensity = 0.35
sh.show_cavity = True
sh.cavity_type = "BOTH"
if hasattr(sh, "show_specular_highlight"):
    sh.show_specular_highlight = True
if scene.world is None:
    scene.world = bpy.data.worlds.new("Click Cuts clip")
scene.world.color = lineair("#1D1426")
scene.view_settings.view_transform = "Standard"
scene.view_settings.exposure = 0.6  # Workbench studio light is dark on the night background
scene.render.film_transparent = False
s = scene.render.image_settings
if hasattr(s, "media_type"):
    s.media_type = "IMAGE"
s.file_format = "PNG"
s.color_mode = "RGB"

begin, eind = scene.frame_start, scene.frame_end
scene.render.resolution_percentage = 50
for f, deel in ((begin, "1"), ((begin + eind) // 2, "midden"), (eind, "eind")):
    scene.frame_set(f)
    scene.render.filepath = os.path.join(uitmap, f"{naam}-{deel}.png")
    bpy.ops.render.render(write_still=True)
    ok = os.path.exists(scene.render.filepath) and os.path.getsize(scene.render.filepath) > 10000
    log(f"SCHERM {'OK' if ok else 'FOUT'} {naam}-{deel} (beeld {f})")

if video:
    scene.render.resolution_percentage = 100
    tmp = os.path.join(uitmap, f"_{naam}_beelden")
    os.makedirs(tmp, exist_ok=True)
    scene.render.filepath = os.path.join(tmp, "b_")
    bpy.ops.render.render(animation=True)
    mp4 = os.path.join(uitmap, f"{naam}.mp4")
    ff = shutil.which("ffmpeg")
    if ff:
        subprocess.run([ff, "-y", "-loglevel", "error", "-framerate", str(scene.render.fps), "-start_number", str(begin),
                        "-i", os.path.join(tmp, "b_%04d.png"), "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                        "-pix_fmt", "yuv420p", "-movflags", "+faststart", mp4], check=False)
    shutil.rmtree(tmp, ignore_errors=True)
    ok = os.path.exists(mp4) and os.path.getsize(mp4) > 20000
    log(f"SCHERM {'OK' if ok else 'FOUT'} {naam}-video ({eind - begin + 1} beelden, 1080 x 1920)")
