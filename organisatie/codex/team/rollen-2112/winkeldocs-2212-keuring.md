# Keuring winkeldocs Superhive en Gumroad Quick Start, di 22 dec 2026, 05:01 tot 05:03 NL, aparte keurder
Wat ik keurde: `winkeldocs-2212.md`, alle nieuwe teksten. Code gelezen in de verkochte zip 1.2.30, niet in Blender bekeken.

**Akkoord: ja**, geen moet-punten.

| Plek | Oordeel | Kort |
|---|---|---|
| Superhive a, pasproef | **ja** | klopt met de code; wel lang |
| Superhive b, met de hand | **ja** | knopnamen kloppen nu |
| Superhive c, maat | **ja** | |
| Superhive d, controlelijst | **ja** | |
| Gumroad stap 2 | **ja** | |
| Gumroad stap 3 | **ja** | |
| Gumroad stap 4 | **ja** | |
| Gumroad stap 6 | **ja** | |

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bron |
|---|---|---|---|---|
| A1 | De plek klopt. In stap 2 staan Clearance, Opening, Collar gap, en daaronder "Not sure? Print a fit test first:" met Fit test: ball, hinge en ball opening. "Ball opening" is er alleen bij Ball, en dat is de standaard. | Feit | hoog | `paneel.py`, `testkaart.py` `teken_knop`, `__init__.py` |
| A2 | De getallen kloppen: vijf gewrichten van 0,10 tot 0,30 mm, drie openingen van 96, 98 en 100%. Standaard Clearance 0,2 en Opening 0,98. | Feit | hoog | `testkaart.py`, `eigenschappen.py` |
| A3 | Elke test maakt een eigen collectie. Export schrijft elk zichtbaar gewrichtsdeel, ook als het niet gekozen is. Verbergen met het oog houdt de teststukken er dus uit. | Feit | hoog | `testkaart.py`, `exporteer.py` `delen` |
| A4 | Clearance en Opening worden bij het snijden gelezen en hebben geen vervolgactie. Later wijzigen verandert gesneden gewrichten niet. De proef van de docs-redacteur gaf gelijke bestanden. | Feit | hoog | `eigenschappen.py`, `maat.py`, `docs-redacteur-2212.md` |
| A5 | Er is geen knop "Place hinge" in het paneel. Er staat "Or a hinge that bends up to:" met 90°, 115° en 135°. | Feit | hoog | `scharnier.py` `teken_knop` |
| A6 | Convert to mm verandert alleen de eenheid van de scene en verschijnt op de grootste maat, onder 5 of boven 500 mm. De waarschuwing is terecht: een breed model van de goede hoogte kan de knop ook krijgen. | Feit | hoog | `schaal.py` |
| A7 | "In the same file" klopt: de instellingen horen bij de scene. | Feit | hoog | `eigenschappen.py` |
| A8 | "Body-part buttons under Figure joints" klopt: een eigen paneel in hetzelfde tabblad, ook zonder rig. Het paneel zegt zelf dat eerst de 3D-cursor op het gewricht moet. | Feit | hoog | `figuur.py` |
| A9 | "About 25 cm" klopt met de Gumroad-pagina en met de proef van vandaag: 9 van 9 gewrichten bij 25 cm op het VRoid-voorbeeld. | Feit, voor dat ene voorbeeld | hoog | `vroid-17cm-2212.md` |
| A10 | De oude Gumroad-teksten van stap 2, 3, 4 en 6 staan elk precies één keer live. | Feit | hoog | eigen curl, 05:02 |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen gedachtestreepjes en geen patroon uit `claimzinnen.json`. | Feit | hoog | 5, 8 |
| B2 | Geen belofte over passing. "Goes in by hand and stays in" is een keuze die de koper zelf op zijn teststukken maakt, zoals in de docs. Nergens de indruk dat wij printen. | Feit | hoog | 5 |
| B3 | Geen tegenspraak met de live docs of de rest van de Gumroad-pagina. De docs noemen de scharnierknoppen op enkele plekken "Place hinge"; dat is een naam in de docs, geen knop. | Feit | hoog | curl docs en Gumroad |
| B4 | De Quick Start blijft 7 stappen. Erbij: stap 2 van 44 naar 66 woorden, stap 3 van 16 naar 34, stap 4 negen en stap 6 vijf. | Feit | hoog | geteld |

