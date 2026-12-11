#!/usr/bin/env bash
# Demostraat (11 dec 2026): model van een klant naar drie beelden en een gewrichtenlijst met Click Joints Pro.
#   bash levering/pro_demo.sh <model.fbx|.glb|.vrm|.blend> <uitmap> [hoogte_mm, standaard 300]
# Blender: $BLENDER (5.2 aangeraden). Pro: $PRO_ZIP (de winkelzip, staat bij Thijs in dortus-uitgaven).
# Uit: <uitmap>/01-front.png, 02-exploded.png, 03-joints.png, joints.txt, uitslag.json, figuur.blend, demo.log.
# Geen klantbestanden in de repo: zet <uitmap> buiten de repo (dortus-uitgaven/klanten/<voornaam>/) en wis het model na het antwoord.
set -euo pipefail
[ $# -ge 2 ] || { echo "gebruik: $0 <model> <uitmap> [hoogte_mm]"; exit 2; }
model="$(realpath "$1")"; uit="$(mkdir -p "$2" && realpath "$2")"; hoogte="${3:-300}"
hier="$(cd "$(dirname "$0")" && pwd)"
: "${BLENDER:?zet BLENDER op blender(.exe), liefst 5.2}"
: "${PRO_ZIP:?zet PRO_ZIP op de zip van Click Joints Pro}"
d="$(mktemp -d)"  # lege Blender-instellingen: Pro van deze zip, niets anders
trap 'rm -rf "$d"' EXIT
log=demo.log; [ "$(basename "$model")" = figuur.blend ] && log=demo-beelden.log  # alleen beelden opnieuw: log van de echte run blijft
BLENDER_USER_RESOURCES="$d" BLENDER_USER_CONFIG="$d/config" BLENDER_USER_EXTENSIONS="$d/extensions" \
  "$BLENDER" -b --factory-startup --python "$hier/pro_demo.py" -- "$PRO_ZIP" "$model" "$hoogte" "$uit" \
  2>&1 | tee "$uit/$log" | grep --line-buffered "\[cj-demo\]\|Error\|Traceback" || true
grep -q "\[cj-demo\] KLAAR" "$uit/$log" || { echo "MISLUKT: zie $uit/$log"; exit 1; }
echo "DEMO $uit"
