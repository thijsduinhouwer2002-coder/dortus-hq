#!/bin/bash
# Ruflo aan het begin van een run: alle lessen inlezen en de lessen bij je taak tonen.
# Gebruik: bash organisatie/ruflo/start.sh "<korte omschrijving van je taak>"
# Elk commando heeft een tijdslimiet, zodat dit nooit je run ophoudt.
cd "$(git rev-parse --show-toplevel)" || exit 0
R="npx -y ruflo@3.84.0"
export RUFLO_NO_SKILLS_SH=1
timeout 60 $R memory import -i organisatie/ruflo/geheugen.json >/dev/null 2>&1
for f in organisatie/ruflo/lessen/*.json; do [ -f "$f" ] && timeout 30 $R memory import -i "$f" >/dev/null 2>&1; done
echo "== Lessen bij je taak (Ruflo-geheugen):"
timeout 60 $R memory search -q "${1:-dortus}" --namespace dortus --limit 5 2>&1 | grep -v "npm warn" | grep -E "^\||Found" | tail -9
timeout 10 $R daemon stop >/dev/null 2>&1
exit 0
