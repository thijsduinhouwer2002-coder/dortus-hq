#!/usr/bin/env bash
# bash neem_op.sh <uitmap> <pro.zip> <AvatarSample_D.glb>   echte Blender met venster onder Xvfb, 1920x1080 (vorm van x81-clip-pro/neem_op.sh)
# Het logboek komt naast de uitmap (<uitmap>.log), nooit erin: alleen beelden en gids.json gaan verder.
set -u
HIER="$(cd "$(dirname "$0")" && pwd)"; M=${1:?uitmap}; ZIP=${2:?zip}; GLB=${3:?glb}; B=${BLENDER:-/tmp/blender/blender}; U=/tmp/x89-gebruiker
rm -rf "$U" /tmp/x89-thuis; mkdir -p "$M" "$U" /tmp/x89-thuis; cp "$GLB" /tmp/x89-thuis/AvatarSample_D.glb
export HOME=/tmp/x89-thuis LIBGL_ALWAYS_SOFTWARE=1 CJ_PYLIB=${CJ_PYLIB:-/tmp/pylib} BLENDER_USER_RESOURCES=$U BLENDER_USER_CONFIG=$U/config BLENDER_USER_EXTENSIONS=$U/ext
"$B" -b --python-exit-code 1 --python "$HIER/voorbereid.py" -- "$ZIP" > "$M.voor.log" 2>&1 && grep -q "Pro aan: True" "$M.voor.log" || { grep -v '^    ' "$M.voor.log" | tail -15; echo "FOUT: Pro niet geinstalleerd"; exit 1; }
timeout "${MAXTIJD:-9000}" xvfb-run -a --server-args="-screen 0 1920x1080x24 -noreset" "$B" --gpu-backend opengl -p 0 0 1920 1080 --python "$HIER/proef.py" -- "$M" "$ZIP" /tmp/x89-thuis/AvatarSample_D.glb > "$M.log" 2>&1
echo "blender klaar, code $?"; rm -f "$M"/ocr_*.pgm; [ -s "$M/gids.json" ]
