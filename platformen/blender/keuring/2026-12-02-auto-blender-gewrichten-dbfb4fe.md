# Keuring blender-gewrichten Blender Artists-plakkaart, 02-12-2026, automatische keurder
Wat ik keurde: commit dbfb4fe10 (33b428e..dbfb4fe), `producten/blender-gewrichten/KAART.md` en `winkel/plak-blender-artists.md`. Alleen tekst, ik zag geen beeld.
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De statusregel gaat van "WACHT op Daan" naar "klaar om te plaatsen", en KAART.md zegt hetzelfde. Dat past bij de opdracht (#774: plakkaart voor de gratis draad). | Feit | Hoog | De diff zelf. |
| 2 | De kop "Limits, so nobody is surprised:" is vervangen door "What it does not do (yet):". Daan vroeg daarom, omdat de oude kop letterlijk die van Bed Fit Splitter was. De rest van de tekst is niet veranderd. | Feit | Hoog | De diff zelf. |
| 3 | "Daan akkoord ja, tekst 8, beeld 8, geen moet (#775)" staat alleen als bewering in de kaart. Ik heb de keuring van Daan niet gezien. | Vermoeden | Midden | Het keuringsbestand of de reactie in #775 met die cijfers en "Akkoord: ja". |
| 4 | De titel noemt "gratis Click Joints 0.1.4". Het meegestuurde CHANGELOG-begin toont 0.1.2 als nieuwste uitgave, met daarboven "Next". Of 0.1.4 al is uitgebracht, kan ik niet zien. | Vermoeden | Laag | De versie op extensions.blender.org of de volledige CHANGELOG. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er zijn geen tests of bestanden aangepast, alleen twee markdownbestanden. Een architectuurupdate is niet nodig. | Feit | Hoog | Tests en architectuur.md |
| 2 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. | Feit | Hoog | Geen persoonsgegevens |
| 3 | De cijfers in de kaart hebben een label (GEZIEN, GOK). "1 GESLAAGD beeld" en "plek 1,0 bij Gemini" kon ik niet naast een blindtestuitslag leggen. | Vermoeden | Midden | De uitslag in `organisatie/blindtest/` |
| 4 | Dit is een Blender Artists-draad, niet extensions.blender.org. De regel dat daar alleen gratis functies getoond mogen worden, geldt hier dus niet. De Pro-draad staat terecht pas vanaf 9 dec. | Feit | Midden | ToS 6.2 (geldt voor extensions.blender.org) |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De nieuwe kop "What it does not do (yet):" leest eerlijk en voorkomt dat de draad een kopie lijkt van Bed Fit Splitter. | Niets nodig. | klein |
| 2 | Ik zie alleen de gewijzigde regels, niet de hele draadtekst of het beeld. Over de smaak van de lezer kan ik dus niets zeggen. | Daan of Iris bekijken de draad, zoals hij gepost zal worden, nog één keer. | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | Niet te geven | Het beeld zit niet in deze wijziging en ik kan het niet zien. Het cijfer 8 van Daan (#775) neem ik niet over als eigen oordeel. |
| Zou ik het zelf kopen of bekijken op basis van dit? | Niet te geven | Zelfde reden. De tekst die ik zag is eerlijk opgebouwd, vergelijkbaar met de aanpak van Bed Fit Splitter. |
| Zou Thijs er trots op zijn? | Niet te geven | Zelfde reden. |

Dit is geen nieuw hoofdbeeld, omslag of thumbnail in deze commit. De blindtest is daarom niet het toetspunt van deze wijziging.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** niets.

**Kan:**
- Controleer vóór het plaatsen of 0.1.4 echt is uitgebracht (A4). Staat er nog 0.1.2, pas dan de titel en de tekst aan, want de draad zou anders een versie noemen die niemand kan downloaden.
- Zet de verwijzing naar Daans keuring (#775 of het bestand) in de kaart, zodat het ja te controleren is (A3).
- Leg de blindtestuitslag van het beeld vast in `organisatie/blindtest/` en noem die in de kaart (B3).

---
Automatische keurder, model `claude-sonnet-5-5`, 19803 tokens in, 3737 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
