# Keuring robotfilm (lange film A) · wo 23 dec 2026 · aparte keurder
Wat ik keurde: `langfiguur/vol/figuur-2312-183655` (.mp4, .srt, -youtube.txt, -miniatuur.png). **Akkoord: nee. Cijfer 6,5; met de knippen hieronder naar schatting 8 (GOK).** Geen nieuwe opname nodig.
Bekeken: een beeld per seconde (295), alle 33 teksten naast het beeld, 20 beelden groot. Niet als lopende film met muziek gezien.
De wijzigingen 1 tot 10 en die op 2:58 samen los geprobeerd (niets in de repo gewijzigd): `plan` en `controle` goed, **4:37**, 36 teksten, 54 knippen. Zes stilstaande beelden daarvan bekeken.

## Moet (in `lang_figuur_knippen.json`; / is een nieuwe regel)
| # | Tijd | Fout | Vervanging |
|---|---|---|---|
| 1 | 0:00 | Blender en printen ontbreken in de eerste 5 s | `Turn your Blender character into a poseable / figure for 3D printing.` |
| 2 | 0:15 tot 0:23 | Zelfde uitleg als op 2:58, met een stilstaand paneel | Blok `Shoulders, hips and neck` eruit |
| 3 | 0:23 | Nieuwe Blender vraagt eerst om internet (GEZIEN in de broncode); lijst blijft anders leeg. Muis staat op Undo | `Free add-on: Edit > Preferences > Get Extensions. / Blender asks? Click Allow Online Access.` (5.5), dan `Search for Click Joints and click Install.` (4). Knippen 3.3, 3.1, 3.1. `edit_menu`: `"kader": [13, 413, 284, 28]` |
| 4 | 0:41,5 tot 0:44 | Nederlands in beeld: `Robot with a hole_gesloten` | Derde knip wordt `dicht_naar` tot `dicht_klik` (1.0) plus `dicht_klaar` (1.5) met `"beeld": [3, 40, 1136], "zoom_in": false` |
| 5 | 0:50 | Zegt 30 cm, niet hoe. Convert to mm maakt van 1,7 m juist 17 cm (GEZIEN, meting) | `Aim for about 30 cm tall: Item tab, Dimensions. / Too small? Press S and move the mouse.` (5.5), dan `Has it a rig? Scale the rig, not the mesh. / Our robot has thick arms, so 22 cm was enough.` (5.5). Knip 11 |
| 6 | 1:00 en 1:58 | Muis staat op New en op Visit Extensions Platform, niet op de knop uit de tekst | `bewaar_menu`: `"kader": [10, 282, 294, 29]`; `disk_menu`: `"kader": [1296, 245, 269, 28]` |
| 7 | 1:08 en 1:20 | Door het inzoomen zie je Ball en Auto maar een halve seconde, en bij "Green, yellow, red" geen kleur | Bij `plaats_naar` en `passing` de `"zoom"` weg |
| 8 | 1:42 | Toets zegt Shift + right click, maar de muis klikt eerst gewoon op de romp. Na een snede is niets gekozen (`gewricht.py`) | `Next joint: click the body first, / then Shift + right click the other arm.` (5), dan `Click Place joint again. You can do / a whole figure for free, ball by ball.` (5). Knip 10, `toets` weg |
| 9 | 1:50 | Nergens staat waar je de zip haalt | `Click Joints Pro is our paid add-on (link below). / It reads the bones (the rig) inside your character.` |
| 10 | 4:21 | 34 s dezelfde lus | Tekst en knip naar 20; `duur` wordt 277.5 |
| 11 | YouTube-tekst | Niet gezegd dat een script klikte en installeerde, en dat stukken versneld zijn (tot 2x) | Voor "Results vary": `How this was recorded: a script moved the mouse and camera, installed the add-ons and filled in a few settings. Blender really made every cut, bend check and STL you see. Some clips are sped up.` |

