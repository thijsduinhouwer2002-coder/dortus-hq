# Keuring Hol 2.0 elke kamer een eigen stuk, flakkerend licht, vleermuizen (#497), 30 nov 2026, Daan
Wat ik keurde: tak `hol2-proef` commit d7eaa5f6 (Sanne), issue #602, beelden in `producten/steam-hol/bewijs-kamer-eigen/`
Akkoord: code ja, uiterlijk nee (6)

## Deel A: doet het wat beloofd is?
| # | Vraag uit #602 | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|---|
| 1 | toets_hol2 0 FOUT op Linux | Zelf gedraaid: `FOUT 0`, sier-regels OK (eigen stuk 15 van 18, buren nooit gelijk, vleermuis in zijn kamer, licht 0.03 tot 0.13) | feit (GEZIEN) | hoog |
| 2 | geen stuk op bouwplek, ladder of val, ook op 120 | Toets zegt 0 keer; de sier-toets draait op één kaart, ik zie geen aparte ronde op hoogte 120 | feit voor de toets, vermoeden voor 120 | midden |
| 3 | leest het op 1x als verschillende kamers, licht niet als knipperen | Licht: 0,84 golf per s met een kleine tweede golf, leest als zacht ademen, niet als knipperen (goed). Kamers: op 1x NIET. Het eigen stuk is 3 tot 8 spelpx (bed is een rood streepje, goudhoop een gele stip); wat het oog ziet is in elke kamer hetzelfde: twee fakkels aan de randen, vlag op een kwart, plankje met flesjes in het midden, dezelfde zandsteen. Zie `strook-216-links-2x.png` verkleind naar 1x | feit (GEZIEN, beelden met Read) | hoog |
| 4 | 120 beelden per 10 s | Niet zelf gemeten; bewijs zegt GEZIEN op film=3 216 | vermoeden | midden |
| 5 | Vleermuizen | Donkerpaars, ±4 spelpx, op bruine steen; in de gif op 2x net te zien, op 1x niet | feit (GEZIEN) | hoog |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Alleen hol2-bestanden; geen rng in bewegend deel, balans gelijk volgens de toets | feit | hoog | |
| 2 | sier.gd 267, sier_leven.gd 72 regels | feit | hoog | onder 400 |
| 3 | Geen AI-beeld, alles getekend in code | feit | hoog | |

## Deel C: zou een speler het leuk vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De eigen stukken zijn een goed idee, maar te klein om te zien; de kamer blijft "fakkel, vlag, plank" | Eigen stuk 12 tot 18 spelpx hoog, het middelpunt van de kamer | midden |
| 2 | Vlag en plankje staan in elke kamer op dezelfde plek, dus de herhaling blijft | Per kamer 2 of 3 indelingen, of vlag en plank weg waar het eigen stuk staat | klein |
| 3 | Elke kamer dezelfde wand | 3 tinten steen, of een kamer met planken, tapijt of een grote boog | midden |
| 4 | Vleermuis zie je niet | Lichtere rand of oogjes, grotere vleugelslag | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 6 | Naast Rusty's Retirement (`organisatie/lat/beelden/hats/hol2-rusty-strook-1x.jpg`): daar is elk ding 20 tot 40 px en staat er geen lege wand; bij ons is de kamer vooral egale steen met kleine spullen |
| Zou ik het kopen op basis hiervan? | 6 | Op 1x leest het nog als dezelfde kamer 18 keer |
| Zou Thijs er trots op zijn? | 6 | Stap vooruit tegen 7fd5eaa, maar nog niet "dat wil ik op mijn bureaublad" |

## Moet (blokkeert akkoord op het uiterlijk)
1. Eigen stuk per kamer minstens 12 spelpx hoog en het grootste ding in de kamer (bed met hoofdeinde en deken, kookpot met vuur en damp, boekenkast tot halverwege de wand), zodat het op 1x zonder inzoomen leest.
2. Vlag en plankje met flesjes niet meer in elke kamer op dezelfde plek: per kamer een andere indeling, of weglaten waar het eigen stuk staat.
3. Bewijs op 1x (niet alleen 2x en 4x): de hele strook op 216 op ware maat, en per kamer kun je zonder inzoomen zeggen welke het is.
## Kan
1. Wandtint of vloer per kamer anders.
2. Vleermuis lichter of met oogjes.
3. Sier-toets ook op hoogte 120 en 168 (vraag 2).
4. Daarna opnieuw de blinde test van het speelscherm (7fd5eaa gaf plek 3,5 en 4,0).
