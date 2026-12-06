# Kit D in een echte slicer (issue #999, 6 dec 2026)

Alle 30 STL's van release `printkit-d-30cm` (10 delen, 20 fit-STL's) gesliced in **PrusaSlicer 2.7.2** (Linux, commandoregel), printer **Original Prusa MK4 Input Shaper 0.4 nozzle**, print **0.20mm SPEED @MK4IS 0.4**, filament **Generic PLA @PGIS**, bed 250 x 210 mm. Supports: automatisch aan (`--support-material --support-material-auto`, standaard drempel van het profiel). Delen staan zoals ze in de kit zitten, niet gedraaid of geschaald.
Dit is slicen, geen print. Wij hebben niets geprint en zeggen niet dat het klikt. Eerlijk te zeggen: "sliced in PrusaSlicer 2.7.2, MK4, PLA, 0.2 mm layers".
Alle cijfers GEZIEN in deze run (23:30 tot 23:45); tijden en grammen zijn de schatting van PrusaSlicer zelf.

## Totaal
| | Slicet zonder fout | Manifold | Met supports | Printtijd | Filament |
|---|---|---|---|---|---|
| Figuur, 10 delen samen op één bed | 10/10 | 10/10 | 10/10 | **7h 32m** | **134 g** (44,9 m) |
| Figuur, 10 delen elk apart (som) | | | | 9h 45m | 134,2 g |
| Fit-test, 20 STL's samen op één bed | 20/20 | 20/20 | 15/20 (de 5 hinge-A niet) | **3h 27m** | **72,8 g** |
| Fit-test, elk apart (som) | | | | 8h 11m | 73,8 g |

Alle 10 delen passen samen op één MK4-bed van 250 x 210 (bezet tot y = 129 mm, 10 mm tussenruimte). Geen enkele melding van PrusaSlicer (geen fout, niets buiten het bed). Samen op één bed is sneller dan apart, omdat opwarmen en de beweging tussen lagen gedeeld worden.