**Op 2:58 (zat ook in de proef), sterk aangeraden: groene strepen op de borst en de vlakke onderarm lijken nu schade.** `Ball joints at the neck, shoulders and hips. / The green marks the fit. It is not in the STL.` (8.4), dan `Hinges at the elbows and knees, with a built-in / stop. The flat cut makes room to bend.` (8.6).
Hoofdstukken na de knippen: 0:00, 0:15, 0:54, 1:46, 3:11, 3:51. `film` en `tekst` maken ze zelf; neem de oude niet over.
**Voor plaatsen ook:** miniatuur heeft geen blinde test (regel in `blindtest/LEESMIJ.md`), en `yt-lang-figuur` staat niet in `meters/bronnen.py`.

## Goed
- **Kleuren:** rig (22 dec) en vandaag gelijk; rood, blauw en wit schelen hooguit 5 van 255, achtergrond gelijk (gemeten op 2:41, 2:46, 2:51). De robot springt daar wel naar rechts.
- **Pro is betaald:** staat op 0:10 en 1:50. **Leestempo:** hoogste 14 tekens per seconde (0:10), de rest hooguit 12.
- **Klopt met code en metingen:** 9 gewrichten, 10 delen, 10 STL's, 600 s rekentijd, geel is krap, rood snijdt niet, eindstop 140 en 120 graden.
- **Links:** alle vier 200, `#quick-start` bestaat. Prijs en korting staan niet in de tekst, dus niets fout. Gumroad nu $19, XMAS30 30% tot 27 dec 05:59 UTC. Geen printbelofte; renders heten "3D render".
- **Miniatuur:** op 168 pixels breed leesbaar en eerlijk; alleen "3D render" valt dan weg. **Privacy:** geen namen; mappen zijn `C:\Users\Public\...`.

## Kan later
Beschrijving: `Pro Personal is $19, one-time.` · 2:22 zeggen dat 98% gelijk is aan Opening 0.980 · 4:05 het mapje echt aanklikken · 0:42 zeggen dat Make watertight de kleuren weghaalt · product: `_gesloten` wordt `_watertight` (ook in Pro).

## Niet gecontroleerd
Muziek; de schaalzin over de rig (punt 5) in Blender zelf; echt installeren via Get Extensions; vergelijking met een film van een concurrent. Mijn linkcontrole opende elke meetlink een keer met curl.

# Nakeuring `figuur-2312-200052` (4:38) · wo 23 dec 2026 · de enige
**Film en YouTube-tekst akkoord: ja. Cijfer 8.** Weer een beeld per seconde bekeken (279), geluid niet beoordeeld.
| Punt | Weg? | Gezien |
|---|---|---|
| 1, 2 | ja | 0:00 nieuwe eerste zin; dubbel blok weg, installeren begint op 0:15 |
| 3, 6 | ja | kader precies om Preferences (0:15), Save Copy (0:55, nu goed leesbaar) en Install from Disk (1:55); Allow Online Access staat erbij |
| 4 | ja | 0:36: na de klik alleen de grijze robot, geen `_gesloten` meer |
| 5 | ja | 0:44 en 0:49: S met klik, en de rig schalen |
| 7 | ja | 1:03 Ball en Auto blijven zichtbaar; 1:15 groen gewricht in beeld |
| 8 | ja | 1:37 eerst klik op de romp, dan de andere arm; 1:42 kader om Place joint |
| 9, 10 | ja | 1:47 "(link below)"; slot 20 s |
| 11 en 2:58 | ja | zin over het script staat erin; 2:55 groen en 3:03 vlakke snede uitgelegd |
Hoofdstukken kloppen met de film (0:00, 0:15, 0:55, 1:47, 3:12, 3:52). `yt-lang-figuur` staat in `meters/bronnen.py`. Geen nieuwe fouten.
**Moet nog:** blinde test van de miniatuur (ongewijzigd, geen set of uitslag gevonden). **Kan:** 0:15, 0:44 en 0:49 zijn met 17 tekens per seconde de snelste teksten; 1 s langer als er toch opnieuw gemaakt wordt. De schaalzin over de rig is niet in Blender geprobeerd.
