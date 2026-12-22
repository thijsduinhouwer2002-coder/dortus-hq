#!/bin/bash
# De overige Gumroad-beelden: figuur D heel, uit elkaar en in een pose (1920x1080), en de drie bewijsbeelden van Click Bind. Draai eerst gumroad_rest.sh.
#   bash gumroad_rest2.sh proef    drie kleine renders (960x540, 16 samples) + proefopmaak
#   bash gumroad_rest2.sh vol      drie renders op 1920x1080 met 48 samples + drie winkelbeelden + drie bewijsbeelden (die laatste zonder Blender)
set -o pipefail
R=C:/Users/thijs/Projects/dortus-hq/ontwerp/winkelset; W=C:/Users/thijs/Projects/dortus-uitgaven/winkelset-2212/gumroad-rest; B=${B:-/c/Users/thijs/tools/blender/blender-5.3.0-windows-x64/blender.exe}
SOORT=$1; [ "$SOORT" = proef ] || [ "$SOORT" = vol ] || { echo "gebruik: gumroad_rest2.sh proef|vol"; exit 2; }
[ -f $W/figuren/kit-d.blend ] || { echo "GESTOPT: kit-d.blend ontbreekt, draai eerst gumroad_rest.sh proef"; exit 1; }
mkdir -p $W/logs; export HAARTINT=1 KIT_KLEUR=1
if [ $SOORT = proef ]; then MAP=$W/proef; X=960; Y=540; S=16; export PROEF=1; else MAP=$W/renders; X=1920; Y=1080; S=${SAMPLES:-48}; fi
for n in kit-heel kit-delen kit-stap; do
  t=$(date +%s); L=$W/logs/$n-$SOORT.log
  REEKS=$n REEKS_JSON=$R/gumroad_rest2.json RX=$X RY=$Y SAMPLES=$S VOOR=+y EXTRA_SHOTS="exec(open(r'$R/reeks_shots.py',encoding='utf-8').read())" "$B" -b $W/figuren/kit-d.blend --factory-startup --python-exit-code 1 --python $R/atelier.py -- $MAP 100 > $L 2>&1
  grep -aq "\[atelier\] KLAAR" $L || { echo "GESTOPT bij $n, zie $L"; grep -aE "FOUT|Error" $L | tail -5; exit 1; }; echo "$n klaar in $(( $(date +%s) - t )) s"
done
if [ $SOORT = proef ]; then python3 $R/opmaak.py $R/gumroad_rest2.json --renders $MAP --uit $W/proef-winkel --proef --blad $W/proef-blad2.jpg; else python3 $R/opmaak.py $R/gumroad_rest2.json --blad $W/blad2.jpg; python3 $R/bind_bewijs.py; fi
