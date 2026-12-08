#!/usr/bin/env bash
# Leverscript beeldje (#1188): VRoid-avatar naar één dicht beeldje met voet en magneetgat.
#   bash levering/maak_beeldje.sh <bestand.vrm> <hoogte_cm> <stand|wave> <uitmap>
# Blender: $BLENDER of /tmp/blender/blender; BLENDER=python3 gebruikt pip bpy. Pro: $PRO_ZIP, anders de betaalde zip van main.
# Uit: <uitmap>/<naam>_figurine_<hoogte>cm_<houding>.zip met figurine.stl, figurine.jpg en README.txt.
# Geen klantbestanden in de repo: zet <uitmap> buiten de repo en wis het .vrm na levering.
set -euo pipefail
[ $# -eq 4 ] || { echo "gebruik: $0 <bestand.vrm> <hoogte_cm> <stand|wave> <uitmap>"; exit 2; }
vrm="$(realpath "$1")"; hoogte="$2"; houding="$3"; uit="$(mkdir -p "$4" && realpath "$4")"
hier="$(cd "$(dirname "$0")" && pwd)"
blender="${BLENDER:-/tmp/blender/blender}"
pro="${PRO_ZIP:-$(PRO_VERSIE="${PRO_VERSIE:-1.2.19}" bash "$hier/../e2e/maak_zip.sh" betaald | tail -n 1)}"
naam="$(basename "$vrm" .vrm | tr -c 'A-Za-z0-9_-' '_' | sed 's/_*$//')"
werk="$(mktemp -d)"
d="$(mktemp -d)"  # lege Blender-instellingen: Pro van deze zip, niets anders
trap 'rm -rf "$werk" "$d"' EXIT
if [ "$blender" = python3 ]; then
  cmd=(python3 "$hier/maak_beeldje.py")
else
  cmd=("$blender" -b --factory-startup --python "$hier/maak_beeldje.py")
fi
BLENDER_USER_RESOURCES="$d" BLENDER_USER_CONFIG="$d/config" BLENDER_USER_EXTENSIONS="$d/extensions" \
  "${cmd[@]}" -- "$pro" "$vrm" "$hoogte" "$houding" "$werk/beeldje" 2>&1 | tee "$uit/${naam}_beeldje.log"
grep -q "\[cj-beeldje\] KLAAR" "$uit/${naam}_beeldje.log" || { echo "MISLUKT: zie $uit/${naam}_beeldje.log"; cp "$werk/beeldje/uitslag.json" "$uit/${naam}_beeldje_uitslag.json" 2>/dev/null || true; exit 1; }
cp "$werk/beeldje/uitslag.json" "$uit/${naam}_beeldje_uitslag.json"
cp "$werk/beeldje/figurine.jpg" "$uit/${naam}_figurine_${houding}.jpg"
zip_pad="$uit/${naam}_figurine_${hoogte}cm_${houding}.zip"
rm -f "$zip_pad"
(cd "$werk/beeldje" && zip -qr "$zip_pad" figurine.stl figurine.jpg README.txt)
echo "BEELDJE $zip_pad"
