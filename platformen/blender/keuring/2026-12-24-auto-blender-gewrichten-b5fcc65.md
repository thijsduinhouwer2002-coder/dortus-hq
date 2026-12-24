# Keuring gewrichten-check (E22), 24-12-2026, automatische keurder
Wat ik keurde: commit 29cd2741d (139b47e..b5fcc65), map `producten/blender-gewrichten/gewrichten-check/`. `lezer.js` is niet meegestuurd (te groot) en dus niet gekeurd.
Akkoord: nee

## Deel A: doet het wat beloofd is?
De opdracht (`ontwerp.md`) beschrijft deze webpagina niet. Ik toets daarom aan de commitregel, `LEESMIJ.md` en de tekst op `index.html`.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De pagina leest een .vrm of .glb in de browser, toont per gewricht "likely" of "probably skipped" met reden, heeft een hoogteschuif en tekent een vooraanzicht. De logica in `pagina.js` en `gewrichten.js` past daarbij. | Feit (uit de code) | midden | Draaien met een echt bestand. `lezer.js` en de render heb ik niet gezien. |
| 2 | "Your file is not uploaded" lijkt te kloppen. De CSP laat alleen `analytics.amami.dev` toe en `pagina.js` stuurt alleen aantal en "vroid ja/nee". | Feit voor `pagina.js`, vermoeden voor `lezer.js` | midden | Netwerktabblad tijdens een run, of `lezer.js` lezen. |
| 3 | "Right for 83 of 90 joints" is gemeten op dezelfde tien figuren waarop NEK, DIJ en SCHOUDER zijn geijkt. Het is dus geen onafhankelijke toets, wat de pagina en `LEESMIJ.md` zelf ook zeggen. | Feit | hoog | Figuren die niet in de afstelling zaten. |
| 4 | Buiten VRoid (KayKit) voorspelt de check 4 en is het echt 2. De pagina waarschuwt daar terecht voor. | Feit (volgens `LEESMIJ.md`) | midden | Meer niet-VRoid figuren. |
| 5 | `test.js` geeft exitcode 0 als geen model gevonden is (n=0, mis=0). Het standaardpad is een lokale Windows-map en de modellen staan niet in de repo. In CI toetst de test dus niets en blijft hij groen. | Feit | hoog | Een run zonder de map: hij hoort te falen of te melden dat er niets getoetst is. |
| 6 | De maten ELLEBOOG 4.0 en BEEN 1.8 zijn vaste getallen die "uit `scharnier_vorm.maten`" komen. Ze worden niet gelezen en kunnen dus uit de pas lopen met Pro. | Vermoeden | midden | Vergelijken met `scharnier_vorm.maten` in Pro 1.2.30. |
| 7 | De commitregel noemt "Click Bind 0.3 gemeten", maar in de wijziging staat daar niets van. | Feit | hoog | Weten of dat werk in een andere commit zit. |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | De cijfers in `LEESMIJ.md` (83 van 90, 60 van 90, 56, 0,7 en 3,4) hebben geen GEZIEN, DERDEN of GOK. Alleen de zes cloudresultaten zijn als DERDEN genoemd. Welke uitslag bij welke figuur hoort is afgeleid uit de kleding, dus GOK. | Feit | hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 2 | De pagina zegt "compared with what Pro really did on ten VRoid characters". Voor zes van de tien is dat een afgeleide koppeling van een derde partij. De pagina maakt dat niet duidelijk. | Feit | hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 3 | `test.js` is een nieuw bestand, dus er is geen test aangepast om te slagen. De drempel 83 is wel gelijk aan de huidige score. | Feit | midden | Tests niet aangepast om te slagen |
| 4 | `gewrichten.js` heeft 195 regels, maar zeer lange en dichte regels. `lezer.js` is een kopie van `kern.js`, met kans op uit elkaar lopen. Het aantal regels van `lezer.js` is niet te zien. | Feit | midden | Bestanden onder ±400 regels |
| 5 | `architectuur.md` is niet bijgewerkt voor dit nieuwe onderdeel. `LEESMIJ.md` dekt dat deels. | Feit | hoog | architectuur.md bijgewerkt |
| 6 | `test.js` bevat een lokaal pad met een gebruikersnaam in een map. | Feit | hoog | Geen persoonsgegevens |
| 7 | Alleen aantal en "vroid ja/nee" gaan naar analytics, geen bestandsnaam of modelinhoud. | Feit | hoog | Geen persoonsgegevens |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Alleen uit de tekst en de code gehaald. Ik heb niets gezien.

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De wachttijd ("up to a minute") heeft alleen een tekstregel, geen voortgang of beweging. | Een voortgangsbalk of stappen ("reading", "measuring"). | klein |
| 2 | De markeringen op het plaatje zijn 13 px op een canvas van 760 px breed. Op een telefoon worden ze vermoedelijk ongeveer 6 px, en de kruisjes nog kleiner. | Markeringen schalen met het canvas, of de lijst tikbaar maken zodat het gewricht oplicht. | klein |
| 3 | Alleen .vrm en .glb kunnen erin. Blender- of FBX-gebruikers, de eigenlijke doelgroep van de add-on, kunnen niets proberen. | Een voorbeeldfiguur om mee te proberen, en een zin over andere formaten. | midden |
| 4 | Bij "skipped" door haar of kleding (reden `haar` en `vast`) staat geen tip. Alleen bij `benen` is er een tip. | Een korte tip per reden. | klein |
| 5 | De knop naar Pro staat pas onder de uitleg. Bij het resultaat staat geen knop. | Een regel met knop direct onder het resultaat, bijvoorbeeld "Pro places these in one click". | klein |
| 6 | De uitslag begint voor een goed resultaat al positief ("Pro will likely place 9 of 9"), maar bij 0 staat er een kale zin zonder uitweg. | Bij 0 of 1 gewricht direct de uitleg en de tip bovenaan. | klein |

