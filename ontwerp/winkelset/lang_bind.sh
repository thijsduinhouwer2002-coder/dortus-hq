#!/bin/bash
# Lange film "Bone Heat Weighting: failed to find solution", liggend 1920x1080, zonder stem.
#   bash ontwerp/winkelset/lang_bind.sh plan                       teksten, duur en hoofdstukken nakijken, zonder Blender
#   BEELDEN=6 bash ontwerp/winkelset/lang_bind.sh los              proef van een run. EERST DIT, voor los, naden, kopie en bind
#   bash ontwerp/winkelset/lang_bind.sh los|naden|kopie|bind|ridder   volle opname van een run (30 beelden per seconde)
#   ridder is een extra: staat die run in de werkmap, dan komt hij vanzelf in de film. RIDDER=0 laat hem weg.
#   bash ontwerp/winkelset/lang_bind.sh blad                       een beeld per knip uit de runs die er al zijn
#   MUZIEK=C:/pad/muziek.mp3 bash ontwerp/winkelset/lang_bind.sh film     film, .srt, YouTube-tekst en miniatuur
# WERK=<map> kiest een andere werkmap; een proef (BEELDEN onder 30) gaat vanzelf naar een eigen map. NOOD_OK=1: noodgrepen zijn bekeken.
# Overschrijft niets: een oude run gaat opzij met zijn tijd erachter. Scherm niet vergrendelen, geen andere Blender open.
set -u
M=${1:-}; HIER="$(cd "$(dirname "$0")" && pwd -W)"; HQ="$(cd "$HIER/../.." && pwd -W)"
export PYTHONUTF8=1 BEELDEN=${BEELDEN:-30} CB_VERSIE=${CB_VERSIE:-0.2.4} VENSTER=1920x1080 KNIP=1920
U=C:/Users/thijs/Projects/dortus-uitgaven; A=$U/winkelset-2212/langbind; NAAM=vol; [ "$BEELDEN" -lt 30 ] && NAAM=proef
W=${WERK:-$A/$NAAM}; MONT=$HIER/lang_bind_montage.py; NU=$(date +%d%m-%H%M%S)
case $M in
  plan) python "$MONT" plan; exit;;
  blad) mkdir -p "$W"; PROEF=1 python "$MONT" blad "$W" "$W/blad-$NU.jpg"; exit;;
  film) python "$MONT" film "$W" "$W/bone-heat-$NU.mp4" && python "$MONT" mini "$W" "$W/bone-heat-$NU-miniatuur.png"; exit;;
  los|naden|kopie|bind|ridder) ;;
  *) sed -n '2,12p' "$0"; exit 2;;
esac
BL=C:/Users/thijs/tools/blender/blender-5.3.0-windows-x64/blender.exe
Z=${ZIP:-$HQ/producten/bind-to-rig/dist/click_bind-$CB_VERSIE.zip}; FIG=D; [ "$M" = ridder ] && FIG=Knight; GLB=${GLB:-$U/click-bind-modellen/$FIG.glb}
for f in "$BL" "$Z" "$GLB"; do [ -f "$f" ] || { echo "ontbreekt: $f"; exit 2; }; done
if tasklist //fi "imagename eq blender.exe" | grep -qi blender.exe; then echo "Er draait al een Blender. Wacht tot die klaar is."; exit 3; fi
SLOT=C:/Users/thijs/dortus-lokaal/blender-slot
mkdir "$SLOT" 2>/dev/null || { echo "Blender-slot is bezet: $SLOT"; exit 3; }
trap 'rmdir "$SLOT" 2>/dev/null' EXIT
export BLENDER_USER_RESOURCES=$A/bl; mkdir -p "$W" "$BLENDER_USER_RESOURCES"
[ -e "$W/$M" ] && mv "$W/$M" "$W/$M-oud-$NU"
LOG=$W/$M-$NU.log
timeout 3000 "$BL" --factory-startup --window-fullscreen --enable-event-simulate --python "$HIER/lang_bind_opname.py" -- "$M" "$Z" "$GLB" "$W/$M" > "$LOG" 2>&1
grep -aE "\[opname6\] (GOED|FOUT|NOODGREEP|menu |KLAAR|MISLUKT|LET OP|STOP)|KLOPT NIET|Bone Heat|Error|Traceback" "$LOG" | cut -c1-240 | tail -80
grep -qa "\[opname6\] KLAAR" "$LOG" || { echo "MISLUKT, zie $LOG"; exit 5; }
echo "GOED: $W/$M"
PROEF=1 python "$MONT" blad "$W" "$W/blad-$M-$NU.jpg"
