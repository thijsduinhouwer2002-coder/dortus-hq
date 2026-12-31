# Keuring blender-gewrichten Pro 1.2.34 en gratis 0.1.16 (zware modellen), 31-12-2026 10:02 NL, automatische keurder
Wat ik keurde: commits 58d2446..545d5a2 (e70f60ab7 en 191849045), alleen als tekst en diff gelezen
Akkoord: ja

Ik kan niets draaien. De cijfers over geheugen, tijd en gewrichten komen uit het keuringsbestand van de bouwer en uit de code, dus ik behandel ze als beweringen, niet als eigen waarneming.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | De opdracht is: geen vol geheugen meer op zware modellen. De diff pakt de oorzaak aan. Boven de grens telt de echte huid (`h_echte_huid`), de Exact-UNION in `een_lid._samen` wordt overgeslagen boven 60.000 vlakken, en `zwaar.bewaak` weigert vooraf. | feit (code gelezen) | hoog | Een run op de trein (497.886 vlakken) in Blender 5.3.0 zonder crash. |
| A2 | De claim dat de trein en de robot nu een gewricht krijgen met een piek van 1,3 tot 1,8 GB staat alleen in het keuringsbestand en in `architectuur.md`. Ik kan het niet nameten. | vermoeden | midden | De groene run van `toetsen_zwaar.py` met de log en de geheugenpiek. |
| A3 | De foutafhandeling klopt in de code. `TeZwaar` is een subklasse van `RuntimeError` en wordt in `scharnier.py` vóór de gewone `RuntimeError` opgevangen. In `plaats` wordt eerst opgeruimd en dan geweigerd. `snij_heel` slaat een te zware poging over en geeft pas `TeZwaar` als er geen bruikbare uitweg is. | feit (code gelezen) | hoog | De toets "te zwaar: model staat er nog en geen restjes". |
| A4 | Op Mac bestaat `os.sysconf("SC_PHYS_PAGES")` volgens mijn kennis niet. De `ValueError` wordt opgevangen, waarna `geheugen()` altijd 8 GB aanneemt. Een Mac met veel geheugen krijgt dan een weigering bij Exact met Self Intersection vanaf ongeveer 215.000 driehoeken, terwijl het eerst werkte. De keurder van de bouwer heeft Mac en Windows alleen gelezen. | vermoeden | midden | Een run van de workflow `click-joints-mac-windows` die `zwaar.geheugen()` print. |
| A5 | Na een weigering lukt een gewoon gewricht weer. Dit is getoetst in `toetsen_zwaar.py`, maar ik heb de uitslag niet gezien. | vermoeden | midden | De regel "daarna werkt Place joint weer" met OK in het log. |
| A6 | `e70f60ab7` (de nieuwe meldingstekst en het scharnier zonder dubbele zin) kwam ná de keuring van 191849045. De bouwer zegt dat de toets groen is, maar een tweede keurder heeft dat deel niet gezien. | vermoeden | midden | Een korte nakeuring van alleen `scharnier.py` en `zwaar.py`. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Er is een nieuwe toets (`toetsen_zwaar.py`). In `toets_zips.py` zijn alleen hashes en commentaar veranderd, er is geen toets versoepeld. De hashes kan ik niet narekenen. | feit (diff), hashes onbekend | midden | Tests niet aanpassen om te slagen |
| B2 | `zwaar.py` is 78 regels en `toetsen_zwaar.py` 109. `gewricht.py` (644) en `een_lid.py` (546) liggen al boven de 400 en worden iets langer. | feit | hoog | Bestanden onder ±400 regels |
| B3 | `architectuur.md` heeft een nieuwe alinea over `zwaar.py` en `CHANGELOG.md` een regel. De changelog heeft 5 regels onder 0.1.16, het maximum. | feit | hoog | architectuur.md bijgewerkt |
| B4 | In de diff staan geen persoonsgegevens of sleutels. | feit | hoog | Geen persoonsgegevens |
| B5 | De cijfers in `zwaar.py` en `architectuur.md` dragen GEZIEN of staan in een meettabel. De 20 KB en 1,5 KB per driehoek zijn een afgeleide schatting, en dat staat er ook bij. | feit | midden | Cijfers met GEZIEN/DERDEN/GOK |
| B6 | In de tekst staan geen AI-beelden, geen spelerstekst van Hats en geen Steam-onderdelen. | feit | hoog | Hats en Steam |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| C1 | Een weigering met uitleg is veel beter dan een Blender die stopt en je werk kwijt is. De melding noemt het geheugen, dat er niets is gesneden, en dan een plek verderop en een grotere voxel. De tekst heb ik alleen gelezen. | Niets nodig. | klein |
| C2 | De melding zegt "about 6 GB" met `:.0f`. Op een kleine of nagebootste computer kan daar "0 GB" staan. | Op één decimaal afronden of "under 1 GB" tonen. | klein |
| C3 | Een gebruiker zonder 8 GB of op Mac kan een weigering krijgen bij een snede die zou passen. Hij ziet dan alleen "te zwaar". | Zie A4. Geef het geheugen aan dat de add-on dacht te hebben. | klein |

## Deel C: is het goed genoeg?
Niet van toepassing. Er is geen beeld, hoofdbeeld, winkeltekst of spel gewijzigd en er staat geen blinde-testuitslag. De drie cijfers (1 tot 10) en de vergelijking met een concurrent geef ik daarom niet. Dit blokkeert niets.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. A4: `geheugen()` op Mac controleren, bijvoorbeeld met `sysctl hw.memsize`. Doe dit vóór de gratis 0.1.16 of Pro 1.2.34 live gaat, want het is een kans op een onterechte weigering.
2. A6: de wijziging na de keuring (`e70f60ab7`) laten nakijken voor het uitbrengen.
3. C2: de GB in de melding op één decimaal afronden.
4. De restpunten uit het keuringsbestand blijven staan: Self Intersection-schatting zonder Self Intersection te laag (kan 3) en de zwaairuimte zonder rem (kan 4).
5. Pro 1.2.34 staat nog op "nog niet uitbrengen". Dat blijft zo tot de run van de workflow met Mac en Windows groen is.

---
Automatische keurder, model `claude-sonnet-5-5`, 35221 tokens in, 6443 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
