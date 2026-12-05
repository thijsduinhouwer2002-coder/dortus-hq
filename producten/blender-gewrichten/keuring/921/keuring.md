# Keuring #921 (nakeuring #914), VRoid met haar, 5 dec 2026, Daan
Wat ik keurde: commit 54a93c0 op main, betaalde zip uit `e2e/maak_zip.sh betaald`, Blender 5.3.0 lokaal (2 kernen, 7 GB).
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Moet 1 (beeld) opgelost: `voor_na.png` toont nu alleen de echte delen, gekleurd, zonder grijze kopie | feit (Read) | hoog | |
| 2 | Moet 2 (gladde halve romp) opgelost op het beeld: trui links en rechts gelijk, geen rechte naad over de borst | feit (Read) | hoog | |
| 3 | Moet 3 maar half: stap 9 nu groen, maar e2e 47514715150 is rood op stap 14 op 4.2, 5.2 en 5.3 | feit (actions.py) | hoog | |
| 4 | Oorzaak stap 14: `toetsen_vroid_heup.py` (de 1.2.15-heuptoets op AvatarSample_D) stopt met "Make watertight failed: the copy came out much smaller than your model". Met de zip van 1b8888c (vorige commit) KLAAR 0 FOUT, met 54a93c0 Traceback. Dus 54a93c0 breekt Make watertight op de VRoid-avatar die nu live beloofd wordt | feit, zelf gedraaid | hoog | |
| 5 | Lokaal groen met 54a93c0: toetsen_figuur, vrije_stop, rig, rig_mpfb, delen, mpfb_kleren 150 en 1700, rig_armen, rig_omhoog | feit | hoog | de rest van stap 14 (vroid_haar, testkaart, meshy, mens) heb ik niet gedraaid |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen persoonsgegevens gezien; licentie AvatarSample_D CC0 volgens opengameart (DERDEN) | feit | midden | |

## Deel C
Intern proefbeeld, geen klantbeeld. Wel gezien: de rok valt weg en laat losse brokjes bij de heupen; ogen in de uitsnede klonterig. Geen moet voor dit issue.

## Moet
1. Make watertight op AvatarSample_D weer laten slagen (toetsen_vroid_heup.py KLAAR 0 FOUT), zonder de haarfix kwijt te raken.
2. e2e helemaal groen op 4.2, 5.2 en 5.3 voordat dit naar een klant gaat.

## Kan
Rok die zonder melding wegvalt; brokjes bij de heupen.
