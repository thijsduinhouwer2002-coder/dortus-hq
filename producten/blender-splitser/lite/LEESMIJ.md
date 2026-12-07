# Click Cuts Lite (gratis, Blender Extensions)

Eén rechte snede met ronde pennen en speling per materiaal. Plan: `plan.md` (#556). Map `click_cuts_lite/` is de extensie.

- `doorsnede.py`, `verbinders.py`, `verbind_3d.py`, `vormen.py`: kopie van Click Cuts (`../split_joints/`). Pas ze daar aan en kopieer ze hierheen; de e2e (`e2e/test_lite.py`) faalt als ze verschillen.
- `snijden.py`: de functies uit `splitsen.py` en `gesloten.py` van Click Cuts, ongewijzigd (ook getoetst).
- `__init__.py`: instellingen, snijvlak, knoppen (Add cut, Cut with pins, Make fit test, Export STL files) en paneel (zijbalk N, tabblad Cut). Naam in Blender sinds 1.1.0: "Pin Cut: Split for 3D Print" (id blijft click_cuts_lite).
- `vertaal.py`: alleen t() (opmaak), geen woordenlijst: zo staat er geen tekst van Click Cuts in de zip.
- Inpakken: `bash maak_zip.sh` (geeft `/tmp/click_cuts_lite.zip`). e2e: `.github/workflows/click-cuts-lite-e2e.yml`.
- Geen link, knop of tekst over Click Cuts in Blender zelf en geen vraag om een beoordeling (afgewezen 1 dec, regels 6.1 en 6.3 van Extensions); de enige weg naar Dortus is het veld Website van het manifest.
