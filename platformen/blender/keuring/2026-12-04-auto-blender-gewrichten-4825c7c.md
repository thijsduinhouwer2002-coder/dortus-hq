# Keuring plakkaart CGTrader Click Joints Pro, 04-12-2026, automatische keurder
Wat ik keurde: commit 4825c7c23 (alleen `producten/blender-gewrichten/winkel/plak-cgtrader.md`, één statusregel)
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De wijziging zet de status van "wacht op Daan" naar "concept staat op CGTrader, wacht op de Payment Agreement van Thijs". Dat is de enige verandering. | Feit | hoog | De diff zelf. |
| 2 | Dat het concept op CGTrader staat (vr 4 dec 13:55) kan ik niet zien. | Vermoeden | midden | Een schermafbeelding of de concept-link van de CGTrader-lijst. |
| 3 | "Daan ja #778" staat alleen als verwijzing in de regel. Ik zie het bericht zelf niet. | Vermoeden | midden | Bericht #778 met een ja van Daan voor Pro 1.2.12. Het akkoord bovenaan `ontwerp.md` noemt in het getoonde stuk alleen 1.2.8 en lager. |
| 4 | De plakkaart noemt Pro 1.2.12. De wijziging toont de tekst van de kaart niet, dus ik kan niet nagaan of die klopt met de zip. | Vermoeden | laag | De volledige kaart naast de zip en de changelog van 1.2.12. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen code en geen tests aangepast, dus niets dat een test omzeilt. | Feit | hoog | Tests niet aangepast om te slagen |
| 2 | Eén regel veranderd, dus de bestandsgrootte is geen punt. `architectuur.md` hoeft niet mee. | Feit | hoog | Bestanden onder ±400 regels, architectuur.md |
| 3 | In de diff staan geen persoonsgegevens, sleutels of wachtwoorden. | Feit | hoog | Geen persoonsgegevens |
| 4 | De status zegt "concept" en "wacht op Thijs". Dat past bij de regel dat niets live gaat zonder zijn stap. | Feit | hoog | Live zetten blijft een keuring door een agent nodig hebben |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Er is hier niets te zien of te spelen. De winkeltekst en de plaatjes van de lijst zitten niet in deze wijziging. | Keur de lijst zelf (tekst en plaatjes) zodra die zichtbaar is op CGTrader. | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | Niet te beoordelen | Alleen een statusregel veranderd, geen beeld of winkeltekst om mee te vergelijken. |
| Zou ik het zelf kopen of bekijken op basis van dit? | Niet te beoordelen | Zie hierboven. |
| Zou Thijs er trots op zijn? | Niet te beoordelen | Zie hierboven. |

Deze keuring geeft dus geen toestemming om de CGTrader-lijst live te zetten. Daarvoor is een aparte keuring van de echte lijst nodig, met een eigen cijfer per vraag.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** niets.

**Kan:**
- Zet in de plakkaart een link of schermafbeelding van het concept, zodat de status te controleren is.
- Verwijs bij "Daan ja #778" naar het bestand of de regel waar het ja staat, en zorg dat het ja bij Pro 1.2.12 hoort. Het akkoord in `ontwerp.md` loopt in het getoonde stuk tot 1.2.8.
- Keur de lijst (tekst en plaatjes) apart voordat Thijs hem live zet.

---
Automatische keurder, model `claude-sonnet-5-5`, 18280 tokens in, 2259 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
