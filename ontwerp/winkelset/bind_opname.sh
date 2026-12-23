#!/bin/bash
# Bindfilm: VRoid D, Automatic Weights faalt, een klik op Bind to rig, arm, vingers en knie bewegen mee.
#   BEELDEN=6 bash ontwerp/winkelset/bind_opname.sh liggend    snelle proef: alle scenes, weinig beelden. EERST DIT, en het blad bekijken
#   BEELDEN=6 bash ontwerp/winkelset/bind_opname.sh staand     zelfde voor de Short
#   bash ontwerp/winkelset/bind_opname.sh liggend              1920x1080, 15 s, voor de winkelpagina
#   bash ontwerp/winkelset/bind_opname.sh staand               1080x1920, 28 s, Short met de vraag van script A
#   RUW=<map ruw> bash ontwerp/winkelset/bind_opname.sh liggend     alleen opnieuw knippen uit een bestaande opname, zonder Blender
# KNIPPEN=ander.json kiest een andere knippenlijst. ZIP=<zip> CB_VERSIE=0.2.4 neemt op met een andere versie van Click Bind.
# Muis en toetsenbord blijven vrij, het scherm mag niet vergrendeld zijn. Overschrijft niets; elke keer een nieuwe map in winkelset-2212/bindfilm.
M=$1; HIER="$(cd "$(dirname "$0")" && pwd -W)"
case $M in
  liggend) V=1920x1080; O="--window-fullscreen";;
  staand) V=1080x1920; O="--window-geometry 400 0 1080 1000";;
  *) echo "liggend of staand"; exit 2;;
esac
B=C:/Users/thijs/tools/blender/blender-5.3.0-windows-x64/blender.exe
U=C:/Users/thijs/Projects/dortus-uitgaven; A=$U/winkelset-2212/bindfilm; GLB=${GLB:-$U/click-bind-modellen/D.glb}
Z=${ZIP:-C:/Users/thijs/Projects/dortus-hq/producten/bind-to-rig/dist/click_bind-0.2.3.zip}
KNIPPEN=${KNIPPEN:-$HIER/bind_knippen_$M.json}
export BEELDEN=${BEELDEN:-60} CB_VERSIE=${CB_VERSIE:-0.2.3} BLENDER_USER_RESOURCES=$A/bl_bind PYTHONUTF8=1
for f in "$B" "$Z" "$GLB" "$KNIPPEN"; do [ -f "$f" ] || { echo "ontbreekt: $f"; exit 2; }; done
UIT=$A/$M-$(date +%d%m-%H%M%S); R=${RUW:-$UIT/ruw}
if [ -z "$RUW" ]; then
  if tasklist //fi "imagename eq blender.exe" | grep -qi blender.exe; then echo "Er draait al een Blender. Wacht tot die klaar is."; exit 3; fi
  SLOT=C:/Users/thijs/dortus-lokaal/blender-slot
  mkdir "$SLOT" 2>/dev/null || { echo "Blender-slot is bezet: $SLOT"; exit 3; }
  trap 'rmdir "$SLOT" 2>/dev/null' EXIT
  mkdir -p "$UIT" "$BLENDER_USER_RESOURCES"
  VENSTER=$V timeout 2400 "$B" --factory-startup $O --enable-event-simulate --python "$HIER/bind_opname.py" -- bind "$Z" "$GLB" "$R" > "$UIT/blender.log" 2>&1
  grep -aE "\[opname6\]|Bone Heat|Error|Traceback" "$UIT/blender.log" | cut -c1-240 | tail -60
  grep -qa "HOOG MISLUKT" "$UIT/blender.log" && { echo "Het hoge venster lukt hier niet. Staat het scherm aan en is het niet vergrendeld?"; exit 4; }
  grep -qa "\[opname6\] KLAAR" "$UIT/blender.log" || { echo "MISLUKT, zie $UIT/blender.log"; exit 5; }
fi
mkdir -p "$UIT"
python "$HIER/bind_opname.py" film "$R" "$KNIPPEN" "$UIT/bind-$M.mp4" && echo "FILM: $UIT/bind-$M.mp4"
