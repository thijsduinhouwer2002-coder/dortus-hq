# Click Bind 0.2.6 "Try three ways" (concept van E47)
Op basis van concept-025, zip 571f574c (24 dec 07:59). Een eerdere versie draaide 17 proeven in Blender 5.3: 16 goed, f2 fout (hersteld in 0.2.5 en hier overgenomen). Deze versie nog niet. Niet uitbrengen en niet noemen in teksten zolang `GRENS.md` niet gehaald is.
- `click_bind/drie.py`: drie manieren (eigen kern, dichte voxelkopie, losse delen met Automatic Weights), een manier die een schouder, elleboog, heup of knie niet echt laat buigen valt af, van de rest wint de kleinste rek in twee keuzehoudingen.
  - Grenzen van die gewichtscontrole: 35% bij schouder en heup, 50% bij elleboog en knie, en minstens de helft van wat de beste manier daar geeft. IJking (`../proef-beste-van/proef_gewrichten.py`, 27 figuren op de HP, 208 gewrichten): gewichten van de makers zelf 0,40 en 0,57 of hoger, geen enkele valt af; 467 keer met opzet stuk gemaakt, alle 467 gevangen.
  - Boven 40.000 punten alleen de eigen manier: in de oude telling van de 98 zijn dat 5 figuren en blijft 57 bruikbaar 57, terwijl de eigen manier op de HP bij 34.000 punten al 117 s duurde.
- `click_bind/skelet.py`: vindt het echte gewricht als een ledemaat uit meer botten bestaat (Rigify, CloudRig-achtig). Alleen voor de houdingen.
- `kern.py` roept `drie.py` aan nadat de eigen gewichten klaar zijn en voordat er iets van de gebruiker verandert. Bewaren en schrijven zijn die van 0.2.5.
- `kern.bind(objs, arm)` zonder meer geeft de eigen manier; de knop geeft `manier="THREE"` door.

## Draaien
- Alles op de HP: `python -B -X utf8 draai_026.py --wacht` (rooktest in 5.3 en 4.2, dan de 20 van M27, dan de noodrem). Uitvoer: `dortus-uitgaven/bindmeting-026/`.
- Zonder Blender: `proef/test_zonder_blender.py`, `proef/test_drie.py figuren`, `proef/test_skelet.py figuren`, `proef/test_draai.py <map proef van ct-7f0jvz>`.
- Cloudproject: `MEETOPDRACHT-98.md`.
- Zip bouwen: `python -B -X utf8 <blender>/5.3/scripts/addons_core/bl_pkg/cli/blender_ext.py build --source-dir click_bind --output-dir dist`.
Na elke wijziging in `click_bind/` klopt de vingerafdruk in `GRENS.md` niet meer en weigert het meetprogramma. Dat is de bedoeling.
