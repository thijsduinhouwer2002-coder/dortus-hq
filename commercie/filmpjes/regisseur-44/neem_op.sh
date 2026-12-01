cd /home/claude/dortus-hq
export CJ_DX3=40 LIBGL_ALWAYS_SOFTWARE=1 CJ_PYLIB=/tmp/pylib CJ_BEELD=1 BLENDER_USER_RESOURCES=/tmp/cj BLENDER_USER_CONFIG=/tmp/cj/config BLENDER_USER_EXTENSIONS=/tmp/cj/ext
rm -rf /tmp/opn; mkdir -p /tmp/opn
timeout 1500 xvfb-run -a --server-args="-screen 0 1080x1920x24 -noreset" bash -c 'xsetroot -xcf /usr/share/icons/DMZ-White/cursors/left_ptr 32 2>/dev/null; /tmp/blender/blender --gpu-backend opengl -p 0 0 1080 1920 /tmp/start.blend --python commercie/filmpjes/regisseur-30b/proces8.py -- /tmp/opn /tmp/click_joints_betaald.zip' > /tmp/opname.log 2>&1
echo KLAAR >> /tmp/opname.log
