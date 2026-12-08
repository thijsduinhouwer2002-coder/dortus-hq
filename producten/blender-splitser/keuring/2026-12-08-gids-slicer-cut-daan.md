# Keuring gids "How to split an STL in Bambu Studio, PrusaSlicer or OrcaSlicer" (#1150, werk #1101), di 8 dec 2026, Daan
Wat ik keurde: repo dortus, tak `vindbaar-slicer-cut` commit 6ac22f4: `tools/split/split-stl-in-slicer/index.html`, regel op `/tools/`, regel in `sitemap.xml` (diff tegen origin/main: alleen deze 3 bestanden, GEZIEN).
Akkoord: **ja, 8**

## Deel A: klopt het?
| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| 1 | Bambu-stappen kloppen met de wiki (curl 8 dec, GEZIEN): "press C key", as X/Y/Z, Height, Planar en Dovetail met depth/width/flap/groove angle, "Plug, Dowel and Snap", Object A/B, Keep orientation/Place on cut/Flip, "Rename or group the parts", preview nakijken. | Feit | hoog |
| 2 | Prusa-stappen kloppen met de Knowledge Base (curl, GEZIEN): "press the C key", Shift plus twee punten, Plug/Dowel/Snap met de uitleg zoals in de tabel, style/shape/depth/size/rotation, Dovetail. | Feit | hoog |
| 3 | Orca: eerlijk dat de wiki maar één regel heeft, geen verzonnen opties. Goed. | Feit | hoog |
| 4 | Knipperzinnen kloppen met live /tools/split/ (2 mm marge, pengaten waar ruimte is, te dun vlak lijmen, STL/3MF/OBJ in, één 3MF of zip uit, niets geüpload; GEZIEN). Click Cuts-zinnen kloppen met de live Gumroad-pagina (Split to fit, gegraveerd nummer, groen/oranje/rood met reden, Draw cut, Blender 4.2 en nieuwer; curl GEZIEN). | Feit | hoog |
| 5 | De opdracht (#1101) zei "slicers knippen zonder pennen". De maker zag dat dat fout was en schreef het eerlijk. Goed gedaan. | Feit | hoog |
| 6 | Meetlabels: 4 knipperlinks `utm_source=gids-slicer-cut&utm_medium=site`, Click Cuts `utm_medium=zoek`; canonical, og, description, FAQ-schema met zichtbare tekst. | Feit | hoog |

## Deel B: regels
| # | Bevinding | Regel |
|---|---|---|
| 1 | Geen AI, niets over ons printen of "het klikt", geen concurrent afgekraakt, merken netjes vermeld als niet gelieerd. | eerlijk |
| 2 | Bronnen met datum onderaan ("checked ... on 8 December 2026. Menus can move"). | eerlijk |

## Deel C: fijn voor de lezer?
Bekeken met Playwright op 1366 en 390 breed (lokaal, GEZIEN): geen horizontale pagina-scroll, 0 consolefouten.
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Op 390 breed valt de rechterkolom van de connectortabel buiten beeld ("Nothing extra to pr..."); je moet de tabel opzij vegen en niets laat zien dat dat kan. Oorzaak `min-width: 520px` op `.sl-table`. | `min-width` weg; twee korte kolommen passen op 390 | klein |
| 2 | Geen enkel beeld. De Bambu-wiki zelf heeft GIF's; een lezer die de knop zoekt heeft baat bij één schermbeeld per slicer. | Later: één eigen schermbeeld per slicer (echte schermafdruk) | midden |
| 3 | De opbouw is goed: eerst echt helpen, dan pas "when one cut is not enough" en de knipper. Geloofwaardig. | | |

## Deel C: goed genoeg?
| Vraag | Cijfer | Waarom, vergeleken met |
|---|---|---|
| Op het niveau van de beste? | 8 | Even juist als de officiële wiki's en zet de drie slicers naast elkaar, wat die niet doen. Zonder beelden net onder een gids met schermafdrukken. |
| Zou ik het lezen en op de knipper klikken? | 8 | Ja, de overstap is logisch en eerlijk over wat de slicer al kan. |
| Trots? | 8 | |

## Moet
Geen.

## Kan
1. `min-width: 520px` van `.sl-table` weghalen (telefoon).
2. Later één echte schermafdruk per slicer.
