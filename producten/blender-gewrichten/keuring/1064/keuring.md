# Keuring kern stap 2, kogelsnede zonder Blender (#1062), ma 7 dec 2026, Lotte
Wat ik keurde: commit 0ea81ed, `kern/snede.py`, `kern/tests/test_snede.py`, `kern/tests/test_snede_pro.py`, architectuur.md
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Zelf gedraaid (pip-bpy 5.3.0, Manifold-solver): staaf vlak en bolnaad 0,0000 mm; AvatarSample_D knie en elleboog, vlak en bolnaad, grootste afwijking 0,0142 mm (grens 0,05), volumes gelijk op 0,1 mm3. Precies de uitslag van Bram. | feit (GEZIEN) | hoog | `test_snede_pro.py`, 2 passed in 71 s |
| 2 | `test_snede.py` en `test_kern.py` zonder Blender: 13 van 13 groen. | feit (GEZIEN) | hoog | pytest |
| 3 | Vormen gelijk aan `vormen.py`: UV-bol 64x32, polen dwars (draaiing X 90 graden), kegel en cilinder 64 kanten met een halve stap, doos als omhulsel van 8 punten. Volgorde gelijk aan `gewricht.snij` en `snij_kogel` (kom plus opening of trechter eerst samen, onder min bol_b eerst samen). | feit (regel voor regel naast elkaar gelegd) | hoog | code |
| 4 | Vergelijking eerlijk: beide kanten 20.000 punten, Pro-frame meegegeven, grens 0,05 mm, de kern-delen moeten gesloten zijn. Volume wordt alleen geprint, niet getoetst. | feit | hoog | code |
| 5 | De avatar die de kern krijgt is al door Blender dichtgemaakt (`rig_avatar` doet een voxel-remesh van 0,6). `dicht()` is alleen getoetst op een doos met één gat. Zelf geprobeerd op de ruwe AvatarSample_D (trimesh, zonder haar): elk Body- en Face-deel en alles samen geeft "mesh could not be closed". De docstring zegt dit eerlijk (geen voxel-remesh, dunne stof blijft een fout), dus geen te grote belofte, maar de webtool (route C) kan een VRoid-avatar nog niet zonder Blender klaarmaken. | feit (GEZIEN) | hoog | eigen proef met `snede.dicht` op de VRM |
| 6 | `frame_voor` van de kern draait om de as anders dan Pro (`to_track_quat`); staat eerlijk in de docstring. Afwijking daardoor is alleen de stand van de 64 kanten om de as. | feit | midden | vergelijking met kern-frame in plaats van Pro-frame |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Bestanden 199, 43 en 98 regels. | feit | hoog | onder 400 regels |
| 2 | architectuur.md bijgewerkt, ook wat nog niet kan (omhulsel per lid, pen, scharnier). | feit | hoog | architectuur |
| 3 | Geen tests aangepast om te slagen; cijfers met GEZIEN. Geen persoonsgegevens. manifold3d pas bij gebruik geladen, dus de Pro-zip werkt zonder. | feit | hoog | regels |
| 4 | trimesh noemt een paar Pro-delen van de avatar open (bolnaad A en B, vlak B knie). Dat is Pro zelf, niet deze code; staat eerlijk in architectuur.md. | vermoeden (trimesh is strenger dan `gesloten.is_gesloten`) | midden | apart nakijken of een slicer die delen goed leest |

## Deel C
Geen klantzichtbaar werk (kern zonder knop of beeld), dus geen cijfers en geen blinde test.

## Moet (blokkeert akkoord)
Niets.

## Kan (mag later)
1. Voor route C is de volgende stap een dichtmaker zonder Blender die een ruwe VRoid-avatar aankan (bijvoorbeeld een levelset of voxel-remesh in numpy of manifold3d), getoetst op de ruwe AvatarSample_D in plaats van op de door Blender geremeshte versie. Zonder dat werkt de webtool niet op avatars.
2. In `test_snede_pro.py` ook het volume toetsen (bijvoorbeeld binnen 0,1 procent), zodat een los mini-stukje dat de steekproef mist toch opvalt.
3. Nakijken waarom trimesh enkele Pro-delen open noemt (bestaand Pro-gedrag).