## Per deel
| Deel | Slicet zonder fout | Manifold | Maat x/y/z mm (zoals geleverd) | Supports nodig (auto) | Printtijd | Filament |
|---|---|---|---|---|---|---|
| head | ja | yes | 43.0 x 45.6 x 65.4 | ja | 2h 13m 23s | 28.68 g |
| left_forearm | ja | yes | 69.7 x 25.2 x 11.1 | ja | 15m 51s | 3.38 g |
| left_shin | ja | yes | 17.0 x 39.9 x 96.8 | ja | 1h 0m 52s | 6.67 g |
| left_thigh | ja | yes | 26.7 x 28.2 x 65.3 | ja | 45m 59s | 7.50 g |
| left_upper_arm | ja | yes | 47.3 x 26.4 x 27.7 | ja | 30m 9s | 7.48 g |
| right_forearm | ja | yes | 69.7 x 25.2 x 11.1 | ja | 15m 47s | 3.38 g |
| right_shin | ja | yes | 16.9 x 39.9 x 96.9 | ja | 1h 0m 31s | 6.69 g |
| right_thigh | ja | yes | 26.7 x 28.2 x 65.3 | ja | 46m 0s | 7.50 g |
| right_upper_arm | ja | yes | 47.1 x 26.3 x 27.6 | ja | 29m 21s | 7.35 g |
| torso | ja | yes | 73.2 x 45.7 x 111.4 | ja | 2h 27m 53s | 55.60 g |
| fit_ball_0_10_A | ja | yes | 20.0 x 20.0 x 44.5 | ja | 31m 0s | 5.29 g |
| fit_ball_0_10_B | ja | yes | 20.0 x 20.0 x 29.5 | ja | 21m 18s | 4.40 g |
| fit_ball_0_15_A | ja | yes | 20.0 x 20.0 x 44.5 | ja | 31m 2s | 5.28 g |
| fit_ball_0_15_B | ja | yes | 20.0 x 20.0 x 29.5 | ja | 21m 21s | 4.43 g |
| fit_ball_0_20_A | ja | yes | 20.0 x 20.0 x 44.5 | ja | 30m 47s | 5.26 g |
| fit_ball_0_20_B | ja | yes | 20.0 x 20.0 x 29.6 | ja | 21m 29s | 4.44 g |
| fit_ball_0_25_A | ja | yes | 20.0 x 20.0 x 44.5 | ja | 30m 56s | 5.25 g |
| fit_ball_0_25_B | ja | yes | 20.0 x 20.0 x 29.7 | ja | 21m 26s | 4.45 g |
| fit_ball_0_30_A | ja | yes | 20.0 x 20.0 x 44.5 | ja | 30m 54s | 5.23 g |
| fit_ball_0_30_B | ja | yes | 20.0 x 20.0 x 29.7 | ja | 21m 37s | 4.50 g |
| fit_hinge_0_10_A | ja | yes | 14.0 x 14.0 x 33.9 | nee | 23m 37s | 2.62 g |
| fit_hinge_0_10_B | ja | yes | 14.0 x 14.0 x 32.9 | ja | 22m 21s | 2.45 g |
| fit_hinge_0_15_A | ja | yes | 14.0 x 14.0 x 33.9 | nee | 23m 38s | 2.61 g |
| fit_hinge_0_15_B | ja | yes | 14.0 x 14.0 x 32.9 | ja | 22m 18s | 2.44 g |
| fit_hinge_0_20_A | ja | yes | 14.0 x 14.0 x 33.9 | nee | 23m 42s | 2.61 g |
| fit_hinge_0_20_B | ja | yes | 14.0 x 14.0 x 32.9 | ja | 22m 19s | 2.44 g |
| fit_hinge_0_25_A | ja | yes | 14.0 x 14.0 x 34.0 | nee | 23m 43s | 2.61 g |
| fit_hinge_0_25_B | ja | yes | 14.0 x 14.0 x 32.9 | ja | 22m 13s | 2.44 g |
| fit_hinge_0_30_A | ja | yes | 14.0 x 14.0 x 34.0 | nee | 23m 45s | 2.61 g |
| fit_hinge_0_30_B | ja | yes | 14.0 x 14.0 x 32.9 | ja | 22m 15s | 2.44 g |

Supports: hoofd, torso en de bovenarmen hebben de meeste supportlagen (zie `uitslag.json`, veld support, en het beeld). Elke rij is een aparte slice met de gcode op het bed gecentreerd.

## Beeld
`ontwerp/pro-avatar-kit-d/beelden/kit-d-slicer.png`: schermafbeelding van de PrusaSlicer 2.7.2 G-code Viewer met de gcode van de 10 delen op één bed (oranje = wanden, groen = supports, links de legenda met 7h32m). Niet bewerkt, alleen ingezoomd met de Z-toets van de viewer.

## Opnieuw doen
In `kit-d-slicer/`: `mk4.ini` (het platgeslagen Prusa-profiel, `flat.py` maakt het uit `resources/profiles/PrusaResearch.ini`, met `binary_gcode = 0`), `slice_all.py` (per deel: `--info` en `--export-gcode`), `plaat.py` (delen naast elkaar, alleen verschoven), en de uitvoer: `log.txt`, `uitslag.json`, `plaat_figuur.txt`, `plaat_fit.txt`. Plaat: `prusa-slicer --load mk4.ini --support-material --support-material-auto --merge --dont-arrange --export-gcode -o plaat.gcode plaat_figuur/*.stl`. PrusaSlicer 2.7.2 AppImage van de GitHub-release van prusa3d, nodig: `libglu1-mesa`; beeld onder Xvfb met `LANG=en_US.UTF-8`.
Let op: `--merge` zonder `--dont-arrange` zette de delen te dicht bij elkaar ("gcode path conflicts") en crashte; daarom zelf neergelegd.
