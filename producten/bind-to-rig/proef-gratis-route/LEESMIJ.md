# Proef gratis route (E12, 24 dec 2026)
Vraag: hoe goed is de gratis route uit onze gids echt, als je eerst dubbele punten samenvoegt? M27 deed dat niet (`eerst_gelast: false`).
**Nog niet in Blender gedraaid.** Droog getest met een nagebootste Blender (`test_droog.py`).
```bash
cd /c/Users/thijs/Projects/dortus-hq/producten/bind-to-rig/proef-gratis-route
python -B -X utf8 draai_gratis.py --groep kaykit   # eerst de drie KayKit-figuren
python -B -X utf8 draai_gratis.py                  # alle 20; slaat over wat klaar is
python -B -X utf8 draai_gratis.py --tabel          # alleen de tabel
```
- Wacht zelf op het Blender-slot, een lopende Blender en 1.200 MB vrij geheugen (hooguit 4 uur per figuur). Tijdslimiet 900 s per figuur, zoals M27. Stoppen: bestand `STOP` in de uitvoermap.
- Uitvoer: `dortus-uitgaven/bindmeting-gratis-eerlijk-2412/`: json, log en jpg per figuur, `tabel-kaykit.md` en `tabel.md`. Rood in het beeld is een punt dat fout telt. Michelle, Soldier en Xbot alleen lokaal.
- Laden, houding en maat zijn de ongewijzigde bestanden van M27 (gecontroleerd op hash). Een figuur telt alleen mee als Automatic Weights hetzelfde geeft als toen.
- Gemeten: alleen samenvoegen; gratis eerlijk (samenvoegen, splitsen, Automatic Weights, weer samenvoegen); en hetzelfde met stap 4 van de gids (Deform uit op stuurbotten, de lijst uit het rapport van Click Bind). KayKit heeft 21 stuurbotten, dus stap 4 kan daar veel uitmaken.
- Niet gemeten: Degenerate Dissolve en Delete Loose (stap 2 van de gids), de voxelkopie (stap 6). Bij tps-soldaat gaf Click Bind geen lijst, dus geen stap 4.
