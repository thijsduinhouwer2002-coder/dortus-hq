#!/bin/bash
# Draait vanzelf als een sessie is ingekort (SessionStart, matcher compact). Wat hier uitkomt, krijgt Claude meteen te lezen.
# Doel (Thijs 7 dec 15:49 en 15:52): niets meer vergeten na het inkorten van een lange chat.
cd "$(git rev-parse --show-toplevel 2>/dev/null || echo .)" || exit 0
git pull -q --rebase --autostash origin main >/dev/null 2>&1
echo "=== Je gesprek is net ingekort. Lees dit EERST, en beweer niets over eerder zonder het hier of in de repo te checken. ==="
echo "--- Overdracht hoofdchat (organisatie/hoofdchat/HANDOFF.md; agents: alleen ter info) ---"
cat organisatie/hoofdchat/HANDOFF.md 2>/dev/null | head -80
echo "--- Laatste 12 besluiten (organisatie/besluiten.md) ---"
tail -12 organisatie/besluiten.md 2>/dev/null | cut -c1-300
echo "--- Laatste lessen (organisatie/ruflo/lessen/) ---"
ls -t organisatie/ruflo/lessen/*.json 2>/dev/null | head -8 | while read f; do python3 -c "import json,sys;print('-',json.load(open(sys.argv[1]))['entries'][0]['value'][:220])" "$f" 2>/dev/null; done
exit 0