## Deel C: is het goed genoeg?
Een beeldbeoordeling kan ik uit tekst niet geven. Ik zet geen cijfers en vergelijk niets met een concurrent. Daan moet de pagina keuren op scherm (desktop en telefoon).

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet gegeven | Niet gezien. Vermoeden: het plaatje is een grijs silhouet met stippen. Een screenshot naast een vergelijkbare check van een concurrent zou dat bevestigen of weerleggen. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet gegeven | Niet gezien. |
| Zou Thijs er trots op zijn? | niet gegeven | Niet gezien. |

## Moet (blokkeert akkoord) / Kan (mag later)

**Moet**
1. Zet bij alle cijfers in `LEESMIJ.md` GEZIEN, DERDEN of GOK, en maak de paginatekst "what Pro really did" eerlijk. Zes van de tien uitslagen zijn van een derde partij en aan figuren gekoppeld op basis van kleding. Zeg dat, of laat de koppeling per figuur weg.
2. Daan keurt de pagina op scherm (desktop en telefoon) en geeft de cijfers van het tweede deel C. Zonder dat kan de pagina niet live.

**Kan**
1. `test.js` laten falen (of duidelijk melden) als er geen modellen zijn, en het hardgecodeerde lokale pad weghalen. Dat pad bevat een gebruikersnaam.
2. Vóór live de prijs op de pagina ("Pro, $19") naast de actuele productpagina leggen. `ontwerp.md` noemt $12 (lanceerprijs $9), maar dat kan verouderd zijn.
3. De maten ELLEBOOG en BEEN lezen uit of controleren tegen `scharnier_vorm.maten`, zodat ze niet uit de pas lopen.
4. `architectuur.md` een regel geven over `gewrichten-check`. Leg ook vast dat `lezer.js` een kopie is van `kern.js`.
5. De punten uit deel C (voortgang tijdens het rekenen, grotere markeringen, tips per reden, knop bij het resultaat).
6. Uitleggen waar "Click Bind 0.3 gemeten" uit de commitregel staat, want in deze wijziging zit het niet.
7. Een eerlijke toets met figuren buiten de afstelling, voordat "83 van 90" als nauwkeurigheid wordt getoond. Het ongebruikte `VAN` in `pagina.js` mag weg.

---
Automatische keurder, model `claude-sonnet-5-5`, 37650 tokens in, 11898 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
