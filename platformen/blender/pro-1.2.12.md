# Click Joints Pro 1.2.12: releasenote (Bram, 29 nov 2026) CONCEPT

**Uitbrengen niet vóór 1.2.11 live staat** (plakkaart `producten/blender-gewrichten/winkel/plak-1.2.11.md`). Tak `claude/blender-419` (bovenop de gekeurde 1.2.11 uit e49e3a3). Issues #493 en #505.

## Releasenote 1.2.12 (Engels, Gumroad en Superhive), concept
```
Click Joints Pro 1.2.12
- Knee, Elbow and Ankle on a figure: the lower leg, forearm or foot is now always the part that moves with the Bend slider. Before, the slider could turn the whole body around the knee. The joint itself bends the same way as before.
- A hinge whose axis runs along the body (for example an elbow that bends up) no longer removes part of the figure far from the joint, such as the head. If it cannot be placed cleanly, Click Joints says so and leaves the mesh unchanged.
- Tested on Blender 4.2 LTS, 5.2 LTS and 5.3.
```
Bewijs: `e2e/toetsen_knie_eind.py` vanuit `test_betaald` (draaivorm lijf plus lid, vooraanzicht): met de fix 0 FOUT in Blender 5.3.0 lokaal, deel B 65 x 30 x 30 mm (het eind van het lid) bij cursor-Z naar het lijf, naar het eind en na Shift-klik, buigkant gelijk; zonder de fix 2 FOUT (deel B 185 x 90 x 90 mm, het lijf), GEZIEN 29 nov. E2e in drie versies: zie #493.

Bewijs #505: `e2e/toetsen_elleboog_lijf.py` vanuit `test_betaald` (Knight-STL uit `gids_stl_bron.py`, Elbow met as-bron 3D cursor): oude build (83d74fa) 1 FOUT, alles samen 202,4 mm hoog (hoofd weg); nieuwe build 0 FOUT, 250,0 mm, deel A 213 x 62 x 250, Hinge placed; de elleboog zoals in de Short blijft 212 x 62 x 250 (lokaal 5.3.0, GEZIEN 29 nov). E2e in drie versies: zie #505.
