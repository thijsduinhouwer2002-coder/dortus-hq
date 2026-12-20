"""Visuele proef in Blender 5.3 met een leeg tijdelijk HOME en eigen virtueel scherm.
xvfb-run -a blender --factory-startup --offline-mode --python-exit-code 1 -P toets_pro_popup.py -- click_joints.zip 0
Gebruik 0–2 voor de pop-ups of 3–4 voor het paneel met nul of drie testmarkeringen.
Gebruik voor het hele paneel xvfb-run -a -s '-screen 0 1024x1800x24' per nieuw profiel. Bekijk popup.png in HOME.
Klik na openen van de zijbalk binnen vier seconden op het tabblad Click Joints.
Vereist ImageMagick import op een geïsoleerd Xvfb-scherm (https://imagemagick.org/script/import.php).
"""
import hashlib
import os
from pathlib import Path
import subprocess
import sys

import bpy

pad = Path(sys.argv[-2]).resolve()
nummer = int(sys.argv[-1])
if not __debug__:
    raise RuntimeError("Assertions vereist")
assert Path(os.environ["XAUTHORITY"]).parent.name.startswith("xvfb-run.")
assert 0 <= nummer <= 4 and "--factory-startup" in sys.argv
assert bpy.app.version[:2] == (5, 3) and not bpy.app.background and not bpy.app.online_access
assert pad.parent == Path.home() and Path(bpy.utils.resource_path("USER")).resolve().is_relative_to(pad.parent)
assert not (Path(bpy.utils.resource_path("USER")) / "config" / "userpref.blend").exists()
assert hashlib.sha256(pad.read_bytes()).hexdigest() == "a40d40675d08ecd3f259fd70c7efdb326e0aa49b4555e7ab19edcd6a94c70091"
assert bpy.ops.extensions.package_install_files(
    filepath=str(pad), repo="user_default", enable_on_install=True) == {"FINISHED"}
from bl_ext.user_default.click_joints import direct

direct.KNOP = direct.ONDERAAN = "View Pro licenses"
if nummer < 3:
    functie = list(direct.UITLEG)[nummer]
else:
    aantal = (nummer - 3) * 3
    functie = f"Paneel met {aantal} markeringen"
    for i in range(aantal):
        obj = bpy.data.objects.new(f"Test{i}", None)
        obj["cj_deel"] = "A"
        bpy.context.scene.collection.objects.link(obj)
    assert direct.met_de_hand(bpy.context.scene) == aantal
venster = bpy.context.window_manager.windows[0]
beeld = pad.parent / "popup.png"
assert not beeld.exists()


def opname():
    with bpy.context.temp_override(window=venster):
        subprocess.run(["/usr/bin/import", "-window", "root", str(beeld)], check=True)
        print(functie, beeld.name)
        bpy.ops.wm.quit_blender()


def toon():
    if nummer >= 3:
        gebied = next(a for a in venster.screen.areas if a.type == "VIEW_3D")
        gebied.spaces.active.show_region_ui = True
        gebied.tag_redraw()
    else:
        with bpy.context.temp_override(window=venster):
            bpy.ops.click_joints.pro_slot("INVOKE_DEFAULT", functie=functie)
    bpy.app.timers.register(opname, first_interval=4.0 if nummer >= 3 else 1.5)


bpy.context.preferences.view.show_splash = False
bpy.app.timers.register(toon, first_interval=2.0)
