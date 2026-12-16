#!/usr/bin/env bash
# Breedtetest over de modellen van Codex, één Blender tegelijk (weinig geheugen).
# Gebruik: bash breedte.sh <map met modellen> <uitmap> <map met click_bind_v01> [delen=AUTO] [model ...]
set -u
MODELLEN=$1; UIT=$2; OUD=$3; OPTIE=${4:-delen=AUTO}; shift 4 || shift $#
BLENDER=${BLENDER:-C:/Users/thijs/Tools/blender/blender-5.3.0-windows-x64/blender.exe}
HIER=$(cd "$(dirname "$0")" && pwd)
LIJST=${*:-"D.glb E.glb F.glb Knight.glb Mage.glb Rogue.glb Barbarian.fbx Skeleton_Mage.glb Skeleton_Warrior.glb CesiumMan.glb RiggedFigure.glb"}
mkdir -p "$UIT"
for m in $LIJST; do
  "$BLENDER" -b --factory-startup -P "$HIER/breedte.py" -- "$MODELLEN/$m" "$UIT" "$OUD" "$OPTIE" > "$UIT/${m%.*}.log" 2>&1
  grep -q CB_BREEDTE "$UIT/${m%.*}.log" && echo "KLAAR $m" || { echo "FOUT $m"; grep -E "Error|Traceback" "$UIT/${m%.*}.log" | head -3; }
done
