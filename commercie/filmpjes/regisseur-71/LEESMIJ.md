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

## Proeven ma 7 dec 21:20 tot 22:05 (GEZIEN, Regisseur, lokaal Blender 5.3.0 met interface, Pro 1.2.16 uit maak_zip.sh betaald, opname 19 en 20)
- Bend-sprong 0 naar 150 gevonden: (1) Preferences > Input > Continuous Grab zet de muis bij een schuif terug naar het beginpunt, dus elke vaste muisplek telde als grote stap; nu `use_mouse_continuous = False` in `opzet()` (losse toets met schuif 0-150: 1,26 graad per 2 px, gelijkmatig). (2) De rust-drift in `stap()` zette de muis elk beeld terug naar het oude anker; `xzet` wist nu het anker.
- Leeg beeld bij de knie: `kijk()` had `clip_start` 0,5 (uit de mm-scènes); alles dichterbij dan 0,5 m viel weg. Nu 0,01 en 1000 (Blender-standaard voor meter).
- Opname 20 (`film-opname20.json`): 61,5 s zonder stem, 1846 beelden, ffprobe 30/1, 0 tijdstempels buiten 1/30 s. Vangnet alleen `bones poging 0` (tweede klik opent hem echt). Knie van opzij: Bend loopt zichtbaar op (1,6 graad per beeld), remt af, stopt op 134,7, daarna rood met "+3° past limit" tot "+15° past limit" (GEZIEN, 8 beelden zelf bekeken). Exploded view echt uit en aan, Export STL echt: 9 nieuwe STL-bestanden.
- Na op20 nog aangepast, niet getoetst: tweede sleepdoel min(stop+12, 149), want de schuif gaat tot 150 en stop+15 haalde hij nooit (7 s vast op 150).

## Proeven ma 7 dec 22:20 tot 22:50 (GEZIEN, Regisseur, nieuwe container: Blender 5.3.0 van download.blender.org, Pro 1.2.16 uit `pro-zip-vast.sh bouw 8facd57 ...` GELIJK, avatar van opengameart)
- Opzet in een lege container: `/home/maker/Documents/VRoid/avatar.blend` maken met `blender -b --factory-startup` (alle objecten weg, opslaan), `.vrm` uit avatarsample_d_0.zip hernoemen naar `AvatarSample_D.glb`, `pip install --target /tmp/pylib mss python-xlib`. Opname duurt ±15 min echte tijd voor ±52 s film (Figure from rig het langst).
- Opname 21 (`film-opname21.json`): 1573 beelden, ffprobe 30/1, 0 tijdstempels buiten 1/30 s, vangnet alleen `bones poging 0` (tweede klik opent hem echt). 8 gewrichten, knie stopt op 134,7, rood tot 147,4, Exploded view uit en aan, 9 nieuwe STL. Contactblad beeld 900 tot 1350 zelf bekeken (31 beelden): onderbeen buigt zichtbaar, rood met "past limit".
- Let op bij nakijken: `ffmpeg -ss` op de .ts zit 1,4 s naast de filmtijd (pts begint op 1,4). Pak beelden met `select=n` op beeldnummer, anders lijkt de knie niet te bewegen.
- op21 te krap: bij dij plus onderbeen met factor 1.15 zwaait het onderbeen boven uit beeld; nu factor 1.7. Eindbeeld Exploded view: figuur klein, nu factor 0.75. Opname 22 met die kaders: 1573 beelden, 30/1, 0 buiten 1/30 s, vangnet alleen `bones poging 0`; knie blijft nu helemaal in beeld bij buigen en rood (GEZIEN, 13 beelden zelf bekeken). Voorleestekst daarna naar de hoofdchat. Zin 31 zegt nu wat de grijze boog is ("The grey arc shows how far it bends", add-on noemt het een protractor).

