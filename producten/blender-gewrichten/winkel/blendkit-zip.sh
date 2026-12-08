#!/usr/bin/env bash
# Blendkit-zip van Click Joints Pro met een eigen id (Bram, 3 dec 2026, #767).
#
# Waarom: Blendkit weigerde de Pro-zip 1.2.12: "An add-on with the ID click_joints already exists on Blendkit"
# (GEZIEN door de hoofdchat 3 dec 05:52), want de gratis pagina heeft dat id al. De code gebruikt overal
# __package__ en relatieve imports, dus alleen het id in het manifest verandert (click_joints -> click_joints_pro).
# De gratis-uit-stap van #114 blijft werken: Pro zoekt modules die op .click_joints eindigen en dat is de gratis.
#
#   bash blendkit-zip.sh <uit.zip>
#     bouwt Pro 1.2.19 uit 466f4585 (9 dec, tak place-hinge-weigert, met de mm-fix van #1182; daarvoor 1.2.18 uit 960392af, 1.2.17 uit 413aedc7 en 1.2.12 uit 06d47adf) (eerst GELIJK aan de geteste zip), zet id = "click_joints_pro",
#     pakt opnieuw in en eindigt met GELIJK (exit 0) of FOUT (exit 1) tegen de vaste inhoud-hash hieronder.
set -euo pipefail

COMMIT=466f45859d2f59c1ff1ea3e1d77a1f59da401252
VERSIE=1.2.19
PRO_HASH=8ecc8346c7cde87a141392e14e42515a07343421cabc72b77743409342381d3d       # gewone Pro-zip (Gumroad, Superhive)
BLENDKIT_HASH=a2c4560594bb77fd532cff196f1e30337f701f25a37ea4de99652f30f751440b  # zelfde 59 bestanden, alleen het id anders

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
