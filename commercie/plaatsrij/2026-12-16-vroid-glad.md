# VRoid-gezicht gladder (voor Pro 1.2.31): NIET KLAAR, niet plaatsen. 15 dec 2026

Status: `click_joints/betaald/glad.py` staat in de repo maar is **niet geregistreerd** (betaald/__init__.py ongewijzigd), dus het zit in geen enkele build. Keuring poging 1: nee (`keuring-2026-12-15-vroid-glad.md`). Poging 2 nog niet nagekeurd: tijd op.

## Wat er beter is (GEZIEN, Blender 5.3.0, AvatarSample_D CC0 op 30 cm)
- Alleen de remesh-stap (`vroid-glad/remesh-voor-na.jpg`, rechts poging 2): geen ringen meer om de ogen. Haar, strik en kraag gelijk aan voorheen (niet beter, niet slechter).
- Oorzaak van de ringen is niet de voxel: met 0,3 mm voor het hele figuur bleven ze (1.141.066 vlakken, piek 1,90 GB). Het oogvlies ligt vlak op het gezicht en verstoort in hetzelfde grid binnen en buiten. Het gezicht apart remeshen lost dat op.

## Cijfers (GEZIEN, logs in dortus-uitgaven/recept-video/eerlijk-hoofd/glad/)
| | voor (zonder glad) | poging 1 (alles klein apart) | poging 2 (alleen gezicht) |
|---|---|---|---|
| Remesh-stap: vlakken | 385.676 | 440.452 | 411.588 |
| Remesh-stap: grote eilanden na snipperfilter | 1 | 1 | 1 |
| Remesh-stap: foute randen | 0 | 0 | 0 |
| Remesh-stap: piek-RAM | 1,10 GB | 2,47 GB | 1,96 GB |
| Figure from rig: gewrichten / delen | 9 / 10 | 9 / 10 | 9 / 10 |
| Figure from rig: losse stukjes weg | 29 | 429 | 255 |
| Figure from rig: piek-RAM | 3,08 GB | 3,36 GB | 2,99 GB |
| Figure from rig: tijd | 240 s | 336 s | 249 s |

## Nog open (volgende stap)
1. 255 tegen 29 weggegooide stukjes: uitzoeken welke (GOK: dunne delen die nu niet meer aan het gezicht vastgroeien, zoals wimpers); moet terug naar rond 29.
2. Het beeld van de hele figuur (`vroid-glad/figuur-voor-na.jpg`, Cycles, alle drie even overbelicht) laat bij poging 2 een andere nekkogel zien en de ogen zijn niet goed te beoordelen: opnieuw renderen met goede belichting en zelf bekijken.
3. Testen op een Mixamo-achtig figuur (rigschaal 0,01, gedraaid): de matrixfout uit de keuring is in de code opgelost (alle stukken op de matrix van het doel) maar nog niet getest.
4. Daarna `glad.register()` toevoegen in `betaald/__init__.py`, `e2e/toetsen_vroid_haar.py` draaien en één nakeuring. Pas na de release van 1.2.30.