## Di 8 dec 14:20 tot 15:10 (GEZIEN, Regisseur, nieuwe container, Blender 5.3.0, Pro 1.2.16 uit pro-zip-vast.sh: GELIJK)
- Opname 23 (zonder stem): 1573 beelden, ffprobe 30/1, vangnet alleen `bones poging 0`, knie stop 135,12, rood tot 147,4, 9 nieuwe STL. Maar: de botten van de VRoid-rig stonden als grote grijze wig (wortelbot van de vloer tot de heup) en spijlen over de rok, in bijna elk beeld. Dat was de "grijze waaier" van hiervoor: het is de rig, niet Show bend range.
- Opgelost: `sp.overlay.show_bones = False` in de opzet (alleen weergave, de rig blijft). Opname 24 (`film-opname24.json`): zelfde uitkomst (1573 beelden, 30/1, vangnet alleen `bones poging 0`, 8 gewrichten, 9 STL) en het beeld is schoon (contactblad 32 beelden plus 4 losse beelden zelf bekeken).
- Met stem loopt de tekst na Export nog door (zin 38 tot 41): `avatar_lang.py` draait nu rustig rond de figuur tot het eind van de stem, in plaats van te eindigen op een stilstaand beeld (alleen met CC_TIJDEN, nog niet getoetst).
- Nieuw: `tijden_lang.py` en `monteer_lang.py` (kopie van regisseur-32), workflow `.github/workflows/regisseur-71.yml` (proef met Kokoro via workflow_dispatch, echt vanzelf zodra `lang-elevenlabs.mp3` er staat; Pro-zip uit 8facd57 met GELIJK-toets, nooit in de release; één beeld per zin in `beelden-per-zin.zip`), `thumb.py` en `thumb-a.jpg` (twee echte beelden uit op24), blinde test `organisatie/blindtest/sets/click-joints-pro-yt-lang-vroid.json`, `beschrijving.md` (titel, beschrijving, hoofdstukken: tijden uit `avatar-lang-hoofdstukken.txt` van de echte montage).

## Di 8 dec 15:20 tot 16:10 (GEZIEN, Regisseur): uitslag Kokoro-proef (run 48076716984, release `regisseur-71-proef`)
- Alles groen: 290,3 s (4:50 met Kokoro; Max spreekt meestal trager, GOK), ffprobe 30/1, 8709 beelden, 0 tijdstempels buiten 1/30 s, geluid_check GOED (-16,2 dB, piek -1,3), whisper 41 van 41 zinnen binnen 0,3 s (grootste 0,1 s), vangnet alleen `bones poging 0`, niets te laat. 8 gewrichten, knie stop 135,12, rood tot 147+, 9 STL.
- Zelf bekeken: overzicht (20 beelden), eerste beeld, 8 beelden knie en einde: knie buigt, stopt, rood met "+14° past limit"; Export met "9 STL files" in de balk; camera draait rustig rond tot het eind.
- Fout gevonden: hoofdstuk 1 (zin 1 tot 4, 35 s) stond op een leeg Blender-raster, want importeren begint pas bij zin 5. Eerste beeld was dus een leeg raster. Opgelost in `monteer_lang.py` (`voorproef()`): onder hoofdstuk 1 nu beelden uit dezelfde echte opname (6 s hele figuur vanaf zin 38, dan de knie die buigt en rood wordt uit zin 32 en 33, dan weer de figuur), met label "The result, later in this video". Getoetst met `--beeld` op 0,5/4/12/25/34/36 s uit de proefopname (6 beelden zelf bekeken): klopt, op 36 s weer de echte import met label "1 Import your VRM". Volle montage met voorproef nog niet gedraaid: nieuwe Kokoro-proef aangezet na de push.
- Klein, niet opgelost: in het bend-spoor één beeld terug (134,2 naar 131,6 naar 136,3) vlak voor de stop. In beeld nauwelijks te zien; laten.
- Hoofdstuktijden met Kokoro: 0:00, 0:35, 1:11, 1:40, 2:16, 2:45, 3:23, 4:08, 4:19. Pas in `beschrijving.md` zetten uit de montage op Max.

## Di 8 dec 18:19 tot 18:40 (GEZIEN, Regisseur): uitslag Kokoro-proef 48108494389 (release `regisseur-71-proef`, commit a33401b)
- Groen: 290,1 s, 8703 beelden, ffprobe 30/1, 0 tijdstempels buiten 1/30 s, geluid_check GOED (-16,2 dB, piek -1,2), whisper 41 van 41 binnen 0,3 s (grootste 0,1 s; zin 23 nu 0,05, de 0,81 van de vorige proef was dus meetruis), vangnet alleen `bones poging 0`, laat: geen. lijst_tikken 12 (was 40), 8 gewrichten, knie stop 135,12, rood tot 148,95.
- Zelf bekeken (12 beelden plus overzicht): 182 s "Done: 8 joints", 188 s lijst Figure joints in beeld bij zin 29, 194 en 200 s melding over de nek groot boven in beeld bij zin 30, 204 en 207 s paneel terug in de oude stand met Bend 0.00 boven de ondertitel (de fout van de vorige proef is weg), 214 s Bend 107 en onderbeen omhoog, 220 s rood met "+14° past limit".
- Klein gat: beeld 0 had nog geen ondertitel (zin 1 begint op 0,35 s). Nu staat de hook-vraag vanaf beeld 0 (`Lagen` in monteer_lang.py, ook in de .srt). Getoetst met Lagen op tijden.json van de proef: ondertitel op t=0. Geen nieuwe proef nodig: de echte montage op Max laat het zien.
- Wacht nu alleen nog op de mp3 van Max (ElevenLabs-credits, hoofdchat 17:11). Daarna draait de workflow vanzelf.

