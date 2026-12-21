# Keuring DETAIL-2212 (knie en schouder), ma 21 dec 2026 23:55 NL, losse keurder
Wat ik keurde: `Detail.png` (1280 x 720) met `LEESMIJ.md`, als los stilstaand detailbeeld voor plek 5 op Gumroad Pro. Niet de uitgestelde lus. Geen omslag, dus geen blinde test nodig.
Bekeken met Read op 1280, 390 en 320 px en in uitsneden, naast vijf beelden van Cleave (opgehaald met curl) en onze beelden in `pose-2112-kleur/` en `galerij-2212/`. Metingen van de maker gelezen, niet opnieuw gedraaid (geheugengrens).

Akkoord: nee

Cijfers: 6, 6, 6. De rechterhelft is dichtbij goed. De linkerhelft, de graden en de rafelige romp houden het tegen.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Rechts werkt: gouden kogel (x 803 tot 883, y 190 tot 270) en open kom ertegenover. Ook op 320 px meteen te begrijpen. | feit | hoog | zelf gezien op drie maten |
| A2 | Links werkt niet: van het scharnier zie je alleen een streepje goud (rond x 247, y 232). Ongeveer 580 gouden pixels tegen 3600 bij de kogel, dus zes keer kleiner. Op 320 px zie je een gebogen been, niet hoe het draait. Tong, gleuf en eindstop zijn niet te herkennen. | feit | hoog | eigen telling op `Detail.png` en gezien op 320 px |
| A3 | "0 to 135°" is niet hard genoeg. De maker vond op 135° geen overlap, maar in een steekproef binnen 22 mm van het gewricht en alleen dij tegen onderbeen. De hoekmeting van 17 dec vond op een andere uitvoer van D, met alle delen erbij, op 134° een eerste raakvlak buiten het gewricht (G 109°, E 108°) en noemt geen getal een bewezen bereik. | feit | hoog | een sweep van de hele figuur op precies deze uitvoer |
| A4 | "20° every way" is niet hard genoeg. Getest: acht richtingen, 700 punten per deel, binnen 20 mm, met alleen een uitgesneden stuk romp. De hoekmeting blokkeerde alle zeven kogelgewrichten: "geen bereikclaim". "Every way" belooft de hele cirkel, ook langs lijf en kleding. | feit | hoog | zelfde sweep met hele romp en kleding, meer richtingen |
| A5 | Beide getallen lezen als eigenschap van elk model. Volgens onze docs is de stop te kiezen (90, 115 of 135), gaat een grens in de rig voor, en probeert Place joint bij een kogel 30, 25 en 20 graden. r8 op plek 3 en de vergelijking op plek 2 tonen een kniestop van 120°. "Results vary by model" of "this sample" ontbreekt. | feit | hoog | docs en beide beelden gelezen |
| A6 | Het beeld toont de getallen ook niet: de knie staat in de bron op 67,5° en de arm hangt los van de kogel. | feit | hoog | `bron/maak.py`, frame 0 |
| A7 | Hooguit 6 woorden per helft: gehaald (5 en 5, met "Render" 6). Alle tekst leesbaar op 320 px, ook "Render". | feit | hoog | gezien |

**Oordeel over de graden:** nee, "0 to 135°" en "20° every way" mogen zo niet in beeld. Als instelling van het gewricht kloppen ze voor dit voorbeeld (`uitslag.json`: knie 0 tot 135, schouder ±20). Een koper leest ze als wat zijn figuur straks kan, en dat is niet gemeten. Weglaten is de beste oplossing: het beeld moet de werking tonen, het paneel op plek 6 geeft de cijfers al.

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen claim dat het klikt, past, houdt of geprint is. "Render" staat in beeld. Geen gedachtestreepjes. | feit | hoog | harde regel 5, claimlijst C3 |
| B2 | Geen AI-beeld: de bron is een eigen renderer op STL-delen, model CC0. | feit | hoog | harde regel 5 |
| B3 | De claimlijst verbiedt deze twee hoeken niet letterlijk (A4 gaat over de nek). Dezelfde lijn geldt wel: een hoek alleen bij het voorbeeld waarop hij is gezien. | feit | midden | claimlijst A3 en A4 |
| B4 | De bron-uitvoer geeft de nek ±15°. Volgens de claimlijst komt dat getal van code die nooit verkocht is. De getoonde delen komen dus mogelijk niet uit de verkochte versie. | vermoeden | midden | versie van de zip achter `pro-schouder/voor-D` opzoeken |
| B5 | De tegenproeven (150, min 20, 35 en 45 graden) staan in de LEESMIJ, maar niet in de scripts in `bron/`, en er is geen log bewaard. Niet na te lopen. | feit | hoog | log of script toevoegen |
| B6 | Geen persoonsgegevens in beeld of LEESMIJ. De LEESMIJ is eerlijk over de steekproef en de uitgestelde lus. | feit | hoog | harde regel 2 |

