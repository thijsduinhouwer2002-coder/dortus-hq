# Keuring gewrichten-check (blender-gewrichten), 24-12-2026, automatische keurder
Wat ik keurde: commit 99e4872ef (db4bd08..99e4872), alleen de map `producten/blender-gewrichten/gewrichten-check/`
Akkoord: nee

## Deel A: doet het wat beloofd is?
(`ontwerp.md` gaat over de add-on en noemt de check niet, voor zover zichtbaar; de tekst is afgekapt. Ik toets daarom tegen `LEESMIJ.md` en het commitbericht.)
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Het commitbericht noemt "probeerpagina live" en "sitepatch klaar". Dat staat niet in de bestandenlijst. `LEESMIJ.md` zegt "niet live". | Feit | Hoog | Een verwijzing naar de site-repo of een sitepatch. Zonder die verwijzing klopt het bericht niet. |
| 2 | Nieuwe controles vooraf: meer dan één figuur, liggend of op zijn kop, iets ver weg, raster te groot, plat. De code leest logisch en `test-kunst.js` dekt elk geval met zelfgemaakte figuren. | Vermoeden | Midden | De uitvoer van `node test-kunst.js` (alle regels "goed"). Die staat niet in de wijziging. |
| 3 | De optelling klopt: 40 + 18 + 8 + 13 = 79 van 90 bij weglaten. De echte uitkomst van `test.js` is niet te zien. | Feit (som), vermoeden (uitkomst) | Midden | Het log van `node --expose-gc test.js` met de modellen erbij. |
| 4 | De teller en de stop na 180 s staan in `pagina.js` en worden getoetst met namaakwerkers. Zonder Worker (de terugval `hier()`) blokkeert de hoofddraad, dus dan telt hij niet mee en stopt hij niet. | Feit (code), vermoeden (browser) | Midden | Een proef in een echte browser met een zwaar bestand. |
| 5 | De pagina zegt "Above 30 cm nothing changed on our ten characters". `test.js` meet alleen 30, 25 en 17 cm. Boven 30 cm staat er geen meting. | Feit | Hoog | Een meting op 35 en 40 cm op alle tien, of de zin schrappen. |
| 6 | De pagina zegt "Eight of the eleven misses looked likely here" en noemt kleding per aantal gewrichten (jurk, korte rok, broek, lange jas). `LEESMIJ.md` zegt dat de kleding door E19 is afgeleid, dus dat is een afleiding. | Vermoeden | Midden | De uitsplitsing te hoopvol/te somber uit `test.js` en per figuur een bron voor de kleding. |
| 7 | "Usually under half a minute" staat er zonder gemeten tijd. De dikteberekening doet nu vier keer zoveel stappen, het raster is wel grover. | Vermoeden | Laag | De tijden uit `test-kunst.js` en één meting op een echt VRM in een browser. |
| 8 | De pagina noemt Pro $19. `ontwerp.md` noemt $12 met lanceerprijs $9. Dat kan inmiddels veranderd zijn. | Vermoeden | Laag | De huidige winkelpagina of prijsbesluit. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | De drempel in `test.js` (83) is niet verlaagd en er staat een weglaatproef bij. De grenzen en `FIJN` zijn wel opnieuw gekozen op dezelfde tien figuren. | Feit | Hoog | Tests niet aanpassen om te slagen: voldaan, maar de maat is deels nog "in het monster". |
| 2 | De 79 is een weglaatproef op dezelfde tien. `LEESMIJ.md` zegt zelf dat G en Victoria bijna hetzelfde lijf hebben en dat er geen onafhankelijke toets is. Dat lekt in de 79. De pagina laat dit weg. | Feit | Hoog | Cijfers eerlijk labelen (GEZIEN/DERDEN/GOK) |
| 3 | Nieuwe cijfers (79, 77, 13 van 20) staan zonder label of runverwijzing in `LEESMIJ.md`. De pagina heeft ze ook. | Feit | Hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 4 | Er staan nu twee extra regels in het ontwerp (de nieuwe weigeringen en de teller) die niet in `architectuur.md` staan. Het fragment is afgekapt, dus ik kan niet zeker zijn. | Vermoeden | Laag | architectuur.md bijgewerkt |
| 5 | `test.js` heeft een standaardpad met een gebruikersnaam (bestond al, niet nieuw). De meter krijgt alleen aantal en soort. | Feit | Hoog | Geen persoonsgegevens: pad in `test.js` opruimen, meter is goed |
| 6 | Alle bestanden blijven onder ±400 regels, maar `test-kunst.js` en `pagina.js` hebben regels van honderden tekens. | Feit | Hoog | Onderhoudbaarheid, geen harde regel |
| 7 | `test.js` kopieert de regels van `oordeel()` in een eigen `zeg`. Dat kan uit de pas lopen. | Vermoeden | Midden | Eén bron van waarheid |
| 8 | De testbestanden horen volgens `LEESMIJ.md` niet op de site, maar niets dwingt dat af. | Feit | Midden | Sitepatch moet ze uitsluiten |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Je moet een eigen VRM of GLB hebben om iets te zien. Wie er geen heeft, stopt meteen. | Een knop "probeer met een voorbeeldfiguur" met een zelfgemaakt figuur. | Midden |
| 2 | De teller met seconden en de duidelijke stop na 3 minuten is prettiger dan een stille wacht. Na de stop kan hij niet doorgaan. | Een knop "toch doorgaan" of een tip om het model te verkleinen. | Klein |
| 3 | De uitleg bij kleding en beengat helpt (korte rok, geen lange jas). Wie al in broek is geëxporteerd, krijgt vooral "overgeslagen" te zien. | Per gewricht één regel die zegt wat hij moet veranderen. | Klein |
| 4 | De uitslag eindigt nu met twee keuzes (gratis of Pro). Bij 0 gewrichten verdwijnt Pro. Dat voelt eerlijk. | Niets, dit is goed gekozen. | n.v.t. |