## Di 8 dec 19:20 tot 20:25 (GEZIEN, Regisseur): definitieve montage met Kokoro (besluit Thijs 18:23)
- Workflow kreeg `definitief=1`: zelfde keten als de proef (Kokoro am_michael), maar release `regisseur-71` met eerlijke notitie. Run 48128901162 (commit 6843e96): alle controles groen: 290,1 s, ffprobe 30/1, 0 tijdstempels buiten 1/30 s, geluid_check GOED (-16,2 dB, piek -1,2), whisper 41 van 41 binnen 0,3 s (grootste 0,1), vangnet alleen `bones poging 0`, laat: geen.
- Maar de laatste stap faalde: release `regisseur-71` maken gaf HTTP 403 "Resource not accessible by integration". De film is dus nergens bewaard. Vermoeden (GOK): GITHUB_TOKEN mag geen nieuwe tag zetten op een commit die zelf een workflow wijzigt (6843e96 wijzigde alleen de workflow); eerdere releases (regisseur-70) maakte de bot wel. Vanuit deze sessie mag ik geen releases maken (geweigerd).
- Daarom opnieuw gestart vanaf een commit die geen workflow raakt (deze commit). Faalt het weer met 403, dan: in de workflow een terugval toevoegen (upload-artifact, of uploaden naar de bestaande release `regisseur-71-proef` met aangepaste notitie).
- `beschrijving.md` heeft nu "Voice: Kokoro (open-source text-to-speech)." Hoofdstuktijden nog invullen uit `avatar-lang-hoofdstukken.txt` (montage.json) van de geslaagde run; met deze tekst waren ze in de proeven 0:00, 0:35, 1:11, 1:40, 2:16, 2:45, 3:23, 4:08, 4:19 (nog nakijken).
- Lengte 4:50, opdracht zei 5 tot 8 min. Niet opgevuld (Thijs koos deze Kokoro-proef); staat als punt in de keuring.

## Nog te doen (eerst, 8 dec avond)
- Kokoro-proef 48088450701 nagekeken (groen: 290,2 s, 30/1, 0 tijdstempels buiten 1/30 s, geluid GOED, whisper 41 van 41 binnen 0,1 s, vangnet alleen de eerste Bones-klik; voorproef onder hoofdstuk 1 en de hook kloppen, GEZIEN). Twee gaten gevonden:
  1. Zin 29 "the list shows every joint": de lijst (vak Figure joints) stond niet in beeld. Nu scrolt de opname tijdens zin 29 en 30 omlaag tot de rij "Labels" en daarna even ver terug (avatar_lang.py, metingen lijst_tikken en lijst_labels). Nog niet getoetst.
  2. De reden voor de nek (gele melding in de statusbalk) stond maar ±0,25 s in beeld, achter de ondertitel, 20 s voor zin 30. Nu zet monteer_lang.py het laatste echte beeld van die melding groot boven in beeld tijdens zin 30 (melding()). Lokaal getoetst met --beeld op de proef: leesbaar.
  Zin 41 zei "the list always tells you why a joint was skipped": klopt niet (de lijst toont geen redenen, de melding wel). Nu "Pro always tells you why". Beschrijving ook.
- Proef 10 s te kort voor de opdracht (5 tot 8 min): Kokoro 4:50 (GEZIEN, ffprobe 290,2 s). Max meestal trager (GOK); valt Max onder 5:00, dan melden in het issue, niet opvullen.

## Nog te doen (eerst, 8 dec)
- Nieuwe Kokoro-proef met voorproef nakijken (eerste beeld, overgang op 35 s).
- Wachten op de mp3 van Max (`lang-elevenlabs.mp3`, hoofdchat, gevraagd 7 dec 22:51): workflow draait dan vanzelf.
- Na de echte montage: hoofdstuktijden in `beschrijving.md`, 10+ beelden zelf bekijken, Keur-issue voor Daan.

## Nog te doen (eerst, 7 dec, gedaan of vervangen)
- Knie-kader op dij plus onderbeen (`paar("Left hip")` deel B), nu staat de knie tegen de bovenrand.
- De grijze waaier (Show bend range) is groot en grijs bij deze schaal: in de tekst uitleggen ("the grey fan shows the measured bend range") of eerst het oogje uit. Exploded view: delen gaan op deze schaal nauwelijks uit elkaar, nakijken.
- Daarna: volledige proef nakijken (10+ beelden), voorleestekst naar de hoofdchat (stap 2 hieronder).

