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

## Stap 1 uitgezocht (GEZIEN 15 dec 21:40, alleen de remesh-stap, poging 2)
Waar de extra stukjes vandaan komen: de remesh van "de rest" (alles behalve de 25 dikke kleine eilanden) heeft zelf al 247 eilanden, waarvan 245 kleiner dan 0,2% van de punten (de lijm 82, de apart geremeshte stukken 10, 8, 7, 7, 4 en 1; na de union 256, waarvan 255 klein). In één remesh van alles (voor) zijn het er 30. Het zijn dunne delen die vroeger aan het gezicht en aan de andere dikke kleine eilanden vastgroeiden en nu los in de lucht hangen: mediaan 8 punten, grootste 7,3 mm. Ze liggen op hoogte 170 tot 290 mm, dus niet alleen bij de ogen maar ook bij kraag en borst. Het grootste (194 punten, 7,3 x 2,6 x 3,5 mm) ligt bij het linkeroog: dat is een zichtbaar stukje oog dat wegvalt. Dezelfde dunne delen gaven vroeger de ringen, dus "terug naar 29" en "geen ringen" botsen met deze aanpak. Eerst een andere manier nodig om ze aan het gezicht vast te houden (idee: alleen het gezicht apart, de 24 andere dikke kleine eilanden terug in de rest; of de stukjes binnen 1 voxel van het gezicht naar het gezichtsoppervlak trekken). Idee 1 meteen geprobeerd (alleen het grootste dikke kleine eiland apart, het gezicht): 95 eilanden in plaats van 256 (rest 91), maar de ruwe randen om de ogen komen deels terug (beeld GEZIEN, dortus-uitgaven/recept-video/eerlijk-hoofd/glad/Q.png). Dezelfde ruil dus. Gestopt zoals afgesproken; stap 2 tot 4 niet gedaan, glad blijft uit.

## Nog open (volgende stap)
1. 255 tegen 29 weggegooide stukjes: uitzoeken welke (GOK: dunne delen die nu niet meer aan het gezicht vastgroeien, zoals wimpers); moet terug naar rond 29.
2. Het beeld van de hele figuur (`vroid-glad/figuur-voor-na.jpg`, Cycles, alle drie even overbelicht) laat bij poging 2 een andere nekkogel zien en de ogen zijn niet goed te beoordelen: opnieuw renderen met goede belichting en zelf bekijken.
3. Testen op een Mixamo-achtig figuur (rigschaal 0,01, gedraaid): de matrixfout uit de keuring is in de code opgelost (alle stukken op de matrix van het doel) maar nog niet getest.
4. Daarna `glad.register()` toevoegen in `betaald/__init__.py`, `e2e/toetsen_vroid_haar.py` draaien en één nakeuring. Pas na de release van 1.2.30.
