#!/usr/bin/env bash
# Haalt de Standard-versie (CC0 1.0, $0, geen account) van een pakket van Quaternius van itch.io.
# 1 dec 2026: itch.io zet de uploads niet meer op de productpagina, maar achter /download_url (de knop "Download").
# Gebruik: bash haal_model.sh <doelmap> [slug]
#   slug modular-character-outfits-fantasy (standaard): Male_Ranger.gltf
#   slug universal-base-characters: het hoofd (Superhero_Male_FullBody.gltf)
set -euo pipefail
DOEL="${1:-/tmp/mcof}"; SLUG="${2:-modular-character-outfits-fantasy}"; mkdir -p "$DOEL"; cd "$DOEL"
P="https://quaternius.itch.io/$SLUG"
curl -sL -c jar -b jar "$P" -o page.html
T=$(grep -o 'csrf_token" value="[^"]*' page.html | head -1 | sed 's/.*value="//')
curl -s -c jar -b jar -X POST --data-urlencode "csrf_token=$T" "$P/download_url" -o d.json
DL=$(python3 -c "import json;print(json.load(open('d.json'))['url'])")
curl -sL -c jar -b jar "$DL" -o dl.html
UP=$(grep -o 'data-upload_id="[0-9]*"' dl.html | head -1 | grep -o '[0-9]*')   # eerste upload = [Standard].zip
T=$(grep -o 'csrf_token" value="[^"]*' dl.html | head -1 | sed 's/.*value="//')
curl -s -c jar -b jar -X POST --data-urlencode "csrf_token=$T" "$P/file/$UP?source=view_game&as_props=1&after_download_lightbox=true" -o f.json
URL=$(python3 -c "import json;print(json.load(open('f.json'))['url'])")
curl -sL "$URL" -o standard.zip
unzip -o -q standard.zip -d x
find x -name "Male_Ranger.gltf" -path "*Godot-Unreal*" -o -name "Superhero_Male_FullBody.gltf" | head -1
