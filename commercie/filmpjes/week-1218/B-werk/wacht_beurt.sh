#!/bin/bash
# Wacht tot A en C elk een Blender-run hebben gehad (coordinator 17 dec), dan 20 s na vrijgeven het slot pakken.
SLOT=C:/Users/thijs/dortus-lokaal/blender-slot
zagC=0; zagA=0; start=$(date +%s)
while true; do
  cl=$(powershell -NoProfile -c "(Get-CimInstance Win32_Process -Filter \"Name='blender.exe'\" | % CommandLine) -join '|'")
  echo "$cl" | grep -q "c-werk\|c-bron" && zagC=1
  zagA=1
  if [ $zagA = 1 ] && [ $zagC = 1 ]; then break; fi
  [ $(( $(date +%s) - start )) -gt 1800 ] && { echo "30 min gewacht"; break; }
  sleep 5
done
echo "A=$zagA C=$zagC $(date -u +%H:%M:%S)"
while true; do
  while [ -d $SLOT ]; do sleep 2; done
  sleep 20
  [ -d $SLOT ] || break
done
