#!/bin/bash
# Click Bind en het gratis figuur D in de winkelstijl: tegel 1200x1200 en hoofdbeeld 1920x1080 uit vier renders van 1200x1600.
#   bash gumroad_rest.sh proef    bouwen + vier kleine renders (600x800, 16 samples) + proefopmaak. Eerst keuren.
#   bash gumroad_rest.sh vol      vier renders op 1200x1600 met 48 samples + de vier winkelbeelden
# Stopt bij de eerste fout. Tweede woord bind of gratis: alleen dat product, bv. "proef bind".
set -o pipefail
R=C:/Users/thijs/Projects/dortus-hq/ontwerp/winkelset; U=C:/Users/thijs/Projects/dortus-uitgaven; W=$U/winkelset-2212/gumroad-rest; B=${B:-/c/Users/thijs/tools/blender/blender-5.3.0-windows-x64/blender.exe}
SOORT=$1; ALLEEN=$2; [ "$SOORT" = proef ] || [ "$SOORT" = vol ] || { echo "gebruik: gumroad_rest.sh proef|vol [bind|gratis]"; exit 2; }
mkdir -p $W/figuren $W/renders $W/proef $W/bl_bind $W/logs; export HAARTINT=1 KIT_KLEUR=1   # D heeft blauw haar: de tint van de avatar telt mee
fout() { echo "GESTOPT bij $1, zie $W/logs/$1.log"; grep -aE "FOUT|Traceback|Error" "$W/logs/$1.log" | tail -5; exit 1; }
if [ "$ALLEEN" != gratis ] && [ ! -f $W/figuren/bind-na.blend ]; then
  BLENDER_USER_RESOURCES=$W/bl_bind "$B" -b --factory-startup --python-exit-code 1 --python $R/bouw_bind.py -- C:/Users/thijs/Projects/dortus-hq/producten/bind-to-rig/dist/click_bind-0.2.3.zip $U/click-bind-modellen/D.glb $W/figuren > $W/logs/bouw-bind.log 2>&1 || fout bouw-bind
  grep -aE "\[bind\] (Automatic|Click)|Bone Heat" $W/logs/bouw-bind.log | cut -c1-220
fi
if [ "$ALLEEN" != bind ] && { [ ! -f $W/figuren/kit-d.blend ] || [ $R/bouw_kit_d.py -nt $W/figuren/kit-d.blend ]; }; then
  "$B" -b $U/winkelset-2212/figuren/vroid-d.blend --factory-startup --python-exit-code 1 --python $R/bouw_kit_d.py -- $U/kit-d-printables-2026-12-22 $W/figuren/kit-d.blend > $W/logs/bouw-kit.log 2>&1 || fout bouw-kit
  grep -a "\[kit-d\]" $W/logs/bouw-kit.log
fi
LIJST="bind-voor bind-na kit-pose kit-open kit-pose-grijs"; BEELD=bind-tegel,bind-hoofd,gratis-tegel,gratis-hoofd,gratis-stl
[ "$ALLEEN" = bind ] && LIJST="bind-voor bind-na" && BEELD=bind-tegel,bind-hoofd; [ "$ALLEEN" = gratis ] && LIJST="kit-pose kit-open kit-pose-grijs" && BEELD=gratis-tegel,gratis-hoofd,gratis-stl
LIJST=${ENKEL-$LIJST}   # ENKEL="kit-pose-grijs": alleen die render, de opmaak gebruikt de andere die er al staan; ENKEL="": alleen opmaak
if [ $SOORT = proef ]; then MAP=$W/proef; X=600; Y=800; S=16; export PROEF=1; else MAP=$W/renders; X=1200; Y=1600; S=${SAMPLES:-48}; fi
for n in $LIJST; do
  t=$(date +%s); case $n in bind-*) f=$n;; *) f=kit-d;; esac
  REEKS=$n REEKS_JSON=$R/gumroad_rest.json RX=$X RY=$Y SAMPLES=$S VOOR=+y EXTRA_SHOTS="exec(open(r'$R/reeks_shots.py',encoding='utf-8').read())" "$B" -b $W/figuren/$f.blend --factory-startup --python-exit-code 1 --python $R/atelier.py -- $MAP 100 > $W/logs/$n-$SOORT.log 2>&1 || fout $n-$SOORT
  grep -aq "\[atelier\] KLAAR" $W/logs/$n-$SOORT.log || fout $n-$SOORT; echo "$n klaar in $(( $(date +%s) - t )) s"
done
if [ "$ALLEEN" != gratis ] && [ -n "$LIJST" ]; then python3 $R/bind_vak.py $MAP || exit 1; fi
if [ $SOORT = proef ]; then python3 $R/opmaak.py $R/gumroad_rest.json --beeld $BEELD --renders $MAP --uit $W/proef-winkel --proef --blad $W/proef-blad.jpg; else python3 $R/opmaak.py $R/gumroad_rest.json --beeld $BEELD --blad $W/blad.jpg; fi
