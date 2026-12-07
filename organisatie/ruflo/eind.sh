#!/bin/bash
# Ruflo aan het eind van een run: één les opslaan en het geheugen terugschrijven naar de repo.
# Gebruik: bash organisatie/ruflo/eind.sh "<één les die de volgende run tijd scheelt>" [label]
cd "$(git rev-parse --show-toplevel)" || exit 0
R="npx -y ruflo@3.84.0"
if [ -n "$1" ]; then
  $R memory store -k "les-${2:-agent}-$(date +%s)" --value "$1" --namespace dortus 2>&1 | grep -v "npm warn" | tail -1
fi
$R hooks post-task --task-id "${2:-agent}-$(date +%s)" --success true 2>&1 | grep -v "npm warn" | tail -2
$R memory export -o organisatie/ruflo/geheugen.json -n dortus 2>&1 | grep -v "npm warn" | tail -1
$R daemon stop >/dev/null 2>&1
echo "Ruflo-geheugen bijgewerkt: organisatie/ruflo/geheugen.json (mee committen)"
