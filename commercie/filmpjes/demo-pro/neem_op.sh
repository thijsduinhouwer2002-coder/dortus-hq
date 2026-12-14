#!/usr/bin/env bash
# Opname demo-pro (14 dec 2026, naar yt-lang/neem_op.sh): echte Blender 5.3.0 met interface onder Xvfb 1920x1080,
# Click Joints Pro 1.2.25 op AvatarSample_D (CC0). Geen stem.
#   bash neem_op.sh <opnamemap> <pro.zip>
# Vooraf: /home/maker/Documents/VRoid/AvatarSample_D.glb en /home/maker/Documents/VRoid/avatar.blend (lege start);
# de STL's komen in /home/maker/Documents/VRoid/click_joints, en dat laat het bestandsvenster zien.
set -u
HIER="$(cd "$(dirname "$0")" && pwd)"
M=${1:?opnamemap}; ZIP=${2:?pro-zip}
export LIBGL_ALWAYS_SOFTWARE=1 CJ_PYLIB=${CJ_PYLIB:-/tmp/pylib}
B=${BLENDER:-/tmp/blender/blender}
U=/tmp/demouser; rm -rf "$M" "$U" /home/maker/Documents/VRoid/click_joints; mkdir -p "$M" "$U"
export BLENDER_USER_RESOURCES=$U BLENDER_USER_CONFIG=$U/config BLENDER_USER_EXTENSIONS=$U/ext
$B -b --python-expr "import bpy; bpy.context.preferences.view.show_splash=False; bpy.ops.wm.save_userpref()" >/dev/null 2>&1
timeout ${CJ_TIMEOUT:-3000} xvfb-run -a --server-args="-screen 0 1920x1080x24 -noreset" bash -c "$B --gpu-backend opengl -p 0 0 1920 1080 /home/maker/Documents/VRoid/avatar.blend --python $HIER/demo.py -- $M $ZIP /home/maker/Documents/VRoid/AvatarSample_D.glb" > "$M.log" 2>&1
echo "KLAAR $?" >> "$M.log"
