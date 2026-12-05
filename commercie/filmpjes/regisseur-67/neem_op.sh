#!/usr/bin/env bash
# Opname regisseur-67 (#864): Pro-Short VRoid-avatar (AvatarSample_D, CC0) naar beweegbare figuur. Was 66: hond knie.
# linkerknie tot de stop uit de rig en rood voorbij, kleur hout en messing, pose. Zoals regisseur-62 zonder enkels.
# Echte Blender 5.3.0 met interface onder Xvfb 1080x1920, Click Joints Pro van main.   bash neem_op.sh [map]
cd /home/claude/dortus-hq
export CJ_DX4=${CJ_DX4:--160}  # r6 (Daan #912 M2): laatste draai van opzij, ellebogen en knie lezen, heupnaad niet frontaal
M=${1:-/home/maker/Documents/Prints/avatar}
export CJ_VULLING=${CJ_VULLING:-0.55} CJ_FIGUUR=vroid CJ_MIDDEN_Z=${CJ_MIDDEN_Z:-175} CJ_ZICHT=${CJ_ZICHT:--40} CJ_POSE=${CJ_POSE:-avatar} CJ_NAAM=${CJ_NAAM:-Avatar} CJ8_KNIE="${CJ8_KNIE:-Left knee}" CJ8_FIJN=${CJ8_FIJN:-1} CJ8_STAP=${CJ8_STAP:-9} CJ8_TERUG=${CJ8_TERUG:-22} CJ8_SX=${CJ8_SX:--28} CJ_N_KLEUR=1 CJ_DX2=${CJ_DX2:--310} CJ_PAN=${CJ_PAN:--150} CJ_VROID_KNIEGRENS=${CJ_VROID_KNIEGRENS:-0} CJ_DX3=${CJ_DX3:-170} CJ_DX4=${CJ_DX4:-40} CJ8_KLIK_MEDIAAN=1 CJ8_EXPL_RONDE=${CJ8_EXPL_RONDE:-260} CJ8_EXPL_DUUR=${CJ8_EXPL_DUUR:-1.7} CJ8_ROOD_TIKS=${CJ8_ROOD_TIKS:-27} LIBGL_ALWAYS_SOFTWARE=1 CJ_PYLIB=/tmp/pylib CJ_BEELD=1 BLENDER_USER_RESOURCES=/tmp/cj BLENDER_USER_CONFIG=/tmp/cj/config BLENDER_USER_EXTENSIONS=/tmp/cj/ext
rm -rf "$M" /tmp/cj; mkdir -p "$M"
[ -f /tmp/start.blend ] || /tmp/blender/blender -b --python-expr "import bpy; bpy.context.preferences.view.show_splash=False; bpy.ops.wm.save_userpref(); bpy.ops.wm.save_as_mainfile(filepath='/tmp/start.blend')" >/dev/null 2>&1
timeout 1500 xvfb-run -a --server-args="-screen 0 1080x1920x24 -noreset" bash -c "xsetroot -xcf /usr/share/icons/DMZ-White/cursors/left_ptr 32 2>/dev/null; /tmp/blender/blender --gpu-backend opengl -p 0 0 1080 1920 /tmp/start.blend --python commercie/filmpjes/regisseur-30b/proces8.py -- $M /tmp/click_joints_betaald.zip" > /tmp/opname67.log 2>&1
echo KLAAR >> /tmp/opname67.log
