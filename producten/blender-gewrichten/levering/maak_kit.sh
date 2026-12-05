#!/usr/bin/env bash
# Proef A (#932): VRoid-avatar naar printkit-zip.
#   bash levering/maak_kit.sh <bestand.vrm> <hoogte_cm> <uitmap>
# Blender: $BLENDER of /tmp/blender/blender. Pro: $PRO_ZIP, anders bouwt dit de betaalde zip van main (e2e/maak_zip.sh).
# Uit: <uitmap>/<naam>_print_kit_<hoogte>cm.zip met parts/, fit_test/, exploded.jpg en README.txt.
# Geen klantbestanden in de repo: zet <uitmap> buiten de repo en wis het .vrm na levering.
set -euo pipefail
[ $# -eq 3 ] || { echo "gebruik: $0 <bestand.vrm> <hoogte_cm> <uitmap>"; exit 2; }
vrm="$(realpath "$1")"; hoogte="$2"; uit="$(mkdir -p "$3" && realpath "$3")"
hier="$(cd "$(dirname "$0")" && pwd)"
blender="${BLENDER:-/tmp/blender/blender}"
pro="${PRO_ZIP:-$(bash "$hier/../e2e/maak_zip.sh" betaald | tail -n 1)}"
naam="$(basename "$vrm" .vrm | tr -c 'A-Za-z0-9_-' '_' | sed 's/_*$//')"
werk="$(mktemp -d)"
d="$(mktemp -d)"  # lege Blender-instellingen: Pro van deze zip, niets anders
trap 'rm -rf "$werk" "$d"' EXIT
tijd=(); [ -x /usr/bin/time ] && tijd=(/usr/bin/time -v)
BLENDER_USER_RESOURCES="$d" BLENDER_USER_CONFIG="$d/config" BLENDER_USER_EXTENSIONS="$d/extensions" \
  "${tijd[@]}" "$blender" -b --factory-startup --python "$hier/maak_kit.py" -- "$pro" "$vrm" "$hoogte" "$werk/kit" \
  2>&1 | tee "$uit/${naam}.log"
grep -q "\[cj-kit\] KLAAR" "$uit/${naam}.log" || { echo "MISLUKT: zie $uit/${naam}.log en $werk/kit/uitslag.json"; cp "$werk/kit/uitslag.json" "$uit/${naam}_uitslag.json" 2>/dev/null || true; exit 1; }
cp "$werk/kit/uitslag.json" "$uit/${naam}_uitslag.json"
zip_pad="$uit/${naam}_print_kit_${hoogte}cm.zip"
rm -f "$zip_pad"
(cd "$werk/kit" && zip -qr "$zip_pad" parts fit_test exploded.jpg README.txt)
echo "KIT $zip_pad"
