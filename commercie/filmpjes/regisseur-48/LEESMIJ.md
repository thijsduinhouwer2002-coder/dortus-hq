# Regisseur 48: Short gratis Click Joints "Will this elbow bend far enough?" (elleboog), wo 2 dec 2026

Geen open regisseur-issue; volgens `organisatie/visie.md` (2 Shorts per dag, alles naar de gratis versie). Za 6 dec had geen geldige YouTube Short (tip-tekst vervallen).

Lokaal opgenomen in een cloudsessie (wo 2 dec ±04:30 NL): Blender 5.3.0 met interface onder Xvfb 1080x1920, schoon profiel, Click Joints 0.1.4 echt via Get Extensions (GEZIEN, film.json).

- `stl48.py`: kopie van `regisseur-47/stl47.py`. Nieuw: de linkerelleboog (prep41 l-elbow 50/1/132) met de cursor-Z van elleboog naar schouder (dan is deel B de onderarm); figuur al gekozen bij beeld 0 (Daan kan #766); deel `A_naar_install`; geen stap Clearance; echte klik op Direction 45° vóór de Bend-schuif (proef: de onderarm kantelt dan in het vlak van het beeld).
- `neem_op.sh <map>`: zoals r47, met `CJ_GROOT=300`.
- `montage48.py`: kopie van montage47 met nieuwe zinnen; hook 2,5 s; "Click Install" vanaf de beweging naar de knop.
- `python3 montage48.py <map> 623.mp3 175.9 uit.mp4 poppins` en `python3 montage48.py --eerste <map> eerste-beeld.jpg poppins`
- Voorbereiding: Blender 5.3.0 van download.blender.org in /tmp/blender, mss en python-xlib in /tmp/pylib, robot-STL met `regisseur-41/prep41.py`.
- Les uit opname 1 (weggegooid): met de as van schouder naar elleboog was deel B de hele robot zonder onderarm, en Bend kantelde dan het lijf; ook kantelde Direction 0° vooral naar de kijker toe. Proef in -b: per richting de verschuiving van deel B gemeten, 45° gaf de grootste in het beeldvlak.
- Controle en uitkomst: `marketing/wachtrij/2026-12-06-yt-short-gratis-elleboog.md`.
