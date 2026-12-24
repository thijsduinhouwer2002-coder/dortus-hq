# Keuring blender-gewrichten wegwijs holte, 24-12-2026, automatische keurder
Wat ik keurde: commit dfdc85646 (d1f62a4..dfdc856), `wegwijs.py`, `e2e/toets_zips.py`, `e2e/toetsen_wegwijs.py`
Akkoord: ja

## Deel A: doet het wat beloofd is?
(Er is geen aparte opdracht voor dit punt. Ik toets tegen de commitbelofte "binnenwand van een hol model telt niet meer als los stuk" en tegen `ontwerp.md`: Check mesh telt losse stukken en "Join into one" verschijnt alleen bij echt losse delen.)
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `losse_stukken` telt alleen stukken met een rand die niet als holte zijn herkend. Een holte is een stuk met omgekeerde inhoud (teken tegenover het grootste stuk) dat binnen de doos van een goed stuk ligt. Dat past bij de belofte. | Feit (uit de diff) | hoog | De groene run van `toetsen_wegwijs.py` in 4.2 en 5.x. |
| 2 | De vier nieuwe gevallen dekken de kern: holle kubus telt 1, hol plus los blok telt 2, omgekeerd blok ernaast telt 2, blok met gewoon blok erin telt 2. Het volledig binnenstebuiten model telt 1. | Feit (toets staat erin) | hoog | Dezelfde run. Ik zie hier geen uitslag. |
| 3 | De test controleert ook dat het advies (`stukken_regels`, `na_weigering`) meebeweegt met de telling. Zo verschijnt "Join into one" niet meer bij een gewone holle figuur. | Feit | midden | Een run waarin de gevallen met telling 1 geen advies tonen. |
| 4 | De doosregel is een benadering: een omgekeerd los onderdeel dat binnen de doos van een ander stuk ligt maar niet in een echte holte, telt niet mee. Dat staat in de docstring als bewuste keuze. | Vermoeden | midden | Een toets met een omgekeerd blok in de doos van een L-vormig deel, buiten het materiaal. |
| 5 | Het teken van de inhoud is alleen betrouwbaar bij gesloten stukken. Een open schil kan door toeval als holte tellen. Check mesh keurt zulke modellen elders wel af. | Vermoeden | laag | Een toets met een open vlak binnen een doos. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er zijn alleen toetsen toegevoegd, geen bestaande aangepast of verzwakt. | Feit | hoog | Tests niet aangepast om te slagen |
| 2 | In `toets_zips.py` is de hash van `wegwijs.py` vervangen, met een toelichtende regel (keuring van PR 1269). Dat is de bedoelde werkwijze van die lijst. Of de nieuwe hash bij het bestand hoort, kan ik niet narekenen. | Vermoeden | midden | Tests niet aangepast om te slagen. Bevestigd door een groene `toets_zips`. |
| 3 | Bestandslengte van `wegwijs.py` en `toetsen_wegwijs.py` is uit de diff niet te zien. | Vermoeden | laag | Bestanden onder ±400 regels. `wc -l` bevestigt het. |
| 4 | `architectuur.md` is niet meegewijzigd, terwijl de telling van Check mesh verandert. De relevante alinea staat in het afgekapte deel, dus ik kan niet zien of ze nu klopt. | Vermoeden | laag | architectuur.md bijgewerkt |
| 5 | Geen persoonsgegevens, sleutels of cijferclaims in de wijziging. | Feit | hoog | Geen persoonsgegevens, GEZIEN/DERDEN/GOK |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Wie een hol model (bijvoorbeeld een uitgeholde pop) controleert, krijgt geen onterechte "Join into one" meer. Dat voorkomt verwarring en een dichtgegoten holte. Gezien in de tekst, niet gespeeld. | Een korte regel in het paneel dat een holte herkend is, zodat de speler weet waarom er niets te voegen valt. | klein |
| 2 | Bij een hol model mét een echt los stuk blijft "Join into one" staan. Als die knop de holte alsnog dichtgiet, wordt het probleem van de keuring van 24 dec daar niet opgelost. De werking van die knop is hier niet te zien. | Join into one laten kijken welke stukken holtes zijn, of een waarschuwing tonen. | midden |

## Deel C: is het goed genoeg?
Deze wijziging raakt geen beeld, winkeltekst, hoofdbeeld of thumbnail. Een blinde test of vergelijking met een concurrent is dus niet van toepassing. Cijfers geef ik niet, want ik kan niets zien of spelen.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | n.v.t. | Geen zichtbare wijziging. |
| Zou ik het zelf kopen of bekijken op basis van dit? | n.v.t. | Een interne telling. |
| Zou Thijs er trots op zijn? | n.v.t. | Niet te zien uit tekst. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Zorg voor een groene e2e-run (4.2 en 5.x) en een groene `toets_zips` voor het uitbrengen. Ik zie hier geen uitslag, dus alles in deel A is tot dan een vermoeden.
- Voeg een toets toe voor de grenzen van de doosregel: een omgekeerd blok in de doos van een L-vorm, buiten het materiaal, en een open schil in een doos.
- Check wat "Join into one" doet bij een hol model met een echt los stuk (zie Deel C punt 2).
- Controleer de lengte van `wegwijs.py` en of `architectuur.md` de nieuwe telling noemt.
- Meet de tijd van `losse_stukken` op het figuur van 200K driehoeken. `np.minimum.at` kan op oudere numpy traag zijn, maar het draait alleen bij Check mesh en bij een geweigerde snede.

---
Automatische keurder, model `claude-sonnet-5-5`, 22454 tokens in, 6340 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
