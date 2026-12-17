#!/bin/bash
# Eén keer het slot, dan een reeks opnames: bash keten.sh "B6:proef B7:proef B1 B2"
B=C:/Users/thijs/tools/blender/blender-5.3.0-windows-x64/blender.exe
SLOT=C:/Users/thijs/dortus-lokaal/blender-slot
until mkdir $SLOT 2>/dev/null; do sleep 1; done
trap 'rmdir $SLOT' EXIT
echo "slot $(date -u +%H:%M:%S)"
for item in $1; do
  n=${item%%:*}; m=${item#*:}; [ "$m" = "$item" ] && m=""
  W=C:/Users/thijs/dortus-lokaal/week-1218/b/$n
  rm -rf $W/${m:-beelden}
  timeout 200 "$B" --factory-startup --enable-event-simulate --python "$(dirname "$0")/neem_b.py" -- $n $W $m > $W/neem-${m:-vol}.log 2>&1
  echo "$n ${m:-vol}: $(ls $W/${m:-beelden} 2>/dev/null | grep -c png) beelden $(date -u +%H:%M:%S)"
  grep -E "Error|Traceback" -A6 $W/neem-${m:-vol}.log | head -14
done
