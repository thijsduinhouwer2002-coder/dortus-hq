#!/usr/bin/env bash
# Pakt Click Cuts Lite in als extensie-zip: /tmp/click_cuts_lite.zip (daarna: blender --command extension validate).
set -euo pipefail
cd "$(dirname "$0")"
rm -f /tmp/click_cuts_lite.zip
(cd click_cuts_lite && zip -qr /tmp/click_cuts_lite.zip . -x '*__pycache__*')
echo /tmp/click_cuts_lite.zip
