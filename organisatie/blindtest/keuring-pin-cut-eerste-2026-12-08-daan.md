# Keuring Pin Cut eerste galerijbeeld (herindiening 1.1.0 op Blender Extensions), di 8 dec 2026, Daan
Wat ik keurde: `ontwerp/cuts-lite-eerste/beelden/pincut-eerste-r1-1920x1080.jpg` (1920x1080, bekeken met Read op vol formaat en verkleind tot 480x270 met PIL), naast het echte paneel `producten/blender-splitser/lite/winkel/lite-na.png`, de bron `producten/blender-splitser/lite/click_cuts_lite/__init__.py` en `blender_manifest.toml` (1.1.0), en de eerste beelden van Easy-Print, SnapSplit en EasySlice Print (webp met curl gehaald, GEZIEN 8 dec).
Blinde test: GESLAAGD (`organisatie/blindtest/uitslag/pin-cut-eerste-2026-12-08-2321.md`, Gemini gem. plek 1,5; Mistral deed niet mee, HTTP 402).
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Tagline in beeld "Cut a model for 3D print with pins, a fit test and STL export" is letterlijk de tagline uit `blender_manifest.toml` 1.1.0 (regel 5). Naam in beeld "Pin Cut" past bij `name = "Pin Cut: Split for 3D Print"` en `bl_label = "Pin Cut"`. | Feit | hoog | grep op manifest en `__init__.py` |
| A2 | "5 mm pin": standaard pendiameter is 5.0 (`default=5.0`, regel 176); het paneel toont 5.0. | Feit | hoog | `__init__.py` regel 176 |
| A3 | "2 parts, 4 pins of 5 mm" en "Clearance 0.20 mm per side" komen uit de echte melding (`tekst = f"2 parts, {n_pen} {woord} of {maten}\nClearance {inst.speling_mm:.2f} mm per side"`, regel 550) en staan zo in `lite-na.png`. PLA standaard 0.20 (regel 34 en 182). | Feit | hoog | `__init__.py` regels 34, 182, 550; `lite-na.png` |
| A4 | Paneeluitsnede is dezelfde als `lite-na.png` (Pin Cut, Add cut, Pins 5.0 / 12.0, PLA, 0.20, 1.2, Make fit test, Cut with pins, melding, Export, Folder, Saves next to the .blend, Export STL files). Alleen de regel met de objectnaam (Suzanne_watertight part 1) is weg. Niets nagetekend dat ik kan zien. | Feit | hoog | naast elkaar bekeken |
| A5 | Bijschrift "The real panel in Blender, after the cut" staat naast het paard, maar het paneel komt van een snede van Suzanne, niet van dit paard. De uitkomst is gelijk (2 delen, 4 pennen van 5 mm), dus de bewering in het paneel klopt voor dit paard ook (LEESMIJ: snij-r1.json). | Feit | hoog | LEESMIJ Pin Cut r1; `beelden/snij-r1.json` |
| A6 | De paardrender is gesneden met zip 1.0.0, niet met 1.1.0. Volgens het plakkaart en de bron zijn de snijstappen gedeeld en ongewijzigd, dus de vorm van pen en gat is dezelfde. | Vermoeden | midden | een snede met 1.1.0 op hetzelfde paard (snij.py met de 1.1.0-zip) en de json vergelijken |
| A7 | Het beeld laat gaten (links, oranje) en pennen half in hun gat (rechts, blauw) zien, plus een uitvergroting van één pen: precies wat een zoeker naar "split" en "pins" wil zien. | Feit | hoog | beeld |

