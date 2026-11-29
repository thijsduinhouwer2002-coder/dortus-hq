# Bewijs Iris #516 zwaarste punt (Sanne, #497), alleen op tak `hol2-proef`

Iris speelde 02d72bb9 als nieuwe speler: na verdieping 3 staan troon, Gloop en plusje onder de rand van 120 spelpx, het doel blijft op HARVEST A HAT met 152 goud, en wie omlaag schuift ziet goud en doel niet meer.

Wat er veranderde:
- **Troon in beeld:** na verdieping 3 schuift de strook bij rust (10 s geen muis) naar de troonvloer in plaats van naar de tuin (op 120 spelpx naar 48, `hol2.gd rust_scroll`). Het pijltje omhoog brengt je naar de tuin.
- **Balk blijft staan:** goud, hoeden, stuurknop en doel schuiven met de tuin mee tot 3 spelpx onder de bovenrand en blijven daar (`bord.gd balk_y`).
- **Doel wijst naar iets te kopen:** na verdieping 3 eerst het goedkoopste wat je nu kunt betalen (UPGRADE A TRAP of GROW GLOOP), HARVEST A HAT alleen als er niets te kopen is (`lus.gd koopbaar`).
- **Plusje klikbaar** (Iris tweede punt): eigen klikvak van 15 x 15 om het plusje, vóór het klikvak van Gloop (`muis.gd op_plus`).
- **Eerste stelen niet meer stil** (Daan #515 kan 1): bij het eerste goud dat een held pakt, één keer de grote regel "A HERO STOLE 2 GOLD!" (concept, spelerstekst is van Thijs).

Beelden (GEZIEN): `film=3 zaad=7 hoogte=120 schaal=1` onder Xvfb, Godot 4.3 OpenGL, beeld 48 (4 s) en 200 (16,7 s). Troonvloer met Gloop, hoedenstapel en knipperend plusje onderin, bovenin de balk met "UPGRADE A TRAP: 40" en 130 goud. Log `film3-120.log`: "schuift terug naar 48" direct na verdieping 3, 0 SCRIPT ERROR.

Toetsen (GEZIEN, Linux): toets_hol2 0 FOUT (8 regels erbij), de 11 van main 0 FOUT. De koper is niet geraakt (gebruikt doel en scroll niet), dus de cijfers van #499 en #498 blijven gelden.