## Deel C: is het goed genoeg?
Ik kan de pagina niet zien. `LEESMIJ.md` zegt zelf "nog niet in een browser gezien". Er is geen blinde test of vergelijking met een concurrent. Daarom geef ik geen cijfers.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te geven | Alleen tekst gezien. Nodig: schermafbeelding op 1280 breed en telefoon, naast de beste concurrentpagina. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te geven | Zelfde reden. |
| Zou Thijs er trots op zijn? | niet te geven | Zelfde reden. Daan keurt het uiterlijk. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. De pagina laat "79 van 90" lijken op een toets met onbekende figuren. Zet erbij dat dezelfde figuren gebruikt zijn (en G en Victoria bijna hetzelfde lijf hebben), of noem een voorzichtiger cijfer (Deel A 6, Deel B 2).
2. Haal de beweringen weg of onderbouw ze: "Above 30 cm nothing changed", "eight of the eleven", de kleding per cijfer, "under half a minute". Geef elk cijfer een label GEZIEN, DERDEN of GOK (Deel A 5 tot 7, Deel B 3).
3. Het commitbericht noemt een live probeerpagina en een sitepatch die niet in de wijziging zitten. Corrigeer het bericht of voeg ze toe (Deel A 1).
4. Voor live: Daan moet de pagina in een browser zien en de Deel C-cijfers invullen. Zonder dat blijft het akkoord nee.

**Kan**
- Plak de uitvoer van `test.js` en `test-kunst.js` in `LEESMIJ.md` of de keuring.
- Gebruikersnaam in het standaardpad van `test.js` weghalen.
- Voorbeeldfiguur en "toch doorgaan" na de stop toevoegen.
- De kopie van `oordeel()` in `test.js` vervangen door de echte functie.
- Sitepatch laat de testbestanden en `LEESMIJ.md` weg.
- Prijs $19 nakijken tegen de winkelpagina.
- `architectuur.md` een korte regel geven over de check.

---
Automatische keurder, model `claude-sonnet-5-5`, 40129 tokens in, 14442 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
