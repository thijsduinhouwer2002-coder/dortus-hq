#!/usr/bin/env bash
# Opname regisseur-57 (Pro-Short Fit test strip): zoals regisseur-56/neem_op.sh, maar met proces9.py (verloop9.py):
# eerst de echte klik op Fit test: ball, numpad 7, inzoomen met het wiel, 0.25 typen in Clearance, dan Figure from rig,
# Exploded view, kleur en pose. Echte Blender 5.3.0 met interface onder Xvfb 1080x1920, Click Joints Pro van main.
#   bash neem_op.sh [map]
cd /home/claude/dortus-hq
M=${1:-/home/maker/Documents/Prints/robot}
export CJ9_GEEN_KNIE=1 CJ_N_KLEUR=1 CJ_DX2=${CJ_DX2:--300} CJ_DX3=${CJ_DX3:-450} LIBGL_ALWAYS_SOFTWARE=1 CJ_PYLIB=/tmp/pylib CJ_BEELD=1 BLENDER_USER_RESOURCES=/tmp/cj BLENDER_USER_CONFIG=/tmp/cj/config BLENDER_USER_EXTENSIONS=/tmp/cj/ext
rm -rf "$M" /tmp/cj; mkdir -p "$M"
[ -f /tmp/start.blend ] || /tmp/blender/blender -b --python-expr "import bpy; bpy.context.preferences.view.show_splash=False; bpy.ops.wm.save_userpref(); bpy.ops.wm.save_as_mainfile(filepath='/tmp/start.blend')" >/dev/null 2>&1
timeout 1500 xvfb-run -a --server-args="-screen 0 1080x1920x24 -noreset" bash -c "xsetroot -xcf /usr/share/icons/DMZ-White/cursors/left_ptr 32 2>/dev/null; /tmp/blender/blender --gpu-backend opengl -p 0 0 1080 1920 /tmp/start.blend --python commercie/filmpjes/regisseur-57/proces9.py -- $M /tmp/click_joints_betaald.zip" > /tmp/opname57.log 2>&1
echo KLAAR >> /tmp/opname57.log
