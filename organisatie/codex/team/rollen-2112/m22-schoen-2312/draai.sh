#!/usr/bin/env bash
# M22: alle figuren na elkaar, een Blender tegelijk, daarna het oordeel.
# Gebruik: bash draai.sh [5.3.0|4.2.23] [model ...]
# Elke run krijgt een eigen map met tijdstempel, zo telt nooit een oude uitslag mee.
set -u
V=${1:-5.3.0}; shift || true
HIER=$(cd "$(dirname "$0")" && (pwd -W 2>/dev/null || pwd))
BLENDER=${BLENDER:-C:/Users/thijs/Tools/blender/blender-$V-windows-x64/blender.exe}
MODELLEN=${MODELLEN:-C:/Users/thijs/Projects/dortus-uitgaven/click-bind-modellen}
UIT=${UIT:-$HIER/uit-$V-$(date +%d%m-%H%M%S)}
LIJST=${*:-"D.glb E.glb F.glb Knight.glb mix/Xbot.glb mix/Michelle.glb Fox.glb"}
if tasklist 2>/dev/null | grep -qi '^blender.exe'; then echo "Er draait al een Blender. Eerst wachten."; exit 3; fi
mkdir -p "$UIT"
for m in $LIJST; do
  n=$(basename "${m%.*}")
  "$BLENDER" -b --factory-startup --python-exit-code 1 -P "$HIER/schoen_vloer.py" -- "$MODELLEN/$m" "$UIT" ${HEUR:+heur=$HEUR} > "$UIT/$n.log" 2>&1
  rc=$?
  grep "^CB_M22" "$UIT/$n.log" || { echo "FOUT $n rc=$rc"; grep -E "Error|Traceback" "$UIT/$n.log" | head -5; }
done
PY=$(ls -d "$(dirname "$BLENDER")"/*/python/bin/python.exe | head -1)
echo "Uitvoer: $UIT"
"$PY" -X utf8 "$HIER/oordeel.py" "$UIT"
