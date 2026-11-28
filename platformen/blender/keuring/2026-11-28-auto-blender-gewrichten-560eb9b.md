# Keuring blender-gewrichten (twee toetsbestanden, commit 560eb9b), 28-11-2026, automatische keurder
Wat ik keurde: commit 560eb9be1 (17e665a..560eb9b), bestanden `e2e/toetsen_as_laagpoly.py` en `e2e/toetsen_maat_leesbaar.py`
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De wijziging raakt alleen e2e-toetsen. De add-on en wat de gebruiker ziet blijven gelijk, dus er is niets nieuws tegen de opdracht te toetsen. | Feit | Hoog | n.v.t. |
| 2 | Nieuwe toets: een cursor 41,4 mm naast de as van een been (straal 21 mm) moet geen gewricht opleveren en geen `been_A`. Dat past bij de bedoeling dat de cursor buiten het been geen kapot gewricht maakt. | Feit (uit de tekst) | Hoog | Een groene e2e-run met de regel "knie met de cursor buiten het been: geen gewricht" |
| 3 | De toets slaagt ook als `plaats_preset` om een andere reden een fout geeft, bijvoorbeeld een mislukte poll. De tekst van de melding wordt niet gecontroleerd, terwijl de commentaarregel over "de eerlijke melding" spreekt. | Vermoeden | Midden | Een controle op de meldingstekst, of het log van de run |
| 4 | De commit noemt "Pro-zip als 1.2.10 (tak)", maar in de diff staat geen manifest- of versiebestand. De zip wordt dus waarschijnlijk in de workflow gebouwd. | Vermoeden | Midden | De e2e-run en de naam van de zip op de tak |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is een toets bijgekomen en niets versoepeld. De aanpassing in `toetsen_maat_leesbaar.py` bouwt alleen de verwachte tekst na zoals de operator hem schrijft (`lm.Maat(...)`). De eis zelf blijft gelijk. | Feit | Midden | Tests niet aangepast om te slagen |
| 2 | Beide bestanden zijn klein, de diff is 14 regels. De volledige lengte van de bestanden zie ik niet. | Vermoeden | Laag | Bestanden onder ±400 regels |
| 3 | `architectuur.md` is niet bijgewerkt. Voor alleen toetsen is dat niet nodig. | Feit | Hoog | architectuur.md bijgewerkt |
| 4 | In de diff staan geen persoonsgegevens, sleutels of cijfers zonder label, en geen spelerstekst of AI-beeld of -geluid. | Feit | Hoog | Persoonsgegevens, cijfers, Steam |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Er is niets te zien of te spelen in deze wijziging, dus ik kan hier niets over zeggen. | n.v.t. | klein |

## Deel C: is het goed genoeg?
Niet van toepassing: er zijn geen beelden, winkeltekst of speelervaring gewijzigd, dus geen blinde test en geen cijfers.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Laat de nieuwe toets ook de tekst van de melding controleren, zodat hij niet om een verkeerde reden slaagt (A3).
- Zet de 1.2.10-zip met sha256 in het bericht of de keuring, zodat Daan of Thijs weet welke zip bij dit akkoord hoort (A4).
- Voor uitbrengen blijft een echte groene e2e-run in 4.2.23, 5.2.3 en 5.3.0 nodig. Dat kan ik uit tekst niet zien.

---
Automatische keurder, model `claude-sonnet-5-5`, 18910 tokens in, 2256 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
