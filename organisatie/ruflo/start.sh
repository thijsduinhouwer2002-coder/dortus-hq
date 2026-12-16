#!/bin/bash
# Gebruik: bash organisatie/ruflo/start.sh "<korte omschrijving van je taak>"
cd "$(git rev-parse --show-toplevel)" || exit 0
R=(npx -y ruflo@3.84.0)
# Alleen voor dit script. Laat een draaiende daemon en de keuze van de gebruiker met rust.
export RUFLO_NO_SKILLS_SH=1 RUFLO_DAEMON_AUTOSTART=0

pakket=$(mktemp) || exit 0
taak=${1:-dortus}
lokaal=0
pakket_ok=ja
trap 'rm -f -- "$pakket"' EXIT
if timeout 15 python3 organisatie/ruflo/bundel.py >"$pakket"; then
    if ! importlog=$(timeout 60 "${R[@]}" memory import -i "$pakket" 2>&1); then
        echo "Ruflo-import niet voltooid." >&2
        lokaal=1
    elif [[ $importlog == *"hash-based embeddings"* ]]; then
        lokaal=1
    fi
else
    pakket_ok=nee
    echo "Bundelen mislukt. Zoek verder in het bestaande geheugen." >&2
fi

echo "== Lessen bij je taak (Ruflo-geheugen):"
if (( ! lokaal )); then
    if ! resultaat=$(timeout 60 "${R[@]}" memory search -q "$taak" --namespace dortus --limit 5 2>&1) ||
        [[ $resultaat == *"hash-based embeddings"* ]]; then
        lokaal=1
    else
        printf '%s\n' "$resultaat" | grep -E '^\||Found|No results|Partial result' | tail -9
    fi
fi
if (( lokaal )); then
    if [[ $pakket_ok == ja ]]; then
        echo "Ruflo-zoekmodel of import niet beschikbaar. Zoek lokaal op woorden." >&2
        timeout 15 python3 organisatie/ruflo/bundel.py "$pakket" "$taak"
    else
        echo "Ruflo kon het geheugen niet doorzoeken." >&2
    fi
fi
exit 0
