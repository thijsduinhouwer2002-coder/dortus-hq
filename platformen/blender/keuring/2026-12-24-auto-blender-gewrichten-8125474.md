# Keuring blender-gewrichten Click Joints 0.1.16 (concept, gratis), 24-12-2026 07:48 NL, automatische keurder
Wat ik keurde: commit 694f7c46e (reeks 1481d71..8125474), alleen de meegestuurde tekst. De zip, de patch, `maat.py`, `toets_zonder_blender.py` en vier andere bestanden zag ik niet.
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `bouw_zip.py` laat in de bestanden buiten CODE alleen andere uitleg toe. Dat controleert hij met een `ast`-vergelijking zonder commentaar en docstrings. Dat is een goede, toetsbare grens. | Feit | hoog | Uitvoer van `python bouw_zip.py kijk` met GOED |
| 2 | De test eist dat de bestanden die echt anders zijn precies de zes van CODE zijn. In `voorbeeld.py` zie ik alleen een docstringwijziging (het diff is daar afgekapt). Dan staat het in "uitleg" en geeft `vergelijk()` FOUT. | Vermoeden | midden | Run van `bouw_zip.py kijk`, of de rest van de diff van `voorbeeld.py` |
| 3 | De commit noemt "nieuwe Click Bind-teksten", maar in de zichtbare diff staat geen Click Bind. Alles heet Click Joints. Misschien zit het in `blender_manifest.toml` of `__init__.py`, die ik niet zag. | Vermoeden | laag | Diff van die twee bestanden |
| 4 | Echte gedragswijziging in `gewricht.startkubus`. De kubus telt alleen als startkubus als hij ongewijzigd is, zonder ouder, kinderen, constraints of modifiers, met een standaardmateriaal en niet gebruikt door een ander object. Een model dat door de kubus heen loopt en niet uit bouwvormen bestaat, moet er ook nog zijn. Bij twijfel is het False, dus een eigen romp "Cube" blijft veilig. | Feit (code), werking vermoeden | midden | Test in `toetsen_*` met een eigen model "Cube" en met een kubus uit een nieuw bestand |
| 5 | `gesloten.figuur_delen` zet "start cube" eerst in de lijst `buiten`, omdat het paneel er maar drie toont. Dat is een stabiele sortering en klopt. | Feit | hoog | n.v.t. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Of de tests niet zijn aangepast om te slagen kan ik niet zeggen. `toets_zonder_blender.py` kwam niet mee, en de wijziging van `startkubus` hoort een test te hebben. | Vermoeden | laag | Tests niet aangepast om te slagen |
| 2 | In de diff staan geen `architectuur.md` en geen CHANGELOG-regel voor 0.1.16. Wel is er nieuwe werking: een andere `startkubus`, een nieuwe paneelregel "Part of your model? Rename it." en `BOUWVORMEN`. | Feit (niet in de diff) | midden | architectuur.md bijgewerkt |
| 3 | In de commentaren zijn interne verwijzingen weggehaald (Daan #…, issuenummers, data, "proef"). Dat is netjes voor een openbare zip. Een deel van de cijfers staat nu zonder label (GEZIEN of GOK), bijvoorbeeld "14,5 GB", "337.684 vlakken", "meer dan 4,5 GB". | Feit | hoog | Cijfers met GEZIEN/DERDEN/GOK (kan) |
| 4 | De gratis code noemt de betaalde kant nog in commentaar: `scharnier_vorm.scharnier_assen` in `cursor_lid.py`, en "een andere build" in `meld.py`. Dat is geen functie, maar wel zichtbaar voor de reviewer van extensions.blender.org (regels 3.3, 3.10 en 6.1). | Feit | midden | Geen verwijzing naar betaald in de gratis versie |
| 5 | `een_lid.py` is 437 regels. `maat.py` is 25K tekens, en `gewricht.py` en `paneel.py` zijn waarschijnlijk ook ruim boven 400. Dit was al zo in 0.1.15-c. | Feit | midden | Bestanden onder ±400 regels (kan) |
| 6 | Geen persoonsgegevens, sleutels of wachtwoorden gezien in de meegestuurde tekst. | Feit | midden | Geen persoonsgegevens |
| 7 | `zonder_uitleg` slaat alleen docstrings over. Een docstring van een Operator-klasse is voor Blender ook de tooltip. Een tooltipwijziging via de docstring zou dus als "alleen uitleg" doorgaan. | Vermoeden | laag | Diff van klassendocstrings (zichtbaar: geen) |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De nieuwe paneelregel "Part of your model? Rename it." staat onder "Left out: Cube (start cube)". Het is niet duidelijk wat je moet hernoemen (het object Cube). | "Rename the object Cube to keep it", in minder dan ±35 tekens | klein |
| 2 | Een nieuwe gebruiker met een eigen romp "Cube" krijgt de melding alleen als hij precies als startkubus eruitziet. Dat is goed. Een figuur uit blokken met `Cube.001` e.d. blijft nu mee, dat is de bedoeling. | Niets nodig. Toets met een echt bestand. | klein |

## Deel C: is het goed genoeg?
Alleen tekst gezien: geen beeld, geen paneel, geen blinde test. Ik geef daarom geen cijfers en vergeleek niet met een concurrent. Dit is een concept en geen uitbrenging. Voor uitbrengen of een winkelplaatje blijven de blinde test en een keuring door Daan of Iris nodig, en de uitslag GESLAAGD.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Draai `python bouw_zip.py kijk` en laat de uitvoer zien. Check vooral of `voorbeeld.py` terecht in CODE staat (A2).
2. Leg uit wat "Click Bind" in de commit is, of pas de commitregel aan (A3).
3. Voeg een toets toe voor de nieuwe `startkubus` (eigen "Cube" als model en een kubus uit een nieuw bestand), en zet 0.1.16 in CHANGELOG en `architectuur.md` voor het samenvoegen (B1, B2).
4. Haal de naam `scharnier_vorm` en de woorden "andere build" uit de commentaren van de gratis zip (B4).
5. Zet GEZIEN, DERDEN of GOK bij de cijfers in `gesloten.py` (B3).
6. Maak de paneelregel over de startkubus duidelijker (C1).
7. Splits `een_lid.py` en `maat.py` bij een volgende ronde (B5).

---
Automatische keurder, model `claude-sonnet-5-5`, 76715 tokens in, 8427 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
