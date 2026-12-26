#!/usr/bin/env bash
# bash neem_op.sh <uitmap> <pro.zip> <avatar.glb>   echte Blender met venster onder Xvfb, 1920x1080 (naar commercie/filmpjes/demo-pro/neem_op.sh)
set -u
HIER="$(cd "$(dirname "$0")" && pwd)"; M=${1:?uitmap}; ZIP=${2:?zip}; GLB=${3:?glb}; B=${BLENDER:-/tmp/blender/blender}; U=/tmp/x81-gebruiker
rm -rf "$U"; mkdir -p "$M" "$U"; export LIBGL_ALWAYS_SOFTWARE=1 CJ_PYLIB=${CJ_PYLIB:-/tmp/pylib} BLENDER_USER_RESOURCES=$U BLENDER_USER_CONFIG=$U/config BLENDER_USER_EXTENSIONS=$U/ext
$B -b --python-expr "import bpy; bpy.context.preferences.view.show_splash=False; bpy.ops.wm.save_userpref(); [bpy.data.objects.remove(o) for o in list(bpy.data.objects)]; bpy.ops.wm.save_as_mainfile(filepath='$U/avatar.blend')" > /dev/null 2>&1
timeout "${MAXTIJD:-9000}" xvfb-run -a --server-args="-screen 0 1920x1080x24 -noreset" "$B" --gpu-backend opengl -p 0 0 1920 1080 "$U/avatar.blend" --python "$HIER/opname.py" -- "$M" "$ZIP" "$GLB" > "$M.log" 2>&1
echo "blender klaar, code $?"; rm -f "$M"/ocr_*.pgm; [ -s "$M/film.json" ]
