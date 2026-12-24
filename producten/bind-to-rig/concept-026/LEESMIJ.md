# Click Bind 0.2.6 "Best of three" (concept van E47, nog nooit in Blender gedraaid)
Kopie van concept-025 (24 dec 06:50, zip 5ed81ff7). Niet uitbrengen en niet noemen in teksten zolang `GRENS.md` niet gehaald is.
- `click_bind/drie.py`: drie manieren (eigen kern, dichte voxelkopie, losse delen met Automatic Weights), kleinste rek in twee keuzehoudingen wint.
- `click_bind/skelet.py`: vindt het echte gewricht als een ledemaat uit meer botten bestaat (Rigify, CloudRig-achtig). Alleen voor de houdingen.
- `kern.py` roept `drie.py` aan nadat de eigen gewichten klaar zijn en voordat er iets van de gebruiker verandert. Bewaren en schrijven zijn die van 0.2.5.
- `kern.bind(objs, arm)` zonder meer geeft de eigen manier; de knop geeft `manier="BEST"` door.

## Draaien
- Alles op de HP: `python -B -X utf8 draai_026.py --wacht` (rooktest in 5.3 en 4.2, dan de 20 van M27, dan de noodrem). Uitvoer: `dortus-uitgaven/bindmeting-026/`.
- Zonder Blender: `proef/test_zonder_blender.py`, `proef/test_drie.py figuren`, `proef/test_skelet.py figuren`, `proef/test_draai.py <map proef van ct-7f0jvz>`.
- Cloudproject: `MEETOPDRACHT-98.md`.
- Zip bouwen: `python -B -X utf8 <blender>/5.3/scripts/addons_core/bl_pkg/cli/blender_ext.py build --source-dir click_bind --output-dir dist`.
Na elke wijziging in `click_bind/` klopt de vingerafdruk in `GRENS.md` niet meer en weigert het meetprogramma. Dat is de bedoeling.
