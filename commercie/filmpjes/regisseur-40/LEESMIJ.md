# Regisseur 40: Short gratis Click Joints, "Free in Blender: Get Extensions > Click Joints" (#580)

Lokaal opgenomen in een cloudsessie (ma 30 nov 2026 ±01:20 tot 02:15 NL): Blender 5.3.0 met interface onder Xvfb 1080x1920, schoon gebruikersprofiel zonder add-ons. De opname installeert Click Joints zelf, online, via Edit > Preferences > Get Extensions (extensions.blender.org, versie 0.1.1, archive sha256 d1643ba5..., GEZIEN in film.json: `versie [0, 1, 1]`).

- `robot_prep40.py` (niet in beeld): de robot van Dortus (`../studio/figuur_robot.py`, eigen werk) als één gesloten mesh met kleuren per vlak, met Make watertight van de gratis 0.1.1, rig weg, als `robot220.blend` (220 mm hoog).
- `gratis40.py`: motor van `regisseur-34/pro_stl.py` (klok 1/30 s, echte X-muis, kliks en toetsen met XTest, scherm met mss). Eén sessie, twee delen:
  - A: Edit, Preferences, Get Extensions, klik in het zoekveld, typ "click joints", Enter, Install op de rij van Click Joints (alleen die rij: zonder treffer stopt het script), wacht tot de add-on echt geladen is.
  - knip (valt weg in de montage): venster Preferences dicht, zijbalk open op het tabblad Click Joints.
  - B: robot groot van voren, klik op het been, Shift + middelste knop schuift de knie naar het midden, Ctrl + middelste knop zoomt in, klik Place joint, muis naar "Bends ±20°", Bend-schuif slepen tot 25 (rood "+5° past limit"), draai.
- `montage40.py`: B eerst (hook), dan A, dan 2,5 s eindbeeld "Click Joints / FREE in Blender / Get Extensions > Click Joints / Edit > Preferences > Get Extensions". Geen prijs, geen link. Tekst, muispijl en muziek als regisseur-39 (Deep Urban, Mixkit 623, vanaf 175,9 s).
  `python3 montage40.py <opnamemap> 623.mp3 175.9 <uit.mp4> poppins` en `python3 montage40.py --eerste <opnamemap> eerste-beeld-r1.jpg poppins`
- Aanroep opname: `xvfb-run -a --server-args="-screen 0 1080x1920x24 -noreset" blender --gpu-backend opengl -p 0 0 1080 1920 start.blend --python gratis40.py -- <map> - robot220.blend` met `LIBGL_ALWAYS_SOFTWARE=1`, `CJ_PYLIB` (mss, python-xlib), `CJ_MID_Z=110` en een leeg `BLENDER_USER_*` (anders laadt Blender add-ons van een vorige proef). Duurt ±7 min.

## Eerlijk over de opname
- In Blender 5.3 staat Get Extensions niet los in het menu Edit: de echte weg is Edit > Preferences > Get Extensions. Zo staat het in beeld en op het eindbeeld.
- Online toegang stond vooraf aan (op een echte pc één keer "Allow Online Access").
- Het venster Preferences heeft onder Xvfb geen vensterbeheer en opent half buiten beeld; het script zet het met Xlib op een vaste plek (alleen plaats en maat, zoals een vensterbeheer doet). Blender tekent zelf de inhoud.
- De 3D-cursor staat bij het begin van B al midden in de knie en de as staat op "3D cursor". Reden: Shift + rechtsklik zet de cursor op de huid, en daar is het voor een kogel te dun ("Too thin here for a ball joint", GEZIEN in proef 3 en in `proef_hoek`). Dus toont de film geen Shift + rechtsklik, alleen de ene klik op Place joint. Gat voor Bram: de gratis versie mist een manier om de cursor met één klik midden in een lid te zetten (Pro heeft Knee/Elbow).
- Uitkomst in de opname (GEZIEN, film.json): 2 delen, passing groen ("Good fit"), kogel 13 mm, "Bends ±20°", Wall 1.65 mm, Clearance 0.20 mm (measured); vangnet leeg.
- De muiswijzer is in de montage op de echte plek getekend (mss neemt hem niet op). Nergens staat dat wij printten of dat iets klikt.

## Proeven
1. Zoekveld gemist en zonder treffer een verkeerde Install geklikt (nu: alleen de rij van Click Joints). 2. Rij gevonden maar in het zoekveld. 3. Knight-STL: Place joint "Too thin". 4. Oude voorkeuren laadden een add-on van proef 1. 5. Robot, alles goed, maar begin B klein en schuin. 6. Begin groot, maar de draai gooide de robot 2 s in een vreemde stand en 25,4 s. 7. Zonder draai, deel A korter.
