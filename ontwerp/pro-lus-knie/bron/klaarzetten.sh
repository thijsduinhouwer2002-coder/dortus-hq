#!/usr/bin/env bash
# Blender 5.3.0 naar /tmp/blender en de Pro-zip 1.2.12 naar /tmp/click_joints_betaald.zip (zelfde als pro-bewijsbeeld.yml).
set -euo pipefail
B="release/Blender5.3/blender-5.3.0-linux-x64.tar.xz"
for u in "https://download.blender.org/$B" "https://ftp.nluug.nl/pub/graphics/blender/$B" "https://mirrors.ocf.berkeley.edu/blender/$B"; do
  curl -fsSL --retry 3 --retry-delay 10 -o /tmp/blender.tar.xz "$u" && break; rm -f /tmp/blender.tar.xz
done
[ -s /tmp/blender.tar.xz ] || { echo "FOUT: Blender niet te downloaden"; exit 1; }
mkdir -p /tmp/blender && tar -xf /tmp/blender.tar.xz -C /tmp/blender --strip-components=1 && rm /tmp/blender.tar.xz
sudo apt-get install -y -q libxi6 libxxf86vm1 libxfixes3 libxrender1 libxkbcommon0 libsm6 libice6 libgl1 libegl1 >/dev/null || true
(cd producten/blender-gewrichten && PRO_VERSIE=1.2.12 bash e2e/maak_zip.sh betaald)
sha256sum /tmp/click_joints_betaald.zip
