#!/bin/bash
# Laat de app zichzelf spelen (Bouw.DEMO) en maak elke seconde een schermbeeld. Gebruik: schermen.sh <horloge>
set -x
D=$1
apt-get update -qq >/dev/null && apt-get install -y -qq imagemagick >/dev/null 2>&1
grep -q 'const DEMO = false;' source/Bouw.mc || exit 1
cp -r . /tmp/bouw && cd /tmp/bouw
sed -i 's/const DEMO = false;/const DEMO = true;/' source/Bouw.mc
. bouw/basis.sh
monkeyc -f monkey.jungle -d "$D" -o /tmp/app.prg -y /tmp/key.der -l 1 || exit 1
monkeydo /tmp/app.prg "$D" >/tmp/do.log 2>&1 &
sleep 5
mkdir -p "/app/schermen/$D"
# Een beeld per 2 seconden van het hele venster; alleen het ronde scherm wordt bewaard.
for n in $(seq -w 1 105); do import -window root "/tmp/s$n.png"; sleep 1.5; done
tail -20 /tmp/do.log
mogrify -fuzz 2% -trim +repage /tmp/s*.png
mogrify -crop "$2" +repage /tmp/s*.png
cp /tmp/s*.png "/app/schermen/$D/"
