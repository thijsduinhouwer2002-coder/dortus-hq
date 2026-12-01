# Opname hook-variant c2 (Daan #724): als neem_op.sh, plus de knie van opzij (rechterknie, weergave na Exploded view
# maar 20 px verder gesleept in plaats van -300, dus ±80 graden gedraaid ten opzichte van voren) en het mesh heet Robot.
cd /home/claude/dortus-hq
M=/home/maker/Documents/Prints/robot
export CJ_N_KLEUR=1 CJ_DX2=${CJ_DX2:-20} CJ_DX3=${CJ_DX3:--280} CJ8_KNIE="${CJ8_KNIE:-Right knee}" CJ_NAAM=Robot
export LIBGL_ALWAYS_SOFTWARE=1 CJ_PYLIB=/tmp/pylib CJ_BEELD=1 BLENDER_USER_RESOURCES=/tmp/cj BLENDER_USER_CONFIG=/tmp/cj/config BLENDER_USER_EXTENSIONS=/tmp/cj/ext
rm -rf "$M" /tmp/cj; mkdir -p "$M"
timeout 1500 xvfb-run -a --server-args="-screen 0 1080x1920x24 -noreset" bash -c "xsetroot -xcf /usr/share/icons/DMZ-White/cursors/left_ptr 32 2>/dev/null; /tmp/blender/blender --gpu-backend opengl -p 0 0 1080 1920 /tmp/start.blend --python commercie/filmpjes/regisseur-30b/proces8.py -- $M /tmp/click_joints_betaald.zip" > /tmp/opname.log 2>&1
echo KLAAR >> /tmp/opname.log
