#!/usr/bin/env bash
# Een schermopname: neem.sh <hoofd|vooraf|installeren> <opnamemap> <pro.zip>
set -u
HIER="$(cd "$(dirname "$0")" && pwd)"; SOORT=$1; M=$2; ZIP=$3
export LIBGL_ALWAYS_SOFTWARE=1 CJ_PYLIB=/tmp/pylib OMP_THREAD_LIMIT=1
U=/tmp/u_$SOORT; mkdir -p "$M" "$U/openbox"; export BLENDER_USER_RESOURCES=$U BLENDER_USER_CONFIG=$U/config BLENDER_USER_EXTENSIONS=$U/ext
B=/tmp/blender/blender; BL=/home/maker/Documents/Robot/robot.blend; S=film.py
$B -b --python-expr "import bpy; bpy.context.preferences.view.show_splash=False; bpy.context.preferences.system.use_online_access=False; bpy.ops.wm.save_userpref()" >/dev/null 2>&1
case $SOORT in hoofd) export CJ_R=1;; vooraf) export CJ_V=1;; installeren) S=inst.py; BL=/home/maker/Downloads/robot.blend;; esac
cat > $U/rc.xml <<X
<?xml version="1.0"?><openbox_config xmlns="http://openbox.org/3.4/rc"><applications><application class="*"><decor>no</decor><focus>yes</focus></application></applications></openbox_config>
X
timeout 4800 xvfb-run -a --server-args="-screen 0 1920x1080x24 -noreset" bash -c "[ $SOORT = installeren ] && (openbox --config-file $U/rc.xml & sleep 2); $B --gpu-backend opengl -p 0 0 1920 1080 $BL --python $HIER/$S -- $M $ZIP geen" > "$M.log" 2>&1
echo "KLAAR $?" >> "$M.log"
