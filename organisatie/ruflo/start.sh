#!/bin/bash
# Ruflo aan het begin van een run: gedeeld geheugen inlezen en lessen bij je taak zoeken.
# Gebruik: bash organisatie/ruflo/start.sh "<korte omschrijving van je taak>"
cd "$(git rev-parse --show-toplevel)" || exit 0
R="npx -y ruflo@3.84.0"
export RUFLO_NO_SKILLS_SH=1
$R memory import -i organisatie/ruflo/geheugen.json 2>&1 | grep -v "npm warn" | tail -2
$R hooks pre-task --description "${1:-onbekende taak}" 2>&1 | grep -v "npm warn" | tail -8
echo "== Lessen bij je taak (Ruflo-geheugen):"
$R memory search -q "${1:-dortus}" --namespace dortus --limit 5 2>&1 | grep -v "npm warn" | tail -12
