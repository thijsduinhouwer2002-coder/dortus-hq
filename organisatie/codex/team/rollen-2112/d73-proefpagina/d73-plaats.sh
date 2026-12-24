#!/usr/bin/env bash
# D73: proefpagina op dortus.com klaarzetten in een verse kopie van de nieuwste live site. COMMIT NIET, PUSHT NIET.
#   bash d73-plaats.sh          kopie maken, pagina zetten, controleren
#   bash d73-plaats.sh kijk     hetzelfde, en daarna lokaal openen op http://localhost:8073/click-joints/try/ (stoppen met Ctrl+C)
set -uo pipefail
export PYTHONUTF8=1
R=$(cygpath -m "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)")
SITE=${SITE:-C:/Users/thijs/Projects/dortus-site}
K=$(cygpath -m "${TEMP:-/tmp}")/d73-site-$(date +%d%H%M%S)
stop() { echo; echo "GESTOPT: $*"; echo "Er is niets gepusht."; exit 1; }
git -C "$SITE" fetch -q origin main || stop "ophalen van de live site lukt niet"
BASIS=$(git -C "$SITE" rev-parse FETCH_HEAD)
git -C "$SITE" -c core.autocrlf=false worktree add -q --detach "$K" "$BASIS" || stop "de kopie maken lukt niet"
echo "Live site: ${BASIS:0:7}   kopie: $K"
python "$R/d73-site.py" "$K" || stop "zie hierboven"
git -C "$K" -c core.autocrlf=false add -A
python "$R/../d57-controle.py" links "$K" "$BASIS" || stop "fout in links, ankers of sitemap"
git -C "$K" --no-pager diff --cached --stat
echo
echo "KLAAR, niets gecommit. Vastleggen: git -C $K commit -m 'Click Joints: probeer het met onze robot'   Pushen: git -C $K push origin HEAD:main"
echo "Opruimen:  git -C $SITE worktree remove --force $K"
if [ "${1:-}" = kijk ]; then
  echo "Kijken:    http://localhost:8073/click-joints/try/   (telt niet mee in de meter)"
  python -m http.server 8073 --bind 127.0.0.1 --directory "$K"
fi
