# Keuring Click Joints Pro 1.2.34 (geheugen vol op zware modellen), 29 dec 2026, onafhankelijke keurder
Wat ik keurde: commit 191849045 op tak claude/project-thread-cldrv6 (Pro 1.2.34 en de gratis kern 0.1.16)
Akkoord: ja

Alles hieronder is zelf gedraaid op Linux, 15 GB, 4 kernen, met Blender 5.3.0 en 4.2.0 als Python-module (GEZIEN), tenzij er iets anders staat.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | De fout is echt. Pro 1.2.33 stopt op de trein (497.886 vlakken, 5.3.0, grens 9 GB): "Malloc returns null: len=14495514624" bij de Exact-snede met Self Intersection. Gratis 0.1.15 stopt op dezelfde plek (grens 6 GB). | feit | hoog | `B=pro trein.py -11 1 .4 9`, rc 139 |
| A2 | De oorzaak klopt. Het omhulsel had 2,98 procent geschatte punten buiten, maar 0 van 197.774 echte huidpunten. Nu wordt het goedgekeurd. | feit | hoog | log van dezelfde plek met `B=pro2` |
| A3 | Pro 1.2.34 plaatst op de trein een gewricht: Good fit, piek 1,58 GB, 22 s. Robot, heup na twee ellebogen: Good fit, piek 1,18 GB. Gratis nieuw plaatst op de trein beide richtingen, piek 1,9 GB. | feit | hoog | `trein.py`, `robot.py 2 7 0` |
| A4 | De rem werkt ook als elke lichte weg mislukt. Bij een kogel en een scharnier (5.3.0 en 4.2.0, nagespeeld met 8 en 4 GB) komt een melding. Bij de kogel op de trein vergeleken: model, aantal objecten, meshes en collecties gelijk aan ervoor. Daarna lukt een gewoon gewricht weer. | feit | hoog | eigen proef met `voxel_h` en `_voxel` uitgezet |
| A5 | De schatting met Self Intersection klopt goed: 0,74 geschat en 0,72 echt, 1,66 en 1,66, 2,93 en 3,05 GB. | feit | hoog | grotere maten zijn niet gemeten |
| A6 | De schatting zonder Self Intersection is te laag als de huiden bijna samenvallen of zichzelf snijden: 0,22 geschat, 0,48 en 1,28 GB echt. Een eigen proef met een sterk gevouwen gereedschap, voxel 0,4 mm, was na 100 s niet klaar. In de echte snede is de vereniging van omhulsel en lid begrensd op 60.000 vlakken en vouwt de voxelvorm niet, dus ik kreeg het zo niet vol. | feit (cijfers), vermoeden (geen gevaar in de praktijk) | midden | een echt figuur dat met Exact zonder Self Intersection boven de helft van het geheugen komt |
| A7 | De zwaairuimte van een scharnier (`scharnier_zwaai._aftrekken`) en de snedes in `heup_lijm.py`, `rig.py` (spleet), `beeldje.py` en `glad.py` lopen niet langs de rem. Ze gebruiken geen eigen instelling voor Self Intersection. Dit was al zo. | feit (code gelezen) | hoog | een zwaar model in 4.2 waar het vlees botst voor de eindstop |
| A8 | Gewone figuren gelijk. Pro oud tegen nieuw: 4 van 4 plekken op de trein (voxel 1,0) gelijk op punten en vlakken; 4 scharnieren op een eigen figuur van 415.512 vlakken gelijk in vlakken en maten; Figure from rig op een eigen figuur met armature (63.882 vlakken) gelijk in namen en vlakken van alle delen, in 5.3.0 en 4.2.0. | feit | hoog | de 121 plekken van de bouwer heb ik niet allemaal herhaald |
| A9 | Figure from rig op een zwaar model (202.074 vlakken, 5.3.0): klaar in 103 s, 14 objecten in de reeks, piek 2,5 GB. | feit | hoog | |
| A10 | Gratis: boven 60.000 vlakken in het lid komt nu de voxelvorm in plaats van de Exact-vereniging. Tegen de kern van een commit eerder: zelfde passing, bereik en maten, in 4.2.0 twee vlakken verschil van 348.453. Niets geweigerd dat eerst lukte. | feit | hoog | |
| A11 | Op een computer met 8 GB weigert de rem een snede met Self Intersection vanaf ongeveer 215.000 driehoeken. Zo'n snede paste soms misschien net. Liever weigeren dan stoppen vind ik goed. | vermoeden (gerekend) | midden | proef op een computer met 8 GB |
| A12 | Windows en Mac heb ik alleen gelezen, niet gedraaid. De Windows-structuur is 64 bytes, zoals Windows vraagt (nagerekend met velden van 4 bytes). Lukt de vraag niet, dan rekent hij met 8 GB. | feit (gelezen) | midden | de workflow click-joints-mac-windows |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | `toetsen_zwaar.py`: 0 FOUT in alle vier de combinaties (Pro en gratis, 5.3.0 en 4.2.0). `toetsen_een_lid.py` en `toetsen_rig.py` met de Pro-zip in 5.3.0: 0 FOUT. | feit | hoog | zelf getest |
| B2 | Geen bestaande toets versoepeld. `toets_zips.py` kreeg alleen nieuwe controlegetallen: 0 FOUT met PRO_VERSIE=1.2.34. | feit | hoog | tests niet aanpassen om te slagen |
| B3 | `zwaar.py` in beide zips is gelijk aan de repo. | feit | hoog | |
| B4 | `gewricht.py` is 644 regels en `een_lid.py` 546. Dat was al boven de 400; de nieuwe code staat netjes in een eigen bestand van 78 regels. | feit | hoog | ongeveer 400 regels |
| B5 | `architectuur.md` en `CHANGELOG.md` bijgewerkt. Geen persoonsgegevens, `check.py` geeft OK. Cijfers dragen GEZIEN. | feit | hoog | openbare repo |

