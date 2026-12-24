# Keuring gewrichten-check: tweede uitslag met benen uit elkaar (schakelaar uit), 24-12-2026, automatische keurder
Wat ik keurde: commit 8e1b3df67 (producten/blender-gewrichten/gewrichten-check: pagina.js, pagina.css, spreid.js, spreid-pagina.js, werker-spreid.js, test-spreid.js, test-kunst.js, LEESMIJ.md)
Akkoord: ja (alleen om samen te voegen met `BENEN_LOS = false`; aanzetten vraagt eerst een nieuwe keuring, zie Moet/Kan)

## Deel A: doet het wat beloofd is?
(Er is geen ontwerp voor deze pagina. Ik toets aan de belofte in LEESMIJ.md: de functie staat UIT en doet dan niets extra.)
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Met de schakelaar uit laadt `pagina.js` geen extra scripts, start het geen werker en toont het geen blok. De `benen()`-aanroepen doen dan niets. | Feit (uit de code en uit de test "schakelaar uit") | hoog | Een groene run van `node --expose-gc test-spreid.js` |
| 2 | `teken` kreeg nieuwe parameters (canvas, meting, uitslag) en deze wijziging past de enige aanroep aan. Dit raakt ook het pad dat nu live staat. | Vermoeden | midden | Een keer de pagina openen in een browser met een echt figuur: tekent het plaatje nog zoals voor deze wijziging? |
| 3 | De test voor "schakelaar aan" gebruikt een nagemaakte pagina en nagemaakte Worker. Of `buf` in een echte browser nog bruikbaar is voor de tweede werker, zie ik niet. Dat hangt af van hoe `pagina.js` de eerste werker voedt, en dat deel staat niet in de wijziging. | Vermoeden | laag | Test in een echte browser. Staat er een `[buf]` als transfer bij de eerste `postMessage`, dan is `buf` daarna leeg. |
| 4 | `Spreid.nodig` wordt maar één keer beoordeeld, op de hoogte die de schuif op dat moment heeft. Schuift de gebruiker later naar een hoogte waarop knie of heup wel door de benen afvalt, dan komt er geen tweede uitslag. | Vermoeden | midden | In de browser: start op 30 cm, schuif naar 17 cm en kijk of het blok verschijnt |
| 5 | De stappen in Blender ("Press R, type 10", voet terugdraaien, "You don't need to apply the pose", Figure from rig) zijn volgens LEESMIJ nog niet gecontroleerd in een echte Blender. | Vermoeden | midden | De goede Blender-uitslag van E51 en één keer de stappen volgen |
| 6 | De uitslagen in LEESMIJ en de testverwachtingen kloppen onderling (Fumiriya 10 graden, 9 van 9; A 15 graden, 5 van 9). | Feit (alleen tegen elkaar gelezen) | midden | De testrun zelf; de tien echte figuren zitten niet in de repo en worden overgeslagen als de map ontbreekt |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er zijn nieuwe tests (`test-spreid.js`) en bestaande tests zijn niet aangepast om te slagen. `test-kunst.js` kreeg alleen hulpfuncties en een uitgebreidere export. | Feit | hoog | Tests niet aanpassen om te slagen |
| 2 | Alle bestanden blijven onder 400 regels (spreid.js 152, test-spreid.js 90). Wel staan er erg lange, dichte regels in, wat het lezen zwaar maakt. | Feit | hoog | Bestanden onder ±400 regels |
| 3 | `architectuur.md` is niet bijgewerkt. De uitleg staat wel in `gewrichten-check/LEESMIJ.md`. Of dat voor dit onderdeel volstaat, is niet duidelijk. | Vermoeden | laag | architectuur.md bijgewerkt |
| 4 | Cijfers in LEESMIJ ("gemeten bij 15 graden", 29 en 30 driehoeken, 12 mm, "echt 3, geen 5") hebben geen GEZIEN/DERDEN/GOK. Ze komen van dezelfde vier figuren als waarop de grens is afgesteld, en LEESMIJ zegt dat zelf ook. | Feit | hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 5 | `test-spreid.js` bevat een vast pad naar een Windows-map met een voornaam erin. Het is geen sleutel of wachtwoord, maar wel een lokaal pad in de repo. | Feit | hoog | Geen persoonsgegevens |
| 6 | De pagina stuurt alleen de soort uitslag naar umami ("winst", "niets", "stof"), nooit bestandsnaam of inhoud. | Feit | hoog | Geen persoonsgegevens |
| 7 | De commitboodschap noemt "Click Bind-teksten gekeurd", maar daar staat niets van in de wijziging. De hash-reeks in de opdracht (7231d6f..c722f5f) komt ook niet overeen met de genoemde commit. | Feit | hoog | Duidelijke commits |

