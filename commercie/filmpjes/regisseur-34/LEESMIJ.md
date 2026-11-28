# Regisseur 34: Short Click Joints Pro "STL zonder rig" (staand 1080x1920)

Stand za 28 nov 2026 ±20:45 NL.
- `voorlees.md`: versie 2 (knie en elleboog), keuring Daan #434. Versie 1 (schouder) klopt niet: zie de STAND daar en Bram #435.
- `pro_stl.py`: echte opname, motor van `regisseur-33/cuts9.py` (klok 1/30 s, echte X-muis, toetsen en kliks met XTest, scherm met mss). Pro-zip van main (`producten/blender-gewrichten/e2e/maak_zip.sh betaald`), Knight-STL (Quaternius, CC0, `e2e/gids_stl_bron.py`) met de gewone STL-import, oranje, Exploded view uit. In beeld: draaien naar voren, klik op het been, echte Shift + rechtsklik op de knie, Knee, muis naar het paneel, klik op de arm, Shift + rechtsklik op de elleboog, Elbow, rondkijken.
  `xvfb-run -a --server-args="-screen 0 1080x1920x24 -noreset" blender --gpu-backend opengl -p 0 0 1080 1920 start.blend --python pro_stl.py -- <map> /tmp/click_joints_betaald.zip <figure.stl>` met `CJ_EL_X=60`, `LIBGL_ALWAYS_SOFTWARE=1`, `CJ_PYLIB` (mss, python-xlib), eigen `BLENDER_USER_RESOURCES` met het welkomstvenster uit. Duurt ±3 min.
- Proef r1 (28 nov ±20:43, zonder stem, GEZIEN): 636 beelden = 21,2 s op 30 bps, vangnet leeg. Knee: "Hinge placed. Bends 0° to 122°. Cursor on the surface: limb axis from the mesh and centred in the limb." Elbow: "Bends 0° to 135°", 3 delen. `strook-proef-r1.jpg` (12 beelden), `film-proef-r1.json`.
- `proef_gui.py`, `proef_schouder.py`, `proef_schouder-uitslag.txt`: de proeven die lieten zien dat de schouder na Shift + rechtsklik niet lukt.

## Nog te doen
1. Na ja van Daan (#434): de hoofdchat neemt `pro-stl-elevenlabs.mp3` op.
2. Kliks op de stem leggen zoals regisseur-32 (tijden per zin), elleboog-label valt nu net tegen de rand van het paneel: weergave iets naar links.
3. Montage (hook "Got an STL with no rig?" vanaf beeld 1, Poppins-ondertitels, muispijl uit muis.txt, alleen stem en klikjes), controles (ffprobe, geluid_check, synchroon), eerste beeld door de blinde test, keuring Daan.
