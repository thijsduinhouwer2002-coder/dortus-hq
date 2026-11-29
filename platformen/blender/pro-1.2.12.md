# Click Joints Pro 1.2.12: releasenote (Bram, 29 nov 2026) CONCEPT

**Uitbrengen niet vóór 1.2.11 live staat** (plakkaart `producten/blender-gewrichten/winkel/plak-1.2.11.md`). Tak `claude/blender-buig` (bovenop `claude/blender-419`, Pro 1.2.11). Issue #493.

## Releasenote 1.2.12 (Engels, Gumroad en Superhive), concept
```
Click Joints Pro 1.2.12
- Knee, Elbow and Ankle on a figure: the lower leg, forearm or foot is now always the part that moves with the Bend slider. Before, the slider could turn the whole body around the knee. The joint itself bends the same way as before.
- Tested on Blender 4.2 LTS, 5.2 LTS and 5.3.
```
Bewijs: `e2e/toetsen_knie_eind.py` vanuit `test_betaald` (draaivorm lijf plus lid, vooraanzicht): met de fix 0 FOUT in Blender 5.3.0 lokaal, deel B 65 x 30 x 30 mm (het eind van het lid) bij cursor-Z naar het lijf, naar het eind en na Shift-klik, buigkant gelijk; zonder de fix 2 FOUT (deel B 185 x 90 x 90 mm, het lijf), GEZIEN 29 nov. E2e in drie versies: zie #493.
