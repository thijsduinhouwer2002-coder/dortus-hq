#!/usr/bin/env bash
# Pakt Click Cuts in als extensie-zip: /tmp/click_cuts.zip (daarna: blender --command extension validate).
# Met "superhive" als argument: /tmp/click_cuts_superhive.zip, dezelfde zip plus winkel.txt, zodat de vraag om
# een review naar Superhive linkt in plaats van Gumroad (kopers kunnen alleen beoordelen waar ze kochten, #637).
set -euo pipefail
cd "$(dirname "$0")/.."
if [ "${1:-}" = "superhive" ]; then
  uit=/tmp/click_cuts_superhive.zip
  rm -f "$uit"
  tmp=$(mktemp -d)
  cp -r split_joints/. "$tmp/"
  find "$tmp" -name '__pycache__' -prune -exec rm -rf {} +
  printf 'superhive\n' > "$tmp/winkel.txt"
  (cd "$tmp" && zip -qr "$uit" .)
  rm -rf "$tmp"
  echo "$uit"
  exit 0
fi
rm -f /tmp/click_cuts.zip
(cd split_joints && zip -qr /tmp/click_cuts.zip . -x '*__pycache__*' -x 'winkel.txt')
echo /tmp/click_cuts.zip