## Deel C: de meldingstekst (geen beeld of winkelpagina gekeurd, dus geen cijfers)
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| C1 | Bij de kogel is de melding duidelijk: hoeveel geheugen, dat er niets is gesneden, en wat je kunt doen. | niets nodig | |
| C2 | Bij een scharnier zit dezelfde tekst in een andere zin: "The cut failed (This cut would need about 6 GB ... along the limb.); the mesh is unchanged." Hij zegt twee keer dat er niets is gebeurd en leest rommelig. | `TeZwaar` in `scharnier.py` apart opvangen en de tekst los tonen | klein |
| C3 | "Go back to your original model" is lastig als er al gewrichten in zitten: die ben je dan kwijt. | eerst "try a spot a little further along the limb" noemen, dan pas de grotere voxel | klein |

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later)
1. C2: de melding bij het scharnier zonder dubbele zin.
2. C3: de makkelijkste uitweg eerst.
3. A6: het getal zonder Self Intersection hoger zetten, of in de uitleg zeggen dat het te laag kan zijn.
4. A7: de rem ook voor de zwaairuimte van het scharnier.

## Niet kunnen controleren
- Windows en Mac (alleen gelezen) en een echte computer met 8 GB.
- Het venster van Blender zelf: alles draaide zonder scherm.
- Figure from rig op 202.074 vlakken in 4.2.0: na 250 s nog niet klaar, dus geen uitslag. Op 63.882 vlakken is 4.2.0 niet trager dan 1.2.33 (97 tegen 103 s).
- Figure from rig met een geforceerde weigering: na 115 s gestopt, geen uitslag.
- De draak, en de meeste van de 121 vergeleken plekken.

## Na de keuring (29 dec, bouwer)
Kan 1 en 2 gedaan: het scharnier toont de melding zonder "The cut failed (...)" eromheen, en de melding noemt eerst een plek verderop. Toets erbij in `e2e/toetsen_zwaar.py`, 0 FOUT in 4.2.0 en 5.3.0. Kan 3 en 4 blijven staan.
