# Opname hook-variant e (#704): houten been, echte klik op 115°, echte Bend-schuif tot de stop en voorbij.
cd /home/claude/dortus-hq
M=/home/maker/Documents/Prints/knee
export LIBGL_ALWAYS_SOFTWARE=1 CJ_PYLIB=/tmp/pylib CJ_BEELD=1 BLENDER_USER_RESOURCES=/tmp/cj BLENDER_USER_CONFIG=/tmp/cj/config BLENDER_USER_EXTENSIONS=/tmp/cj/ext
rm -rf "$M" /tmp/cj; mkdir -p "$M"
/tmp/blender/blender -b --python-expr "import bpy; bpy.context.preferences.view.show_splash=False; bpy.ops.wm.save_userpref(); bpy.ops.wm.save_as_mainfile(filepath='/tmp/start.blend')" >/dev/null 2>&1
timeout 1500 xvfb-run -a --server-args="-screen 0 1080x1920x24 -noreset" bash -c "xsetroot -xcf /usr/share/icons/DMZ-White/cursors/left_ptr 32 2>/dev/null; /tmp/blender/blender --gpu-backend opengl -p 0 0 1080 1920 /tmp/start.blend --python commercie/filmpjes/regisseur-44/proces_e.py -- $M /tmp/click_joints_betaald.zip" > /tmp/opname.log 2>&1
echo KLAAR >> /tmp/opname.log
