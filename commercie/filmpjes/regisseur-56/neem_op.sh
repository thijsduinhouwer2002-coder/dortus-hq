#!/usr/bin/env bash
# Opname regisseur-56 (Pro-Short elleboog met eindstop): zoals regisseur-44/neem_op.sh (b2), maar de eindstop-demo op de
# elleboog (CJ8_KNIE="Right elbow", van opzij) in plaats van de knie. Echte Blender 5.3.0 met interface onder Xvfb 1080x1920,
# Click Joints Pro van main (maak_zip.sh betaald), echte muis met xdotool, beeld voor beeld 30 bps.
#   bash neem_op.sh [map]
cd /home/claude/dortus-hq
M=${1:-/home/maker/Documents/Prints/robot}
export CJ8_KNIE="${CJ8_KNIE:-Right elbow}" CJ8_STAP=${CJ8_STAP:-9} CJ8_TERUG=${CJ8_TERUG:-22} CJ8_SX=${CJ8_SX:--28} CJ_N_KLEUR=1 CJ_DX2=${CJ_DX2:--420} CJ_DX3=${CJ_DX3:-40} CJ_PAN=${CJ_PAN:-140} LIBGL_ALWAYS_SOFTWARE=1 CJ_PYLIB=/tmp/pylib CJ_BEELD=1 BLENDER_USER_RESOURCES=/tmp/cj BLENDER_USER_CONFIG=/tmp/cj/config BLENDER_USER_EXTENSIONS=/tmp/cj/ext
rm -rf "$M" /tmp/cj; mkdir -p "$M"
[ -f /tmp/start.blend ] || /tmp/blender/blender -b --python-expr "import bpy; bpy.context.preferences.view.show_splash=False; bpy.ops.wm.save_userpref(); bpy.ops.wm.save_as_mainfile(filepath='/tmp/start.blend')" >/dev/null 2>&1
timeout 1500 xvfb-run -a --server-args="-screen 0 1080x1920x24 -noreset" bash -c "xsetroot -xcf /usr/share/icons/DMZ-White/cursors/left_ptr 32 2>/dev/null; /tmp/blender/blender --gpu-backend opengl -p 0 0 1080 1920 /tmp/start.blend --python commercie/filmpjes/regisseur-30b/proces8.py -- $M /tmp/click_joints_betaald.zip" > /tmp/opname56.log 2>&1
echo KLAAR >> /tmp/opname56.log