## Nog te doen (eerst, ouder)
- Bend springt in één beeld van 0 naar 150 (knie_bij_stop 150, op17 en op18): de schuif lijkt de waarde absoluut uit de muisplek te nemen of heel gevoelig te zijn. Uitzoeken (Ctrl voor fijn, of beginnen bij de linkerrand van de schuif), zodat hij zichtbaar tot 135 loopt, stopt en daarna rood wordt.
- Inzoomen op de knie: deel A van de knie is de hele romp (`Body_gesloten_A_A_A`), dus kader alleen op het onderbeen (staat erin, nog niet getoetst). Avatar ook verder in het begin groter.
- Na Make watertight is de gesloten kopie grijs (geen textuur) tot Figure from rig; bij de knie staat een grijze waaier (bend range) met een bolletje: lelijk of uitleggen in de tekst.

## Nog te doen (volgende runs, ouder)
0. Knie: "Bend 0.00" toetsen; klik op het scheenbeen raak maken (punt uit het midden van de zichtbare kant, of eerst inzoomen); `kies Body` raak; kijkrichting na Figure from rig.
1. Pro-deel na Figure from rig repareren: Bend-schuif (sleep vanaf het linkerdeel van de rij "Bend 0.00", y uit OCR), oogje strook (x van het oogje uit de outliner-rij), Exploded view en Export STL (knop staat onder in het paneel: scrollen); avatar groter in beeld (dichterbij zoomen na numpad .). Was: het Pro-deel in `verloop()`: N en tab Click Joints, Fit test: hinge, body klikken, Check mesh, Make watertight, Figure from rig, lijst lezen, linkerknie klikken en Bend slepen tot de stop en rood voorbij, heup, Exploded view, Export STL (exportmap in een eigen map).
2. Volledige proef zonder vangnet, minstens 10 beelden zelf bekijken, dan voorleestekst onderaan `berichten/hoofdchat.md` als `regisseur-71/lang-elevenlabs.mp3`.
3. Workflow `regisseur-71.yml` (zoals regisseur-32: Kokoro-proef, dan vanzelf op de mp3), thumbnail met `thumb.py` uit een echt beeld, blinde test, titel en beschrijving met hoofdstukken en `https://dortus.com/avatar/?utm_source=youtube&utm_medium=avatar&utm_campaign=lang-vroid`, keuring Daan.

- 8 dec 17:45, proef 48098402428 rood op twee punten: (1) lijst-scroll bij zin 29 kon zijn grens nooit halen (paneel houdt onder de lijst op), dus 40 tikken met elk een tesseract-ronde en daarna 40 terug: zin 31 2,08 s te laat en het paneel schoot boven de oude stand uit (GEZIEN, beeld 205 s). Gerepareerd in avatar_lang.py: grens onderrand - 220, stoppen als 'Labels' stilstaat, alleen echte tikken terug, terug beginnen op tijd. Nog niet getoetst. (2) whisper zin 23 -0,81 s (zin 1 tot 40 zijn dezelfde Kokoro-audio als de groene proef ervoor; GOK: whisper-ruis na de korte zin 'Click it.'). Met de mp3 van Max wordt opnieuw gemeten.
- Stem Max wacht op ElevenLabs-credits (hoofdchat 17:11: 3.514 over, 3.624 nodig). Inkorten tot onder 3.514 kost ±110 tekens en maakt de video nog korter dan de 5 min uit de opdracht: niet gedaan.

## Titel (concept)
`VRoid avatar to poseable 3D print in Blender, step by step (VRM to STL)`

