# Click Bind 0.2.5 (concept, nog niet in Blender gedraaid)

Kopie van 0.2.4 met vier herstellingen, zie `CHANGELOG.md`. De rekenbestanden zijn letterlijk gelijk aan 0.2.4.

- Alles testen: `python -B -X utf8 draai_025.py`. Laatste regel ALLES GOED of FOUT. Test de zip in `dist/`, niet `click_bind/`.
- Zonder Blender: `python -B -X utf8 proef/test_zonder_blender.py`.
- Na een wijziging eerst opnieuw bouwen: `python -B -X utf8 <blender>/5.3/scripts/addons_core/bl_pkg/cli/blender_ext.py build --source-dir click_bind --output-dir dist`.
- Nieuw bestand: `click_bind/bewaren.py` (kopie van oud werk, props op een socket, de juiste modifier).
- Verslag en keuzes: `organisatie/codex/team/rollen-2112/f1-bind-025-2412.md`.
