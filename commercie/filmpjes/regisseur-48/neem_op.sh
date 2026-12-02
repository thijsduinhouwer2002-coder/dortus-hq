#!/usr/bin/env bash
# Opname regisseur-48: Blender 5.3.0 met interface onder Xvfb 1080x1920, schoon profiel, Click Joints echt via Get Extensions.
cd /home/claude/dortus-hq
M=${1:-/tmp/r48/opn}
export LIBGL_ALWAYS_SOFTWARE=1 CJ_PYLIB=/tmp/pylib CJ_MID_Z=110 CJ_GROOT=300 BLENDER_USER_RESOURCES=/tmp/cc48 BLENDER_USER_CONFIG=/tmp/cc48/config BLENDER_USER_EXTENSIONS=/tmp/cc48/ext
rm -rf "$M" /tmp/cc48 /home/max/Documents/robot; mkdir -p "$M" /home/max/Documents/robot
/tmp/blender/blender -b --python-expr "import bpy; bpy.context.preferences.view.show_splash=False; bpy.context.preferences.system.use_online_access=True; bpy.ops.wm.save_userpref(); bpy.ops.wm.save_as_mainfile(filepath='/home/max/Documents/robot/robot.blend')" >/dev/null 2>&1
timeout 1500 xvfb-run -a --server-args="-screen 0 1080x1920x24 -noreset" /tmp/blender/blender --gpu-backend opengl -p 0 0 1080 1920 /home/max/Documents/robot/robot.blend --python commercie/filmpjes/regisseur-48/stl48.py -- "$M" - /tmp/r48/actiefiguur.stl > /tmp/r48/opname.log 2>&1
echo KLAAR >> /tmp/r48/opname.log
