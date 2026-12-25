#!/bin/bash
# Koperscontrole (alleen proeftak): alles.sh naam model hoogte [extra]. Oud (1.2.30) en nieuw naast elkaar op een figuur.
cd /tmp/cj; N=$1; M=$2; H=$3; X=$4
export BL=/tmp/blender/blender
for s in oud nieuw; do
  Z=/tmp/cj/pro-$s.zip
  (SET=$s ZIP=$Z ./run.sh $N $M $H $X; SET=$s ZIP=$Z TO=1200 ./run.sh $N-beeldje $M $H "$X,beeldje") > log-r-$s 2>&1 &
  (SET=$s ZIP=$Z ./hand.sh $N $M $H) > log-h-$s 2>&1 &
done
wait
kijk() { timeout 500 python3 -I keur.py "$1" 2>&1 | grep -v "Traceback" | cut -c1-420 | head -40; }
for s in oud nieuw; do
  { echo "FIGUUR $N $s"; kijk uit/$s/$N; grep -hE "exit [^0]" log-r-$s log-h-$s; echo "nieuwe code: $(grep -ah ^VERSIE uit/$s/$N/log uit/$s/$N-beeldje/log hand/$s/$N/log | cut -d" " -f2 | tr '\n' ' ')"; grep -aE "Error" uit/$s/$N/log hand/$s/$N/log | cut -c1-250 | sort | uniq -c | head -8
    python3 -I - "$N" "$s" <<'P'
import sys,json,os
n,s=sys.argv[1:]; p=f"/tmp/cj/uit/{s}/{n}-beeldje/r.json"
print("BEELDJE",json.load(open(p)).get("beeldje") if os.path.exists(p) else "geen")
P
    grep -aE "igurine|base" uit/$s/$N-beeldje/log | cut -c1-300 | head -4; } > t-$s-1
  { echo "KNOPPEN $N $s"; for d in hand/$s/$N/*/; do echo "- $(basename $d): $(grep -a "^HAND $(basename $d | tr _ ' ') " hand/$s/$N/log | cut -c1-200)"; kijk ${d%/} | grep -vE "^##|dubbele"; done; } > t-$s-2
done
python3 -I - <<'P'
for s in ("oud","nieuw"):
    for i in (1,2):
        t=open(f"/tmp/cj/t-{s}-{i}").read()[:9000]; print(t)
        print(f"::notice title=koper {s} {i}::"+t.replace("%","%25").replace("\r","").replace("\n","%0A"))
P
