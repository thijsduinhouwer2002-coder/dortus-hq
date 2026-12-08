# Keuring scharnierdoos tools/hinge-box/, 8 dec 2026, Lotte
Wat ik keurde: dortus tak webtool-scharnierdoos, 3bed30c (tools/hinge-box/, kaart op /tools/, sitemap), issue #1165
Akkoord: nee (één kleine tekstfix, daarna nakeuring van alleen die zin)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Pagina laadt in Chromium op 1366 en 390 breed, geen consolefouten (ook geen CSP-fout van de importmap), geen horizontale scroll (scrollWidth 1366 en 390) | feit, GEZIEN | hoog | |
| 2 | Make box geeft twee STL's (72 KB en 56 KB); trimesh: beide waterdicht, 1 lichaam, doos 64 x 50 x 34,85, deksel 64 x 50 x 16,85, beide op z = 0 | feit, GEZIEN | hoog | |
| 3 | Eigen draaiproef (Python manifold3d, los van het script van de bouwer) op de gedownloade STL's, deksel teruggezet en 0 tot 180 graden per 5: grootste overlap 3e-14 mm³, dus nul. Deksel 0,05 mm omlaag geeft 20 mm³ overlap: hij ligt echt op de rand | feit, GEZIEN | hoog | |
| 4 | Overhang in printstand: alleen de bovenkant van het pengat (2,1 mm, strook van 1,4 mm breed) is steiler dan 45 graden; de rest van de knokkels zit op 45 graden of minder | feit, GEZIEN | hoog | echte print |
| 5 | Samenvatting "Box: 64.0 x 50.0 x 46.0 mm closed" klopt met de maten (44 + 2 x 2,85 + 0,3 = 50) | feit, GEZIEN | hoog | |
| 6 | Of het scharnier soepel draait en of 1,75 mm filament in een gat van 2,1 mm niet te los zit: niet geprint | vermoeden | laag | proefprint bij Thijs |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | "so most printers can print it without support" is een voorspelling over printen die niemand getest heeft. De geometrie ondersteunt het (A4), maar de zin moet zeggen wat we gemeten hebben, niet wat printers doen | feit | hoog | beloof nooit meer dan getest is |
| 2 | Geen AI, geen "not print tested", geen bewering dat wij printten. "We checked this on the files from this page" klopt met A3 | feit | hoog | |
| 3 | Links: /tools/split/ (200) en Gumroad click-cuts (200, curl), beide met utm_source=hingebox | feit, GEZIEN | hoog | meetlabels |
| 4 | Bestanden onder 400 regels, geen persoonsgegevens | feit | hoog | |

## Deel C: zou een gebruiker het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Met de schuif op 0 graden (dicht) zie je een schuine lichtere driehoek op het deksel, alsof er een vouw in zit. Komt van computeVertexNormals op een mesh met gedeelde hoekpunten | `g = g.toNonIndexed()` voor computeVertexNormals, of flatShading | klein |
| 2 | "all the way back" is vaag: open tot waar? | "opens to 180 degrees, flat behind the box, without touching it" | klein |
| 3 | Het deksel heeft geen sluiting: het valt open als je de doos kantelt. Veel scharnierdozen op modelsites hebben een klikje of magneetgat (vermoeden, kon MakerWorld niet lezen: curl 403) | later een optie "snap latch" of gaten voor schijfmagneten (sluit mooi aan bij Click Cuts) | midden |
| 4 | De link naar de knipper staat er wat los bij; een doos-maker trekt andere mensen dan "te groot voor je printer" | geen actie nu, wel meten via utm_source=hingebox of het iets oplevert | |

## Deel C: is het goed genoeg?
Geen blinde test nodig: dit is een toolpagina, geen hoofdbeeld of omslag.
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit? | 8 | Strak, zelfde stijl als /tools/split/, 3D-voorbeeld met openende schuif werkt meteen. Kon de beste concurrent (MakerWorld parametrische scharnierdoos) niet naast leggen: curl 403. Vergeleken met onze eigen /tools/split/ |
| Zou ik het gebruiken? | 8 | Snel, gratis, twee bestanden, knokkels zelfdragend; mist alleen een sluiting |
| Zou Thijs trots zijn? | 8 | Goede techniek, door mij los nagemeten |

## Moet (blokkeert akkoord)
1. Vervang "Each knuckle hangs on a 45 degree web, so most printers can print it without support." door iets wat we gemeten hebben, bijvoorbeeld: "Each knuckle sits on a 45 degree web. Apart from the top of the small pin hole, nothing overhangs more than 45 degrees, so the parts are made to print without support."

## Kan (mag later)
1. Vouw-schaduw weg (C1). 2. "all the way back" helderder (C2). 3. Sluiting of magneetgaten (C3).