## Deel C: zou een koper het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | De romp oogt kapot: een losse punt bij x 708, y 98, een donkere flard aan de linkerrand bij x 641 tot 650, y 120 tot 140, en een gescheurde donkere strook van x 735, y 330 tot x 765, y 520. | andere uitsnede of camerahoek, zodat je vooral het schoudervlak met de kogel ziet | klein tot midden |
| C2 | Links vult het oranje onderbeen het vak, het gewricht zit klein in de hoek. | inzoomen, en de delen uit elkaar zoals rechts | midden |
| C3 | Je ziet niet dat het een figuur is: twee losse brokken zonder hand, voet of gezicht. | klein figuurtje met een stip op de plek van het gewricht | midden |
| C4 | Rechts trekt de elleboog aan de rand (x 1180 tot 1280) de aandacht weg, en die is oranje waar het gewricht elders goud is. | elleboog buiten beeld of ook goud | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 6 | Tekst, kleur en kogel zijn sterk, en op 320 px rustiger dan [Cleaves lussen](https://public-files.gumroad.com/0jaru4bsydpr2gs226nyrvlbtm7y). Maar [Cleaves verbindingenkaart](https://public-files.gumroad.com/cuapoy1qqvv2z7ntswiuj5tcjnh9) toont elke verbinding open, schoon en even groot. Onze knie is dicht en klein, onze romp rafelig. Ook minder af dan onze eigen `Gumroad-r2.jpg`. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 6 | De schouder maakt nieuwsgierig. De knie, juist wat Pro extra heeft, legt niets uit. |
| Zou Thijs er trots op zijn? | 6 | Rechts bijna, links en de rafels niet. |

## Moet (blokkeert akkoord)
1. **Graden weg**, de twee gouden regels (x 46 tot 278 en x 685 tot 1083, y 635 tot 685). Voorstel: "Hinge knee / Bends, then stops" en "Ball shoulder / Tilts and turns". Wil je de cijfers houden, dan alleen als "on this sample", na een sweep van de hele figuur op deze uitvoer.
2. **Knie laten zien hoe hij werkt**, linkerhelft rond x 190 tot 300, y 200 tot 290. Het scharnier minstens zo groot in beeld als de kogel rechts, met tong en gleuf zichtbaar, bij voorkeur uit elkaar geschoven. Op 320 px te herkennen.
3. **Rafels van de romp uit beeld**, de drie plekken bij C1. Met uitsnede of camera, niet door het model mooier te maken dan de uitvoer is.

## Kan (mag later)
1. Elleboog rechts buiten beeld of in goud (C4).
2. Klein figuurtje dat de plek aanwijst (C3).
3. Trapjes langs de oranje rand (x 510 tot 639, y 275 tot 400) en de romprand (x 757 tot 762, y 340 tot 500) gladder. Zichtbaar op volle maat, niet op 320 px.
4. Maak hem op 1920 x 1080 zoals de rest van de galerij, en apart in 2:1 voor Superhive.
5. Tegenproeven als script of log in `bron/`, en de versie van de add-on achter deze uitvoer in de LEESMIJ (B4 en B5).

Bij de nakeuring alleen de drie moet-punten. De galerij kan tot die tijd zonder dit beeld, zoals `galerij-2212.md` al zegt. De lus krijgt een eigen keuring.
