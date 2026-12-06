# Keuring beeld gratis kit AvatarSample_D (#985), zo 6 dec 2026, Lotte
Wat ik keurde: `ontwerp/pro-avatar-kit-d/beelden/kit-d-1920x1080.jpg` en `kit-d-1200x1200.jpg` (commit 54347b8), LEESMIJ en kit-d.json. Beide beelden zelf bekeken.
**Akkoord: nee** (geen uitslag GESLAAGD in de blinde test; licentievraag #891 nog open). Het beeld zelf is wel een grote stap vooruit op de grijze viewport-render van #982.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Echte Cycles-render in de kleuren van de avatar, goud op de gewrichten; links uit elkaar, rechts geposeerd. Laat in één oogopslag zien wat je krijgt. | feit (beelden bekeken) | hoog | |
| 2 | Telling klopt met wat je ziet: hoofd, romp, 2 bovenarmen, 2 onderarmen, 2 bovenbenen, 2 onderbenen = 10 delen; nek, 2 schouders, 2 ellebogen, 2 heupen, 2 knieën = 9 gewrichten | feit (beeld naast kit-d.json) | hoog | |
| 3 | Pose binnen het bereik van de add-on (heup 55 van 60, knie 110 van 135) | feit (kit-d.json, LEESMIJ) | hoog | |
| 4 | Blinde test: twee keer HTTP 503 van Gemini, dus geen uitslag | feit (issue, commit 17ce402, geen bestand in `organisatie/blindtest/uitslag/`) | hoog | blinde test opnieuw draaien |
| 5 | Licentie: alleen opengameart zegt CC0, voor een alpha-model (0.14.0); de vraag uit #891 en #982 is niet beantwoord | feit (besluiten.md en #891 nagekeken, geen besluit) | hoog | tweede bron of een ja van de hoofdchat op het risico |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen "printed", geen "clicks", geen "not print tested", geen AI; "Rendered in Blender" staat erop | feit | hoog | harde regel 5 |
| 2 | Bronregel eerlijk ("early VRoid Studio alpha"), niet "the sample avatar from VRoid Studio" | feit | hoog | #891 |
| 3 | Geen persoonsgegevens | feit | hoog | harde regel 2 |

## Deel C: goed genoeg?
| Vraag | Cijfer | Waarom |
|---|---|---|
| Top, op niveau van de beste? | 7 | verzorgde render en nette opmaak, maar de hoofdbeelden van Cleave (https://superhivemarket.com/products/cleave) tonen één groot figuur; hier zijn beide figuren klein (rechts nog geen kwart van de hoogte in 16:9) |
| Zelf kopen (downloaden) op basis hiervan? | 7 | uit elkaar plus geposeerd vertelt het verhaal; de pose rechts (armen half opzij, ellebogen als vleugels) oogt stijf, niet als speelgoed |
| Thijs trots? | 7 | ja als bewijs, nog net niet als lokker |

## Moet (voor de nakeuring)
1. Blinde test opnieuw draaien tot er een uitslag is; alleen GESLAAGD mag als eerste beeld.
2. Licentievraag #891: hoofdchat beslist of AvatarSample_D (alpha, alleen opengameart als bron) mag als gratis kit, of kiest een andere CC0-avatar. Zonder dat geen plaatsing.

## Kan (maakt het beter)
- Geposeerd figuur groter en naar voren (bijvoorbeeld 60% van de hoogte), uit-elkaar-figuur kleiner erachter of ernaast.
- Een levendiger pose binnen het bereik: armen omlaag langs het lijf of één hand op de heup, hoofd iets gekanteld; de ellebogen als vleugels nu ogen onnatuurlijk.
- Het gouden blok onder de kin (nekkogel) in het uit-elkaar-figuur is een vreemde vlek: iets meer afstand tussen hoofd en romp zodat je de kogel als kogel herkent.
