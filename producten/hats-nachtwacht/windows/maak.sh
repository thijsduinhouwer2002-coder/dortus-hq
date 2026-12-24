#!/bin/bash
# bash windows/maak.sh <uitmap> [win32|linux]: maakt een map met het spel als programma. Geen installatie nodig.
set -euo pipefail
V=45.8.2; P=${2:-win32}; HIER=$(cd "$(dirname "$0")" && pwd); UIT=$1; Z=electron-v$V-$P-x64.zip; C=${TMPDIR:-/tmp}/electron-$V; NAAM="Hats of the Fallen"
mkdir -p "$C" "$UIT"; B=https://github.com/electron/electron/releases/download/v$V
[ -f "$C/$Z" ] || { curl -fsSL -o "$C/$Z.deel" "$B/$Z"; mv "$C/$Z.deel" "$C/$Z"; }
curl -fsSL "$B/SHASUMS256.txt" | grep -F "*$Z" | sed "s#\*#$C/#" | sha256sum -c -
D="$UIT/$NAAM"; [ -e "$D" ] && { echo "bestaat al: $D"; exit 1; }
mkdir -p "$D"; unzip -q "$C/$Z" -d "$D"; rm -f "$D/resources/default_app.asar"; mkdir "$D/resources/app"
cp "$HIER/main.js" "$HIER/package.json" "$D/resources/app/"; python3 "$HIER/../build.py" "$D/resources/app/spel.html"
if [ "$P" = win32 ]; then mv "$D/electron.exe" "$D/$NAAM.exe"; else mv "$D/electron" "$D/hats"; fi
find "$D/locales" -name '*.pak' ! -name 'en-US.pak' ! -name 'nl.pak' -delete
