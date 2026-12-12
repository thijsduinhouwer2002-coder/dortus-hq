#!/usr/bin/env bash
# Sneeuwbal (12 dec 2026): model van een klant naar één deelbaar beeld (1080 x 1350) en een draaiclip met Click Joints Pro.
#   bash sneeuwbal/figuur_beeld.sh <model.vrm|.fbx|.glb|.blend> <uitmap> [hoogte_mm, standaard 300]
# Blender: $BLENDER (5.3). Pro: $PRO_ZIP (de winkelzip, staat in dortus-uitgaven).
# Uit: <uitmap>/figuur-1080x1350.png, figuur-draai.mp4, overgeslagen.txt, uitslag.json, figuur.blend, beeld.log.
# Geen klantbestanden in de repo: <uitmap> in dortus-uitgaven/klanten/<voornaam>/, en wis het model na het antwoord.
set -euo pipefail
[ $# -ge 2 ] || { echo "gebruik: $0 <model> <uitmap> [hoogte_mm]"; exit 2; }
model="$(realpath "$1")"; uit="$(mkdir -p "$2" && realpath "$2")"; hoogte="${3:-300}"
hier="$(cd "$(dirname "$0")" && pwd)"
: "${BLENDER:?zet BLENDER op blender(.exe) 5.3}"
: "${PRO_ZIP:?zet PRO_ZIP op de zip van Click Joints Pro}"
d="$(mktemp -d)"  # lege Blender-instellingen: Pro van deze zip, niets anders
trap 'rm -rf "$d"' EXIT
BLENDER_USER_RESOURCES="$d" BLENDER_USER_CONFIG="$d/config" BLENDER_USER_EXTENSIONS="$d/extensions" \
  "$BLENDER" -b --factory-startup --python "$hier/figuur_beeld.py" -- "$PRO_ZIP" "$model" "$uit" "$hoogte" \
  2>&1 | tee "$uit/beeld.log" | grep --line-buffered "\[cj-demo\]\|Error\|Traceback" || true
cat "$uit/overgeslagen.txt" 2>/dev/null || true
if grep -q "\[cj-demo\] GEEN DEELBEELD" "$uit/beeld.log"; then
  grep -a "\[cj-demo\] GEEN DEELBEELD" "$uit/beeld.log" | sed 's/^\[cj-demo\] //'
  echo "Het beeld $uit/alleen-intern-niet-sturen.png is alleen om zelf te kijken."
  exit 3
fi
grep -q "\[cj-demo\] KLAAR" "$uit/beeld.log" || { echo "MISLUKT: zie $uit/beeld.log"; exit 1; }
echo "BEELD $uit/figuur-1080x1350.png (eerst zelf bekijken, dan keuren)"
