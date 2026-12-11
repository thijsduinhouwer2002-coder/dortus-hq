#!/usr/bin/env bash
# Blendkit-zip van Click Joints Pro met een eigen id (Bram, 3 dec 2026, #767).
#
# Waarom: Blendkit weigerde de Pro-zip 1.2.12: "An add-on with the ID click_joints already exists on Blendkit"
# (GEZIEN door de hoofdchat 3 dec 05:52), want de gratis pagina heeft dat id al. De code gebruikt overal
# __package__ en relatieve imports, dus alleen het id in het manifest verandert (click_joints -> click_joints_pro).
# De gratis-uit-stap van #114 blijft werken: Pro zoekt modules die op .click_joints eindigen en dat is de gratis.
#
#   bash blendkit-zip.sh <uit.zip>
#     bouwt Pro 1.2.23 uit de commit van plak-1.2.23.md (11 dec, of CJ_COMMIT; daarvoor 1.2.22 uit de commit van plak-1.2.22.md, 1.2.21 uit f397134c, 1.2.20 uit d9e0a114, 1.2.19 uit 466f4585, 1.2.18 uit 960392af, 1.2.17 uit 413aedc7 en 1.2.12 uit 06d47adf) (eerst GELIJK aan de geteste zip), zet id = "click_joints_pro",
#     pakt opnieuw in en eindigt met GELIJK (exit 0) of FOUT (exit 1) tegen de vaste inhoud-hash hieronder.
set -euo pipefail

COMMIT="${CJ_COMMIT:-$(git -C "$(dirname "$0")" log -1 --format=%H -- plak-1.2.23.md)}"
VERSIE=1.2.23
PRO_HASH=142afc4de87faad5dcaafe49f8bd4fff083a917493459b1b989b268abfd7bf7c       # gewone Pro-zip (Gumroad, Superhive)
BLENDKIT_HASH=c39e73728d16356058dde5b12028d49b3f5f74730b9cc60f73d63a229df7808e  # zelfde 63 bestanden, alleen het id anders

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
