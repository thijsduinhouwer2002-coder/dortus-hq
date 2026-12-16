#!/bin/bash
# Ruflo aan het eind van een run: je les in een EIGEN bestand zetten (geen botsingen met andere agents).
# Gebruik: bash organisatie/ruflo/eind.sh "<één les die de volgende run tijd scheelt>" <jouw label>
cd "$(git rev-parse --show-toplevel)" || exit 0
[ -z "$1" ] && { echo "Geen les opgegeven, niets opgeslagen."; exit 0; }
L="${2:-agent}"; T="$(date -u +%Y%m%dT%H%M%S)"
F="organisatie/ruflo/lessen/${L}-${T}.json"
python3 - "$1" "$L" "$T" "$F" <<'PY'
import json,sys,time
les,label,t,f=sys.argv[1:5]
json.dump({"schema":"ruflo-memory-export/v1.1","namespace":"dortus","count":1,"entries":[{"key":f"les-{label}-{t}","namespace":"dortus","value":les,"tags":[label],"createdAt":int(time.time()*1000),"updatedAt":int(time.time()*1000)}]},open(f,"w",encoding="utf-8"),ensure_ascii=False,indent=1)
PY
echo "Les opgeslagen in $F (mee committen; geheugen.json zelf niet aanraken)."
