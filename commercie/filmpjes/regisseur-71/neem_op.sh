#!/usr/bin/env bash
# Opname regisseur-71 (#1075): lange video, liggend 1920x1080, echte Blender 5.3.0 met interface onder Xvfb, Pro 1.2.16.
#   bash neem_op.sh <opnamemap> <pro.zip> [<tijden.json>]     (CJ_STOP=<deel> stopt eerder, voor een proef)
# Vooraf: /home/maker/Documents/VRoid/AvatarSample_D.glb (de .vrm uit avatarsample_d_0.zip, hernoemd) en
# /home/maker/Documents/VRoid/avatar.blend (lege start, zonder welkomstvenster), zodat het importvenster daar opent.
set -u
HIER="$(cd "$(dirname "$0")" && pwd)"
M=${1:?opnamemap}; ZIP=${2:?pro-zip}; T=${3:-}
U=${CJ_USER:-/tmp/r71user}
rm -rf "$M" "$U"; mkdir -p "$M" "$U"
export LIBGL_ALWAYS_SOFTWARE=1 CJ_PYLIB=${CJ_PYLIB:-/tmp/pylib} BLENDER_USER_RESOURCES=$U BLENDER_USER_CONFIG=$U/config BLENDER_USER_EXTENSIONS=$U/ext
[ -n "$T" ] && export CC_TIJDEN="$T"
B=${BLENDER:-/tmp/blender/blender}
$B -b --python-expr "import bpy; bpy.context.preferences.view.show_splash=False; bpy.ops.wm.save_userpref()" >/dev/null 2>&1
timeout ${CJ_TIMEOUT:-3000} xvfb-run -a --server-args="-screen 0 1920x1080x24 -noreset" bash -c "xsetroot -xcf /usr/share/icons/DMZ-White/cursors/left_ptr 32 2>/dev/null; $B --gpu-backend opengl -p 0 0 1920 1080 /home/maker/Documents/VRoid/avatar.blend --python $HIER/avatar_lang.py -- $M $ZIP /home/maker/Documents/VRoid/AvatarSample_D.glb" > "$M.log" 2>&1
echo "KLAAR $?" >> "$M.log"
