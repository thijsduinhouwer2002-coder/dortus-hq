#!/usr/bin/env bash
# Opname regisseur-60 (Pro-Short: rig wordt poseerbare print, delen uit elkaar langer in beeld): zoals regisseur-30b v8c (proces8.py), maar de linkerknie van de rig
# heeft een Limit Rotation van 0 tot 90 graden (CJ_KNIE=90 in e2e/proef_mens.py, standaard 120). Echte klik op
# regisseur-60: CJ8_EXPL_RONDE en CJ8_EXPL_DUUR houden Exploded view 1,7 s langer in beeld (netto zelfde draai: CJ_DX2 -310 = -50 - 260); CJ8_ROOD_TIKS 27 houdt rood 0,5 s langer vast (Daan #812 kan).
# Figure from rig: Left knee 0-90 from rig, Right knee mirror; de knie tot de stop en rood voorbij de stop, kleur en pose.
# Echte Blender 5.3.0 met interface onder Xvfb 1080x1920, Click Joints Pro van main.   bash neem_op.sh [map]
cd /home/claude/dortus-hq
M=${1:-/home/maker/Documents/Prints/robot}
export CJ_KNIE=${CJ_KNIE:-120} CJ_NAAM=${CJ_NAAM:-Robot} CJ_N_KLEUR=1 CJ_DX2=${CJ_DX2:--310} CJ8_EXPL_RONDE=${CJ8_EXPL_RONDE:-260} CJ8_EXPL_DUUR=${CJ8_EXPL_DUUR:-1.7} CJ8_ROOD_TIKS=${CJ8_ROOD_TIKS:-27} CJ_DX3=${CJ_DX3:-200} CJ_PAN=${CJ_PAN:-140} CJ8_KNIE="${CJ8_KNIE:-Right knee}" CJ8_FIJN=${CJ8_FIJN:-1} LIBGL_ALWAYS_SOFTWARE=1 CJ_PYLIB=/tmp/pylib CJ_BEELD=1 BLENDER_USER_RESOURCES=/tmp/cj BLENDER_USER_CONFIG=/tmp/cj/config BLENDER_USER_EXTENSIONS=/tmp/cj/ext
rm -rf "$M" /tmp/cj; mkdir -p "$M"
[ -f /tmp/start.blend ] || /tmp/blender/blender -b --python-expr "import bpy; bpy.context.preferences.view.show_splash=False; bpy.ops.wm.save_userpref(); bpy.ops.wm.save_as_mainfile(filepath='/tmp/start.blend')" >/dev/null 2>&1
timeout 1500 xvfb-run -a --server-args="-screen 0 1080x1920x24 -noreset" bash -c "xsetroot -xcf /usr/share/icons/DMZ-White/cursors/left_ptr 32 2>/dev/null; /tmp/blender/blender --gpu-backend opengl -p 0 0 1080 1920 /tmp/start.blend --python commercie/filmpjes/regisseur-30b/proces8.py -- $M /tmp/click_joints_betaald.zip" > /tmp/opname60.log 2>&1
echo KLAAR >> /tmp/opname60.log