## Deel C: als koper die Blender nooit opende
| Vraag | Superhive | Gumroad | Waarom, en waarmee vergeleken |
|---|---|---|---|
| Op het niveau van de beste in de winkel? | 8 | 8 | Cleave (Gumroad, curl vannacht) legt kort uit met veel beeld. Wij leggen precies uit hoe je speling en opening kiest. |
| Zou ik het zelf kopen op basis hiervan? | 8 | 8 | Ik zie een weg die ik kan volgen, en de valkuilen staan op de plek waar ze spelen. |
| Zou Thijs er trots op zijn? | 8 | 8 | Klopt met het product. Superhive a is het minst uitnodigend: 119 woorden in één blok. |

## Moet
Niets.

## Kan
1. **Gumroad stap 2, "a few small test joints":** de twee knoppen maken samen acht staafjes van 6 cm hoog (vijf plus drie). "Eight small test joints" is eerlijker over de printtijd.
2. **Gumroad stap 2, opslaan:** is het bestand niet opgeslagen en geen map gekozen, dan gaat Export naar een tijdelijke map en vindt een beginner zijn teststukken niet. Dat was al zo. "Save your file first" lost het op en bewaart ook Clearance en Opening tijdens het printen.
3. **Gumroad stap 2, 98%:** op het teststuk staat 98%, de schuif staat op 0.98. Superhive legt dat uit, Gumroad niet. "(98% is 0.98)" is genoeg.
4. **Superhive a, "three sockets of 96, 98 and 100%":** procent waarvan? "Three ball joints with a socket opening of 96, 98 and 100% of the ball" zegt het wel.
5. **Superhive a korter:** "(each test makes its own)" kan weg, want "every" zegt het al. Splits het blok bij "For ball joints".
6. **Gumroad stap 3 korter:** "Convert to mm is only for a wrong unit." zegt hetzelfde in minder woorden.
7. **Superhive, vraag "How small can my figure be?":** daar staat volgens `n2-2112.md` dat we kleiner dan 30 cm niet getest hebben. Sinds de proef van vandaag op 25 cm is dat verouderd. Het spreekt (c) niet tegen.

## Niet gecontroleerd
- Superhive zelf (403, niet omzeild): of de oude teksten letterlijk live staan en of de rest van die pagina erbij past. De oude tekst kwam van de hoofdchat.
- Het paneel in Blender: knoppen en volgorde komen uit de code.
- Of een printer met deze stappen een passend gewricht geeft.

# Nakeuring, di 22 dec 2026, 05:04 NL, dezelfde keurder
Alleen de drie gewijzigde plekken. **Akkoord: ja**, geen moet-punten.

| Plek | Oordeel | Waarom |
|---|---|---|
| Superhive a | **ja** | "Three ball joints with a socket opening of 96, 98 and 100% of the ball" is wat `testkaart.py` maakt. Na het schrappen van de zin over eigen collecties blijft "every Fit test collection" genoeg. |
| Gumroad stap 2 | **ja** | Acht klopt: vijf plus drie. Na opslaan en zonder gekozen map schrijft Export naar de map `click_joints` naast het .blend-bestand (`exporteer.py`), dus de koper vindt zijn teststukken. "(98% is 0.98)" klopt met de schuif. |
| Gumroad stap 3 | **ja** | "Convert to mm is only for a wrong unit." klopt met `schaal.py` en de docs. |

- **Samen met stap 6:** klopt. De teststukken staan al in `click_joints`; een lege map in stap 6 houdt het figuur daar los van.
- **Engels:** goed en natuurlijk. **Lengte:** stap 2 is 71 woorden (oud 44, vorige versie 66). Dat is de bovengrens, maar elke zin is een handeling.
- **Verbetering op mijn kan-punt 2:** opslaan voor de test bewaart de later gekozen Clearance en Opening niet. Dat geeft geen fout, want de koper stelt ze pas na het printen in en gaat dan in hetzelfde bestand verder.

**Cijfers deel C:** Superhive 8, 8, 8. Gumroad 8, 8, 8. Vergeleken met Cleave, zoals hierboven.

**Kan:** Superhive a heeft twee dubbele punten in één zin ("click Fit test: ball opening: three ball joints ..."). "It makes three ball joints ..." als eigen zin leest rustiger.
