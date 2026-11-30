# Regisseur 42: Short gratis Click Cuts Lite, "Too big for your bed?" (#611)

Lokaal opgenomen in een cloudsessie (ma 30 nov 2026 ±07:20 tot 08:30 NL): Blender 5.3.0 met interface onder Xvfb 1080x1920, schoon gebruikersprofiel zonder add-ons. De opname installeert Click Cuts Lite 1.0.0 zelf, uit de gekeurde zip `producten/blender-splitser/lite/uitgave/click_cuts_lite-1.0.0.zip` (sha256 1f420c0a..., GEZIEN), via Edit > Preferences > Get Extensions > menu (pijltje rechtsboven) > Install from Disk. Lite staat nog niet op extensions.blender.org (curl 30 nov 07:25: 404, GEZIEN), dus kan "zoeken en Install" nog niet echt.

- `cutslite42.py`: motor van `regisseur-41/stl41.py` (klok 1/30 s, echte X-muis, kliks en toetsen met XTest, scherm met mss), paard en rood kader van `regisseur-39/split39.py`. Eén sessie, twee delen:
  - A: Edit, Preferences, Get Extensions, menu, Install from Disk, de bestandskiezer opent in de map van het .blend met alleen de zip, klik op de zip, Install from Disk, wacht tot Lite echt geladen is (film.json `versie [1, 0, 0]`).
  - knip (valt weg in de montage): Preferences dicht, zijbalk open op het tabblad Cut.
  - B: paard (Horse Statue 01, Poly Haven, CC0, 330 mm hoog) steekt boven het rode kader van het bed uit (256 mm, 12 buisjes: een object in de scène van de gebruiker, geen functie van Lite), kleine draai met de middelste knop, klik op het paard, het paneel zegt "Not watertight: 90 open edges", klik Make watertight copy, Add cut (oranje vlak dwars op de langste kant), Cut with pins, uitslag "2 parts, 3 pins of 5 mm / Clearance 0.20 mm per side". Dan klik op deel 2 en verplaatsen met het toetsenbord (G X -240 Enter, G Z -165 Enter), Shift + middelste knop schuift beide delen in beeld, wiel zoomt uit, kleine draai.
- `montage42.py`: B eerst (hook), dan A, dan 2,5 s eindbeeld "Click Cuts Lite / FREE in Blender / Get Extensions > Click Cuts Lite / Edit > Preferences > Get Extensions". Geen prijs, geen link. Tekst, muispijl en muziek als regisseur-41 (Deep Urban, Mixkit 623, vanaf 175,9 s).
- Aanroep opname: `xvfb-run -a --server-args="-screen 0 1080x1920x24 -noreset" blender --gpu-backend opengl -p 0 0 1080 1920 <werk>/start.blend --python cutslite42.py -- <map> - <modelmap>` met `LIBGL_ALWAYS_SOFTWARE=1`, `CJ_PYLIB` (mss, python-xlib), lege `BLENDER_USER_*`, `CC_HOOGTE=330`, `CC_DRAAI=90`; `<werk>` bevat alleen `start.blend` (fabrieksstand) en de zip. Duurt ±6 min.
  `python3 montage42.py <map> 623.mp3 175.9 <uit.mp4> poppins` en `python3 montage42.py --eerste <map> eerste-beeld-r1.jpg poppins`

## Eerlijk over de opname
- De installatie in beeld is Install from Disk met de zip, niet zoeken op Extensions (Lite staat daar nog niet). Plaatsen pas als Lite live staat; het eindbeeld noemt dan de weg die kijkers echt gebruiken.
- Online toegang stond vooraf aan. De vensters Preferences en de bestandskiezer zet het script op een vaste plek (onder Xvfb is er geen vensterbeheer); de zijbalk van de bestandskiezer staat dicht (anders stonden de schijfnamen van de cloudmachine in beeld). De muiswijzer is in de montage op de echte plek getekend (mss neemt hem niet op).
- Elk deel past in 256 mm (GEZIEN, film.json `deel_mm`: 222,6 x 161,7 x 164,7 en 203,1 x 89,7 x 164,7). De montage stopt als een deel groter is.
- De uitslag zegt ook "no safe spot for a pin ... Glue this joint" voor één plek: dat staat gewoon in beeld.
- Nergens staat dat wij printten of dat iets klikt.

## Proeven
1. Paard 360 mm: 266,7 mm lang, past niet in 256, en "Not watertight: 90 open edges". 2. Paard 330 mm, installatie goed, Cut with pins weigerde (gaten), weergave links en schuin. 3. Make watertight copy erbij, 2 delen, maar de draai sprong: de rustige hand bleef op een oude plek staan, dus drukte de middelste knop 560 px van de muis (opgelost in `xzet`). 4. (afgebroken) 5. Draai goed, deel 2 verplaatst maar links uit beeld. 6. Echte schuif en meer uitzoomen.

## Controle (GEZIEN, opname 8)
ffprobe 1080x1920, 30/1, 777 beelden, 25,9 s, 0 tijdstempels buiten 1/30 s; geluid_check GOED (-13,4 dB, piek -2,1 dB); vangnet leeg; 26 beelden in `strook.jpg` en 3 groot bekeken. 7. Deel 2 te ver en kader onder de zijbalk. 8. G X -240, eerst uitzoomen dan schuiven: beide delen heel in beeld (deze versie).
