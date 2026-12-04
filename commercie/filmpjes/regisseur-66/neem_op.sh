#!/usr/bin/env bash
# Opname regisseur-66: Pro-Short HOND KNIE (rechterachterknie van opzij, stop 110 uit de rig, pose hond_knie). Was 65: hond elleboog. Was 64: Pro-Short tekenpop ELLEBOOG van opzij (zoals 63 r2, rechterelleboog 0-140 uit de rig, pose met gebogen elleboog). Was 63: Pro-Short houten tekenpop): echte klik Figure from rig op de tekenpop (CJ_FIGUUR=tekenpop), Exploded view,
# linkerknie tot de stop uit de rig en rood voorbij, kleur hout en messing, pose. Zoals regisseur-62 zonder enkels.
# Echte Blender 5.3.0 met interface onder Xvfb 1080x1920, Click Joints Pro van main.   bash neem_op.sh [map]
cd /home/claude/dortus-hq
M=${1:-/home/maker/Documents/Prints/dog}
export CJ_VULLING=${CJ_VULLING:-0.55} CJ_FIGUUR=hond CJ_POSE=${CJ_POSE:-hond_knie} CJ_NAAM=${CJ_NAAM:-Dog} CJ8_KNIE="${CJ8_KNIE:-Right knee}" CJ8_FIJN=${CJ8_FIJN:-1} CJ8_STAP=${CJ8_STAP:-9} CJ8_TERUG=${CJ8_TERUG:-22} CJ8_SX=${CJ8_SX:--28} CJ_N_KLEUR=1 CJ_STOP_KNIE=${CJ_STOP_KNIE:-110} CJ_DX2=${CJ_DX2:--310} CJ_DX3=${CJ_DX3:--260} CJ_PAN=${CJ_PAN:-300} CJ8_EXPL_RONDE=${CJ8_EXPL_RONDE:-260} CJ8_EXPL_DUUR=${CJ8_EXPL_DUUR:-1.7} CJ8_ROOD_TIKS=${CJ8_ROOD_TIKS:-27} LIBGL_ALWAYS_SOFTWARE=1 CJ_PYLIB=/tmp/pylib CJ_BEELD=1 BLENDER_USER_RESOURCES=/tmp/cj BLENDER_USER_CONFIG=/tmp/cj/config BLENDER_USER_EXTENSIONS=/tmp/cj/ext
rm -rf "$M" /tmp/cj; mkdir -p "$M"
[ -f /tmp/start.blend ] || /tmp/blender/blender -b --python-expr "import bpy; bpy.context.preferences.view.show_splash=False; bpy.ops.wm.save_userpref(); bpy.ops.wm.save_as_mainfile(filepath='/tmp/start.blend')" >/dev/null 2>&1
timeout 1500 xvfb-run -a --server-args="-screen 0 1080x1920x24 -noreset" bash -c "xsetroot -xcf /usr/share/icons/DMZ-White/cursors/left_ptr 32 2>/dev/null; /tmp/blender/blender --gpu-backend opengl -p 0 0 1080 1920 /tmp/start.blend --python commercie/filmpjes/regisseur-30b/proces8.py -- $M /tmp/click_joints_betaald.zip" > /tmp/opname66.log 2>&1
echo KLAAR >> /tmp/opname66.log
