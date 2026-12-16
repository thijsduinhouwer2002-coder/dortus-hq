# Keuring blender-gewrichten voorbeeld-README printkit D, 2026-12-16, automatische keurder
Wat ik keurde: commits 51553fd..1ace785 (1ace7855a), bestand `producten/blender-gewrichten/proeven/932-kit/voorbeeld_README.txt`
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De diff doet precies wat het commitbericht zegt: nek van ±20° naar ±15°, linkerheup van 0 tot 56° naar 0 tot 60°. Verder is er niets veranderd. | Feit | Hoog | De diff zelf. |
| 2 | De opdracht (ontwerp.md) zegt niets over dit voorbeeldbestand. Of de nieuwe getallen kloppen met wat de add-on echt meet, kan ik niet uit de tekst halen. | Vermoeden | Midden | Het log van de run waaruit het voorbeeld komt (bereik per gewricht in het paneel of in `cj_*`). |
| 3 | Nek ±15° past bij de changelog van 0.1.14: een kogel met kraagspleet kan "soms iets minder buigen". | Vermoeden | Midden | Een run op 0.1.14 met de nek van dit figuur die ±15° geeft. |
| 4 | Linkerheup gaat omhoog van 56 naar 60°, terwijl de rechterheup al 60° had. Dat oogt als gelijktrekken en niet als meten. Een scharnier met eindstop kan wel precies 60° zijn. | Vermoeden | Laag | Dezelfde run: geeft links werkelijk 60°, of nog steeds 56°? |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Alleen één tekstbestand van een paar regels is gewijzigd. Geen tests aangepast, geen groot bestand, geen persoonsgegevens. | Feit | Hoog | Tests niet aangepast, bestanden onder ±400 regels, geen persoonsgegevens. |
| 2 | `architectuur.md` is niet bijgewerkt. Dat hoeft hier niet, want er verandert geen gedrag. | Feit | Hoog | architectuur.md bijgewerkt. |
| 3 | De getallen in de diff hebben geen GEZIEN-, DERDEN- of GOK-label en geen bron. Of er elders in het bestand een bron staat, zie ik niet. | Vermoeden | Midden | Cijfers met GEZIEN/DERDEN/GOK. |
| 4 | Geen spelerstekst van Hats en geen AI-beeld of -geluid. | Feit | Hoog | Hats-regel, Steam-regel. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Een voorbeeld-README dat in een kit meegaat, geeft de koper een eerste indruk van het bereik per gewricht. Een klein verschil tussen belofte en echte meting valt een koper op bij de eerste print. | Zet er één regel in waar de getallen vandaan komen, bijvoorbeeld "gemeten in Blender 4.2.23 met Click Joints Pro, datum". | Klein |

## Deel C: is het goed genoeg?
Dit is een kleine tekstwijziging in een proefbestand. Ik kan geen beeld zien, geen vergelijking met een concurrent maken en geen blinde test beoordelen. Cijfers geef ik daarom niet. Dit is geen hoofdbeeld, omslag of thumbnail, dus de blinde test is hier niet van toepassing. Als dit bestand zo in een verkoopkit gaat, moeten Daan en Iris de kit zelf keuren.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Leg vast uit welke run de getallen komen (run-id of GEZIEN-label), zodat de getallen niet met de hand zijn gezet.
- Controleer of linkerheup echt 0 tot 60° is en niet 56°. Zo niet, dan hoort het getal terug.
- Voeg versie en datum van de meting toe aan het voorbeeld.

---
Automatische keurder, model `claude-sonnet-5-5`, 19286 tokens in, 2434 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
