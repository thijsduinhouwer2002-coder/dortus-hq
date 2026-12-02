# Regisseur 49: Short gratis Click Joints "Will this leg swing at the hip?" (heup), wo 2 dec 2026

Geen open regisseur-issue; volgens `organisatie/visie.md` (2 Shorts per dag, alles naar de gratis versie). Zo 7 dec had geen geldige YouTube Short (tip-export vervallen).

Lokaal opgenomen in een cloudsessie (wo 2 dec ±06:30 NL): Blender 5.3.0 met interface onder Xvfb 1080x1920, schoon profiel, Click Joints 0.1.4 echt via Get Extensions (GEZIEN, film.json).

- `stl49.py`: kopie van `regisseur-48/stl48.py`. Nieuw: de linkerheup (17/0/112, net onder prep41 l-upper-leg) met de cursor-Z omlaag (deel B is het hele been); echte klik op Direction 225° (proef: het been gaat dan zijwaarts in het beeldvlak); draai korter (`CJ_DRAAI_PX`, standaard -110) zodat de zijwaartse stand zichtbaar blijft.
- `neem_op.sh <map>`: zoals r48, met `CJ_GROOT=150` (minder ingezoomd, de hele figuur blijft in beeld).
- `montage49.py`: kopie van montage48 met nieuwe zinnen; "One click: Place joint" 0,35 s vóór de klik.
- `python3 montage49.py <map> 623.mp3 175.9 uit.mp4 poppins` en `python3 montage49.py --eerste <map> eerste-beeld.jpg poppins`
- Voorbereiding: Blender 5.3.0 van download.blender.org in /tmp/blender, mss en python-xlib in /tmp/pylib, robot-STL met `regisseur-41/prep41.py`.
- Proef vooraf in -b (GEZIEN): nek groen maar kogel 1,5 mm en oranje bij 182; schouder en taille "too thin"; enkel buigt 0°; heup 17/0/112 as omlaag groen, wand 2,66 mm, ±22°. Per richting de voet bij 20° gemeten: 225° gaf de grootste zijwaartse verschuiving (x +34 mm, y gelijk).
- Les uit opname 1 (weggegooid): met `CJ_GROOT=230` viel het been half achter de ondertitel en was de zwaai nauwelijks te zien.
- Controle en uitkomst: `marketing/wachtrij/2026-12-07-yt-short-gratis-heup.md`.
