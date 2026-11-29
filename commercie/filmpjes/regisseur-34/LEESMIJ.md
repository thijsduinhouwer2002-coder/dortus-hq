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

## Zonder stem (29 nov ±04:40 NL, hoofdmanager 03:45 in #457)
De mp3 van Max blijft een rem, dus deze Short gaat eerst zonder stem, tekst in beeld zoals de Fit test-Short (regisseur-35).
- `stil34.py`: vaste tijdlijn (tijden.json in dezelfde vorm als tijden34.py), ±2 s leestijd per kaart; `pro_stl.py` wacht er met CJ_TIJDEN op.
- `pro_stl.py`: nieuw met `CJ_UITEEN=1` een echte klik op Exploded view in stap 8 (je ziet het onderbeen los met het scharnier); `use_mouse_continuous = False` (anders werkt een sleep op een getalschuif niet onder Xvfb); een stap 9 (sleep op de schuif Bend) staat erin maar uit: bij een figuur draait Bend het hele lijf (gemeld aan Bram).
- `montage34stil.py`: kopie van regisseur-35/montage35.py; kaarten bovenin (onderin staan Knee en Elbow), hook vol vanaf beeld 1, eerste beeld van de Beeldmaker optioneel (`-` = geen).
- Workflow `.github/workflows/regisseur-34-stil.yml`: zelfde keten in Actions, release `regisseur-34-stil`; met env `EERSTE=<pad>` komt het geslaagde eerste beeld vooraan.
- r3 (29 nov ±06:45, Daan #486): `zoom_hand` zoomt echt in met Ctrl + middelste knop. Blender (Dolly) schuift de afstand recht met de muis, dus 1/breedte loopt recht met y: een proefstukje van 30 px meet de helling, dan één zachte glijbeweging naar 80 % en een bijsturing (raakt 390/313/330 px precies). Eerst schuift de hand het gewricht naar het midden (zoomen gaat naar het midden; anders schiet het gewricht uit beeld of zoom je door de figuur heen). Exploded view schuin van voren, ingezoomd, 5,5 s stil. `marketing/wachtrij/2026-12-02-yt-short-pro-stl-stil.mp4` (31,2 s), `film-stil-r3.json`, `strook-stil-r3.jpg`, `opname-stil-r3.log.gz`. Let op bij lokaal proberen: maak `BLENDER_USER_CONFIG` elke keer leeg, Blender bewaart voorkeuren. Lokaal:
  `python3 stil34.py T; CJ_UITEEN=1 CJ_TIJDEN=T/tijden.json CJ_EL_X=60 xvfb-run ... pro_stl.py -- O pro.zip figure.stl; python3 montage34stil.py O 623.mp3 175.9 uit.mp4 poppins - T/tijden.json`
