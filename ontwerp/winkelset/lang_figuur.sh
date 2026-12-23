#!/bin/bash
# Lange film A "How to Make an Articulated Action Figure in Blender for 3D Printing", liggend 1920x1080, zonder stem.
#   bash ontwerp/winkelset/lang_figuur.sh plan                          teksten, leestijd en hoofdstukken nakijken, zonder Blender
#   BEELDEN=6 bash ontwerp/winkelset/lang_figuur.sh start               proef van een run. EERST DIT, voor start, bal, proin, buig en los
#   bash ontwerp/winkelset/lang_figuur.sh start|bal|proin|buig|los      volle opname van een run (30 beelden per seconde)
#   bash ontwerp/winkelset/lang_figuur.sh blad                          een beeld per knip uit de runs die er al zijn
#   MUZIEK=C:/pad/muziek.mp3 bash ontwerp/winkelset/lang_figuur.sh film film, .srt, YouTube-tekst en miniatuur
# WERK=<map> kiest een andere werkmap; een proef (BEELDEN onder 30) gaat vanzelf naar een eigen map. NOOD_OK=1: noodgrepen zijn bekeken.
# Overschrijft niets: een oude run gaat opzij met zijn tijd erachter. Scherm niet vergrendelen, geen andere Blender open.
set -u
M=${1:-}; HIER="$(cd "$(dirname "$0")" && pwd -W)"; HQ="$(cd "$HIER/../.." && pwd -W)"
export PYTHONUTF8=1 BEELDEN=${BEELDEN:-30} VENSTER=1920x1080 KNIP=1920
U=C:/Users/thijs/Projects/dortus-uitgaven; S=$U/winkelset-2212; A=$S/langfiguur; NAAM=vol; [ "$BEELDEN" -lt 30 ] && NAAM=proef
W=${WERK:-$A/$NAAM}; MONT=$HIER/lang_figuur_montage.py; NU=$(date +%d%m-%H%M%S)
case $M in
  plan) python "$MONT" plan; exit;;
  blad) mkdir -p "$W"; PROEF=1 python "$MONT" blad "$W" "$W/blad-$NU.jpg"; exit;;
  film) python "$MONT" film "$W" "$W/figuur-$NU.mp4" && python "$MONT" mini "$W" "$W/figuur-$NU-miniatuur.png"; exit;;
  start|bal|proin|buig|los) ;;
  *) sed -n '2,10p' "$0"; exit 2;;
esac
BL=C:/Users/thijs/tools/blender/blender-5.3.0-windows-x64/blender.exe
export GRATIS_ZIP=${GRATIS_ZIP:-$U/click-joints-0.1.14/click_joints-0.1.14.zip}
PRO_ZIP=${PRO_ZIP:-$U/click-joints-pro-1.2.30/click_joints_pro-1.2.30.zip}
# start en proin beginnen elke keer met een leeg profiel; de andere houden een vast profiel, gratis en Pro apart
case $M in
  start) Z=$GRATIS_ZIP; F=$S/figuren/robot-f3.blend;  PROF=$A/bl-start-$NU;;
  bal)   Z=$GRATIS_ZIP; F=$S/figuren/robot-f3.blend;  PROF=$A/bl-gratis;;
  proin) Z=$PRO_ZIP;    F=$S/figuren/robot-rig.blend; PROF=$A/bl-proin-$NU;;
  buig)  Z=$PRO_ZIP;    F=$S/figuren/robot.blend;     PROF=$A/bl-pro;;
  los)   Z=$PRO_ZIP;    F=$S/figuren/robot-rig.blend; PROF=$A/bl-pro;;
esac
for f in "$BL" "$GRATIS_ZIP" "$Z" "$F"; do [ -f "$f" ] || { echo "ontbreekt: $f"; exit 2; }; done
if tasklist //fi "imagename eq blender.exe" | grep -qi blender.exe; then echo "Er draait al een Blender. Wacht tot die klaar is."; exit 3; fi
SLOT=C:/Users/thijs/dortus-lokaal/blender-slot
mkdir "$SLOT" 2>/dev/null || { echo "Blender-slot is bezet: $SLOT"; exit 3; }
trap 'rmdir "$SLOT" 2>/dev/null' EXIT
export BLENDER_USER_RESOURCES=$PROF; mkdir -p "$W" "$PROF"
[ -e "$W/$M" ] && mv "$W/$M" "$W/$M-oud-$NU"
LOG=$W/$M-$NU.log
timeout 2400 "$BL" --factory-startup --offline-mode --window-fullscreen --enable-event-simulate --python "$HIER/lang_figuur_opname.py" -- "$M" "$Z" "$F" "$W/$M" > "$LOG" 2>&1
grep -aE "\[opname6\] (GOED|FOUT|NOODGREEP|KLAAR|MISLUKT|LET OP|STOP|los |geinstalleerd)|KLOPT NIET|Error|Traceback" "$LOG" | cut -c1-240 | tail -80
grep -qa "\[opname6\] KLAAR" "$LOG" || { echo "MISLUKT, zie $LOG"; exit 5; }
echo "GOED: $W/$M"
PROEF=1 python "$MONT" blad "$W" "$W/blad-$M-$NU.jpg" "$M"
