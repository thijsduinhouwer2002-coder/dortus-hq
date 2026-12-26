#!/usr/bin/env bash
# Zet Blender 5.3.0, het voorbeeldfiguur en de Pro-zip klaar in /tmp (nooit in een artefactmap). bash klaar.sh <map met de broncode van Pro>
set -euo pipefail
HIER="$(cd "$(dirname "$0")" && pwd)"; BRON="$1/producten/blender-gewrichten"
bash "$HIER/../x31-film/klaarzetten.sh"
echo "$AVATAR_SHA  $HIER/../x46-touch-set/bron/D.glb" | sha256sum -c
(cd "$BRON" && bash e2e/maak_zip.sh betaald > /dev/null)
I=$(bash "$BRON/winkel/pro-zip-vast.sh" inhoud /tmp/click_joints_betaald.zip)
[ "${I%% *}" = "$PRO_INHOUD" ] || { echo "FOUT: dit is niet de verkochte Pro $PRO_VERSIE: $I"; exit 1; }
echo "Pro $PRO_VERSIE: inhoud gelijk aan de verkochte zip"
