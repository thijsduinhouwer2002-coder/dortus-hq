# Props That Bite (werknaam, eerst Mimic Maker)
Blender-add-on: elk voorwerp wordt een happend monster met botten en acht spelclips. Gemaakt in de nacht van 23 op 24 dec 2026. **Niets staat te koop.** Thijs beslist.

- `mimic_maker/` de add-on. `build.py` snijdt en bouwt, `shape.py` zoekt de rand van de snede, `clips.py` maakt de beweging, `export.py` schrijft GLB en FBX, `__init__.py` de knoppen.
- `bash maak_zip.sh` maakt `dist/props_that_bite-<versie>.zip`. Andere naam? `python3 hernoem.py "Nieuwe Naam"`.
- `test/toets.py` alle toetsen. `.github/workflows/mimic-maker-e2e.yml` draait ze in Blender 4.2, 4.5, 5.2 en 5.3 en maakt schermfoto's van het paneel.
- `demo/` de demo voor de browser en het filmscript. De modellen daarvoor zijn van Kay Lousberg (CC0) en zitten niet in de repo.
- `winkel/` winkelpagina en handleiding in het Engels.

**Hoe het werkt:** het zoekt een hoogte met veel ruimte, snijdt het voorwerp daar in een glimlach door, en maakt langs de rand tandvlees, tanden en een keel die niet dieper gaan dan het voorwerp toelaat. De bovenkant scharniert achter. In de clip Disguise krimpt al het nieuwe tot een stipje binnenin, daarom zie je dan precies het oude voorwerp.

**In een echte spelmotor:** `test/godot/` is een klein Godot-project. Zet er `chest_001.glb`, `stool_001.glb` en `food_burger_001.glb` in, draai Godot 4.5 eerst met `--headless --import` en dan gewoon. Het schrijft botten, clips en maat naar het scherm en bewaart vier beelden. Gedaan op 24 dec met GLB en FBX: goed.
