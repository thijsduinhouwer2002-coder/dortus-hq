# Keuring Blender-gewrichten gratis 0.1.16 (concept), 24-12-2026, automatische keurder
Wat ik keurde: commit 7d729adc4 (reeks 85acf03..49d4697), map `producten/blender-gewrichten/concept-0116-gratis/`: bron (`__init__.py`, `gesloten.py`, `gewricht.py`, `paneel.py`), `bouw_zip.py`, `proef_e30.py`, de patch en `CHANGELOG-0.1.16.md`. De zip en `toets_zonder_blender.py` (te groot) zag ik niet.
Akkoord: ja

Dit ja geldt alleen voor het bewaren van dit concept in de repo. Het is geen akkoord voor uitbrengen: er is geen groene run, geen zip-hash en geen oordeel van Daan of Iris.

## Deel A: doet het wat beloofd is?
(Er is geen ontwerpeis of Daan-akkoord voor 0.1.16 in `ontwerp.md`. Ik toets tegen `CHANGELOG-0.1.16.md` en de commitregel.)
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De "Fixed"-regels staan in de code: de weigering blijft in het paneel (`cj_melding`, `waarom`), "cursor niet op je model" heeft een eigen tekst, en de knop Make watertight verschijnt bij een open net. | Feit | hoog | Diff van `gewricht.py` en `paneel.py`. |
| 2 | "Your own parts stay in the file, hidden" klopt met `o.hide_set(True)` in `maak_gesloten`. | Feit | hoog | Diff van `gesloten.py`. |
| 3 | "Place joint cuts the part under the 3D cursor" en "Load sample character zooms in" steun ik niet met code uit deze diff. De zoomregel staat in `voorbeeld.py`, de rest in `onder_cursor`, en dat zag ik hier niet. | Vermoeden | midden | Groene run met de ritsproef (`proef_e30.py`) op de zip. |
| 4 | De commitregel noemt "ritsproef beoordeeld: niet plaatsen". Dat oordeel staat niet in de meegestuurde bestanden. | Vermoeden | laag | Het bestand met die beoordeling. |
| 5 | De build blijft 0.1.15 als het manifest niet leesbaar is (`versie != "unknown"`). Dat is een veilige terugval. | Feit | hoog | Diff van `__init__.py`. |
| 6 | Of `Vector` in `gewricht.py` geïmporteerd is (nieuw in `startkubus`) en of `mee` in `paneel.py` altijd gevuld is bij `len(mee) > 1`, zie ik niet. Een fout geeft dan een paneel dat niet tekent. | Vermoeden | midden | Een paneeltoets of Blender-run op de zip. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | `proef_e30.py` past de proef aan via tekstvervanging in een kopie, en stopt als de bron intussen anders is. Eén controle is veranderd van "Too thin" naar "too thin" (hoofdletterongevoelig), omdat de nieuwe tekst anders begint. Dat is een aanpassing aan de nieuwe tekst en ziet er niet uit als aanpassen om te slagen. | Vermoeden | midden | Tests niet aangepast om te slagen. |
| 2 | `toets_zonder_blender.py` (28115 tekens) zag ik niet. Of daar iets versoepeld is, kan ik niet nagaan. | Vermoeden | laag | Idem. Bevestigen kan met `git diff` op dat bestand. |
| 3 | `gesloten.py` is 349 regels. De grootte van `gewricht.py` en `paneel.py` zie ik niet, maar `gewricht.py` is vermoedelijk ruim boven ±400. | Vermoeden | laag | Bestanden onder ±400 regels. |
| 4 | `architectuur.md` is niet bijgewerkt voor `startkubus`, `net`, `melding_bij`, `cj_net` en `EERSTE_HULP`. Dat is aanvaardbaar voor een concept, maar moet bij samenvoegen naar main. | Feit | hoog | architectuur.md bijgewerkt. |
| 5 | Geen persoonsgegevens, sleutels of wachtwoorden in de diff. | Feit | hoog | Geen persoonsgegevens. |
| 6 | De nieuwe code bevat geen nieuwe cijfers zonder label. De oude opmerkingen hebben GEZIEN. | Feit | midden | Cijfers met GEZIEN/DERDEN/GOK. |
| 7 | De changelog heeft 8 regels voor 0.1.16. Het bestand zegt "at most 5 lines per version". De lengte (±850 tekens) blijft waarschijnlijk onder de 1024 van extensions.blender.org. Oudere versies (0.1.9) zijn ook ruimer. | Feit | midden | CHANGELOG-regel van maximaal 5 regels. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
(Alleen tekst gezien, niets gespeeld.)
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De nieuwe weigeringen zeggen wat er gebeurde en wat je nu moet doen, bijvoorbeeld "Nothing was cut… Shift + right-click a thicker spot, then click Place joint". Dat is voor een beginner veel duidelijker dan de oude tekst. Vermoeden: de teksten lopen goed af in de smalle zijbalk. | Een schermafbeelding van het paneel met zo'n melding. | klein |
| 2 | De melding blijft staan zolang het net en de eenheid niet veranderen. Een oud oordeel verdwijnt dus vanzelf. Slim, maar het paneel kan lang worden. | Kijk bij de schermen of het paneel te lang wordt met melding, Join-uitleg en Check mesh. | klein |
| 3 | "Makes one copy, can take minutes. Save first." is eerlijk en voorkomt verlies van werk. | Geen. | klein |
| 4 | Op een nieuwe scène werkt Place joint pas als je de kubus verbergt. Nu zegt de melding precies dat (kubus, H, dan opnieuw Shift + rechtsklik). Vermoeden: een beginner zou liever dat Join de kubus zelf negeert. De code doet dat nu al, dus dit is goed. | De proef-run `c-join` moet dit bevestigen. | klein |

## Deel C: is het goed genoeg?
Niet te beoordelen: ik zie geen beeld, geen scherm en geen blinde test. Er is ook geen nieuw hoofdbeeld, omslag of thumbnail in deze wijziging.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
| Ziet het er top uit, op het niveau van de beste in de winkel? | geen cijfer | Geen beeld. Vereist schermen van 0.1.16 naast Cleave of Cut Flex. |
| Zou ik het zelf kopen of bekijken op basis van dit? | geen cijfer | Idem. |
| Zou Thijs er trots op zijn? | geen cijfer | Idem. |
Voor uitbrengen is een beoordeling met beeld door Daan of Iris verplicht. Zonder cijfers van 8 of hoger is het akkoord voor uitbrengen nee.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen voor dit concept.

**Voorwaarden voor uitbrengen** (nu nog niet vervuld, dus geen akkoord voor live):
- Groene e2e-run op de zip in 4.2, 5.2 en 5.3, met de ritsproef en alle acht routes. Noem de run en de sha256 van `click_joints-0.1.16.zip`.
- Controleer dat `toets_zonder_blender.py` niet is versoepeld (`git diff`).
- Schermen van het paneel met de nieuwe meldingen, beoordeeld door Daan of Iris met cijfers.
- Bevestig dat `Vector` is geïmporteerd en dat `mee` altijd bestaat in `paneel.py` (zie A6).
- `architectuur.md` bijwerken bij samenvoegen naar main.

**Kan:**
- Changelog terugbrengen naar 5 regels.
- `gewricht.py` splitsen als hij ruim boven ±400 regels zit.
- Het oordeel "ritsproef: niet plaatsen" bij deze commit zetten, zodat het terug te vinden is.

---
Automatische keurder, model `claude-sonnet-5-5`, 47121 tokens in, 8330 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
