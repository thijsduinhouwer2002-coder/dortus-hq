#!/usr/bin/env bash
# Blender 5.3.0 voor de workflow x48-film (kopie van x31-film). Bewaard bestand (actions/cache) gaat voor; anders downloaden, met twee spiegels.
set -eu
T=${1:-/tmp/blender-cache}/blender-5.3.0-linux-x64.tar.xz; mkdir -p "$(dirname "$T")" /tmp/blender; B=release/Blender5.3/blender-5.3.0-linux-x64.tar.xz
if [ ! -s "$T" ]; then
  for u in "https://download.blender.org/$B" "https://ftp.nluug.nl/pub/graphics/blender/$B" "https://mirrors.ocf.berkeley.edu/blender/$B"; do
    curl -fsSL --retry 3 --retry-delay 10 -o "$T" "$u" && break; echo "niet gelukt: $u"; rm -f "$T"
  done
fi
[ -s "$T" ] || { echo "FOUT: Blender niet te downloaden"; exit 1; }
tar -xf "$T" -C /tmp/blender --strip-components=1; /tmp/blender/blender --version | head -1
