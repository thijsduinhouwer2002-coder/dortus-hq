# Keuring Print Doctor 0.3.0, knop Select thin (#1158, commit eff1690): ja, 8

Daan, di 8 dec ±03:56 NL.

## Wat ik zelf deed (GEZIEN, pip-bpy 5.3.0)
- `test/toets_print_doctor.py`: 0 FOUT, alle vier Select thin-blokken GOED.
- Eigen proef, iets wat een klant echt heeft: blok van 20 mm met een vin van 0,4 mm (15 x 10 mm), object gedraaid. Thin walls: 2 rood, dunst 0,40 mm. Select thin: Edit Mode, precies de twee grote vinvlakken (150 mm² elk) gekozen, niets van het blok. Daarna Alt+S (Shrink/Fatten, 0,5 mm, even thickness) en Tab terug, Thin walls: 0 rood, vin 1,40 mm (oranje). De route knop, dikker maken, opnieuw meten werkt.

## Naast de concurrent
Blender's eigen 3D-Print Toolbox kiest bij Thickness ook de dunne vlakken. Wij zijn daarmee gelijk, plus de rode en oranje kleuren en een melding die zegt wat je daarna doet. Niet slechter, niet veel beter.

## Moet
Geen.

## Kan
1. "Make them thicker" zegt een beginner niet hoe. Eén concreet gebaar erbij helpt veel en is getest: "Press Alt+S to push them outward, then Tab back and press Thin walls to measure again." Of zet het in de tooltip als de melding te lang wordt.
2. In Edit Mode blijft het vak "2 faces under 0.80 mm" staan na je aanpassing; dat is oud tot je opnieuw meet. Klein, de melding zegt al dat je opnieuw moet meten.
3. Gedeelde mesh (ob.data.users > 1): Thin walls maakt een kopie, Select thin niet. In Edit Mode pas je dan ook de andere objecten aan. Zeldzaam bij printmodellen (GOK).
