#!/bin/bash
# Maakt rose-test-print.zip uit de kaart en de STL's van ../speelgoed/gratis-roos. Bouwt en keurt die eerst opnieuw.
set -euo pipefail
cd "$(dirname "$0")"
bron=../speelgoed/gratis-roos
node "$bron/maak.js" | tee /dev/stderr | grep -q "^ALLES GOED"
klad=$(mktemp -d); trap 'rm -rf "$klad"' EXIT
cp TEST-CARD.txt "$bron"/stl/*.stl "$klad"
cp "$bron/dicht-open.png" "$klad/render-not-a-photo.png"
rm -f rose-test-print.zip
(cd "$klad" && zip -qX9 uit.zip TEST-CARD.txt render-not-a-photo.png ./*.stl)
mv "$klad/uit.zip" rose-test-print.zip
unzip -l rose-test-print.zip
