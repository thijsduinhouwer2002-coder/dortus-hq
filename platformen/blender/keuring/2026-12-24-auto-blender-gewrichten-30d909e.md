# Keuring blender-gewrichten, beeldproef 0.1.16, 24-12-2026, automatische keurder
Wat ik keurde: commit 924123591 "Beeldproef 0.1.16 meet nu goed", bestand `producten/blender-gewrichten/concept-0116-gratis/proef_beeld.py`. De opgegeven reeks 239680d..30d909e noemt een ander einde dan de commit in de lijst, dus ik heb alleen de meegestuurde diff gekeurd.
Akkoord: ja

## Deel A: doet het wat beloofd is?
(Er is geen opdracht voor dit bestand in `ontwerp.md`. Ik toets tegen de belofte in de commit en in de kop van het script.)
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Het script meet nu de echte huid van het figuur (alle hoekpunten) in plaats van de 8 hoeken van het kader. Het trekt de vrije ruimte af voor zijbalk, knoppen en koppen, en eist minstens 30% hoogte. | Feit (uit de code) | Hoog | Niet nodig. |
| 2 | De droge proef is na te rekenen. Het vrije deel komt uit op (62, 0, 971, 710). "29% hoog" geeft 28,98% en valt af, "31% hoog" slaagt. De overige zes nagemaakte gevallen geven met de code ook de verwachte uitkomst. | Feit (nagerekend, niet gedraaid) | Hoog | `python proef_beeld.py droog` geeft "GOED". |
| 3 | De tegenproef zet het beeld drie keer expres verkeerd en eist dat elk wordt afgekeurd. Daarna zet hij het beeld terug en vergelijkt hij dat. Of "-0,4 keer de afstand" echt achter de zijbalk uitkomt, hangt af van het gezichtsveld en kan ik uit de tekst niet zien. | Vermoeden | Midden | Een echte run in 5.3 en 4.2 met `uitslag.json`, waarin de drie tegenproeven op "niet goed" staan. |
| 4 | `rv3d.update()` in `zet` moet de projectie echt verversen zonder hertekenen. Anders meet de tegenproef nog het oude beeld en kleurt hij verkeerd. | Vermoeden | Midden | Dezelfde run: de drie tegenproeven geven duidelijk verschillende uitkomsten. |
| 5 | In de diff zit geen uitslag van een echte run. Dat "meet nu goed" ook echt klopt, is dus niet te zien. | Feit | Hoog | `uitslag.json` van 5.3 en 4.2 met code 0. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | De meting is niet versoepeld om te slagen. Ze is op andere punten strenger (balken tellen mee) en ze krijgt een eigen tegenproef. De rechtvaardiging past bij de reden in de kop (lege hoek buiten beeld). | Vermoeden | Midden | Tests niet aangepast om te slagen |
| 2 | Alleen een proefscript is veranderd, ruim onder de 400 regels per bestand (de diff beslaat tot ±regel 210). | Feit | Hoog | Bestanden onder ±400 regels |
| 3 | `architectuur.md` is niet bijgewerkt. Dat hoeft hier niet: het is geen onderdeel van de add-on. | Feit | Midden | Architectuur bijgewerkt |
| 4 | De schermmaten (773, 973, 62 enzovoort) staan zonder label. Ze komen waarschijnlijk uit een eerdere 5.3-run, maar GEZIEN staat er niet bij. | Feit | Hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 5 | Geen persoonsgegevens, sleutels, AI-beeld of spelerstekst in de wijziging. | Feit | Hoog | Persoonsgegevens, AI-beeld |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Een klant ziet dit script niet. Het gaat om een interne proef, dus er is niets om te spelen of te kijken. | n.v.t. | n.v.t. |
| 2 | De kop zegt "Code 0: goed. 1: niet goed", maar een mislukte droge proef geeft ook 1. Dat is verwarrend. | Een eigen code of een duidelijke melding voor "proef zelf stuk". | klein |

## Deel C: is het goed genoeg?
Niet van toepassing: dit is geen beeld, video, winkeltekst, spel of site die een klant ziet. Er zijn dus geen cijfers gegeven en de blinde test geldt hier niet.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Voer de proef echt uit in 5.3 en 4.2 en bewaar `uitslag.json`. Daarmee zijn deel A punt 3, 4 en 5 bevestigd of weerlegd.
- Zet GEZIEN bij de schermmaten in `droog()`, met de run waar ze vandaan komen.
- Geef een mislukte droge proef een andere afsluitcode dan een mislukte beeldproef.

---
Automatische keurder, model `claude-sonnet-5-5`, 22824 tokens in, 4992 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
