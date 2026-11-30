# Regisseur 41: Short gratis Click Joints aan een actiefiguur-STL, "Figure STL that can't bend?" (#600)

Lokaal opgenomen in een cloudsessie (ma 30 nov 2026 ±04:20 tot 04:30 NL): Blender 5.3.0 met interface onder Xvfb 1080x1920, schoon gebruikersprofiel zonder add-ons. Zelfde motor en zelfde echte installatie als regisseur-40 (Click Joints 0.1.1 van extensions.blender.org via Edit > Preferences > Get Extensions, GEZIEN in film.json `versie [0, 1, 1]`).

Anders dan regisseur-40:
- De figuur is een **STL zonder gewrichten en zonder rig**: `prep41.py` schrijft de robot van Dortus (`../studio/figuur_robot.py`, eigen werk) als één gesloten mesh naar `actiefiguur.stl`; de opname laadt die met de STL-import van Blender (niet in beeld) in een scène in millimeters. Een STL heeft geen kleuren, dus de weergave staat op Solid, Color: Single (oranje E8743B), zoals een gebruiker zelf kiest.
- Haak "Figure STL that can't bend?" (vraag aan de kijker, beeld 1).
- Daans K1 en K2 uit #591: het stuk Get Extensions is 6,6 s in plaats van 9,8 s (klik op Get Extensions, zoeken, Install op de rij, alles in één beeld) en de band staat daar op y 1450 in het lege deel van het venster, zodat hij de rij en Install niet bedekt. Inzoomen kon niet: de rij met Install loopt over de hele breedte.

Aanroep (zoals regisseur-40):
- `blender -b --python prep41.py -- /tmp/click_joints.zip actiefiguur.stl` (zip van `producten/blender-gewrichten/e2e/maak_zip.sh`, alleen voor Make watertight vooraf)
- `xvfb-run -a --server-args="-screen 0 1080x1920x24 -noreset" blender --gpu-backend opengl -p 0 0 1080 1920 start.blend --python stl41.py -- <map> - actiefiguur.stl` met `LIBGL_ALWAYS_SOFTWARE=1`, `CJ_PYLIB` (mss, python-xlib), `CJ_MID_Z=110` en lege `BLENDER_USER_*`. Duurt ±9 min.
- `python3 montage41.py <map> 623.mp3 175.9 <uit.mp4> poppins` en `python3 montage41.py --eerste <map> eerste-beeld-r1.jpg poppins`

## Eerlijk over de opname
- De 3D-cursor staat bij het begin van de knie al midden in de knie (18,5 / -1 / 57 mm) en de as op "3D cursor", net als in regisseur-40 (Daan akkoord #591). Shift + rechtsklik zet de cursor op de huid (GEZIEN: -14,6 mm diep in een proef van vanochtend), daar is het te dun voor een kogel. De film toont dus alleen de klik op het been en de klik op Place joint, en zegt "One click: Place joint".
- Online toegang stond vooraf aan. Het venster Preferences zet het script op een vaste plek (onder Xvfb is er geen vensterbeheer). De muiswijzer is op de echte plek getekend.
- Uitkomst in de opname (GEZIEN, film.json): 2 delen, passing groen ("Good fit"), kogel 13 mm, "Bends ±20°", bij Bend 25 rood; vangnet leeg.
- Nergens staat dat wij printten of dat iets klikt.

## Controle (GEZIEN)
ffprobe 1080x1920, 30/1, 626 beelden, 20,87 s, 0 tijdstempels buiten 1/30 s; geluid_check GOED (-13,4 dB gemiddeld, piek -2,1 dB); 21 beelden in `strook.jpg` en 3 groot bekeken (eerste beeld, Install met "Installed click_joints", uitslag).

## Keuring
Daan ja 8 (#606, formulier `platformen/blender/keuring/2026-11-30-short-gratis-stl-knie-606.md`). Zijn kan-punten C1 (haak na ±2,5 s laten overgaan in de klik op het been) en C3 ("Too far? It turns red" ±1,5 s in plaats van 3 s) zijn in deze versie niet gedaan: de ruwe opname (`scherm-ruw.ts`) stond alleen in de cloudsessie van 30 nov ±04:30 en is weg, en knippen in de mp4 geeft een springende muis. Ze gaan mee in de volgende Short, samen met C2 (het onderbeen echt ±20° laten kantelen, zodat je "poseable" ziet).
