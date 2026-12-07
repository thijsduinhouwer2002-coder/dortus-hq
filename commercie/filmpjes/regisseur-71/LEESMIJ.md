# Regisseur 71: lange YouTube-video "VRoid avatar to poseable 3D print, step by step" (#1075)

Liggend 1920x1080, 30 bps, doel 5 tot 8 min, stem Max (ElevenLabs, via de hoofdchat). Click Joints Pro 1.2.16 (zip uit commit 8facd57, `winkel/pro-zip-vast.sh bouw ...`: GELIJK aan de geteste zip). Avatar AvatarSample_D (CC0, opengameart, `.vrm` hernoemd naar `.glb`, niet in de repo). Stand ma 7 dec 2026 ±18:00 NL.

## Werkwijze: stem eerst, beeld volgt (zoals regisseur-32)
1. `voorlees.md`: 41 zinnen in 9 hoofdstukken, bron per zin. Nog NIET naar de hoofdchat: eerst één volledige proefopname met precies deze stappen, dan pas inspreken (anders twee keer opnemen).
2. Later `tijden_lang.py` (van regisseur-32) maakt `tijden.json` uit de mp3; `avatar_lang.py` met `CC_TIJDEN` laat elke klik op zijn zin wachten; `monteer_lang.py` (van regisseur-32) legt stem, ondertitels, hoofdstuklabels en klikjes eronder.

## Wat er is
- `avatar_lang.py`: echte opname, gebouwd op `regisseur-32/cuts_lang.py` (klok van 1/30 s per beeld, echte X-muis en kliks, OCR). Nieuw: `lijkt()` (OCR mag lange woorden iets anders lezen), `wacht_ocr`, `klik_op`, `typ`, `toets_combi`, en `CJ_STOP=<deel>` om een proef eerder te stoppen. Bestandsvenster als groot vak (`filebrowser_display_type = "SCREEN"`), want een los venster viel onder Xvfb half buiten beeld. Solid met `TEXTURE`: de avatar in haar eigen kleuren.
- `neem_op.sh <map> <pro.zip> [tijden.json]`: start Xvfb 1920x1080 en Blender 5.3.0 met interface op `/home/maker/Documents/VRoid/avatar.blend` (leeg, zonder welkomstvenster), zodat het importvenster in die map opent.

## Proeven ma 7 dec (GEZIEN)
- Zonder venster (Blender 5.3.0, Pro 1.2.16, Temperance, S 0.2):
  - schaal toegepast (Ctrl A): Make watertight 2,0 s; Figure from rig: "8 joints. 719 loose bits thinner than the voxel left out (a thin skirt or frill ...). Skipped: Neck (the cut lost part of the model here, place it by hand)", 9 delen; lijst ellebogen en knieën Hinge 0–135°, schouders Ball ±20°, heupen Hinge 0–60°. Met en zonder 180 graden draaien hetzelfde, dus niet draaien.
  - schaal niet toegepast: 6 gewrichten, rechterknie weg ("the cut lost part of the model here"). Dus Ctrl A > All Transforms hoort in de film.
  - Pro noemt de figuur na S 0.2 319,6 mm; paneel: Body, Face en Hair001 op dezelfde rig.
- Met venster (opname 6 en 7): File > Import > glTF 2.0 met de echte muis, bestand gekozen, "Bones & Skin" open (eerste klik klapt hem niet open, tweede wel; staat als poging in film.json), Bone Dir op Temperance, Import, avatar in beeld in eigen kleuren, S 0.2 Enter. Ctrl A-menu opende, maar de OCR koos een woord buiten het menu (vangnet "toepassen"): nu zoekt hij alleen rond de muis. Opname 8 (18:00): Ctrl A > All Transforms echt geklikt, schaal toegepast, vangnet alleen de eerste Bones-klik; 545 beelden, 30/1. Home kaderde camera en lamp mee (avatar een stipje): nu numpad . (View Selected), nog niet getoetst.

## Nog te doen (volgende runs)
1. Proef tot "schaal" zonder vangnet, dan het Pro-deel in `verloop()`: N en tab Click Joints, Fit test: hinge, body klikken, Check mesh, Make watertight, Figure from rig, lijst lezen, linkerknie klikken en Bend slepen tot de stop en rood voorbij, heup, Exploded view, Export STL (exportmap in een eigen map).
2. Volledige proef zonder vangnet, minstens 10 beelden zelf bekijken, dan voorleestekst onderaan `berichten/hoofdchat.md` als `regisseur-71/lang-elevenlabs.mp3`.
3. Workflow `regisseur-71.yml` (zoals regisseur-32: Kokoro-proef, dan vanzelf op de mp3), thumbnail met `thumb.py` uit een echt beeld, blinde test, titel en beschrijving met hoofdstukken en `https://dortus.com/avatar/?utm_source=youtube&utm_medium=avatar&utm_campaign=lang-vroid`, keuring Daan.

## Titel (concept)
`VRoid avatar to poseable 3D print in Blender, step by step (VRM to STL)`
