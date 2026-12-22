#!/bin/bash
# Short A: de schermopnames van stap 1 tot 4 (VRoid G, echte Pro 1.2.30). Een voor een draaien, in deze volgorde:
#   BEELDEN=10 bash ontwerp/winkelset/short_a.sh buigen   snelle proef op het al gesneden figuur (figuren/vroid-g.blend), ongeveer 4 min (GOK)
#   bash ontwerp/winkelset/short_a.sh begin               import, gezicht, Check mesh, Make watertight, ongeveer 6 min (GOK)
#   bash ontwerp/winkelset/short_a.sh knop                echte klik op Figure from rig, 15 tot 30 min (GOK; de robot rekende op 22 dec 600 s)
#   bash ontwerp/winkelset/short_a.sh buigen              buigen en Exploded view op de uitkomst van `knop`, ongeveer 7 min (GOK)
# `alles` doet begin, knop en buigen achter elkaar. Daarna short_a_plank.py en short_a_montage.sh.
# Muis en toetsenbord blijven vrij, het scherm mag niet vergrendeld zijn. Overschrijft niets; elke keer een nieuwe map in winkelset-2212/short-a.
# Schijf: ongeveer 1 GB aan losse schermafdrukken per volle opname, de map `ruw` mag weg als de mp4 goed is.
M=${1:-buigen}; HIER="$(cd "$(dirname "$0")" && pwd -W)"
B=C:/Users/thijs/tools/blender/blender-5.3.0-windows-x64/blender.exe
U=C:/Users/thijs/Projects/dortus-uitgaven; W=$U/winkelset-2212; A=$W/short-a; Z=$U/click-joints-pro-1.2.30/click_joints_pro-1.2.30.zip
export GLB=${GLB:-$U/recept-video/avatars/avatar_g.glb} BLENDER_USER_RESOURCES=$W/bl_user PYTHONUTF8=1 BEELDEN=${BEELDEN:-60}
nieuwste() { ls -1dt "$A"/$1 2>/dev/null | head -1; }   # nieuwste bestand dat past
if [ "$M" = alles ]; then for m in begin knop buigen; do bash "$0" $m || exit $?; done; exit 0; fi
case $M in
  begin) F=$GLB; MAX=1800;;
  knop) F=${BLEND:-$(nieuwste 'begin-*/ruw/voor-knop.blend')}; MAX=5400; [ -n "$F" ] || { echo "Eerst: short_a.sh begin"; exit 2; };;
  buigen) F=${BLEND:-$(nieuwste 'knop-*/ruw/na-knop.blend')}; F=${F:-$W/figuren/vroid-g.blend}; MAX=2400;;
  *) echo "begin, knop, buigen of alles"; exit 2;;
esac
for f in "$B" "$Z" "$F"; do [ -f "$f" ] || { echo "ontbreekt: $f"; exit 2; }; done
if tasklist //fi "imagename eq blender.exe" | grep -qi blender.exe; then echo "Er draait al een Blender. Wacht tot die klaar is."; exit 3; fi
SLOT=C:/Users/thijs/dortus-lokaal/blender-slot
mkdir "$SLOT" 2>/dev/null || { echo "Blender-slot is bezet: $SLOT"; exit 3; }
trap 'rmdir "$SLOT" 2>/dev/null' EXIT
UIT=$A/$M-$(date +%d%m-%H%M%S); mkdir -p "$UIT"; R=$UIT/ruw; echo "figuur: $F"
VENSTER=1080x1920 timeout $MAX "$B" --factory-startup --window-geometry 400 0 1080 1000 --enable-event-simulate \
  --python "$HIER/short_a_opname.py" -- $M "$Z" "$F" "$R" > "$UIT/blender.log" 2>&1
grep -aE "\[opname6\]|Error|Traceback" "$UIT/blender.log" | tail -14
grep -qa "HOOG MISLUKT" "$UIT/blender.log" && { echo "Het hoge venster lukt hier niet (op 22 dec wel). Staat het scherm aan en is het niet vergrendeld?"; exit 4; }
python "$HIER/opname_vloeiend.py" film "$R" "$UIT/$M.mp4" && cp "$R/opname.json" "$UIT/$M.json" && echo "FILM: $UIT/$M.mp4"
