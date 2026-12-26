#!/usr/bin/env bash
# X96: kerstkorting van dortus.com. Zelfde stappen als d68-m61.sh, maar met een verse kloon en controle.py als toets.
# (d68-m61.sh stopt sinds 26 dec 03:56 op een datum in /ja/click-joints/creators/ die niets met korting te maken heeft.)
#   bash site.sh            zo 27 dec vanaf 06:59 NL: verse kloon, kerst weg, controles, commit. PUSHT NIET, toont de opdracht.
#   PROEF=1 BRON=pad bash site.sh   oefening op een eigen kloon
set -uo pipefail
export PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1
H=$(cygpath -m "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"); R=$H/..
BRON=${BRON:-https://github.com/thijsduinhouwer2002-coder/dortus.git}
K=$(cygpath -m "${WERK:-${TEMP:-/tmp}}")/x96-site-$(date +%d%H%M%S)
stop() { echo "GESTOPT: $*"; echo "Er is niets gepusht. Kopie: $K"; exit 1; }
g() { git -C "$K" -c core.autocrlf=false "$@"; }
[ "$(date -u +%s)" -ge "$(date -u -d '2026-12-27 05:59' +%s)" ] || [ -n "${PROEF:-}" ] || stop "de korting loopt nog tot zo 27 dec 06:59 NL"
git -c core.autocrlf=false clone -q --no-hardlinks "$BRON" "$K" || stop "klonen lukt niet"
g config core.autocrlf false
# naam onder de commit: die van dortus-site, anders die van de laatste commit (een verse kloon heeft er geen)
for v in name email; do
  w=$(git -C C:/Users/thijs/Projects/dortus-site config "user.$v" || g log -1 --format="%a${v:0:1}"); g config "user.$v" "$w"
done
[ -z "${PROEF:-}" ] || g -c advice.detachedHead=false checkout -q --detach "${BASIS:-HEAD}"
BASIS=$(g rev-parse HEAD); echo "Live site: ${BASIS:0:7}"
if g apply --check "$H/site.patch" 2>/dev/null; then
  g apply "$H/site.patch"; echo "site.patch past."
else
  echo "site.patch past niet meer op de nieuwste site: m61 doet het werk."
fi
# m61 altijd ook: vangt pagina's die er na de patch bij kwamen. Zijn eigen eindoordeel telt niet, controle.py wel.
python "$R/m61-kerst-weg-2312.py" "$K" --schrijf ${PROEF:+--te-vroeg} > "$K.log" 2>&1
grep -E "ZONDER KENMERK|sluit niet|pagina's veranderd" "$K.log"
grep -q "^Geschreven in" "$K.log" || stop "m61 schreef niets, log: $K.log"
grep -q "sluit niet meer hetzelfde" "$K.log" && stop "HTML kapot, log: $K.log"
python "$H/controle.py" map "$K" || stop "nog kerstresten, zie hierboven"
g add -A
g diff --cached --quiet && { echo "Niets te doen: de kerstkorting is al van de site."; exit 0; }
python "$R/d57-controle.py" links "$K" "$BASIS" || stop "nieuwe fouten in links of pagina's"
g commit -q -m "Kerstkorting weg, prijzen terug naar 19 en 49 dollar" || stop "git commit"
(cd "$K" && python "$R/../../../controle/check.py" "$BASIS" HEAD) > "$K.log3" 2>&1 || stop "check.py: $(tail -3 "$K.log3")"
g --no-pager show --shortstat --format='Commit %h  %s' HEAD
echo "KLAAR, niet gepusht."
[ -n "${PROEF:-}" ] && echo "Oefening: NIET pushen." || echo "Pushen:  git -C $K push origin HEAD:main"
