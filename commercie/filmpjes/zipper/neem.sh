#!/usr/bin/env bash
# Een schermopname: neem.sh <opnamemap> <zipper.zip> <banaan|meloen>
set -u
HIER="$(cd "$(dirname "$0")" && pwd)"
export LIBGL_ALWAYS_SOFTWARE=1 CJ_PYLIB=/tmp/pylib OMP_THREAD_LIMIT=1
U=/tmp/u; mkdir -p "$U"; export BLENDER_USER_RESOURCES=$U BLENDER_USER_CONFIG=$U/config BLENDER_USER_EXTENSIONS=$U/ext
B=/tmp/blender/blender
$B -b --python-expr "import bpy; bpy.context.preferences.view.show_splash=False; bpy.context.preferences.system.use_online_access=False; bpy.ops.wm.save_userpref()" >/dev/null 2>&1
timeout 5000 xvfb-run -a --server-args="-screen 0 1920x1080x24 -noreset" $B --gpu-backend opengl -p 0 0 1920 1080 --python "$HIER/opname.py" -- "$1" "$2" "$3" > /tmp/log.txt 2>&1
echo "KLAAR $?" >> /tmp/log.txt
