#!/bin/bash
# Haalt de originele Dummy 13 v1.0-bestanden (soozafone, CC BY 4.0) van Printables naar /tmp/d13dl.
# Alleen de Printables-bestanden gebruiken: de MakerWorld-kopie heeft een andere licentie (CC BY-NC).
# Daarna: python3 build.py /tmp/d13out && python3 plate.py && python3 verify.py
set -e
mkdir -p /tmp/d13dl && cd /tmp/d13dl
# frame: knie en elleboog, heup en schouder, enkel, dij, bovenarm, onderarm, scheen, heupen, sleutelbeen
for id in 4184820 4184823 4184821 4184829 4184827 4184830 4184832 4184831 4184833; do
  L=$(curl -s -X POST https://api.printables.com/graphql/ -H 'Content-Type: application/json' \
    -d "{\"query\":\"mutation G(\$id: ID!, \$printId: ID!, \$fileType: DownloadFileTypeEnum!, \$source: DownloadSourceEnum!) { getDownloadLink(id: \$id, printId: \$printId, fileType: \$fileType, source: \$source) { ok output { link } } }\",\"variables\":{\"id\":\"$id\",\"printId\":\"981111\",\"fileType\":\"stl\",\"source\":\"model_detail\"}}" \
    | python3 -c "import json,sys; print(json.load(sys.stdin)['data']['getDownloadLink']['output']['link'])")
  curl -s -o "$(basename "$L")" "$L"
done
ls -la
