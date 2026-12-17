#!/bin/bash
# Eén Blender tegelijk op de HP: eerst het slot pakken, dan één of meer opnames na elkaar.
# Gebruik: bash neem.sh "B1 B2" [proef]
B=C:/Users/thijs/tools/blender/blender-5.3.0-windows-x64/blender.exe
SLOT=C:/Users/thijs/dortus-lokaal/blender-slot
until mkdir $SLOT 2>/dev/null; do sleep 2; done
trap 'rmdir $SLOT' EXIT
for n in $1; do
  W=C:/Users/thijs/dortus-lokaal/week-1218/b/$n
  rm -rf $W/${2:-beelden}
  timeout 480 "$B" --factory-startup --python "$(dirname "$0")/neem_b.py" -- $n $W $2 > $W/neem.log 2>&1
  echo "$n: $(ls $W/${2:-beelden} 2>/dev/null | grep -c png) beelden"
  grep -E "Error|Traceback" -A4 $W/neem.log | head -12
done
