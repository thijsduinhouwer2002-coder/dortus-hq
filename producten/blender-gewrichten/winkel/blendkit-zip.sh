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

COMMIT="${CJ_COMMIT:-3e5a5e97a3127f078954141b8eacf92db7c98aba}"  # de code van 1.2.23 (plak-1.2.23.md)
VERSIE=1.2.23
PRO_HASH=a342721c8cbded8296d4ba6552ec3aab126fad9d0b8e9c352c667e629f2a7462       # gewone Pro-zip (Gumroad, Superhive)
BLENDKIT_HASH=36717e24e1cb9162d448d5293b55025b18cad0e6295e398c328e3f2b19e508f8  # zelfde 63 bestanden, alleen het id anders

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
