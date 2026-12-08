# Keuring gratis tool 'Will it fit my printer?' /tools/fit/, 8 dec 2026, Lotte
Wat ik keurde: repo dortus, tak webtool-fit, commit 2115cb4 (#1206 voor #1205). Eerste keuring.
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | test-fit.mjs zelf gedraaid op de tak: ALLES GOED (dozen met de hand nagerekend, zwaard x1 en x3 op 9 printers gelijk aan splitModel, open model geeft de melding) | feit (GEZIEN) | hoog | |
| 2 | pagina.mjs zelf gedraaid in Chromium 1366 en 390: geen consolefouten, geen horizontale scroll, 9 rijen, eigen bed 1200 geeft Fits, 'Split it' opent de knipper met het zwaard en de gekozen printer (from=fit, utm_source=tool-fit) | feit (GEZIEN) | hoog | |
| 3 | Tellen voor 9 printers met het voorbeeldzwaard duurt 1,9 s (GEZIEN, swiftshader); daarna is de statusregel leeg | feit | hoog | |
| 4 | 3D-beeld A1: zwaard steekt ver boven de rode bouwruimte uit, label 'Bambu Lab A1: too big'. In één blik duidelijk | feit (eigen schermafdruk) | hoog | |
| 5 | De test 'delen gelijk aan de knipper' vergelijkt partsFor met splitModel, en partsFor roept splitModel aan. Dat bewijst dus alleen dat de doorgifte klopt, niet dat het aantal delen goed is. Dat laatste rust op de al gekeurde knipper | feit | hoog | |
| 6 | Tak voegt schoon samen met main (git merge-tree) | feit | hoog | |
| 7 | Niet getest door mij: 3MF en OBJ op deze pagina, heel grote modellen, een rij 'Fits when turned' in beeld | | | eigen proef met zulke bestanden |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen bewering dat wij printten of dat iets klikt, geen AI, geen persoonsgegevens | feit | hoog | eerlijk, openbaar |
| 2 | Link naar Click Cuts heeft eigen utm_source=tool-fit; links naar repair en scale ook | feit | hoog | meten |
| 3 | Bedmaten komen uit de knipper. X1/P1 staat op 256 x 256 x 250; Bambu noemt 256 x 256 x 256. Voorzichtig (geeft nooit vals 'Fits'), dus geen fout | vermoeden over de Bambu-maat (uit mijn geheugen, niet met curl nagekeken) | midden | eerlijk |
| 4 | Bestanden klein: app.js 201, index.html 175, fit.js 29 regels | feit | hoog | ±400 regels |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Het voorbeeld laat alleen rood zien: nooit een groene of 'Fits when turned'-rij. Wie de tool test zonder eigen bestand ziet niet dat hij ook 'ja' kan zeggen | Na het laden een regel 'Tip: try a smaller bed below' of een tweede klein voorbeeld | klein |
| 2 | Bij 'Fits when turned' staat het model in beeld zoals het in het bestand staat, dus het steekt uit een blauw kader. Kan verwarren ('past toch niet?') | In beeld het gedraaide model tonen, of in het label 'shown as in the file' | midden |
| 3 | FAQ 'Fix it with the free scale tool' heeft geen link (bovenin wel) | link erbij | klein |
| 4 | Statusregel bij een open model zegt 'The size check above'; op desktop staat de lijst ernaast (bouwer zag dit zelf) | 'The size check is still right' | klein |
| 5 | Geld: de pagina noemt Click Cuts ($24) maar niet Split Pro ($19, magneetgaten in de webknipper), terwijl elke klik naar de knipper gaat | Eén zin met Split Pro bij 'Want to choose where it cuts?' | klein |

## Deel C: is het goed genoeg?
Geen hoofdbeeld van een winkelpagina, dus geen blinde test nodig. Er is geen lat voor gratis webtools in organisatie/lat/. Vergeleken met wat een klant nu doet: het model in zijn slicer laden (Bambu Studio en PrusaSlicer tonen ook of het past, GEZIEN uit eigen kennis, niet nu nagekeken). Wat deze pagina extra geeft: 9 printers tegelijk en hoeveel delen het wordt, met één klik naar de knipper. Een vergelijkbare online tool met aantal delen ken ik niet (GOK, niet gezocht).
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit? | 8 | Rustig, zelfde stijl als knipper en reparatie, 3D-beeld leest in één blik. Geen 9 omdat het voorbeeld alleen rood toont |
| Zou ik het gebruiken? | 8 | Antwoord in 2 s, delen per printer is iets wat een slicer niet geeft |
| Zou Thijs trots zijn? | 8 | Werkt, eerlijk, stuurt door naar de knipper en dus naar Split Pro |

## Moet
Geen.

## Kan (mag later)
C1 (voorbeeld laat ook 'ja' zien), C5 (Split Pro noemen), C3, C4, C2.
