#!/usr/bin/env bash
# Pro-zip vastzetten zonder deadline (Bram, 29 nov 2026, #455, opdracht hoofdmanager 03:45).
#
# Waarom: de betaalde zip mag niet openbaar (besluit Thijs 15 nov 19:52) en staat daarom maar 3 dagen
# als artefact in Actions. De zip-sha verschilt per bouw (tijdstempels in de zip; dezelfde run gaf in
# 4.2.23, 5.2.3 en 5.3.0 drie verschillende sha's, GEZIEN 29 nov). De inhoud verschilt niet. Daarom zetten
# we de inhoud vast: commit plus een inhoud-hash (sha256 over alle bestandsnamen en hun sha256, op naam
# gesorteerd). Wie plakt, bouwt de zip uit die commit opnieuw en dit script zegt GELIJK of FOUT.
#
#   bash pro-zip-vast.sh inhoud <zip>                           -> drukt de inhoud-hash af
#   bash pro-zip-vast.sh bouw <commit> <versie> <uit.zip> <hash> -> bouwt de Pro-zip uit die commit,
#                                                                  zet hem op <uit.zip>, eindigt met GELIJK
#                                                                  (exit 0) of FOUT (exit 1)
set -euo pipefail

inhoud() {
  python3 -I - "$1" <<'EOF'
import hashlib, sys, zipfile
z = zipfile.ZipFile(sys.argv[1])
regels = []
for n in sorted(z.namelist()):
    if n.endswith("/") or "__pycache__" in n:
        continue
    regels.append(f"{n} {hashlib.sha256(z.read(n)).hexdigest()}")
print(hashlib.sha256("\n".join(regels).encode()).hexdigest(), len(regels))
EOF
}

case "${1:-}" in
  inhoud)
    inhoud "$2"
    ;;
  bouw)
    commit="$2"; versie="$3"; uit="$4"; verwacht="$5"
    repo="$(git rev-parse --show-toplevel)"
    git -C "$repo" cat-file -e "$commit^{commit}" 2>/dev/null || git -C "$repo" fetch -q --depth=1 origin "$commit"
    werk="$(mktemp -d)"
    git -C "$repo" archive "$commit" producten/blender-gewrichten | tar -x -C "$werk"
    (cd "$werk/producten/blender-gewrichten" && PRO_VERSIE="$versie" bash e2e/maak_zip.sh betaald >/dev/null)
    cp /tmp/click_joints_betaald.zip "$uit"
    rm -rf "$werk"
    set -- $(inhoud "$uit")
    echo "zip: $uit"
    echo "zip-sha256 (verschilt per bouw, niet erg): $(sha256sum "$uit" | cut -d' ' -f1)"
    echo "inhoud-hash: $1 ($2 bestanden)"
    unzip -p "$uit" blender_manifest.toml | grep -E '^(name|version) ='
    if [ "$1" = "$verwacht" ]; then echo "GELIJK aan de geteste zip"; else echo "FOUT: verwacht $verwacht"; exit 1; fi
    ;;
  *)
    echo "gebruik: inhoud <zip> | bouw <commit> <versie> <uit.zip> <inhoud-hash>" >&2; exit 2
    ;;
esac
