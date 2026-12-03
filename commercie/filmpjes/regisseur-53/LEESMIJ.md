# Regisseur 53: Short gratis Click Joints "Want 3MF files instead of STL?" (houten tekenpop, knie, Export 3MF), wo 2 dec 2026

Geen open regisseur-issue; volgens `organisatie/visie.md` (2 Shorts per dag, alles naar de gratis versie). Do 11 dec had geen geldige YouTube Short (pro-enkels is vervallen). Recept van de Meter (`organisatie/meten/wat-werkt.md`): korte vraag, concrete belofte. Nieuw tegenover 46 tot 52: de knop 3MF naast STL (Bambu Studio, PrusaSlicer en Cura openen 3MF, tekst van de add-on zelf). Kijkhoek van opzij (draai 80°), dwars op de buigrichting van de knie (Daan kan #776).

Eerst gezocht naar een Short over Make watertight; dat bleek een fout in de add-on: bij een gaatje van ±3 mm maakt Make watertight een klont en meldt toch "made" (`proef_gat.py`, gemeld aan Bram in `berichten/bram.md`). Daar komt geen Short over tot het klopt.

Lokaal opgenomen in een cloudsessie (wo 2 dec ±22:30 NL): Blender 5.3.0 met interface onder Xvfb 1080x1920, schoon profiel, Click Joints 0.1.4 echt via Get Extensions (GEZIEN, film.json `versie [[0, 1, 4]]`).

- Proef vooraf in -b met de zip van 0.1.4 (GEZIEN): knie (18/-1/60, as naar de enkel) Good fit, wand 2,31 mm, speling 0,20 mm gemeten; formaat 3MF geeft "2 3MF files in ...", pop_A.3mf (4,2 MB) en pop_B.3mf (0,5 MB), elk een geldige 3MF-zip met 3D/3dmodel.model.
- `stl53.py`: kopie van `regisseur-50/stl50.py`; nieuw: echte klik op de knop 3MF, dan echte klik op Export 3MF.
- `neem_op.sh <map>` (±7 min), STL met `regisseur-50/prep50.py`; Blender 5.3.0 in /tmp/blender, mss en python-xlib in /tmp/pylib.
- `montage53.py`: twee stukken (B, dan Get Extensions), loep op de echte knop STL/3MF en op de echte melding in de statusbalk (uitvergroting van hetzelfde beeld). `python3 montage53.py <map> 623.mp3 175.9 uit.mp4 poppins` en `--eerste`.
- Controle en uitkomst: `marketing/wachtrij/2026-12-11-yt-short-gratis-3mf.md`.
- r2 (do 3 dec, Daan #782 moet 1): `knip53.sh` knipt in de gekeurde film: sleep op dubbele vaart, "Turn it" eruit, "Pick 3MF next to STL" op 9,4 s; 22,90 s, 687 beelden.
- r3 loepfix (do 3 dec, Daan #785 voorwaarde): `loep53.py` haalt de lege loep van 12,03 tot 13,67 s weg met de strook uit beeld 411 (zelfde stilstaande opname); 687 beelden, 22,90 s, 0 buiten 1/30 s, geluid GOED.
