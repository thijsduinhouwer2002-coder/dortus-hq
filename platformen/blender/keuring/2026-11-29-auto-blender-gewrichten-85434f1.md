# Keuring blender-gewrichten KAART.md (#505 nakeuring #508), 29-11-2026, automatische keurder
Wat ik keurde: commit 85434f199, alleen `producten/blender-gewrichten/KAART.md` (de code van 06d47ad zit niet in deze wijziging)
Akkoord: ja

Dit akkoord geldt alleen voor de kaarttekst. Het is geen akkoord op de code van Pro 1.2.12 en geen akkoord om uit te brengen. Dat blijft aan Daan (nakeuring #508).

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De kaart legt de reactie op Daans "nee" goed vast: de terugval op de oude snede gebeurt niet meer stil, maar geeft een WARNING in melding en paneel. | Feit (over de tekst) | hoog | Alleen de tekst is gewijzigd, en die zegt dit duidelijk. |
| 2 | Dat de code echt een WARNING toont in melding en paneel, kan ik uit deze wijziging niet zien. | Vermoeden | midden | Diff van 06d47ad, of in het log van e2e 46240987322 een toets op de WARNING-tekst in melding en paneel. |
| 3 | De kaart beweert niet dat Daan akkoord is: "Daan nee (7, #506)" staat er en de nakeuring staat nog open. De status is eerlijk. | Feit | hoog | De tekst van de kaart. |
| 4 | De kaart noemt twee uitkomsten: 357 OK lokaal en e2e 46240987322 groen in 4.2.23, 5.2.3 en 5.3.0, beide als GEZIEN. Ik heb de run en het log niet gezien. | Vermoeden | midden | De run 46240987322 op GitHub, en dat 06d47ad de commit is die hij gebouwd heeft. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er zijn geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. | Feit | hoog | Geen persoonsgegevens |
| 2 | Cijfers hebben een bron: GEZIEN bij 357 OK en bij de e2e-run, met een runnummer. Er staat geen cijfer zonder label. | Feit | hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 3 | Het tak-commit is vervangen van e866280 naar 06d47ad. Dat past bij een nieuwe fix na Daans nee, maar de oude regel staat niet meer in de tekst. | Feit | midden | Geen regel geschonden, wel een aandachtspunt |
| 4 | Een WARNING in het paneel is zichtbare gedrag. Of `architectuur.md` daarvoor is bijgewerkt, zie ik hier niet, want alleen KAART.md is gewijzigd. | Vermoeden | laag | architectuur.md bijgewerkt |
| 5 | Of een test is aangepast om te slagen, kan ik niet zien. De kaart zegt dat de toets oud 1 FOUT en nieuw 0 FOUT gaf, en dat het aantal toetsen steeg van 351 naar 357. Dat wijst eerder op erbij gekomen toetsen. | Vermoeden | midden | Tests niet aangepast om te slagen |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Niet van toepassing: dit is een interne kaart, de gebruiker ziet er niets van. Over het beeld of de paneeltekst van de WARNING zeg ik niets. | Daan keurt de zichtbare WARNING in het paneel in #508. | klein |

## Deel C: is het goed genoeg?
Niet van toepassing: deze wijziging bevat geen beeld, video, winkeltekst, spel of site die een klant ziet. Daarom geen cijfers en geen blinde test.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Zet bij de kaarttekst waar de WARNING precies staat en hoe hij luidt, zodat Daan hem kan opzoeken.
- Controleer dat `architectuur.md` het gedrag van de terugval met WARNING beschrijft (zie punt B4).
- Splits de kaartregel van #505, want hij is erg lang en moeilijk leesbaar.

---
Automatische keurder, model `claude-sonnet-5-5`, 19044 tokens in, 2662 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
