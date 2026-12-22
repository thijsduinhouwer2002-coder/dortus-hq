#!/bin/bash
# Vloeiende opname van 10 seconden: bash ontwerp/winkelset/opname_vloeiend.sh glad   (daarna eventueel: knop)
# Muis en toetsenbord van de HP blijven vrij; het scherm mag niet vergrendeld zijn. Overschrijft niets.
M=${1:-glad}; HIER="$(cd "$(dirname "$0")" && pwd -W)"
B=C:/Users/thijs/tools/blender/blender-5.3.0-windows-x64/blender.exe
U=C:/Users/thijs/Projects/dortus-uitgaven; W=$U/winkelset-2212; Z=$U/click-joints-pro-1.2.30/click_joints_pro-1.2.30.zip
case $M in glad) F=$W/figuren/robot.blend;; knop) F=$W/figuren/robot-rig.blend;; *) echo "glad of knop"; exit 2;; esac
for f in "$B" "$Z" "$F"; do [ -f "$f" ] || { echo "ontbreekt: $f"; exit 2; }; done
if tasklist //fi "imagename eq blender.exe" | grep -qi blender.exe; then echo "Er draait al een Blender. Wacht tot die klaar is."; exit 3; fi
SLOT=C:/Users/thijs/dortus-lokaal/blender-slot
mkdir "$SLOT" 2>/dev/null || { echo "Blender-slot is bezet: $SLOT"; exit 3; }
trap 'rmdir "$SLOT" 2>/dev/null' EXIT
export BLENDER_USER_RESOURCES=$W/bl_user PYTHONUTF8=1
UIT=$W/vloeiend/$M-$(date +%d%m-%H%M%S); mkdir -p "$UIT"
neem() { # $1 = venster, $2 = ruwmap, rest = opties van Blender
  local v=$1 r=$2; shift 2
  VENSTER=$v timeout 2400 "$B" --factory-startup "$@" --enable-event-simulate --python "$HIER/opname_vloeiend.py" -- $M "$Z" "$F" "$r" > "$r.log" 2>&1
  grep -a "\[opname6\]" "$r.log" | tail -4; }
R=$UIT/staand; neem 1080x1920 "$R" --window-geometry 400 0 1080 1000
if grep -qa "HOOG MISLUKT" "$R.log"; then echo "Hoog venster lukt hier niet: liggend opnemen, staande uitsnede volgt de muis"
  R=$UIT/liggend; neem 1920x1080 "$R" --window-fullscreen; fi
python "$HIER/opname_vloeiend.py" film "$R" "$UIT/$M.mp4" && ffprobe -v error -show_entries stream=width,height,r_frame_rate,nb_frames -of csv=p=0 "$UIT/$M.mp4" && echo "FILM: $UIT/$M.mp4"
