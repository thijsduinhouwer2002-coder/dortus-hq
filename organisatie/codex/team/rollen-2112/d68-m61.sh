#!/usr/bin/env bash
# D68: kerstkorting van dortus.com, in een keer. Gebruikt het bestaande m61-script, met alle toetsen ongewijzigd.
#   bash d68-m61.sh          op zo 27 dec vanaf 06:59 NL: verse kopie van de live site, kerst weg, controles, commit. PUSHT NIET.
#   bash d68-m61.sh live     na het pushen: elke pagina op dortus.com nalezen (ongeveer 4 minuten)
#   PROEF=1 bash d68-m61.sh  oefening voor die tijd (zelfde stappen, commit alleen in de kopie; nooit pushen)
# Push geweigerd omdat iemand eerder was? Gewoon opnieuw draaien, het begint altijd op de nieuwste live site.
set -uo pipefail
export PYTHONUTF8=1
R=$(cygpath -m "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)")
SITE=${SITE:-C:/Users/thijs/Projects/dortus-site}
K=$(cygpath -m "${TEMP:-/tmp}")/d68-site-$(date +%d%H%M%S)
stop() { echo; echo "GESTOPT: $*"; echo "Er is niets gepusht."; [ -d "$K" ] && echo "Opruimen: git -C $SITE worktree remove --force $K"; exit 1; }
g() { git -C "$K" -c core.autocrlf=false "$@"; }

[ "$(date -u +%s)" -ge "$(date -u -d '2026-12-27 05:59' +%s)" ] || [ -n "${PROEF:-}" ] || stop "de korting loopt nog tot zo 27 dec 06:59 NL"
git -C "$SITE" fetch -q origin main || stop "ophalen van de live site lukt niet"
BASIS=$(git -C "$SITE" rev-parse --verify -q FETCH_HEAD) || stop "geen commit van de live site gevonden"
git -C "$SITE" -c core.autocrlf=false worktree add -q --detach "$K" "$BASIS" || stop "de kopie maken lukt niet"
echo "Live site: ${BASIS:0:7}   kopie: $K"

if [ "${1:-}" = live ]; then
  python "$R/m61-kerst-weg-2312.py" "$K" --live; CODE=$?
  git -C "$SITE" worktree remove --force "$K"
  exit $CODE
fi

python "$R/m61-kerst-weg-2312.py" "$K" --schrijf ${PROEF:+--te-vroeg} > "$K.log" 2>&1; CODE=$?
grep -E "ZONDER KENMERK|FOUT|pagina's veranderd|^UITSLAG" "$K.log"
[ $CODE = 0 ] || stop "m61 eindigt niet op SCHOON (code $CODE). Volledige log: $K.log"
python "$R/m61-kerst-weg-2312.py" "$K" --controle > "$K.log2" 2>&1 && grep -q "^UITSLAG: SCHOON" "$K.log2" || stop "de controle is niet SCHOON, log: $K.log2"
g add -A || stop "git add"
g diff --cached --quiet && { echo "Niets te doen: de kerstkorting is al van de site."; git -C "$SITE" worktree remove --force "$K"; exit 0; }
python "$R/d57-controle.py" links "$K" "$BASIS" || stop "nieuwe fouten in links of pagina's, zie hierboven"
TREE=$(g write-tree) && P=$(g commit-tree "$TREE" -p "$BASIS" -m proef) || stop "git write-tree"
(cd "$K" && python "$R/../../../controle/check.py" "$BASIS" "$P") > "$K.log3" 2>&1 || stop "check.py: $(tail -3 "$K.log3")"
g commit -q -m "Kerstkorting weg, prijzen terug naar 19 en 49 dollar" || stop "git commit"
[ "$(g rev-parse HEAD^)" = "$BASIS" ] && [ "$(g rev-parse 'HEAD^{tree}')" = "$TREE" ] || stop "de commit is niet wat er gekeurd is"
g --no-pager show --shortstat --format='Commit %h  %s' HEAD
echo
echo "KLAAR, niet gepusht."
[ -n "${PROEF:-}" ] && { echo "Dit was een oefening: NIET pushen."; } || echo "Pushen:    git -C $K push origin HEAD:main"
echo "Opruimen:  git -C $SITE worktree remove --force $K"
