#!/usr/bin/env bash
# Blendkit-zip van Click Joints Pro met een eigen id (Bram, 3 dec 2026, #767).
#
# Waarom: Blendkit weigerde de Pro-zip 1.2.12: "An add-on with the ID click_joints already exists on Blendkit"
# (GEZIEN door de hoofdchat 3 dec 05:52), want de gratis pagina heeft dat id al. De code gebruikt overal
# __package__ en relatieve imports, dus alleen het id in het manifest verandert (click_joints -> click_joints_pro).
# De gratis-uit-stap van #114 blijft werken: Pro zoekt modules die op .click_joints eindigen en dat is de gratis.
#
#   bash blendkit-zip.sh <uit.zip>
#     bouwt Pro 1.2.12 uit 06d47adf (eerst GELIJK aan de geteste zip), zet id = "click_joints_pro",
#     pakt opnieuw in en eindigt met GELIJK (exit 0) of FOUT (exit 1) tegen de vaste inhoud-hash hieronder.
set -euo pipefail

COMMIT=06d47adfb7279363bd52d4dd6206cb0e2554596d
VERSIE=1.2.12
PRO_HASH=aafdab907e868d31e50c6949cba66711eb9588bef504969a5f38b3dbe765b795       # gewone Pro-zip (Gumroad, Superhive)
BLENDKIT_HASH=249e7af882ed23242abcdc3e7cd9ff9c2e718de7d9668098dd6de18e08715c3a  # zelfde 50 bestanden, alleen het id anders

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
