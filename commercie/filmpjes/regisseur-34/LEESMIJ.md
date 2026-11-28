# Regisseur 34: Short Click Joints Pro "STL zonder rig" (staand 1080x1920)

Stand za 28 nov 2026 ±20:45 NL.
- `voorlees.md`: versie 2 (knie en elleboog), keuring Daan #434. Versie 1 (schouder) klopt niet: zie de STAND daar en Bram #435.
- `pro_stl.py`: echte opname, motor van `regisseur-33/cuts9.py` (klok 1/30 s, echte X-muis, toetsen en kliks met XTest, scherm met mss). Pro-zip van main (`producten/blender-gewrichten/e2e/maak_zip.sh betaald`), Knight-STL (Quaternius, CC0, `e2e/gids_stl_bron.py`) met de gewone STL-import, oranje, Exploded view uit. In beeld: draaien naar voren, klik op het been, echte Shift + rechtsklik op de knie, Knee, muis naar het paneel, klik op de arm, Shift + rechtsklik op de elleboog, Elbow, rondkijken.
  `xvfb-run -a --server-args="-screen 0 1080x1920x24 -noreset" blender --gpu-backend opengl -p 0 0 1080 1920 start.blend --python pro_stl.py -- <map> /tmp/click_joints_betaald.zip <figure.stl>` met `CJ_EL_X=60`, `LIBGL_ALWAYS_SOFTWARE=1`, `CJ_PYLIB` (mss, python-xlib), eigen `BLENDER_USER_RESOURCES` met het welkomstvenster uit. Duurt ±3 min.
- Proef r1 (28 nov ±20:43, zonder stem, GEZIEN): 636 beelden = 21,2 s op 30 bps, vangnet leeg. Knee: "Hinge placed. Bends 0° to 122°. Cursor on the surface: limb axis from the mesh and centred in the limb." Elbow: "Bends 0° to 135°", 3 delen. `strook-proef-r1.jpg` (12 beelden), `film-proef-r1.json`.
- `proef_gui.py`, `proef_schouder.py`, `proef_schouder-uitslag.txt`: de proeven die lieten zien dat de schouder na Shift + rechtsklik niet lukt.

## Keten op de stem (28 nov ±22:15 NL)
- `tijden34.py`: knipt `pro-stl-elevenlabs.mp3` (STEM_MP3) per zin met `stem/splits.py`, legt de 8 zinnen van "Versie 2" op vaste pauzes (0,35 s), schrijft `tijden.json` (via `regisseur-32/tijden_lang.py`).
- `pro_stl.py` met `CJ_TIJDEN`: elke echte klik wacht op zijn zin; vóór zin 6 schuift de hand de weergave met Shift + middelste knop (Daan #434: het elleboog-label staat nu heel in beeld); bij zin 7 wijst de muis "Fit test: hinge" aan; nieuwe delen krijgen meteen de kleur (geen grijze beelden na Knee).
- `monteer34.py`: montage van regisseur-32 staand, hook "Got an STL with no rig?" groot bovenin tot het eind van zin 2, Poppins-ondertitels, alleen stem en klikjes.
- Workflow `.github/workflows/regisseur-34.yml`: draait vanzelf zodra de mp3 op main staat; `proef=1` toetst de keten met Kokoro (nooit voor keuring), release `regisseur-34-proef`.
- Proef run 46187021487 (GEZIEN): 29,8 s, 894 beelden op 30 bps, 0 tijdstempels buiten 1/30 s, geluid_check GOED (-16,1 dB, piek -1,4 dB), 8 van 8 zinnen binnen 0,3 s (grootste 0,08 s), 5 echte kliks elk binnen hun zin, vangnet leeg.

## Nog te doen
1. De hoofdchat neemt `pro-stl-elevenlabs.mp3` op (Daan ja #434, gemeld in hoofdchat.md 28 nov 21:50).
2. Dan: uitkomst van workflow regisseur-34 nakijken (beelden zelf), eerste beeld door de blinde test, keuring Daan, wachtrij vóór di 1 dec.