## Deel B: houdt het zich aan onze regels (en die van Extensions 6.1 tot 6.3)?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Nergens in beeld (ook niet in de paneeluitsnede) de woorden Click Cuts, Lite, Pro, Free, een prijs, een webadres, een logo of een ander product. Het enige merk is "Pin Cut" zelf. | Feit | hoog | Extensions 6.1, 6.2, 6.3 (geen reclame of verwijzing naar betaalde versie) |
| B2 | Geen knop of tekst die naar een andere versie, beoordeling of website wijst; het paneel toont alleen werkende knoppen van 1.1.0. | Feit | hoog | afwijzing 1 dec ("advertisement and intrusive pop-up") |
| B3 | Geen AI-beeld: model is Horse Statue 01 van Poly Haven (CC0), render in Blender Cycles; paneel is een schermafbeelding. | Feit (volgens LEESMIJ, beeld past erbij) | hoog | regel 5 |
| B4 | Het beeld beweert niet dat het een foto van een print is: het is duidelijk een render, en het bijschrift zegt "in Blender". Geen "print tested" of "it clicks". | Feit | hoog | regel 5 |
| B5 | Geen persoonsgegevens in beeld. | Feit | hoog | regel 2 |
| B6 | Buiten dit beeld, ter info voor de hoofdchat: het manifest heeft `website = "https://dortus.com/click-cuts/"`. Dat is geen beeld en valt buiten deze keuring, maar een reviewer die op 6.1 tot 6.3 let kan op die pagina een betaalde versie zien. Click Joints 0.1.5 deed hetzelfde en kreeg Daan ja (#984). | Vermoeden | laag | Extensions 6.1 tot 6.3 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Op 480x270 lees je "Pin Cut", de tagline en "5 mm pin, half in its hole" goed. Het paneel is daar alleen nog een grijs blok met een gele regel; de tekst erin lees je niet. Dat is goed genoeg, het paneel zegt vooral "echte Blender-tool". | Paneel iets smaller en de twee delen groter laten zien, dan wint het beeld op de kleine kaart. | midden |
| C2 | De knop "Cut with pins" staat grijs in het paneel (zo ziet hij er na een snede echt uit). Op het beeld oogt het alsof de hoofdknop uit staat. | Bij een nieuwe render een paneel vóór de snede of met de knop actief; nu niet nodig. | klein |
| C3 | De render is wat donker en vlak naast EasySlice Print (lichte, gladde studiorender met merk en vier kenmerken). Gemini zei het ook in beide rondes ("less polished than B", "higher-fidelity render"). | Bij een nieuwe render: meer licht van boven, een zachte vloer, iets meer contrast op het oranje deel. | midden |
| C4 | Het oranje deel staat links tegen de rand en is kleiner dan het blauwe; het oog gaat vooral naar de uitvergroting. Dat werkt: de pen is het verhaal. | Geen actie nodig. | klein |

## Deel C: is het goed genoeg?
Blinde test GESLAAGD (Gemini gem. 1,5 van 4). Naast elkaar bekeken met de drie concurrenten (curl, GEZIEN 8 dec).
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Beste concurrent is [EasySlice Print](https://extensions.blender.org/media/thumbnails/7f/7f182b5d2d09fd2b48344f28b60f4b1e1dbc947703f4502c7f704ceb1585c2c4_1920x1080.webp): mooier gelicht, maar laat maar één gat zien. Ons beeld laat gat, pen, maat en het echte paneel zien. Ruim beter dan Easy-Print (abstract, geen snede) en SnapSplit (grijze schermafbeelding). |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Ja: in twee seconden zie je "paard in twee delen met pennen van 5 mm", precies mijn probleem als maker. |
| Zou Thijs er trots op zijn? | 8 | Schoon, eerlijk, zonder reclame; het oude afwijzingspunt is uit beeld. Met een lichtere render (C3) zou het een 9 zijn. |

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later)
1. A5: bijschrift "after the cut" hoort bij een snede van Suzanne. Eerlijker bij een volgende ronde: paneel van de paardsnede zelf (paneel.py met snij.blend en de 1.1.0-zip), of het bijschrift "The real panel in Blender" zonder "after the cut".
2. A6: bij de volgende render het paard opnieuw snijden met zip 1.1.0, zodat beeld en zip één bron hebben.
3. C3: lichtere, gladdere render (de opmerking van Gemini in beide rondes).
4. C1: paneel smaller, delen groter, voor de kleine kaart.
5. B6 (buiten dit beeld): hoofdchat beslist of het websiteveld naar /click-cuts/ mag blijven of naar een neutrale Pin Cut-pagina wijst.
