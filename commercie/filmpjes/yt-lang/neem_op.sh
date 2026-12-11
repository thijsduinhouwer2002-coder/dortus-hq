#!/usr/bin/env bash
# Opname yt-lang (11 dec 2026, naar regisseur-71/neem_op.sh): lange tutorial, liggend 1920x1080, echte Blender 5.3.0
# met interface onder Xvfb. Twee sessies op één tijdlijn: eerst de gratis Click Joints (CJ_DEEL=gratis, tot zin 12),
# dan een nieuwe Blender met Click Joints Pro 1.2.21 op AvatarSample_D (CJ_DEEL=pro); voeg.py plakt ze aan elkaar.
#   bash neem_op.sh <opnamemap> <pro.zip> <gratis.zip> <tijden.json>
# Vooraf: /home/maker/Documents/VRoid/AvatarSample_D.glb (de .vrm uit avatarsample_d_0.zip, hernoemd) en
# /home/maker/Documents/VRoid/avatar.blend (lege start, zonder welkomstvenster), zodat het importvenster daar opent.
set -u
HIER="$(cd "$(dirname "$0")" && pwd)"
M=${1:?opnamemap}; ZIP=${2:?pro-zip}; GRATIS=${3:?gratis-zip}; T=${4:?tijden.json}
export LIBGL_ALWAYS_SOFTWARE=1 CJ_PYLIB=${CJ_PYLIB:-/tmp/pylib} CC_TIJDEN="$T"
B=${BLENDER:-/tmp/blender/blender}
: > "$M.log"
for DEEL in gratis pro; do
  U=/tmp/ytlanguser-$DEEL; rm -rf "$M-$DEEL" "$U"; mkdir -p "$M-$DEEL" "$U"
  export CJ_DEEL=$DEEL BLENDER_USER_RESOURCES=$U BLENDER_USER_CONFIG=$U/config BLENDER_USER_EXTENSIONS=$U/ext
  $B -b --python-expr "import bpy; bpy.context.preferences.view.show_splash=False; bpy.ops.wm.save_userpref()" >/dev/null 2>&1
  echo "=== sessie $DEEL" >> "$M.log"
  timeout ${CJ_TIMEOUT:-3000} xvfb-run -a --server-args="-screen 0 1920x1080x24 -noreset" bash -c "xsetroot -xcf /usr/share/icons/DMZ-White/cursors/left_ptr 32 2>/dev/null; $B --gpu-backend opengl -p 0 0 1920 1080 /home/maker/Documents/VRoid/avatar.blend --python $HIER/lang.py -- $M-$DEEL $ZIP /home/maker/Documents/VRoid/AvatarSample_D.glb $GRATIS" >> "$M.log" 2>&1
  echo "KLAAR $DEEL $?" >> "$M.log"
done
python3 "$HIER/voeg.py" "$M-gratis" "$M-pro" "$T" "$M" >> "$M.log" 2>&1
echo "KLAAR voeg $?" >> "$M.log"
