#!/usr/bin/env bash
# Opnamestraat touch-lang: voert een stappenlijst uit in echte Blender (Xvfb 1920x1080) en neemt op.
#   bash neem_op.sh <stappen.json> <uitmap> [add-on.zip]
# Uit: <uitmap>/beelden/000000.jpg ... (30 fps), film.json (tijden, kliks, muis), log.txt, bij een fout fout.png.
# Uitleg van de stappen staat bovenin opname.py. Vooraf eenmalig (als root):
#   apt-get update; apt-get install -y tesseract-ocr dmz-cursor-theme x11-xserver-utils; pip install --target /tmp/pylib mss python-xlib
# KERNEN=0,1 (standaard) bepaalt welke kernen; FIGUREN is de map die het importvenster opent.
set -u
HIER="$(cd "$(dirname "$0")" && pwd)"
LIJST=$(realpath "${1:?stappen.json}"); UIT=$(realpath -m "${2:?uitmap}"); ZIP=${3:-}
B=${BLENDER:-/tmp/blender/blender}; KERNEN=${KERNEN:-0,1}; FIGUREN=${FIGUREN:-/home/maker/Documents/Characters}
[ -n "$ZIP" ] && ZIP=$(realpath "$ZIP")
AANTAL=$(awk -F, '{print NF}' <<<"$KERNEN")
rm -rf "$UIT/beelden" "$UIT/film.json" "$UIT/fout.png"; mkdir -p "$UIT/beelden" "$FIGUREN"
U=$(mktemp -d /tmp/opname-user.XXXX); trap 'rm -rf "$U"' EXIT
export HOME=/home/maker LIBGL_ALWAYS_SOFTWARE=1 LP_NUM_THREADS=$AANTAL CJ_PYLIB=${CJ_PYLIB:-/tmp/pylib}
export BLENDER_USER_RESOURCES=$U XCURSOR_THEME=DMZ-White XCURSOR_SIZE=${MUISMAAT:-36} XCURSOR_PATH=/usr/share/icons
START="$FIGUREN/start.blend"
# Lege start in de figurenmap: het importvenster opent dan daar, zonder persoonlijke paden. Add-on vast installeren als er een zip is.
taskset -c "$KERNEN" "$B" -b --factory-startup --python-expr "
import bpy
bpy.context.preferences.view.show_splash=False
if '$ZIP': bpy.ops.extensions.package_install_files(filepath='$ZIP', repo='user_default', enable_on_install=True)
bpy.ops.wm.save_userpref(); bpy.ops.wm.save_as_mainfile(filepath='$START', compress=False)" > "$UIT/log.txt" 2>&1
timeout "${MAXTIJD:-3000}" taskset -c "$KERNEN" xvfb-run -a --server-args="-screen 0 1920x1080x24 -noreset" \
  bash -c 'xsetroot -cursor_name left_ptr; exec "$@"' _ \
  "$B" -t "$AANTAL" --gpu-backend opengl -p 0 0 1920 1080 "$START" --python "$HIER/opname.py" -- "$LIJST" "$UIT" >> "$UIT/log.txt" 2>&1
C=$?
grep "\[opname\]" "$UIT/log.txt" | tail -${REGELS:-3}
exit $C
