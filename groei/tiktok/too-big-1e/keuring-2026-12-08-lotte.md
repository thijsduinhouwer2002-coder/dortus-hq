# Keuring TikTok Too big Part 1 vijfde versie (sci-fi helm), 2026-12-08, Lotte
Wat ik keurde: groei/tiktok/too-big-1e/ (film-stil.mp4, eerste-beeld.png, BRON.md), issue #1142
Akkoord: nee

## Hoofdreden: geen uitslag blinde test
Run 47960309665 (8 dec 01:10 UTC) gaf geen uitslag: Gemini HTTP 429, quotum op (GEZIEN in het log). Er staat geen bestand groei-tiktok-too-big-1e in organisatie/blindtest/uitslag/. Regel: eerste beeld zonder GESLAAGD = nee, ook als de rest goed is. Herstart de set als het Gemini-quotum terug is (gratis laag, meestal per dag, GOK).

## Deel A: klopt het met de tool?
| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| 1 | Film 1080x1920, 30 bps, 17,2 s, geen geluidsspoor (GEZIEN, ffprobe) | feit | hoog |
| 2 | Opname toont echte uitslag: 6 delen, Bambu Lab A1 256 mm, model 253 x 275 x 320 mm (GEZIEN in beeld 4 tot 10 s) | feit | hoog |
| 3 | "Pin holes where they fit. 9 pins in the zip." klopt met BRON.md en de melding "Glue it flat" | feit | hoog |
| 4 | Licentie CC0 volgens BRON.md; ik heb metadata.json niet zelf nagekeken | niet gecontroleerd | |

## Deel B: regels
Geen "printed", "clicks", "wearable" of AI in film, posttekst of voorleestekst (GEZIEN). Geen merk of bekend figuur. In orde.

## Deel C: kijker (13 beelden bekeken)
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Eerste beeld: de helm is zacht en leest eerder als een gesmolten borstbeeld met een gezicht dan als een strakke sci-fi helm. Het label "PART 1" valt over de bovenkant van de helm, precies het stuk dat boven de bouwruimte uitsteekt (het bewijs van "too big") | Helm groter en iets lager, label ernaast of erboven met lucht; strakkere belichting zodat panelen randen krijgen | midden |
| 2 | Onderaan het eerste beeld staat een rijtje grijze streepjes (de 9 pennen, heel klein). Op een telefoon ziet het eruit als een barcode of foutje. Dat stuk valt bovendien onder de TikTok-tekst onderin | Pennen weg uit de opening of groot genoeg om als pennen te lezen; delen hoger zodat niets in de onderste 20% staat | klein |
| 3 | Delen onderin staan links van het midden, rechts is leeg | Centreren | klein |
| 4 | Inzoom (13 tot 14,5 s): groot paars vlak met een gat op een lipje aan de rand. Zonder uitleg ziet een kijker niet dat dit een pengat op een snijvlak is | Snijvlak recht van voren, met de pen ernaast of erin schuivend; of korter vasthouden | midden |
| 5 | Schermopname (1,5 tot 6,5 s): tekst van de tool is op een telefoon te klein om te lezen; de kijker ziet vooral een formulier | Inzoomen op de knop Split en de 3D-kijker, minder formulier | midden |
| 6 | Bij 11 tot 12 s dekt de tekstbalk de helm in de bouwruimte bijna helemaal af | Balk lager of helm lager | klein |

| Vraag | Cijfer | Waarom, vergeleken met |
|---|---|---|
| Top niveau? | 6 | Cleave en SnapSplit (set groei-tiktok-too-big-1e) tonen een strak, herkenbaar model met heldere snijvlakken; hier is het model zacht en vaag |
| Zou ik stoppen met scrollen? | 7 | de gele vraag werkt, het groot-naar-delen idee ook, maar het model trekt niet |
| Trots? | 6 | het idee staat, de uitvoering nog niet |

## Moet
1. Blinde test met uitslag GESLAAGD (Gemini plek 2 of beter).
2. Eerste beeld: helm groter en scherper, "PART 1" niet over het bewijs, geen streepjesrij onderin, niets belangrijks in de onderste 20%.
3. Inzoom moet als pengat op een snijvlak te lezen zijn.
## Kan
- Schermopname inzoomen op wat ertoe doet; delen centreren; balk bij 11 s lager.
