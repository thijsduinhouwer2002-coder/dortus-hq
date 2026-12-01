# Hol 2.0 figuren met rand, bord als plank (#716), Olaf 1 dec 2026

Daan #712 (kan 1, 3, 5): "de figuren blijven klein en grijs", Gemini: "muted and hard to read at a glance"; het zwarte blok rechtsboven hing los op de lucht van het bureaublad.

**Wat er veranderde (tak `hol2-proef`):**
- Helden en Gloop krijgen bij de start een donkere rand van 1 kunstpixel en iets meer kleur (verzadiging x 1,3, helderheid x 1,06, donkere lijntjes blijven). Nieuw bestand `hol2/rand.gd`. Elk beeld krijgt 1 px ruimte links, rechts en boven; anker en hoogte gaan 1 omhoog, dus elke kunstpixel blijft op zijn plek. Kost per beeld niets (één keer bij de start).
- Doel, stuurknop, goud en hoeden staan op één houten plank met twee paaltjes in het gras (`plank` in `hol2/bord.gd`), in plaats van twee halfdoorzichtige zwarte blokken op de lucht. Schuif je naar beneden, dan blijft de plank 3 spelpx onder de bovenrand zonder paaltjes.
- `bewijs-hol2-687/LEESMIJ.md`: "tot en met 809 hoog schaal 1".
- `itch/maak_schermen.py`: waar het spel niets tekent (zwart in Xvfb) komt bij x0 = -1 het bureaublad, zoals op Windows.

**Bewijs (GEZIEN, Linux, Godot 4.3, Xvfb 1920x1080, film=2, zaad 7):**
- `strook-1080-schaal2-rand-plank.png`: de strook op 94 s, schaal 2 (240 schermpx). Voor: `voor-687-strook.png`.
- `figuren-met-rand-2x.png` (30 s, rechterhelft 2x) en `plank-op-gras-2x.png` (bord 2x).
- `bureau-1080-schaal2-ware-maat.png`: op ware maat op een bureaublad, voor de blinde test (set `organisatie/blindtest/sets/hats-hol2-716-rand.json`).
- Toetsen: de 11 van main en toets_hol2 0 FOUT, met 2 nieuwe regels in toets_hol2 (rand: beeld 19 x 17, anker 5, figuur op dezelfde plek, 35 randpixels; plank: paaltjes tot in het gras). Film 100 s: 0 SCRIPT ERROR.
