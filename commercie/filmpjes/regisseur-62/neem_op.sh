#!/usr/bin/env bash
# Opname regisseur-62 (Pro-Short enkels): echte klik op 'More bones (ankles too)' (CJ8_KNOP, nieuw in regisseur-30b/verloop8.py),
# delen uit elkaar (zoals 60/61), dan de linkerenkel tot de stop en rood voorbij (CJ8_KNIE Left ankle, CJ8_FIJN 1 zodat hij op de stop blijft).
# zodat de film anders is dan 60. CJ_DX2 -680 = -420 (56) - 260 (extra draai tijdens Exploded view).
# r2 (Daan #831): CJ8_ENKEL_POSE buigt de rechterenkel 40 graden in de pose, CJ_DX3 -120 eindigt de weergave van opzij (-90,8 graden).
# Echte Blender 5.3.0 met interface onder Xvfb 1080x1920, Click Joints Pro van main.   bash neem_op.sh [map]
cd /home/claude/dortus-hq
M=${1:-/home/maker/Documents/Prints/robot}
export CJ8_ENKEL_POSE="${CJ8_ENKEL_POSE:-Right ankle:40}" CJ_NAAM=${CJ_NAAM:-Robot} CJ8_KNOP="${CJ8_KNOP:-More bones}" CJ8_KNIE="${CJ8_KNIE:-Left ankle}" CJ8_FIJN=${CJ8_FIJN:-1} CJ8_STAP=${CJ8_STAP:-9} CJ8_TERUG=${CJ8_TERUG:-22} CJ8_SX=${CJ8_SX:--28} CJ_N_KLEUR=1 CJ_DX2=${CJ_DX2:--680} CJ_DX3=${CJ_DX3:--120} CJ_PAN=${CJ_PAN:-140} CJ8_EXPL_RONDE=${CJ8_EXPL_RONDE:-260} CJ8_EXPL_DUUR=${CJ8_EXPL_DUUR:-1.7} CJ8_ROOD_TIKS=${CJ8_ROOD_TIKS:-27} LIBGL_ALWAYS_SOFTWARE=1 CJ_PYLIB=/tmp/pylib CJ_BEELD=1 BLENDER_USER_RESOURCES=/tmp/cj BLENDER_USER_CONFIG=/tmp/cj/config BLENDER_USER_EXTENSIONS=/tmp/cj/ext
rm -rf "$M" /tmp/cj; mkdir -p "$M"
[ -f /tmp/start.blend ] || /tmp/blender/blender -b --python-expr "import bpy; bpy.context.preferences.view.show_splash=False; bpy.ops.wm.save_userpref(); bpy.ops.wm.save_as_mainfile(filepath='/tmp/start.blend')" >/dev/null 2>&1
timeout 1500 xvfb-run -a --server-args="-screen 0 1080x1920x24 -noreset" bash -c "xsetroot -xcf /usr/share/icons/DMZ-White/cursors/left_ptr 32 2>/dev/null; /tmp/blender/blender --gpu-backend opengl -p 0 0 1080 1920 /tmp/start.blend --python commercie/filmpjes/regisseur-30b/proces8.py -- $M /tmp/click_joints_betaald.zip" > /tmp/opname62.log 2>&1
echo KLAAR >> /tmp/opname62.log
