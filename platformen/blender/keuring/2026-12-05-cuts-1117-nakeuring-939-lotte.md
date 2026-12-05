# Nakeuring Click Cuts 1.1.17 (#939, moet 1 en 2 uit Daan #935), 5 dec 2026, Lotte
Wat ik keurde: commit 02b1378 (gesloten.py, e2e/modellen.py, e2e/toetsen_klik.py, gebruikerstest-2026-12-05.md), e2e-run 47533356821.
Akkoord: **ja** (alleen moet 1 en 2 nagekeken, zoals Daan vroeg).

## Deel A
| # | Bevinding | Feit of vermoeden | Zekerheid | Bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | M1: schedel weer de oude maat. Log beide jobs: "Closed copy made (voxel): Skull_watertight, 79,582 faces", geen "2 mm thick" | feit (GEZIEN, jobs 145715266553 en 145715266661, run 47533356821 op 02b1378, beide success) | hoog | |
| A2 | Helm-toets (koepel) houdt de wand: "Open surface made 2 mm thick", gemiddeld 1,93 mm, in 4.2.23 en 5.3.0 | feit (GEZIEN, log) | hoog | |
| A3 | M2: open randen geteld op `naad` (kopie mét samengevoegde naden), opmerking zegt dat nu eerlijk. Nieuwe toets "twee dozen met naden, rand met 4 vlakken": "closed copy made (voxel)", maat [160, 80, 160], OK in beide versies | feit (GEZIEN, code en log) | hoog | |
| A4 | Logica: gewone voxelkopie eerst; wand alleen bij minstens 25 % meer volume; te groot (boven model + 2x wand + 2x voxel) wordt gemeten vóór de voxelstap; eerst gelijke dikte, dan zonder, anders gewone kopie. Lege uitkomst geeft nette foutmelding | feit (code gelezen) | hoog | |
| A5 | De nieuwe toets had op cb97a0a gefaald (daar telde open_randen op `basis` zonder samengevoegde naden, dus wand) | vermoeden | midden | toets draaien op cb97a0a |

## Deel B
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen toets aangepast of weggehaald, alleen een toets erbij | feit (diff) | hoog | tests niet aangepast om te slagen |
| B2 | gesloten.py 295 regels; toetsen_klik.py 538 regels (was al boven 400) | feit | hoog | ±400 regels (kan) |
| B3 | Regel in gebruikerstest noemt cijfers met GEZIEN en zegt eerlijk dat de slicer niet opnieuw draaide | feit | hoog | eerlijk |

## Moet
Geen.

## Kan
1. Open modellen doen nu twee of drie voxelstappen (gewone kopie plus wand): trager op grote scans met open randen. Tijd meten op de schedel in de volgende gebruikerstest.
2. toetsen_klik.py opsplitsen als hij nog groeit.
3. De twee kan-punten van Daan (#935: dikte bij voxel boven 2 mm, binnen/buiten na recalc) staan nog open.

Bij ja: productbouwer bouwt de zip en zet "klaar om te plaatsen".
