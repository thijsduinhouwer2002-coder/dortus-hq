#!/usr/bin/env bash
# M49: alle figuren na elkaar, een Blender tegelijk, daarna het oordeel. Uitvoer buiten de openbare repo.
# Gebruik: bash draai.sh [5.3.0|4.2.23] [volledig pad naar model ...]
set -u
V=${1:-5.3.0}; shift || true
HIER=$(cd "$(dirname "$0")" && (pwd -W 2>/dev/null || pwd))
BLENDER=${BLENDER:-C:/Users/thijs/Tools/blender/blender-$V-windows-x64/blender.exe}
U=C:/Users/thijs/Projects/dortus-uitgaven
C=$U/click-bind-modellen
UIT=${UIT:-$U/winkelset-2212/schoen-samen/$V-$(date +%d%m-%H%M%S)}
[ $# -gt 0 ] || set -- $C/D.glb $C/E.glb $C/F.glb $U/recept-video/avatars/avatar_g.glb $C/Knight.glb $C/mix/Xbot.glb $C/mix/Michelle.glb $C/Fox.glb
if tasklist 2>/dev/null | grep -qi '^blender.exe'; then echo "Er draait al een Blender. Eerst wachten."; exit 3; fi
mkdir -p "$UIT"
for m in "$@"; do
  n=$(basename "${m%.*}")
  "$BLENDER" -b --factory-startup --python-exit-code 1 -P "$HIER/schoen_samen.py" -- "$m" "$UIT" ${HEUR:+heur=$HEUR} > "$UIT/$n.log" 2>&1
  rc=$?
  grep "^CB_M49" "$UIT/$n.log" || { echo "FOUT $n rc=$rc"; grep -E "Error|Traceback" "$UIT/$n.log" | head -5; }
done
PY=$(ls -d "$(dirname "$BLENDER")"/*/python/bin/python.exe | head -1)
echo "Uitvoer: $UIT"
"$PY" -B -X utf8 "$HIER/oordeel.py" "$UIT"
