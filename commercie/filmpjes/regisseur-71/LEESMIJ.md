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

## Proeven ma 7 dec avond (GEZIEN, Regisseur 18:20 tot 19:00)
- Kijkrichting 200 graden: eerst stond ze met de rug naar ons (VRM kijkt naar +Y). Numpad . kadert haar nu (opname 9).
- Opname 10 (`film-opname10.json`, tot Figure from rig): 1067 beelden, 30/1. Alles met echte kliks, vangnet alleen de eerste Bones-klik: N, tab Click Joints (OCR op de gedraaide tabstrook), Fit test: hinge (10 nieuwe delen), Body geklikt, Check mesh, Make watertight (Body_gesloten), Figure from rig: 8 gewrichten (ellebogen en knieën Hinge 0–135°, schouders Ball ±20°, heupen Hinge 0–60°).
- Met venster zegt Pro bij de nek: "no clean spot for a neck ball (the neck is short or sits inside the head)" en 734 losse stukjes (zonder venster eerder een andere reden). Zin 30 is daarop aangepast; zin 19 zegt nu ook dat je de strook met het oogje verbergt.
- Opname 12 (`film-opname12.json`, alles): 1685 beelden, 30/1. Na Figure from rig ging het mis: vangnet strook verbergen (OCR vond "Fit test" in de outliner niet), onderbeen, knie (Bend bleef 0,0: de sleep begon naast de schuif), exploded, export (geen bestand). Opname 11 hing: n² in de lijst boven de voet, opgelost.
- Zijbalk slepen naar 440 lukt niet (blijft 362) en kost ±9 s film: weghalen of anders slepen.
- De strook staat voor haar benen (Pro zet hem achter alles in +Y, wij kijken van +Y).

## Proeven ma 7 dec 19:20 tot 20:00 (GEZIEN, Regisseur, lokaal Blender 5.3.0 met interface, Pro 1.2.16 GELIJK)
- Opname 15 (1628 beelden, ffprobe 30/1): strook nu echt met het oogje verborgen (OCR op de outliner 2x vergroot, `ocr(..., groot=2)`; terugval rij onder "Armature"), Exploded view echt uit en weer aan (staat standaard AAN: `eigenschappen.py` default=True, dus zin 36 aangepast), Export STL echt geklikt (knop onderaan: omlaag scrollen): 9 STL-bestanden in `click_joints/` naast de .blend. Zijbalk-sleep weg (bleef 362, kostte 9 s).
- Vangnet nog: `kies Body`, `onderbeen` (klik op het scheenbeen mist), `knie` (OCR vond "Flip bend" (op14, zette Flip bend aan!) en daarna "Bends 0° to 135°" (op15); nu zoekt hij "Bend 0.00", nog NIET getoetst).
- `kader()` had een minimum van 40 (mm-scènes); deze scène is in meter, dat gaf een leeg beeld (op14). Nu 0,04.
- Na Figure from rig ziet het beeld de figuur van achteren (as-kruis gedraaid): nog uitzoeken waarom (kader zonder rot hoort de kijkrichting te houden).

## Proeven ma 7 dec 20:20 tot 21:00 (GEZIEN, Regisseur, lokaal Blender 5.3.0 met interface, Pro 1.2.16 GELIJK, opname 16 tot 18)
- `raak_punt(ob)`: straal vanaf het oog door een punt op het object, het eerste geraakte object moet dat object zijn. Daarmee zijn `kies Body` en `onderbeen` nu echte kliks zonder vangnet (op16, op17, op18).
- Strook: tesseract hier leest "Fit test" in de outliner als "ficces"; nu een lijstje varianten. op17 en op18: oogje echt geklikt, geen vangnet.
- `bend_rij()`: zoekt precies het woord "bend", niet na "flip", niet "bends", niet "bend up/to"; scrollt omlaag als hij er niet staat. op17 en op18: echte sleep, knie rood met "past limit" (GEZIEN), geen vangnet "knie".
- Knie nu van opzij (orbit naar 290 graden): van voren zag je de buiging niet (op17). op18: onderbeen buigt zichtbaar.
- Export: "export" in het vangnet was vals (de bestanden van een vorige proef stonden er al, log zegt "9 STL files"); nu op wijzigingstijd, nog niet getoetst.
- Vangnet op18: alleen `bones poging 0` (eerste klik klapt niet open, tweede wel) en de valse `export`. 47,6 s zonder stem, ffprobe 30/1.

## Nog te doen (eerst)
- Bend springt in één beeld van 0 naar 150 (knie_bij_stop 150, op17 en op18): de schuif lijkt de waarde absoluut uit de muisplek te nemen of heel gevoelig te zijn. Uitzoeken (Ctrl voor fijn, of beginnen bij de linkerrand van de schuif), zodat hij zichtbaar tot 135 loopt, stopt en daarna rood wordt.
- Inzoomen op de knie: deel A van de knie is de hele romp (`Body_gesloten_A_A_A`), dus kader alleen op het onderbeen (staat erin, nog niet getoetst). Avatar ook verder in het begin groter.
- Na Make watertight is de gesloten kopie grijs (geen textuur) tot Figure from rig; bij de knie staat een grijze waaier (bend range) met een bolletje: lelijk of uitleggen in de tekst.

## Nog te doen (volgende runs, ouder)
0. Knie: "Bend 0.00" toetsen; klik op het scheenbeen raak maken (punt uit het midden van de zichtbare kant, of eerst inzoomen); `kies Body` raak; kijkrichting na Figure from rig.
1. Pro-deel na Figure from rig repareren: Bend-schuif (sleep vanaf het linkerdeel van de rij "Bend 0.00", y uit OCR), oogje strook (x van het oogje uit de outliner-rij), Exploded view en Export STL (knop staat onder in het paneel: scrollen); avatar groter in beeld (dichterbij zoomen na numpad .). Was: het Pro-deel in `verloop()`: N en tab Click Joints, Fit test: hinge, body klikken, Check mesh, Make watertight, Figure from rig, lijst lezen, linkerknie klikken en Bend slepen tot de stop en rood voorbij, heup, Exploded view, Export STL (exportmap in een eigen map).
2. Volledige proef zonder vangnet, minstens 10 beelden zelf bekijken, dan voorleestekst onderaan `berichten/hoofdchat.md` als `regisseur-71/lang-elevenlabs.mp3`.
3. Workflow `regisseur-71.yml` (zoals regisseur-32: Kokoro-proef, dan vanzelf op de mp3), thumbnail met `thumb.py` uit een echt beeld, blinde test, titel en beschrijving met hoofdstukken en `https://dortus.com/avatar/?utm_source=youtube&utm_medium=avatar&utm_campaign=lang-vroid`, keuring Daan.

## Titel (concept)
`VRoid avatar to poseable 3D print in Blender, step by step (VRM to STL)`
