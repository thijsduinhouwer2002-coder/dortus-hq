# Opname hook-variant b2 (Daan #718): als b, plus CJ_N_KLEUR=1 (echte toets N bij het begin van de kleur, zijbalk dicht)
# en een gewone gebruikersmap, zodat er nergens /tmp in beeld staat.
cd /home/claude/dortus-hq
M=/home/maker/Documents/Prints/robot
export CJ_N_KLEUR=1 CJ_DX3=40 LIBGL_ALWAYS_SOFTWARE=1 CJ_PYLIB=/tmp/pylib CJ_BEELD=1 BLENDER_USER_RESOURCES=/tmp/cj BLENDER_USER_CONFIG=/tmp/cj/config BLENDER_USER_EXTENSIONS=/tmp/cj/ext
rm -rf "$M"; mkdir -p "$M"
timeout 1500 xvfb-run -a --server-args="-screen 0 1080x1920x24 -noreset" bash -c "xsetroot -xcf /usr/share/icons/DMZ-White/cursors/left_ptr 32 2>/dev/null; /tmp/blender/blender --gpu-backend opengl -p 0 0 1080 1920 /tmp/start.blend --python commercie/filmpjes/regisseur-30b/proces8.py -- $M /tmp/click_joints_betaald.zip" > /tmp/opname.log 2>&1
echo KLAAR >> /tmp/opname.log
# montage: python3 commercie/filmpjes/regisseur-44/hook_v8c.py $M marketing/wachtrij/2026-11-28-yt-short-pro-sale-v8c-geluid.mp4 uit.mp4