## Deel C: zou een gebruiker het leuk en fijn vinden?
(Alleen tekst gezien, geen scherm. Met de schakelaar uit ziet de klant niets nieuws; dit gaat over wat er straks komt.)
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Zes stappen in Blender is veel voor een "even kijken"-pagina. Bij de stappen staat geen plaatje van de pose zelf. | Eén plaatje of korte clip van het Blender-scherm bij stap 2 en 3 | midden |
| 2 | De uitleg heeft veel voorwaarden (hoeken, "kleiner ook genoeg", "likely", "probably still skipped"). Dat kan verwarrend zijn. | Eén duidelijke zin bovenaan met wat je moet doen, de rest als toelichting eronder | klein |
| 3 | De stof-melding ("we can't tell") laat de gebruiker met lege handen. | Eén concreet tip erbij, bijvoorbeeld de jas of rok even apart zetten | klein |
| 4 | Het blok verschijnt met een stopknop die elke stap van tekst wisselt. Voor schermlezers staat alleen het statusveld op `role=status`. | Ook de voortgang laten voorlezen | klein |

## Deel C: is het goed genoeg?
Geen cijfers: er is niets gezien, en met de schakelaar uit ziet de klant niets nieuws. De blinde test is hier niet van toepassing, want er is geen hoofdbeeld. Voor aanzetten is een keuring van de tekst en een echte browsertest nodig (LEESMIJ zegt dat ook).
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet beoordeeld | Niet te zien uit tekst; schakelaar uit |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet beoordeeld | Idem |
| Zou Thijs er trots op zijn? | niet beoordeeld | Idem |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen. Samenvoegen met de schakelaar op false kan.

**Moet voordat `BENEN_LOS` op true gaat (nieuwe keuring, niet nu):**
- Een goede Blender-uitslag van E51 en de stappen echt volgen.
- Pagina en teksten in een echte browser bekijken, ook op een telefoon. Controleer daarbij dat `buf` nog bruikbaar is voor de tweede werker (punt A3).
- De laatste zin in `spreid-pagina.js` aanpassen als Pro inmiddels wel met gespreide figuren is vergeleken.

**Kan:**
- Punt A4 oplossen: `nodig` opnieuw beoordelen bij de schuif.
- Cijfers in LEESMIJ labelen met GEZIEN, DERDEN of GOK.
- Het vaste pad met voornaam uit `test-spreid.js` halen (omgevingsvariabele of alleen het argument).
- Controleren of `architectuur.md` een regel over de nieuwe bestanden nodig heeft.
- De commitboodschap en de hash-reeks rechtzetten.
- Geheugengebruik op een telefoon nagaan: de tweede werker maakt een kopie van het bestand (tot 150 MB) en daarna drie bewerkte kopieën. Dat is een vermoeden, laag zeker. De test meet het alleen met de echte figuren, die niet in de repo staan.
- De deel C-punten hierboven.

---
Automatische keurder, model `claude-sonnet-5-5`, 42336 tokens in, 8197 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
