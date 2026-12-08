#!/usr/bin/env bash
# Blendkit-zip van Click Joints Pro met een eigen id (Bram, 3 dec 2026, #767).
#
# Waarom: Blendkit weigerde de Pro-zip 1.2.12: "An add-on with the ID click_joints already exists on Blendkit"
# (GEZIEN door de hoofdchat 3 dec 05:52), want de gratis pagina heeft dat id al. De code gebruikt overal
# __package__ en relatieve imports, dus alleen het id in het manifest verandert (click_joints -> click_joints_pro).
# De gratis-uit-stap van #114 blijft werken: Pro zoekt modules die op .click_joints eindigen en dat is de gratis.
#
#   bash blendkit-zip.sh <uit.zip>
#     bouwt Pro 1.2.18 uit 960392af (sinds #1180, 8 dec; daarvoor 1.2.17 uit 413aedc7 en 1.2.12 uit 06d47adf) (eerst GELIJK aan de geteste zip), zet id = "click_joints_pro",
#     pakt opnieuw in en eindigt met GELIJK (exit 0) of FOUT (exit 1) tegen de vaste inhoud-hash hieronder.
set -euo pipefail

COMMIT=960392af1217b87ccb5ea54cf06fcacdafb60e09
VERSIE=1.2.18
PRO_HASH=ee1b0e7a75e686be71ab8a598f19e23b892b7d7a58c529328c2e7461f5b67cb2       # gewone Pro-zip (Gumroad, Superhive)
BLENDKIT_HASH=d964578ca3e97ab8b75ca93a39229f7ab4c76348aed1240f23b36806201065f1  # zelfde 58 bestanden, alleen het id anders

uit="$(realpath -m "${1:?gebruik: blendkit-zip.sh <uit.zip>}")"
hier="$(cd "$(dirname "$0")" && pwd)"
werk="$(mktemp -d)"
trap 'rm -rf "$werk"' EXIT

bash "$hier/pro-zip-vast.sh" bouw "$COMMIT" "$VERSIE" "$werk/pro.zip" "$PRO_HASH" >/dev/null
mkdir "$werk/x"
(cd "$werk/x" && unzip -q ../pro.zip)
m="$werk/x/blender_manifest.toml"
grep -q '^id = "click_joints"$' "$m" || { echo "FOUT: id in manifest niet zoals verwacht"; exit 1; }
sed -i 's/^id = "click_joints"$/id = "click_joints_pro"/' "$m"
rm -f "$uit"
(cd "$werk/x" && zip -qrX "$uit" . -x '*__pycache__*')

set -- $(bash "$hier/pro-zip-vast.sh" inhoud "$uit")
echo "zip: $uit"
echo "zip-sha256 (verschilt per bouw, niet erg): $(sha256sum "$uit" | cut -d' ' -f1)"
echo "inhoud-hash: $1 ($2 bestanden)"
unzip -p "$uit" blender_manifest.toml | grep -E '^(id|name|version) ='
if [ "$1" = "$BLENDKIT_HASH" ]; then echo "GELIJK aan de geteste Blendkit-zip"; else echo "FOUT: verwacht $BLENDKIT_HASH"; exit 1; fi