## Di 8 dec 21:20 tot 21:40 (GEZIEN, Regisseur): definitieve film staat in release `regisseur-71`
- Run 48140281441 (commit 79aefd3, raakt geen workflow): release `regisseur-71` nu wel gemaakt door de bot. Dat past bij het vermoeden dat de 403 kwam doordat 6843e96 zelf een workflow wijzigde (GOK, niet bewezen).
- Controles (GEZIEN): 290,0 s, 8701 beelden, 1920x1080, ffprobe 30/1, 0 tijdstempels buiten 1/30 s, geluid_check GOED (-16,2 dB, piek -1,3, ook lokaal nagedraaid), whisper 41 van 41 binnen 0,3 s (grootste 0,1), vangnet alleen `bones poging 0`, laat: geen. 8 gewrichten, knie stop 135,12.
- Zelf bekeken, 16 beelden (0 tot 288 s): hook-vraag met ondertitel op beeld 0 boven de voorproef "The result, later in this video"; import op 40 s nog op het lege raster terwijl zin 5 de importer uitlegt (de klik volgt meteen); avatar op ware grootte; paneel met fit test; nekmelding groot bij zin 30; knie rood met "+14° past limit"; Export met "9 STL files" in de statusbalk; prijzen en kitdienst; einde draait rustig rond.
- Klein, niet opgelost, gaat mee naar Daan: bij 262 tot 288 s staat de muispijl op het label "Left knee" (dekt een letter af); geen link of url in beeld aan het eind (de stem zegt "Both links are in the description"); lengte 4:50, opdracht zei 5 tot 8 min.
- Hoofdstuktijden in `beschrijving.md` ingevuld uit `avatar-lang-hoofdstukken.txt`: 0:00, 0:35, 1:11, 1:40, 2:16, 2:45, 3:22, 4:08, 4:19.
- Thumbnail `thumb-a.jpg`: blinde test GESLAAGD (Gemini gemiddeld plek 1, `organisatie/blindtest/uitslag/click-joints-pro-yt-lang-vroid-2026-12-08-1502.md`; Mistral deed niet mee, HTTP 402).
- Volgende: keuring door Daan (Keur-issue). Na een ja: één regel "klaar om te plaatsen" onderaan `berichten/hoofdchat.md`.

## Di 8 dec 22:18 tot 22:40 (Regisseur): keuring Lotte #1241 'nee', één moet-punt
- Moet (gedaan): zin 2 begon met "Yes." op de hook-vraag. Dat belooft dat de print werkt; niet getest. Nu: "In this video I take a VRoid avatar ... to printable parts with joints, step by step, in Blender." ("real" ook weg).
- C5 (gedaan): zin 28 zegt nu ook wat de waarschuwing na Figure from rig is ("The warning is about the thin skirt and frills I mentioned: those bits are left out."). Geen aantal genoemd: dat wisselt per opname (719, 734, 910).
- C3 (gedaan): `tijden_lang.py` STAART 2,4 naar 12,4 s: 10 s extra rustig ronddraaiend eindbeeld voor een YouTube-eindscherm.
- C4 (gedaan): voor het eind-draaien gaat de muis naar de lege hoek linksonder in de weergave, niet meer op het label "Left knee".
- C2 (knie achter in het been, koperfeedback Bram): niet aangeraakt. Wacht op Bram; verandert Pro, dan 3:27 tot 4:13 opnieuw.
- Nieuwe tijdlijn lokaal met Kokoro (GEZIEN): 41 zinnen, film 304,7 s (5:04, nu wel binnen 5 tot 8 min), laatste zin eindigt op 292,3 s. Hoofdstukken 0:00, 0:34, 1:10, 1:39, 2:15, 2:44, 3:27, 4:13, 4:24.
- Nieuwe run met definitief=1 gestart na deze push; uploadt met --clobber in de bestaande release `regisseur-71` (oude film met "Yes." wordt vervangen).

## Wo 9 dec 00:20 tot 01:10 NL (GEZIEN, Regisseur): zin 28 en nakeuring
- Zin 28 zei "The warning is about the thin skirt and frills I mentioned", maar het kaartje met Pro's melding staat pas bij zin 30, en zin 24 noemt alleen de rok (GEZIEN, beeld 183 s oude film). Nu: "Done: 8 joints, in 9 parts. The thinnest bits, like parts of the skirt, are left out."
- Run 48175415393 (tak regisseur-71-zin28, definitief=1): 302,6 s (5:02), 9079 beelden, 1920x1080, ffprobe 30/1, 0 tijdstempels buiten 1/30 s, geluid_check GOED (-16,5 dB, piek -1,3, ook lokaal), whisper 41 van 41 binnen 0,3 s (grootste 0,08), vangnet alleen `bones poging 0`, laat: geen. Hoofdstukken nu 0:00, 0:34, 1:10, 1:39, 2:15, 2:44, 3:25, 4:11, 4:22 (beschrijving.md bijgewerkt).
- Zelf bekeken: 12 beelden (0 tot 298 s) plus beelden rond zin 28. Nakeuring door aparte keurder in de run: akkoord ja (`commercie/filmpjes/keuring/2026-12-09-avatar-lang-nakeuring.md`). Kan: "always" in zin 41, "doesn 't" in de ondertitel.
- C2 (knie, koperfeedback Bram) staat nog open: verandert Pro, dan 3:25 tot 4:11 opnieuw.
