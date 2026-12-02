# Regisseur 50: Short gratis Click Joints "How far will this knee bend?" (houten tekenpop), wo 2 dec 2026

Geen open regisseur-issue; volgens `organisatie/visie.md` (2 Shorts per dag, alles naar de gratis versie). Ma 8 dec had geen geldige YouTube Short (tip-dubbel vervallen). Daan kan #770: na de robot-reeks een andere figuur, en waaier en tekst gelijk.

Lokaal opgenomen in een cloudsessie (wo 2 dec ±08:25 NL): Blender 5.3.0 met interface onder Xvfb 1080x1920, schoon profiel, Click Joints 0.1.4 echt via Get Extensions (GEZIEN, film.json `versie [0, 1, 4]`).

- `prep50.py`: kopie van `regisseur-41/prep41.py` met de houten tekenpop (`studio/figuur_tekenpop.py`, eigen werk) als één gesloten mesh, als STL `mannequin.stl` (125,6 x 34,6 x 220 mm).
- `stl50.py`: kopie van `regisseur-49/stl49.py`. Nieuw: linkerknie (18/-1/60, as naar de enkel, deel B is het onderbeen), houtkleur D9A066 in Solid, echte klik op Direction 135° (de voet gaat naar achteren, zoals een knie buigt), weergave schuin van opzij (`CJ_B_DRAAI=50`).
- `neem_op.sh <map>`: opname, export naar ~/Documents/mannequin.
- `montage50.py`: kopie van montage49 met nieuwe zinnen. `python3 montage50.py <map> 623.mp3 175.9 uit.mp4 poppins` en `--eerste`.
- Proef vooraf in -b (GEZIEN): knie groen, wand 2,31 mm, ±30° in alle 8 richtingen (waaier en paneel geven dus hetzelfde getal); elleboog groen ±30 maar wand 1,61; schouder en taille rood (too thin); nek ±20; enkel ±16 tot 21; pols 0°. Richting 135° schuift de voet 10 mm naar achteren (+y).
- Opname 1 in één keer goed: vangnet leeg.
- Controle en uitkomst: `marketing/wachtrij/2026-12-08-yt-short-gratis-tekenpop-knie.md`.
