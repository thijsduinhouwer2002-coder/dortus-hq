#!/bin/bash
# Kits E en G opnieuw met Pro van main (be7d24276a), werkwijze voorbeeldfiguur.yml (bouw.py -> maak_kit.py), 30 cm.
W=C:/Users/thijs/dortus-lokaal/kits-eg-2026-12-17
B=C:/Users/thijs/tools/blender/blender-5.3.0-windows-x64/blender.exe
SLOT=C:/Users/thijs/dortus-lokaal/blender-slot
while true; do
  while [ -d $SLOT ]; do sleep 2; done
  sleep 20
  mkdir $SLOT 2>/dev/null && break
done
trap 'rmdir $SLOT 2>/dev/null' EXIT
echo "slot $(date -u +%H:%M:%S)"
for L in $*; do
  d=$W/cfg-$L; rm -rf $d $W/w-$L; mkdir -p $d
  V=$(find $W/a -name "AvatarSample_$L.vrm" | head -1)
  BLENDER_USER_RESOURCES=$d BLENDER_USER_CONFIG=$d/config BLENDER_USER_EXTENSIONS=$d/extensions \
    timeout 2700 "$B" -b --factory-startup --python $W/src/ontwerp/voorbeeldfiguur/bron/bouw.py -- $W/pro.zip "$V" 30 $W/w-$L > $W/bouw-$L.txt 2>&1
  echo "$L klaar $? $(date -u +%H:%M:%S)"
done
