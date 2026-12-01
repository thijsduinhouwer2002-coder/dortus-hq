#!/usr/bin/env bash
# Opname regisseur-46: Blender 5.3.0 met interface onder Xvfb 1080x1920, schoon profiel, Click Joints echt via Get Extensions.
cd /home/claude/dortus-hq
M=${1:-/tmp/r46/opn}
export LIBGL_ALWAYS_SOFTWARE=1 CJ_PYLIB=/tmp/pylib CJ_MID_Z=110 BLENDER_USER_RESOURCES=/tmp/cc46 BLENDER_USER_CONFIG=/tmp/cc46/config BLENDER_USER_EXTENSIONS=/tmp/cc46/ext
rm -rf "$M" /tmp/cc46 /tmp/click_joints; mkdir -p "$M"
/tmp/blender/blender -b --python-expr "import bpy; bpy.context.preferences.view.show_splash=False; bpy.context.preferences.system.use_online_access=True; bpy.ops.wm.save_userpref(); bpy.ops.wm.save_as_mainfile(filepath='/tmp/r46/start.blend')" >/dev/null 2>&1
timeout 1500 xvfb-run -a --server-args="-screen 0 1080x1920x24 -noreset" /tmp/blender/blender --gpu-backend opengl -p 0 0 1080 1920 /tmp/r46/start.blend --python commercie/filmpjes/regisseur-46/stl46.py -- "$M" - /tmp/r46/actiefiguur.stl > /tmp/r46/opname.log 2>&1
echo KLAAR >> /tmp/r46/opname.log
