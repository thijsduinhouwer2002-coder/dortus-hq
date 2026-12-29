# Keuring blender-gewrichten Pro 1.2.34 (melding te zware snede bij scharnier), 29-12-2026, automatische keurder
Wat ik keurde: commits 1918490..e70f60a (e70f60ab7), alleen de tekst van de diff
Akkoord: ja

Ik zie alleen tekst en heb niets gedraaid. Wat ik over testuitslagen noem, komt uit het keuringsbestand van de bouwer en is dus niet door mij gezien.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | `plaats_scharnier` vangt `zwaar.TeZwaar` nu apart op. De code ruimt hulpobjecten en bronmesh op, zet `cj_weigering` en meldt de tekst zonder "The cut failed (...)" eromheen. Dat is wat Kan 1 uit de vorige keuring vroeg. | feit (code gelezen) | hoog | Een run van `toetsen_zwaar.py` in 4.2 en 5.3 |
| A2 | De melding noemt nu eerst "a spot a little further along the limb" en pas daarna de grotere voxel. De woorden "GB of memory" en "Voxel size" staan er nog in, dus de oude kogeltoets blijft kloppen. Dit dekt Kan 2. | feit | hoog | Log van `toetsen_zwaar.py` |
| A3 | `TeZwaar` staat vóór `except RuntimeError`. Dat werkt alleen goed als de volgorde zo bedoeld is, en de weigering stopt meteen zonder nieuwe poging. Of `TeZwaar` een subklasse van `RuntimeError` is, zie ik niet. | vermoeden | midden | `class TeZwaar` in `zwaar.py` en een run met een geforceerde weigering |
| A4 | De nieuwe handler zet het bronobject niet terug (`hide_set`) en herstelt niets anders. De toets eist `not ob.hide_get()`, dus het bronobject blijft dan zichtbaar. Dat is alleen zeker als `bewaak` vóór het verbergen draait. | vermoeden | midden | Plek van `bewaak()` in de operator, en de toets met 0 FOUT |
| A5 | De Kan-punten A6 en A7 uit de vorige keuring blijven open: de schatting zonder Self Intersection kan te laag zijn, en de zwaairuimte van het scharnier loopt niet langs de rem. De bouwer zegt dat zelf ook. | feit | hoog | Niet nodig voor dit akkoord |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Er is geen bestaande toets versoepeld. In `toetsen_zwaar.py` is alleen een stuk toegevoegd. In `toets_zips.py` is alleen de hash van `zwaar.py` bijgewerkt, wat klopt omdat het bestand veranderde. | feit | hoog | tests niet aanpassen om te slagen |
| B2 | Of de nieuwe hash echt bij het gewijzigde `zwaar.py` hoort, kan ik niet narekenen. Als hij niet klopt, wordt `toets_zips` rood, wat dus een controle is. | vermoeden | midden | Een run van `toets_zips.py` met 0 FOUT |
| B3 | De nieuwe toets staat in `if om:` en `om` zie ik niet gedefinieerd. Als `om` onwaar is, wordt de toets stil overgeslagen. De toets zet bij een `RuntimeError` zelf `cj_weigering`, wat de echte waarde kan overschrijven. | vermoeden | midden | Een log met de regel "te zwaar scharnier" |
| B4 | De mailkeuring van de bouwer staat in het keuringsbestand van de onafhankelijke keurder, onder "Na de keuring". Die keurder heeft de nieuwe code dus niet zelf gezien. Er is geen moet, dus een nieuwe ronde was niet verplicht. | feit | hoog | regels keuren, "Na de keuring" |
| B5 | `architectuur.md` en `CHANGELOG.md` zijn in deze commit niet aangepast. Het gaat om een tekstwijziging, dus de achterstand is klein. Wel kan de Pro-changelog een regel over scharnier-melding missen. | vermoeden | laag | CHANGELOG van Pro |
| B6 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. De cijfers in het keuringsbestand dragen GEZIEN of staan als eigen meting. | feit | hoog | openbare repo |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| C1 | De melding bij het scharnier is nu hetzelfde als bij de kogel: kort, concreet en met een uitweg. Dat is rustiger dan de dubbele zin van eerst. | niets nodig | klein |
| C2 | "Go back to your original model" kan voelen als alles kwijt zijn als er al gewrichten in zitten. De melding zegt dat nu wel pas als tweede stap. | Eén zin erbij dat gewrichten die al geplaatst zijn dan verloren gaan | klein |

## Deel C: is het goed genoeg?
Dit is een tekstwijziging in een melding. Er is geen beeld, winkelpagina of spel dat een klant als eerste ziet, dus de blinde test en de cijfers 1 tot 10 gelden hier niet. Ik geef daarom geen cijfers. Zonder cijfer gaat er ook niets onder de 8.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. B3: controleer in het log dat de regel "te zwaar scharnier" echt draait, dus dat `om` waar is, en dat de toets niet alleen zijn eigen waarde leest.
2. B2: laat `toets_zips.py` draaien met de nieuwe hash voor het uitbrengen.
3. A3 en A4: controleer dat `TeZwaar` vóór het verbergen van het bronobject wordt gegooid, of dat de handler het weer zichtbaar maakt.
4. C2: noem bij de melding dat al geplaatste gewrichten verloren gaan bij teruggaan naar het origineel.
5. A5: de twee open punten uit de vorige keuring (schatting zonder Self Intersection en zwaairuimte) later oppakken.

---
Automatische keurder, model `claude-sonnet-5-5`, 24686 tokens in, 4902 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
