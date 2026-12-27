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
for n in $(seq -w 1 200); do import -window root "/tmp/s$n.jpg"; sleep 0.8; done
cat /tmp/do.log | tail -20
for n in $(seq -w 1 200); do cp "/tmp/s$n.jpg" "/app/schermen/$D/$n.jpg"; done
