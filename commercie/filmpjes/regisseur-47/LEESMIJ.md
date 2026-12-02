# Regisseur 47: Short gratis Click Joints "Will this knee be too tight?" (speling), wo 2 dec 2026

Geen open regisseur-issue; volgens `organisatie/visie.md` (2 Shorts per dag, alles naar de gratis versie). Vr 5 dec had geen geldige YouTube Short (tip-val vervallen).

Lokaal opgenomen in een cloudsessie (wo 2 dec ±02:30 NL): Blender 5.3.0 met interface onder Xvfb 1080x1920, schoon profiel, Click Joints 0.1.4 echt via Get Extensions (GEZIEN, film.json).

- `stl47.py`: kopie van `regisseur-46/stl46.py`. Nieuw: vóór Place joint een echte klik op het veld Clearance en "0.3" typen; de Bend-schuif in één vloeiende sleep tot net onder de grens (doel bends min 1) en daar laten staan; weergave draaien; Export STL.
- `neem_op.sh <map>`: het .blend staat in `/home/max/Documents/robot/`, zodat de statusbalk na de export een gewone map toont (Daan kan-punt #763).
- `montage47.py`: kopie van montage46 met nieuwe zinnen (gemeten speling uit film.json).
- `python3 montage47.py <map> 623.mp3 175.9 uit.mp4 poppins` en `python3 montage47.py --eerste <map> eerste-beeld.jpg poppins`
- Voorbereiding: Blender 5.3.0 van download.blender.org in /tmp/blender, mss en python-xlib in /tmp/pylib, robot-STL met `regisseur-41/prep41.py`.
- Les uit opname 1 (weggegooid): met 2 tot 4 px per beeld slepen ziet Blender als een klik (veld gaat in tekstinvoer) en rondt het de waarde per stap af (Clearance kwam maar op 0,22, Bend bleef 0). Dus: typen in het veld, en slepen met één vloeiende beweging (glij), zoals in r46.
- Controle en uitkomst: `marketing/wachtrij/2026-12-05-yt-short-gratis-speling.md`.
