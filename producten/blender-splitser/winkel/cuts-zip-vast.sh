#!/usr/bin/env bash
# Click Cuts-zip vastzetten zonder deadline (Bram, 4 dec 2026, #827). Zelfde werkwijze als
# producten/blender-gewrichten/winkel/pro-zip-vast.sh (Daan ja, #455).
#
# Waarom: de betaalde zip mag niet openbaar (besluit Thijs 15 nov 19:52) en staat als kandidaat maar 3 dagen
# in Actions; het vastzetten met een tag werd steeds geweigerd (HTTP 403). De zip-sha verschilt per bouw
# (tijdstempels), de inhoud niet. Daarom zetten we de inhoud vast: commit plus inhoud-hash (sha256 over alle
# bestandsnamen en hun sha256, op naam gesorteerd). Wie plakt, bouwt de zip uit die commit opnieuw en dit
# script zegt GELIJK of FOUT.
#
#   bash cuts-zip-vast.sh inhoud <zip>                             -> drukt de inhoud-hash af
#   bash cuts-zip-vast.sh bouw <commit> <soort> <uit.zip> <hash>   -> soort: gumroad of superhive; bouwt de zip
#                                                                    uit die commit met e2e/maak_zip.sh, eindigt
#                                                                    met GELIJK (exit 0) of FOUT (exit 1)
set -euo pipefail

inhoud() {
  python3 -I - "$1" <<'PY'
import hashlib, sys, zipfile
z = zipfile.ZipFile(sys.argv[1])
regels = []
for n in sorted(z.namelist()):
    if n.endswith("/") or "__pycache__" in n:
        continue
    regels.append(f"{n} {hashlib.sha256(z.read(n)).hexdigest()}")
print(hashlib.sha256("\n".join(regels).encode()).hexdigest(), len(regels))
PY
}

case "${1:-}" in
  inhoud)
    inhoud "$2"
    ;;
  bouw)
    commit="$2"; soort="$3"; uit="$4"; verwacht="$5"
    case "$soort" in
      gumroad) arg=""; gebouwd=/tmp/click_cuts.zip ;;
      superhive) arg="superhive"; gebouwd=/tmp/click_cuts_superhive.zip ;;
      *) echo "soort moet gumroad of superhive zijn" >&2; exit 2 ;;
    esac
    repo="$(git rev-parse --show-toplevel)"
    git -C "$repo" cat-file -e "$commit^{commit}" 2>/dev/null || git -C "$repo" fetch -q --depth=1 origin "$commit"
    werk="$(mktemp -d)"
    git -C "$repo" archive "$commit" producten/blender-splitser/split_joints producten/blender-splitser/e2e/maak_zip.sh | tar -x -C "$werk"
    (cd "$werk/producten/blender-splitser" && bash e2e/maak_zip.sh $arg >/dev/null)
    cp "$gebouwd" "$uit"
    rm -rf "$werk"
    set -- $(inhoud "$uit")
    echo "zip: $uit"
    echo "zip-sha256 (verschilt per bouw, niet erg): $(sha256sum "$uit" | cut -d' ' -f1)"
    echo "inhoud-hash: $1 ($2 bestanden)"
    unzip -p "$uit" blender_manifest.toml | grep -E '^(id|name|version) ='
    if [ "$1" = "$verwacht" ]; then echo "GELIJK aan de geteste zip"; else echo "FOUT: verwacht $verwacht"; exit 1; fi
    ;;
  *)
    echo "gebruik: inhoud <zip> | bouw <commit> <gumroad|superhive> <uit.zip> <inhoud-hash>" >&2; exit 2
    ;;
esac
