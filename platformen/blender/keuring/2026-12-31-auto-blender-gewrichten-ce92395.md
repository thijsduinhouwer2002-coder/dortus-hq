# Keuring blender-gewrichten Pro 1.2.34 en gratis 0.1.16 (geheugen vol op zware modellen), 31-12-2026, automatische keurder
Wat ik keurde: commits 4317a6e..ce92395 (e70f60ab7 en 191849045), alleen de tekst van de wijziging
Akkoord: ja

Ik heb niets gedraaid. Wat uit de gelezen code komt, noem ik feit. Wat alleen in `keuring/1.2.34/keuring.md` van de bouwkant staat, behandel ik als vermoeden.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | De rem is logisch ingebouwd. `bak` roept `zwaar.bewaak` aan voordat Blender de modifiers uitrekent. `TeZwaar` wordt afgevangen in `plaats`, in `plaats_scharnier` (vóór de brede `RuntimeError`) en in `snij_heel`. Daar wordt een te zware poging overgeslagen en alleen geweigerd als er geen goed alternatief is. | feit (code gelezen) | hoog | Groene run van `e2e/toetsen_zwaar.py` in 4.2 en 5.3 |
| A2 | De driehoekentelling (`loops - 2*polygons`) klopt. De Windows-structuur is 64 bytes, zoals `MEMORYSTATUSEX` vraagt. | feit | hoog | n.v.t. |
| A3 | De meetcijfers (trein piek 1,58 GB, robot 1,18 GB, schatting 0,74 geschat tegen 0,72 echt) staan alleen in het keuringsbestand. Ik kan ze niet nalopen. | vermoeden | midden | Een CI-run op de trein en robot met geheugenpiek in het log |
| A4 | Op macOS bestaat `SC_PHYS_PAGES` in `os.sysconf` waarschijnlijk niet. Dan valt `geheugen()` terug op 8 GB. Een Mac met meer geheugen kan dan een snede met Self Intersection vanaf ±200.000 driehoeken ten onrechte weigeren. | vermoeden | midden | Een print van `zwaar.geheugen()` in de Mac-run van `click-joints-mac-windows` |
| A5 | De changelog zegt "no longer runs Blender out of memory". Dat is te absoluut. Zonder Self Intersection kan de schatting te laag zijn, en de zwaairuimte van het scharnier (`_aftrekken`) loopt niet langs de rem. Dit staat ook in het keuringsbestand. | feit (code en keuring) | midden | Een zwaar model waarbij een scharnier of Exact zonder Self Intersection boven de helft van het geheugen komt |
| A6 | Boven 60.000 vlakken gebruikt het lid nu de voxelvorm in plaats van de Exact-vereniging. Dat is ook een gedragsverandering voor gratis. Volgens het keuringsbestand blijven passing, bereik en maten gelijk. | vermoeden | midden | Vergelijking oud tegen nieuw op een figuur boven 60.000 vlakken |
| A7 | De code- en tekstwijzigingen in `scharnier.py` en `zwaar.py` (melding, scharnier-except) kwamen ná het akkoord van de onafhankelijke keurder op 191849045. Alleen de bouwer heeft ze getoetst, in `toetsen_zwaar.py`. | feit | hoog | Een korte nakeuring van alleen die twee punten |
| A8 | De changelog van 0.1.16 heeft 5 regels, geschreven vanuit de gebruiker, ruim onder 1024 tekens. | feit | hoog | n.v.t. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen bestaande toets is versoepeld. `toets_zips.py` kreeg alleen nieuwe hashes en `zwaar.py` erbij. `toetsen_zwaar.py` is nieuw en toetst echt: weigering, geen restjes, daarna weer werkend. | feit | hoog | tests niet aanpassen om te slagen |
| B2 | De hash van `zwaar.py` in `GEKEURD` moet bij de laatste tekstwijziging passen. Dat kan ik niet narekenen. Klopt hij niet, dan is `toets_zips` rood, wat dan vanzelf zichtbaar wordt. | vermoeden | laag | tests; hashlijst |
| B3 | De nieuwe code staat in een eigen bestand (`zwaar.py`, 78 regels). `gewricht.py` (644 regels volgens het keuringsbestand) en `een_lid.py` zaten al boven de ±400 regels en groeiden iets. | feit | midden | bestanden onder ±400 regels |
| B4 | `architectuur.md` is bijgewerkt met `zwaar.py`, de oorzaak en de drempels. De `CHANGELOG.md` is ook bijgewerkt. | feit | hoog | architectuur.md bijgewerkt |
| B5 | Geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. | feit | hoog | geen persoonsgegevens |
| B6 | De meetcijfers dragen GEZIEN. `DEEL = 0.5` en de terugval op 8 GB zijn keuzes zonder label. | feit | midden | cijfers met GEZIEN/DERDEN/GOK |
| B7 | Spelerstekst van Hats en AI-beeld of -geluid op Steam: niet van toepassing. | feit | hoog | n.v.t. |

## Deel C: zou een gebruiker het leuk en fijn vinden? (alles wat je kunt zien of spelen)
Ik zie alleen tekst, dus ik beoordeel de melding en de changelog.
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| C1 | De melding zegt hoeveel geheugen nodig is, hoeveel driehoeken het model heeft, dat er niets is gesneden, en geeft twee uitwegen (eerst een plek verderop, dan een grotere voxel). Dat is duidelijk en eerlijk. | niets nodig | n.v.t. |
| C2 | Het advies "go back to your original model" kost iemand die al gewrichten heeft geplaatst veel werk. Het keuringsbestand wijst daar ook op. | Erbij zeggen dat je de al geplaatste gewrichten kwijt bent, of een ongedaan-tip noemen | klein |
| C3 | De changelog belooft meer dan de rem kan, zie A5. | "no longer runs ... out of memory" afzwakken tot "stops with a message instead of crashing on very heavy cuts" | klein |

## Deel C: is het goed genoeg?
Niet van toepassing: er is geen hoofdbeeld, omslag, thumbnail of winkelpagina gewijzigd, dus geen blinde test. Ik geef geen cijfers, want zonder beeld of spel zou ik die verzinnen. Beeld en speelplezier blijven voor Daan en Iris.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. A4: Mac-geheugen meten (bijvoorbeeld via `sysctl hw.memsize`) in plaats van terugvallen op 8 GB, of de Mac-run controleren.
2. A5 en C3: de changelogzin afzwakken, of de rem ook op de zwaairuimte van het scharnier zetten.
3. A7: de twee wijzigingen na het akkoord kort nakeuren, voor Pro 1.2.34 echt wordt uitgebracht.
4. C2: de melding aanvullen voor wie al gewrichten heeft geplaatst.
5. B3: `gewricht.py` en `een_lid.py` ooit opsplitsen onder ±400 regels.
6. De versie is "nog niet uitbrengen". Uitbrengen blijft een apart besluit.

---
Automatische keurder, model `claude-sonnet-5-5`, 35221 tokens in, 9427 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
