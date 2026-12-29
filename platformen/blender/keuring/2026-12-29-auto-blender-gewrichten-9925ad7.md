# Keuring blender-gewrichten (Pro 1.2.34 en gratis 0.1.16, geheugenrem op zware modellen), 29-12-2026, automatische keurder
Wat ik keurde: commits e70f60ab7 en 191849045 (f32814f..9925ad7), alleen de tekst van de wijziging
Akkoord: ja

Ik las alleen tekst. Alle uitslagen van runs en proeven komen uit het keuringsbestand van de bouwer en ik kon ze niet narekenen. Ze staan hieronder als "feit volgens verslag".

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De oorzaak is in de code goed te volgen. Boven de grens telt `voxel_h` de echte huid (`_lid_buiten`, `PROEF`) in plaats van de schatting van 2,98 procent. Zo wordt een goede hulpvorm niet meer afgekeurd en komt de dure Exact-terugval niet meer in beeld. | feit (code gelezen) | hoog | De run `toetsen_zwaar.py` op de eindstand, met "hulpvorm goed als de echte huid erin ligt" en "fout als de echte huid eruit steekt". |
| 2 | Gratis krijgt dezelfde grens (`MAX_UNION_EXACT` 60.000) en gaat daarboven naar de voxelvorm. De lus is leeg gemaakt met `() if zwaar else (False, True)`. De code erna moet dus een lege lus aankunnen. | vermoeden | midden | De test "zwaar lid: voxelvorm en een gewricht" in de gratis zip, in 4.2 en 5.3. |
| 3 | `gewricht.bak` roept `zwaar.bewaak` aan. `snij_heel` slaat een te zware poging over en geeft pas `TeZwaar` als er geen goede uitweg is. `plaats` en `plaats_scharnier` vangen dat netjes op, met opruimen en zonder extra tekst eromheen. | feit (code gelezen) | hoog | Het testverslag met "te zwaar: niet gesneden" en "geen restjes". |
| 4 | De schatting is 1,5 KB per driehoek zonder Self Intersection en 20 KB met. Volgens het verslag klopt dat met Self Intersection goed. Zonder Self Intersection is hij te laag als huiden samenvallen. De rem kan dan nog te laat komen. | feit volgens verslag (cijfers), vermoeden (praktijk) | midden | Een echt figuur met Exact zonder Self Intersection boven de helft van het geheugen. |
| 5 | De drempel is de helft van het geheugen. Op een computer met 8 GB weigert de rem vanaf ongeveer 215.000 driehoeken met Self Intersection, ook als dat net had gepast. Dat is een bewuste keuze, maar het kan een gebruiker verrassen. | vermoeden (gerekend) | midden | Een proef op een machine met 8 GB. |
| 6 | Windows en Mac zijn alleen gelezen en niet gedraaid. Lukt de geheugenvraag niet, dan wordt 8 GB aangenomen. Dat is veilig. | feit volgens verslag | midden | Een run van de workflow `click-joints-mac-windows`. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is een nieuwe toets `toetsen_zwaar.py`. Geen bestaande toets is versoepeld. In `toets_zips.py` zijn alleen hashes en een commentaarregel erbij gekomen. | feit (diff gelezen) | hoog | Tests niet aanpassen om te slagen. |
| 2 | De 0 FOUT-uitslagen staan alleen in het verslag van de bouwer, zonder run-nummer. Na de keuring is het scharnier gewijzigd (`scharnier.py`) en de meldingstekst (`zwaar.py`). Dan moet de hash van `zwaar.py` in `toets_zips.py` nog kloppen. | vermoeden | midden | Een groene run van `toets_zips.py` en `toetsen_zwaar.py` op de eindcommit. |
| 3 | De nieuwe code staat in een eigen bestand van 78 regels. `gewricht.py` en `een_lid.py` zaten al ver boven de ±400 regels en groeien nu verder. | feit | hoog | Bestanden onder ±400 regels (bestaand en klein). |
| 4 | `architectuur.md` is bijgewerkt met `zwaar.py`, de oorzaak en de grenzen. Cijfers dragen GEZIEN. | feit | hoog | Architectuur bijgewerkt, cijfers met GEZIEN. |
| 5 | `CHANGELOG.md` houdt 5 regels onder 0.1.16 en blijft ruim onder 1024 tekens. De regel is vanuit de gebruiker geschreven. | feit | hoog | Regels van de changelog. |
| 6 | Persoonsgegevens, sleutels en wachtwoorden zag ik in de wijziging niet. | feit | hoog | Geen persoonsgegevens. |
| 7 | Het keuringsbestand heet "onafhankelijke keurder", maar de commit "keuring ja" komt van dezelfde Claude als de bouw. Of die keurder echt een ander was, kan ik niet zien. | vermoeden | laag | De sessie of het bericht waaruit blijkt dat een andere agent keurde. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | De melding bij een te zware snede noemt het geheugen, dat er niets is gesneden en twee uitwegen. Dat is duidelijk en eerlijk. De volgorde van de uitwegen is verbeterd: eerst een plek verderop, dan een grotere voxel. | Niets nodig. | |
| 2 | "Go back to your original model" is zwaar als er al gewrichten in zitten. De tekst waarschuwt daar niet voor. | Een halve zin toevoegen dat bestaande gewrichten dan opnieuw moeten. | klein |
| 3 | Een gebruiker met 8 GB krijgt eerder een weigering dan met 16 GB. De melding zegt niet dat dit aan het geheugen van de computer ligt. | De hoeveelheid werkgeheugen van de computer in de melding noemen. | klein |

## Deel C: is het goed genoeg?
Niet van toepassing: er is geen beeld, video, winkelpagina of spel gewijzigd. Er is alleen een foutmelding en een changelogregel. Ik geef daarom geen cijfers en vergelijk niets met concurrenten. Deel C van Daan en Iris (speelplezier en uiterlijk) blijft los hiervan nodig voor de uitgave.

## Moet (blokkeert akkoord) / Kan (mag later)
Moet: geen.

Kan:
1. Laat de eindcommit door `toets_zips.py` en `toetsen_zwaar.py` in de CI gaan. Zo staat het run-nummer erbij en blijft de hash van `zwaar.py` na de laatste wijziging gelijk (B2).
2. Zet bij de uitweg "go back to your original model" erbij dat bestaande gewrichten dan opnieuw moeten (C2).
3. Leg uit dat de drempel van het geheugen afhangt van de computer (C3 en A5).
4. Heb voor de schatting zonder Self Intersection een ruimere marge, of zeg dat hij te laag kan zijn (A4).
5. Splits `gewricht.py` en `een_lid.py` ooit op, want ze zijn al ver boven ±400 regels.
6. Pro 1.2.34 en gratis 0.1.16 zijn "nog niet uitbrengen". De gratis uitgave vraagt volgens `toets_zips.py` een eigen keuring, en live zetten vraagt een keuring door een agent en een besluit van de hoofdchat. Dit akkoord geldt dus niet als toestemming om uit te brengen.

---
Automatische keurder, model `claude-sonnet-5-5`, 35220 tokens in, 7199 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
