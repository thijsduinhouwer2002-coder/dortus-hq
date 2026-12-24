# Click Bind 0.3 op de 98 figuren (do 24 dec 2026, 09:17 tot 09:18 NL)
Code `063ce8da2ed5`, ongewijzigd, Blender 5.3.0 zonder scherm, `draai_030.py` van main. Geen figuur viel af, geen terugval op de oude methode. Automatic Weights gaf op alle 98 hetzelfde als eerder, dus het zijn dezelfde figuren. De andere manieren komen uit de eerdere rondes en zijn niet opnieuw gemeten.

## Grens uit GRENS.md: niet gehaald, dus stoppen
| Eis | Nodig | Uitslag |
|---|---|---|
| Dichter bij het origineel dan Surface Heat | 59 | 71, gehaald |
| Bruikbaar begin | 60 | **55, niet gehaald** |
| Vaker bruikbaar dan elke gratis weg | meer dan 40 | 55, gehaald |

Bruikbaar per manier: 0.3 55, 0.2.4 45, voxelkopie 40, Surface Heat 30, losse delen 23, Automatic Weights 8.
Zonder de 9 figuren uit de eigen proef van de HP (89 over): 0.3 46, 0.2.4 37, voxelkopie 35, Surface Heat 26.

## Posecontrole (waarschuwt hij als het misgaat?)
- Tegen Surface Heat: bij verlies 10 van 24 keer een waarschuwing, bij winst 11 van 71.
- Bij een niet bruikbaar figuur 18 van 43 keer, bij een bruikbaar figuur 4 van 55 keer.
- Hij mist dus ruim de helft. Hij kijkt naar rek, en 21 van de 43 missers hebben weinig rek maar te veel punten op de verkeerde plek.

## Meer manieren proberen en de kleinste rek houden
| Keuze uit | Bruikbaar | Met perfecte keuze |
|---|---|---|
| 0.3 alleen | 55 | 55 |
| 0.3, voxelkopie, losse delen | 57 | 65 |
| 0.3, 0.2.4, voxelkopie, losse delen | 61 | 69 |

De grens in `e45-bind-januari-2412.md` was minstens 7 erbij en minstens 60. Het beste is 6 erbij: niet gehaald. Dit is achteraf gerekend op dezelfde 98, dus op nieuwe figuren kan het lager zijn.

## Vijf slechtste
Op foute punten: q-zombie 84,5%, gdq-gdbot 81,1%, q-doctor 76,2%, br-hexweaver 72,3%, m3-spartan 65,9%. De meeste rek: neon-robot, 88% van de hoogte.
Tijd per figuur: midden 0,4 s, langste 5,8 s.

## Bestanden
`uitkomsten.json`: per figuur en per manier alle ruwe getallen. `oordeel.txt`: uitvoer van `draai_030.py`. `telling.txt`: uitvoer van `tel.py`. Afwijking van de opdracht: Blender liep als Python-module en zonder plaatjes, want deze machine heeft geen beeldkaart. Dat verandert de getallen niet.
