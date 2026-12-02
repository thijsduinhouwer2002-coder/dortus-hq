#!/usr/bin/env bash
# Opname regisseur-52: Blender 5.3.0 met interface onder Xvfb 1080x1920, schoon profiel, Click Joints echt via Get Extensions.
# Figuur: de houten tekenpop van Dortus als STL (prep50.py), weergave schuin van opzij (CJ_B_DRAAI).
cd /home/claude/dortus-hq
M=${1:-/tmp/r52/opn}
export LIBGL_ALWAYS_SOFTWARE=1 CJ_PYLIB=/tmp/pylib CJ_MID_Z=110 CJ_GROOT=${CJ_GROOT:-300} CJ_B_DRAAI=${CJ_B_DRAAI:-72} CJ_B_Z=${CJ_B_Z:-112} CJ_B_AFSTAND=${CJ_B_AFSTAND:-300} BLENDER_USER_RESOURCES=/tmp/cc52 BLENDER_USER_CONFIG=/tmp/cc52/config BLENDER_USER_EXTENSIONS=/tmp/cc52/ext
rm -rf "$M" /tmp/cc52 /home/max/Documents/mannequin; mkdir -p "$M" /home/max/Documents/mannequin
/tmp/blender/blender -b --python-expr "import bpy; bpy.context.preferences.view.show_splash=False; bpy.context.preferences.system.use_online_access=True; bpy.ops.wm.save_userpref(); bpy.ops.wm.save_as_mainfile(filepath='/home/max/Documents/mannequin/mannequin.blend')" >/dev/null 2>&1
timeout 1500 xvfb-run -a --server-args="-screen 0 1080x1920x24 -noreset" /tmp/blender/blender --gpu-backend opengl -p 0 0 1080 1920 /home/max/Documents/mannequin/mannequin.blend --python commercie/filmpjes/regisseur-52/stl52.py -- "$M" - /tmp/r52/mannequin.stl > "$M.log" 2>&1
echo KLAAR >> "$M.log"
