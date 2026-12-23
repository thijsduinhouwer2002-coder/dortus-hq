# Keuring blender-gewrichten schermproef (Place joint-klik), 24-12-2026, automatische keurder
Wat ik keurde: commit d45b8a157 (producten/blender-gewrichten/e2e/scherm_wegwijs.py, plus 20 wegwijs-schermen .jpg die ik niet te zien kreeg)
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De enige codewijziging is `klik_knop(532)` naar `klik_knop(597)`, met de reden "onder de tip bij het voorbeeldfiguur". Dat past bij het changelog-punt van 0.1.16: een tip na het tweede gewricht en het voorbeeldfiguur. | Feit (diff en changelog) | Hoog | Niet nodig. |
| 2 | Of 597 nu echt op Place joint valt, kan ik niet zien. De test eist daarna wel `aantal_delen() == 2`, dus een misklik zou de run laten falen. | Vermoeden | Midden | Een groene e2e-run van `scherm_wegwijs.py` en het scherm `4a-na-snede-1.png`. |
| 3 | De 20 jpg's (import, lijf gekozen, convert, check mesh, fout; voor en na; 4.2.23 en 5.3.0) horen niet bij de gewijzigde regel, die stap 4a raakt. Of ze kloppen, kan ik niet beoordelen. | Vermoeden | Laag | De beelden met Read bekijken. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen eis of test is versoepeld: de eis `aantal_delen() == 2` blijft staan en alleen de klikplek is verplaatst. Het is een lay-outcorrectie, geen aanpassing om te slagen. | Feit | Hoog | Tests niet aanpassen om te slagen |
| 2 | Het bestand is bijna zeker onder 400 regels niet meer: de diff begint bij regel 157 en het script heeft stappen tot minstens 4a. De werkelijke lengte zie ik niet. | Vermoeden | Laag | Bestanden onder ±400 regels |
| 3 | Geen persoonsgegevens, sleutels of wachtwoorden gezien in de diff. | Feit | Hoog | Geen persoonsgegevens |
| 4 | `architectuur.md` hoeft niet bij te werken, want er is geen gedrag van de add-on veranderd. | Feit | Hoog | architectuur.md bijgewerkt |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De wijziging raakt alleen een testscript en geen gebruikersgedrag, dus hier valt niets te spelen of te zien. | n.v.t. | klein |
| 2 | De klik staat op een vaste pixelhoogte. Elke paneelwijziging (zoals nu de tip) of een ander Blender-thema kan hem weer laten missen. | De knop zoeken via de regio-coördinaten van de knop, of de hoogte uit de lay-out lezen, in plaats van een getal. | midden |

## Deel C: is het goed genoeg?
Niet van toepassing op dit werk. Het is een testscript en geen beeld dat een klant als eerste ziet (geen hoofdbeeld, omslag of thumbnail), dus de blinde test geldt hier niet. Ik heb de jpg's niet gezien en geef daarom geen cijfers.
| Vraag | Cijfer | Waarom |
|---|---|---|
| Top op het niveau van de beste in de winkel? | niet beoordeeld | Beelden niet gezien. |
| Zou ik het zelf kopen of bekijken? | niet beoordeeld | Idem. |
| Zou Thijs er trots op zijn? | niet beoordeeld | Idem. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Vermeld bij de commit de run-id van de groene e2e, zodat te zien is dat 597 klopt in 4.2.23 en in 5.3.0. Eén vaste hoogte voor beide versies is een vermoeden, geen feit.
- Vervang de vaste pixel door een plek die uit de lay-out volgt, anders breekt de volgende paneelwijziging de test weer.
- Als de `wegwijs-schermen` ooit voor klanten of in de winkel bedoeld zijn, laat Daan ze eerst bekijken. Dat kon ik niet.

---
Automatische keurder, model `claude-sonnet-5-5`, 20912 tokens in, 2672 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
