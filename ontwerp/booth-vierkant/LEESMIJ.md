# BOOTH-vierkant Click Joints (issue #817)

Daan (#778): BOOTH-beeld pas na een blindtest tegen BOOTH-buren. Geen nieuwe render: de geslaagde Blendkit-vierkanten (`producten/blender-gewrichten/winkel/blendkit/`), plus een variant met één Japanse regel.

- `beelden/booth-pro-vierkant-en-300x300.jpg`, `beelden/booth-vierkant-en-300x300.jpg`: Blendkit-vierkant verkleind tot de lijstmaat van BOOTH (300x300, GEZIEN in de zoekpagina).
- `beelden/booth-pro-vierkant-jp-r2-*`: plus "リグから可動フィギュアへ" (van rig naar beweegbare figuur), pillen in één rij. Maken: `python3 ontwerp/booth-vierkant/bron/vierkant_pro_jp.py ontwerp/booth-vierkant/beelden r2`.
- `beelden/booth-vierkant-jp-r2-*`: plus "関節をワンクリックで" (gewrichten in één klik). Maken: `python3 ontwerp/booth-vierkant/bron/vierkant_jp.py ontwerp/booth-vierkant/beelden r2`.
- Lettertype Japans: Noto Sans CJK JP Bold (SIL OFL). Figuren: Human Base Meshes (CC0) en de robot van Dortus, zie de bronscripts.

Sets: `organisatie/blindtest/sets/click-joints-pro-booth-vierkant.json` en `click-joints-booth-vierkant.json`, tegen Pose to Print en twee populaire Blender-add-ons op BOOTH (wensenlijsten GEZIEN met curl, 3 dec).

## Click Cuts (issue #903, 5 dec)
- `beelden/cuts-booth-1200x1200.jpg` (en `-300x300.jpg`, de lijstmaat): het paard voor en na uit dezelfde Blender-render als het GESLAAGDE Gumroad-vierkant (`ontwerp/cuts-hoofdbeeld/beelden/paard-render.jpg`; Horse Statue 01, Poly Haven, CC0; gesneden door de echte knop Split to fit, 12 stukken, 48 pennen, GEZIEN in `paard.json`). Kop "モデルをベッドに / 収まるパーツへ分割" uit de BOOTH-titel (`producten/blender-splitser/winkel/plak-booth-cuts.md`), labels in het Japans. Maken: `python3 ontwerp/booth-vierkant/bron/vierkant_cuts_jp.py ontwerp/booth-vierkant/beelden def`.
- Set: `organisatie/blindtest/sets/click-cuts-booth-vierkant.json`, tegen de steunengenerator (enige andere Blender-printtool in de categorie), Pose to Print en Mochi Fitter.

## Click Cuts cosplayzwaard JP (issue #1159, di 8 dec 2026)
- `beelden/cuts-booth-zwaard-1200x1200.jpg` (en `-300x300.jpg`, de lijstmaat): dezelfde echte render als het gekeurde zwaard-vierkant (`ontwerp/cuts-prop`, Daan ja #1034): zwaard 1030 mm, zelf gemaakt, gesneden door de echte knop Split to fit (zip van main, Blender 5.3.0 bpy): 5 stukken, alle groen, 5 pennen (GEZIEN, `beelden/cuts-booth-zwaard.json`). Kop "大きな小道具を / 収まるパーツへ分割" (grote props in passende delen; tweede regel gelijk aan de BOOTH-titel), regel "コスプレの剣も、プリンターのベッドに収まるパーツへ。ピンとパーツ番号付き。". Renders, geen foto van een print.
- Maken: render zoals in `ontwerp/cuts-prop/LEESMIJ.md` (vierkant en sv), dan `python3 ontwerp/booth-vierkant/bron/tekst_zwaard_jp.py vierkant.png vierkant.json beelden/cuts-booth-zwaard-1200x1200.jpg vierkant <canvas-fonts> producten/blender-splitser/merk/icoon.svg sv.png`, en verkleinen naar 300x300 (LANCZOS).
- Op 300 px oogt het paard-vierkant zwaarder (groter voorwerp); dit beeld is voor wie props maakt. Blinde test beslist of het plek 1 wordt of plek 2: set `organisatie/blindtest/sets/click-cuts-booth-zwaard-vierkant.json`.
