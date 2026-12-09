# Keuring blender-gewrichten toets elleboog lidas, 09-12-2026, automatische keurder
Wat ik keurde: commit 8a96aa651 (66df33d..8a96aa6), bestand `producten/blender-gewrichten/e2e/toetsen_mens_buig.py`
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Alleen de drempel van eis (e) gaat van 35 naar 15 graden, in de uitleg bovenaan en in de check. Beide plekken zijn gelijk aangepast. | Feit | Hoog | Het diff zelf. |
| 2 | De toets wordt strenger, niet soepeler. Dat past bij de opdracht (de lidas uit de vorm, met het bereik van de elleboog als belofte). | Feit | Hoog | Het diff: 15 is kleiner dan 35. |
| 3 | De opmerking "gemeten 0,1" staat in de wijziging, maar de meting zelf zie ik niet. Het commitbericht zegt dat de e2e nog op de claude-tak moet starten. | Vermoeden | Midden | Een groene e2e-run met in het log de regel `[cj-mens-buig] lidas 0.1 graden ...` en "KLAAR 0 FOUT". |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Een toets die strenger wordt, is geen toets die is aangepast om te slagen. De 15 graden zijn gekozen na een keuring (kan 5) en staan met reden in de tekst. | Feit | Hoog | Tests niet aanpassen om te slagen |
| 2 | Het gewijzigde bestand is klein en de wijziging is twee regels. De 400 regels worden niet bedreigd. | Feit | Hoog | Bestanden onder ±400 regels |
| 3 | `architectuur.md` is niet bijgewerkt, maar het is alleen een testdrempel. Er verandert niets aan het gedrag van de add-on. | Feit | Hoog | architectuur.md bijgewerkt |
| 4 | Ik zie geen persoonsgegevens, sleutels of spelerstekst in de wijziging. | Feit | Hoog | Geen persoonsgegevens |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Er is niets te zien of te spelen: dit is alleen een proefscript. Ik kan hier niets over de ervaring zeggen. | Niet van toepassing. | n.v.t. |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | n.v.t. | Geen beeld, spel, winkeltekst of site in deze wijziging. Er is geen blinde test nodig. |
| Zou ik het zelf kopen of bekijken op basis van dit? | n.v.t. | Een klant ziet dit niet. |
| Zou Thijs er trots op zijn? | n.v.t. | Een strengere test is wel in lijn met de lat "mooi stuk techniek", maar het blijft een interne wijziging. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Laat de e2e op de claude-tak draaien en controleer of de run groen is met de afwijking van 0,1 graden. Zo komt het getal in de opmerking van gemeten vermoeden naar gezien feit (Deel A, 3).
2. Zet de meetdatum of het run-nummer bij "gemeten 0,1", zoals dat bij de andere metingen in dit bestand ook gebeurt. Dan is de bron te vinden.

---
Automatische keurder, model `claude-sonnet-5-5`, 19323 tokens in, 2077 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
