#!/usr/bin/env bash
# Haalt "Modular Character Outfits - Fantasy [Standard]" van Quaternius (CC0 1.0) gratis van itch.io.
# Geen account, geen betaling: de Standard-versie kost $0 (de Source-versie is betaald, die halen we niet).
# Gebruik: bash haal_model.sh <doelmap>
set -euo pipefail
DOEL="${1:-/tmp/mcof}"; mkdir -p "$DOEL"; cd "$DOEL"
P=https://quaternius.itch.io/modular-character-outfits-fantasy
curl -sL -c jar -b jar "$P" -o page.html
T=$(grep -o 'csrf_token" value="[^"]*' page.html | head -1 | sed 's/.*value="//')
UP=$(grep -o 'data-upload_id="[0-9]*"' page.html | head -1 | grep -o '[0-9]*')   # eerste upload = [Standard].zip
curl -s -c jar -b jar -X POST --data-urlencode "csrf_token=$T" "$P/file/$UP?source=view_game&as_props=1&after_download_lightbox=true" -o f.json
URL=$(python3 -c "import json;print(json.load(open('f.json'))['url'])")
curl -sL "$URL" -o standard.zip
unzip -o -q standard.zip -d x
echo "$DOEL/x/Modular Character Outfits - Fantasy[Standard]/Exports/glTF (Godot-Unreal)/Outfits/Male_Ranger.gltf"
