# Keuring #914 (#900, VRoid-avatar met haar), za 5 dec 2026, Daan
Wat ik keurde: commit 4eca8f1, e2e-run 47509893695, beelden in `proeven/900-haar/`, eigen run lokaal.
Akkoord: nee

## Zelf gedraaid (GEZIEN)
Blender 5.3.0 (download.blender.org), 2 kernen, `e2e/toetsen_vroid_haar.py` met de betaalde zip van main (e6397ec) en `avatarsample_d_0.zip` van opengameart: **KLAAR 0 FOUT**, 9 gewrichten (ellebogen en knieën 0 tot 135, heupen 0 tot 60, nek en schouders kogel), 10 gesloten delen, niets overgeslagen. De melding "the cut also changed the mesh away from the joint" kwam bij de eerste elleboog. Daarna de .blend zelf bekeken, alleen de zichtbare delen (beelden hiernaast).

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het bevestigt |
|---|---|---|---|---|
| A1 | 9 van 9 met haar, geheugen houdt (geen kill) | feit, eigen run | hoog | log hierboven |
| A2 | e2e rood op 4.2, 5.2 en 5.3: stap "Betaalde build", `toets_zips.py` FOUT "gratis zip gelijk aan de gekeurde stand 014172e" voor `een_lid.py` en `gesloten.py`. De haartoets is in CI dus nooit gedraaid. Rood sinds 447de09 (run 47505010221) | feit, log | hoog | groene run |
| A3 | `voor_na.png` toont niet de uitkomst: `kijk_vroid_haar.py` zet `hide_render` niet op de verborgen tussenstappen (Body, Body_gesloten en 8 kopieën Body_gesloten_A...), dus de grijze, ongeknipte kopie ligt over de gekleurde delen. Daarom is de rechterfiguur grijs en heeft hij nog een rok | feit, eigen render | hoog | `delen_voor_zij.jpg` |
| A4 | Echte uitkomst: op de romp is de linkerhelft van de figuur (borst tot zoom van de trui) vervangen door een glad vlak met een rechte naad over de borst; ook bij de rechtermouw een glad stuk en een klont rond de ellebogen | feit, eigen render | hoog | `romp.jpg` |
| A5 | A4 is de "changed the mesh away from the joint" die de knop meldt; of het nieuw is door het overslaan van de Exact-UNION of al in 1.2.15 live zit, weet ik niet | vermoeden | midden | zelfde render met 1.2.15 (zonder haar) |
| A6 | De rok verdwijnt al bij Make watertight (voxel 0,51 mm): alleen losse slierten blijven over, ook in de figuur | feit | hoog | `rok.jpg` (links Body_gesloten, rechts de delen) |
| A7 | Licentie AvatarSample_D: CC0 volgens opengameart (DERDEN, https://opengameart.org/content/vroid-studio-cc0-models, "explicitly released by VRoid under CC0"). De link in het issue (`vroid-studio-avatarsample-d`) geeft "Page not found" | feit | hoog | curl |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Wijziging in het gratis deel (`click_joints/een_lid.py`) zonder bijgewerkte gekeurde stand; toets gaat rood in plaats van bewust bijgewerkt | feit | hoog | controleur eis 6 in `toets_zips.py` |
| B2 | Toetsen niet aangepast om te slagen | feit | hoog | ok |

## Deel C: zou een koper het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Haar houdt grof zijn vorm (pony, lokken), maar met traptreden van de voxels; ogen worden vage vlekken | voxel kleiner of oogvlak sparen | groot |
| C2 | Halve romp glad (A4): een koper ziet dat meteen bij het eerste beeld | oplossen of netjes weigeren met uitleg | midden |
| C3 | Rok weg zonder dat de knop het zegt | na Make watertight melden "thin parts lost: skirt" met het volume dat wegviel | klein |
| C4 | 10 verborgen tussenkopieën (100.000 tot 330.000 vlakken) blijven in het bestand (82 MB), en F12 rendert ze | opruimen of `hide_render` | klein |

## Is het goed genoeg?
| Vraag | Cijfer | Waarom |
|---|---|---|
| Op niveau van de beste? | 5 | Cleave (https://superhivemarket.com/products/cleave) knipt zonder het oppervlak buiten de snede te veranderen; hier is een halve romp glad |
| Zou ik het kopen hierop? | 5 | 9 van 9 klinkt goed, maar het beeld van de echte delen niet |
| Zou Thijs trots zijn? | 4 | het voor-en-na-beeld liet iets anders zien dan wat de knop maakt |

## Moet
1. A3: beeld opnieuw met alleen de zichtbare delen (`hide_render = True` op elk mesh dat niet `visible_get()` is), en dan opnieuw kijken.
2. A4: het gladde vlak op de romp weg (of aantonen dat 1.2.15 live hetzelfde doet, dan apart issue en deze wijziging los keuren).
3. A2/B1: e2e groen: de gratis wijziging in `een_lid.py` (en `gesloten.py` van 447de09) bewust in de gekeurde stand zetten na keuring van dat gratis deel, of de wijziging naar `betaald/` verplaatsen.
## Kan
C3, C4, link in het issue naar de goede opengameart-pagina.
