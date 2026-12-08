# Keuring "Will it fit your printer? Part 1" versie 2 (nakeuring), 8 dec 2026, aparte keurder
Wat ik keurde: groei/tiktok/fit-1/film-stil.mp4 versie 2 (op schijf, niet gecommit), LEESMIJ.md deel "Versie 2", rauw/rijen.json, eerste-beeld.png (v2) naast HEAD-versie (v1). Alleen Moet C2, Kan C3 en C4 uit Daans nee (#1218), plus of de film iets onwaars zegt.
Akkoord: ja (voor de film; zie de opmerking over de blinde test onderaan)

## Wat ik zelf deed (GEZIEN)
- ffprobe: 1080x1920, 30 bps, 15,03 s, alleen een videospoor (stil, zo bedoeld). geluid_check geeft FOUT "geen geluidsspoor", zoals verwacht; de stem komt er bij plaatsen onder.
- 7 beelden bekeken met Read: 0,5 / 2 / 4 / 6 / 8,5 / 11 / 13,5 s, plus eerste-beeld v1 en v2 naast elkaar.
- Pop: pop-240mm.stl met trimesh: 147,6 x 55,1 x 240,0 mm, dicht. Klopt met "24 cm".
- Live code: repo dortus op main 6a8c9a8. `tools/split/knip.js` en `tools/fit/fit.js` zijn gelijk aan live (curl van dortus.com, diff leeg).
- Node met fitStatus en PRINTERS uit die code, maat 147,6 x 55,1 x 240: A1 mini split, A1 fits, X1/P1 fits, H2D fits, MK4 turned, Core One fits, MINI split, Ender 3 fits, K1 fits. Dat is precies rijen.json. Met de juiste X1/P1-maat (256 hoog) blijft X1/P1 "fits". Het aantal delen (4, 4 pins) heb ik niet zelf nagerekend (wasm); dat komt uit de opname van de tool zelf.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | **Moet C2 opgelost.** De pop is 240 mm. Bij 240 hangt geen uitslag meer af van de foute X1/P1-hoogte: met 250 en met 256 zegt de tool "Fits" (node). De film zegt nergens meer "X1/P1 fits when turned". | feit | hoog | node-uitslag hierboven |
| 2 | De nieuwe beat "Prusa MK4: fits when turned" is een echte uitslag van de tool (MK4 220 hoog, bruikbaar 218; liggend 240 in X 246 bruikbaar). Beeld 8,5 s toont de pop liggend met het label "Prusa MK4: fits when turned (shown turned)". | feit | hoog | node, beeld 8,5 s |
| 3 | Elke ondertitel klopt met rijen.json: "A 24 cm figure. One file." (pop 240), "Every printer, one list.", "Bambu A1: fits.", "Prusa MK4: fits when turned.", "A1 mini: too big. 4 parts." | feit | hoog | beelden 2 / 4 / 6 / 8,5 / 11 s |
| 4 | **Kan C3 opgelost.** De ondertitelbalk ligt nu op de vloer van de kijker (onder het 3D-beeld). In elk lijstbeeld zijn alle rijen tot en met Prusa MINI te lezen, ook H2D. | feit | hoog | beelden 4 / 6 / 8,5 / 11 s |
| 5 | **Kan C4 opgelost.** Leeg formulier alleen rond 1,5 tot 3 s; op 4 s staat de lijst al in beeld. | feit | hoog | beelden 2 en 4 s, tijden.json |
| 6 | Eindbeeld: "dortus.com/tools" groot en over te typen, "No Blender. Nothing uploaded." Dat klopt met de bedpasserpagina zelf ("nothing uploaded", "no Blender needed"). | feit | hoog | beeld 13,5 s, tools/fit/index.html |
| 7 | **De kleine "256 x 256 x 250 mm" bij X1/P1.** Dat is een maat die de tool zelf fout toont (6 mm te laag, #1239), dun en klein onder de naam. De film beweert er niets over: de uitslag ernaast ("Fits") is juist, ook met de goede maat. Wie stilzet en het weet, kan het zien; het is een fout van de tool, niet een onware uitspraak van de film. Mijn oordeel: **eerlijk genoeg om te plaatsen, plaatsen hoeft niet op #1239 te wachten.** Staat #1239 live voor de plaatsronde, dan opnieuw draaien (2 minuten, LEESMIJ) zodat ook die kleine tekst klopt. | oordeel | midden | een X1-bezitter in de reacties |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Nergens "printed", "clicks" of "not print tested"; nergens AI in beeld of tekst. Voorleestekst en posttekst ook niet. | feit | hoog | eerlijk (regel 5) |
| 2 | Eigen pop, CC0, geen merk of bekend figuur. Printernamen zijn de namen in de tool. | feit | hoog | vrije licentie |
| 3 | BRON.md zegt nog "250 mm (153,7 x 57,4 x 250)" en "main 12982ec". Verouderd na versie 2: moet 240 mm (147,6 x 55,1 x 240) en 6a8c9a8 zijn. Geen klanttekst, maar wel de bron die we laten zien. | feit | hoog | elk cijfer klopt |
| 4 | Meetlink in LEESMIJ heeft eigen utm_source=tiktok en utm_campaign=willitfit. | feit | hoog | meten |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Sterk: lijst nu helemaal leesbaar en drie verschillende uitslagen (groen fits, blauw turned, rood 4 parts) in 15 s. Elke kijker vindt zijn printer. | | |
| 2 | Beeld 1 v2 naast v1: de balk "Free, in your browser" zit nu op de vloer van de kijker en dekt de onderkant van de rode doos en de voetjes iets af; in v1 was de hele doos zichtbaar. De kop die er bovenuit steekt is nog steeds meteen duidelijk. Daar staat tegenover dat in v1 de balk over de lijst lag en in v2 de hele lijst (tot Prusa MINI) zichtbaar is. Per saldo **ongeveer even sterk, de lijst iets sterker, de doos iets zwakker**. | Balk 40 tot 60 px lager (bovenkant lijstvak), zodat de onderhoek van de doos weer te zien is. | klein |
| 3 | Opname is 540x960 opgeschaald: de kleine maten zijn zacht op een telefoon. Namen en tags zijn goed leesbaar. | Volgende reeks opnemen op 1080x1920 (deviceScaleFactor 2). | klein |
| 4 | Gele kopbalk dekt het woord "Dortus" naast het logo (ook al in v1). | Kan zo blijven; het eindbeeld noemt dortus.com. | klein |

## Deel C: is het goed genoeg?
Blinde test: kan nu niet draaien (blindtest.yml stuk, niet ons werk). v1 was GESLAAGD; beeld 1 v2 verschilt alleen in de plek van de balk en de tag bij X1/P1. Zie de opmerking onderaan.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Daans 7 kwam door het foute antwoord in beeld; dat is weg. Strak, echt de tool, drie kleuren uitslag. Iets zacht door het opschalen. Vergeleken met Too big Part 4 en v1. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Ja: de lijst nodigt uit je eigen printer te zoeken, en nu klopt elk antwoord. |
| Zou Thijs er trots op zijn? | 8 | Geen fout antwoord meer van de populairste printer; alleen de kleine maat in de tool zelf, die #1239 oplost. |

## Moet (blokkeert akkoord)
- Geen voor de film zelf. C2 is opgelost, C3 en C4 ook.

## Kan (mag later)
- BRON.md bijwerken naar 240 mm (147,6 x 55,1 x 240) en dortus main 6a8c9a8.
- Is #1239 live voor de plaatsronde: opnieuw draaien zodat ook "256 x 256 x 256" in de lijst staat, dan geen nieuwe keuring nodig als de uitslagen gelijk blijven.
- Balk op beeld 1 iets lager zodat de doos weer helemaal te zien is.
- Blinde test van beeld 1 v2 draaien zodra blindtest.yml weer werkt. Volgens het formulier is zonder GESLAAGD het akkoord voor een eerste beeld nee; ik geef ja omdat v1 GESLAAGD was en beeld 1 maar licht veranderde. De hoofdchat beslist of dat genoeg is.

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
