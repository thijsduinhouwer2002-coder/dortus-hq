# Regisseur 55: Short gratis Click Joints "Want the waist to turn?" (houten tekenpop, pen in de taille), do 3 dec 2026

Geen open regisseur-issue; volgens `organisatie/visie.md` (2 Shorts per dag, alles naar de gratis versie). Zo 13 dec had geen geldige YouTube Short (tip-es-kogel is vervallen). Nieuw tegenover 46 tot 54: het type **Pin** (pen en gat, draait om één as) in plaats van de kogel, en het bovenlijf echt gedraaid in Blender.

Lokaal opgenomen in een cloudsessie (do 3 dec ±06:40 NL): Blender 5.3.0 met interface onder Xvfb 1080x1920, schoon profiel, Click Joints 0.1.4 echt via Get Extensions (GEZIEN, film.json `versie [[0, 1, 4]]`).

- Proef vooraf in -b met de zip van 0.1.4 (GEZIEN): Pin in de taille (0/0/130, as omhoog) Good fit, wand 1,71 mm, pen 7,0 mm; ook in de nek (wand 1,77) groen. Pin heeft geen buigregel en geen Bend-schuif in het paneel (alleen bij Ball), daarom draait de film het bovenlijf met de gewone Blender-draai R, Z.
- `stl55.py`: kopie van `regisseur-54/stl54.py`; nieuw B-deel: echte klik op Pin, Place joint, inzoomen op de pen (Exploded view staat standaard aan), echte klik op het vinkje Exploded view (uit), uitzoomen, echte klik op de borst (kiest mannequin_B), R, Z, muis in een boog van 90° om het draaipunt (de oorsprong tussen de voeten, op de as van de pen), klik, weergave een stukje draaien.
- `neem_op.sh <map>` (±7 min), STL met `regisseur-50/prep50.py`; Blender 5.3.0 in /tmp/blender, mss en python-xlib in /tmp/pylib.
- `montage55.py`: kopie van montage54.py; eerste stuk (1,2 s) is het einde van dezelfde opname (bovenlijf al gedraaid) onder de hookvraag (Daan kan 1 #787), dan de taille, dan de installatie. Geen loep.
- Uitkomst (film.json, GEZIEN): Pin Good fit, wand 1,708 mm; Exploded view na de klik uit; bovenlijf (mannequin_B) 89,8° om Z, onderlijf 0,0°; vangnet leeg.
- Controle en kaart: `marketing/wachtrij/2026-12-13-yt-short-gratis-taille.md`.
