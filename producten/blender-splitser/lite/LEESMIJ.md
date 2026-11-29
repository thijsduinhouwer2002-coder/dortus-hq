# Click Cuts Lite (gratis, Blender Extensions)

Eén rechte snede met ronde pennen en speling per materiaal. Plan: `plan.md` (#556). Map `click_cuts_lite/` is de extensie.

- `doorsnede.py`, `verbinders.py`, `verbind_3d.py`, `vormen.py`: kopie van Click Cuts (`../split_joints/`). Pas ze daar aan en kopieer ze hierheen; de e2e (`e2e/test_lite.py`) faalt als ze verschillen.
- `snijden.py`: de functies uit `splitsen.py` en `gesloten.py` van Click Cuts, ongewijzigd (ook getoetst).
- `__init__.py`: instellingen, snijvlak, knoppen en paneel (zijbalk N, tabblad Cut).
- Inpakken: `bash maak_zip.sh` (geeft `/tmp/click_cuts_lite.zip`). e2e: `.github/workflows/click-cuts-lite-e2e.yml`.
- Geen link, knop of tekst over Click Cuts in Blender zelf (regels 6.1 en 6.3 van Extensions); de verwijzing staat alleen in de beschrijving op de Extensions-pagina.
