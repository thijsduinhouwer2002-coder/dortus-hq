#!/bin/bash
# Short C, de hond ("cute or creepy?"). In deze volgorde, een voor een. Aan proef A (short_a*) verandert niets.
#   bash ontwerp/winkelset/short_c.sh controle            kijkt hond.blend na en maakt figuren/hond-rig.blend; zonder GOED geen opname
#   BEELDEN=10 bash ontwerp/winkelset/short_c.sh buigen   snelle proef op het al gesneden figuur (figuren/hond.blend)
#   bash ontwerp/winkelset/short_c.sh begin               hond, snuit, oren, staart, Check mesh
#   bash ontwerp/winkelset/short_c.sh knop                echte klik op Figure from rig, rekent minuten
#   bash ontwerp/winkelset/short_c.sh buigen              poten, kop, Exploded view, op de uitkomst van `knop`
#   bash ontwerp/winkelset/short_c.sh plank-proef         4 beelden; daarna plank-beweging (100 kleine) en plank (300 beelden)
#   bash ontwerp/winkelset/short_c.sh montage             film van 28 s, met controle van het allereerste beeld; geen Blender
# Tijden en valkuilen: organisatie/codex/team/rollen-2112/m18-hondshort-2312.md. Het scherm mag niet vergrendeld zijn. Uitvoer: winkelset-2212/short-c.
M=${1:-}; HIER="$(cd "$(dirname "$0")" && pwd -W)"
B=C:/Users/thijs/tools/blender/blender-5.3.0-windows-x64/blender.exe
U=C:/Users/thijs/Projects/dortus-uitgaven; W=$U/winkelset-2212; C=$W/short-c; Z=$U/click-joints-pro-1.2.30/click_joints_pro-1.2.30.zip
HOND=$W/figuren/hond.blend; RIG=$W/figuren/hond-rig.blend
export BLENDER_USER_RESOURCES=$W/bl_user PYTHONUTF8=1
nieuwste() { ls -1dt "$C"/$1 2>/dev/null | head -1; }
STEMPEL=$(date +%d%m-%H%M%S)

if [ "$M" = montage ]; then
  export BEGIN=${BEGIN:-$(nieuwste 'begin-*/begin.mp4')} KNOP=${KNOP:-$(nieuwste 'knop-*/knop.mp4')} BUIGEN=${BUIGEN:-$(nieuwste 'buigen-*/buigen.mp4')}
  export PLANK=${PLANK:-$C/plank} KNIPPEN=${KNIPPEN:-$HIER/short_c_knippen.json} UIT=${UIT:-$C/montage-$STEMPEL}
  for f in "$BEGIN" "$KNOP" "$BUIGEN"; do [ -f "$f" ] || { echo "ontbreekt: begin, knop of buigen ($f)"; exit 2; }; done
  bash "$HIER/short_a_montage.sh" || exit $?          # zelfde montage als proef A; die noemt de film short-a.mp4 en meldt dat 30 knippen er meer dan 25 zijn: dat hoort hier zo
  mv "$UIT/short-a.mp4" "$UIT/short-c.mp4" || exit 4
  ffmpeg -v error -nostdin -i "$UIT/short-c.mp4" -frames:v 1 -update 1 "$UIT/eerste.png" || exit 4
  python - "$UIT/eerste.png" <<'PY' || exit 5
import sys
from PIL import Image
im = Image.open(sys.argv[1]).convert("RGB").crop((100, 480, 980, 1380)).resize((110, 112))
px = list(im.getdata()); deel = sum(r > b * 1.25 and r > 38 for r, g, b in px) / len(px)
print(f"[montage] eerste beeld: {deel:.0%} van het midden is bruine hond")
if deel < 0.08: sys.exit("[montage] FOUT: het eerste beeld is leeg of heeft de verkeerde kleur")
PY
  echo "KLAAR: $UIT/short-c.mp4 (nakijken: $UIT/blad.jpg en $UIT/eerste.png)"; exit 0
fi

case $M in
  controle) F=$HOND; MAX=900;;
  begin) F=${BLEND:-$RIG}; MAX=2400;;
  knop) F=${BLEND:-$RIG}; MAX=5400;;
  buigen) F=${BLEND:-$(nieuwste 'knop-*/ruw/na-knop.blend')}; F=${F:-$HOND}; MAX=2400;;
  plank-proef|plank-beweging|plank) F=${BLEND:-$HOND}; MAX=3600;;
  *) echo "controle, begin, knop, buigen, plank-proef, plank-beweging, plank of montage"; exit 2;;
esac
for f in "$B" "$Z" "$F"; do [ -f "$f" ] || { echo "ontbreekt: $f (hond-rig.blend maak je met: short_c.sh controle)"; exit 2; }; done
if tasklist //fi "imagename eq blender.exe" | grep -qi blender.exe; then echo "Er draait al een Blender. Wacht tot die klaar is."; exit 3; fi
SLOT=C:/Users/thijs/dortus-lokaal/blender-slot
mkdir "$SLOT" 2>/dev/null || { echo "Blender-slot is bezet: $SLOT"; exit 3; }
trap 'rmdir "$SLOT" 2>/dev/null' EXIT
mkdir -p "$C"; echo "figuur: $F"

case $M in
  controle)
    timeout $MAX "$B" -b --factory-startup --python "$HIER/short_c_controle.py" -- "$Z" "$HOND" "$RIG" > "$C/controle-$STEMPEL.log" 2>&1; R=$?
    grep -aE "^\[hond\]|^Traceback|^[A-Za-z]*Error" "$C/controle-$STEMPEL.log"; echo "log: $C/controle-$STEMPEL.log"; exit $R;;
  plank*)
    declare -A S=([plank-proef]=proef [plank-beweging]=beweging [plank]=vol); L=$C/$M-$STEMPEL.log
    # BEELDEN hoort bij de schermopnames (beelden per seconde); voor losse plankbeelden: PLANKBEELDEN=0,120
    BEELDEN=${PLANKBEELDEN:-} timeout $MAX "$B" -b "$F" --factory-startup --python-exit-code 1 --python "$HIER/short_c_plank.py" -- "$C/$M" "${S[$M]}" > "$L" 2>&1; R=$?
    grep -aE "\[plank\]|Error|Traceback" "$L" | tail -8; echo "log: $L"; exit $R;;
esac

export BEELDEN=${BEELDEN:-60}
UIT=$C/$M-$STEMPEL; mkdir -p "$UIT"; R=$UIT/ruw
VENSTER=1080x1920 timeout $MAX "$B" --factory-startup --window-geometry 400 0 1080 1000 --enable-event-simulate \
  --python "$HIER/short_c_opname.py" -- $M "$Z" "$F" "$R" > "$UIT/blender.log" 2>&1
grep -aE "\[opname6\]|Error|Traceback" "$UIT/blender.log" | tail -24
grep -qa "HOOG MISLUKT" "$UIT/blender.log" && { echo "Het hoge venster lukt hier niet. Staat het scherm aan en is het niet vergrendeld?"; exit 4; }
python "$HIER/opname_vloeiend.py" film "$R" "$UIT/$M.mp4" && cp "$R/opname.json" "$UIT/$M.json" && echo "FILM: $UIT/$M.mp4"
