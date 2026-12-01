#!/usr/bin/env bash
# Opname Short Assemble clip (#747): Blender 5.3.0 met interface onder Xvfb, Click Cuts van main, Horse Statue 01 (Poly Haven, CC0).
cd /home/claude/dortus-hq
M=/home/maker/Documents/Prints/horse
export LIBGL_ALWAYS_SOFTWARE=1 CJ_PYLIB=/tmp/pylib BLENDER_USER_RESOURCES=/tmp/cc BLENDER_USER_CONFIG=/tmp/cc/config BLENDER_USER_EXTENSIONS=/tmp/cc/ext
rm -rf "$M" /tmp/cc; mkdir -p "$M"
/tmp/blender/blender -b --python-expr "import bpy; bpy.context.preferences.view.show_splash=False; bpy.ops.wm.save_userpref(); bpy.ops.wm.save_as_mainfile(filepath='/tmp/start.blend')" >/dev/null 2>&1
timeout 1500 xvfb-run -a --server-args="-screen 0 1080x1920x24 -noreset" /tmp/blender/blender --gpu-backend opengl -p 0 0 1080 1920 /tmp/start.blend --python commercie/filmpjes/regisseur-45/split45.py -- "$M" /tmp/click_cuts.zip /tmp/horse/horse_statue_01 > /tmp/opname45.log 2>&1
echo KLAAR >> /tmp/opname45.log
