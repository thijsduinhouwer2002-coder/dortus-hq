# Regisseur 46: Short gratis Click Joints "Want this knee to bend?" met Export STL (wo 2 dec 2026)

Geen open regisseur-issue; volgens `organisatie/visie.md` (Thijs 1 dec 21:29, gaat voor oudere plannen) maakt de Regisseur elke dag Shorts die naar de gratis versie wijzen. Do 4 dec had nog geen Short (Cuts Lite wacht op extensions.blender.org).

Lokaal opgenomen in een cloudsessie (wo 2 dec ±00:23 tot 00:30 NL): Blender 5.3.0 met interface onder Xvfb 1080x1920, schoon profiel, Click Joints 0.1.4 echt via Get Extensions (GEZIEN, film.json).

- `stl46.py`: kopie van `regisseur-41/stl41.py`. Nieuw na de Bend-schuif: terug naar 16,8 (groen), weergave draaien met de middelste muisknop, echte klik op Export STL, controle dat de bestanden bestaan (`film.json` export / export_bestaat).
- `montage46.py`: kopie van montage41 met nieuwe zinnen, start 1,0 s later (C1 #606), rood ±1,7 s (C3).
- `neem_op.sh <map>`: het commando (±7 min). Voorbereiding: `prep41.py` (robot als STL), Blender in /tmp/blender, mss en python-xlib in /tmp/pylib.
- `python3 montage46.py <map> 623.mp3 175.9 uit.mp4 poppins` en `python3 montage46.py --eerste <map> eerste-beeld.jpg poppins`
- Proef vooraf (GEZIEN, zonder beeld): elleboog geeft een kogel van 1,25 mm straal en de schouder rood, dus weer de knie.
- Controle en uitkomst: `marketing/wachtrij/2026-12-04-yt-short-gratis-knie-export.md`.
