# Regisseur 44: hook-variant b van de TikTok van 1 dec (issue #704)

Wat: dezelfde film als v8c (Click Joints Pro, van rig naar figuur), met een nieuw begin volgens patroon 2 uit `marketing/hooks-onderzoek.md` (eindresultaat eerst, dan "this is how") en de 4 punten van de hoofdchat in #704.

- Opname: echt, opnieuw opgenomen op 1 dec ±01:30 NL in deze sessie: Blender 5.3.0 met interface onder Xvfb 1080x1920, Pro van main, `regisseur-30b/proces8.py` (zelfde verloop als v8c), echte muis met xdotool, beeld voor beeld 30 bps. Alleen `CJ_DX3=40`: de laatste draai is korter, zodat het gekleurde figuur in pose van voren en van opzij in beeld komt. Commando: `neem_op.sh`; log `opname-hook-b.log.gz`; delen `film-hook-b.json` (vangnet leeg).
- Montage: `hook_v8c.py` met `plan.json`. Begin (2,6 s): het gekleurde figuur van voren, dat gaat poseren, ingezoomd. Dan klik op Figure from rig, delen in kleur, knie met eindstop, rood voorbij de stop, telkens ingezoomd op wat telt. Tekst wisselt per moment. Slot: de studio-render uit v8c (5,5 s, al gekeurd).
- Nu: stille versie met de muziek van v8c (Mixkit, al gekeurd). Met stem: voorleestekst in `stem.txt`; zodra `tiktok-rig-hook-b-elevenlabs.mp3` hier staat, opnieuw opnemen (`neem_op.sh`, ±7 min) en `python3 hook_v8c.py /tmp/opn <v8c.mp4> uit.mp4 tiktok-rig-hook-b-elevenlabs.mp3`, daarna de tijden in plan.json op de zinnen zetten.
- Controle (GEZIEN 1 dec): 15,37 s, 461 beelden, 30/1, 0 tijdstempels buiten 1/30 s, geluid_check GOED (gemiddeld -13,5 dB, piek -2,5 dB). mpdecimate laat 43 bijna gelijke beelden vallen: dat zijn echte rustmomenten (muis staat stil voor de klik en naast de schuif), de gekeurde v8c heeft er 47.
- Blinde test: set `blindtest-set-hook-b.json` staat klaar; na 09:00 NL naar `organisatie/blindtest/sets/` (Gemini-quotum, zie #711).

## Ronde 2 (b2), 1 dec ±02:35 NL, na Daan nee 7,5 (#718)
- Opnieuw echt opgenomen (Blender 5.3.0, Pro van main, `neem_op.sh`), nu met `CJ_N_KLEUR=1`: bij het begin van de kleur drukt de muis in de weergave de echte toets N, de zijbalk gaat dicht. De hook (kleur en pose) staat zo zonder paneel in beeld: geen tekst over knoppen, geen 'No joint yet', geen map. Werkmap is `/home/maker/Documents/Prints/robot` (geen /tmp meer in de statusregel).
- Hook begint 0,35 s later in de pose (van_plus 1,85, 2,3 s), zodat de draai eerder in beeld komt.
- Shot 'Every joint gets a hinge or a ball': uitsnede 1000 breed, het hele figuur van kop tot voet in beeld (was 760, afgesneden).
- Tekst in de Blender-shots kleiner (76) en links van het paneel (midden x 370), en lager dan de kop: 'Figure from rig' ligt niet meer over het hoofd.
- Controle (GEZIEN): 14,73 s, 442 beelden, 30/1, 0 tijdstempels buiten 1/30 s, geluid_check GOED (-13,4 dB, piek -2,5 dB), vangnet leeg, 0 botsingen in de pose; mpdecimate 37 bijna gelijke beelden (rust voor de klik). 14 beelden in `strook-hook-b2.jpg` en het eerste beeld groot bekeken.
- Blinde test: `blindtest-set-hook-b2.json`, na 09:00 NL naar `organisatie/blindtest/sets/`.

## Ronde 3 (b3) en variant c, 1 dec ±03:35 NL (nieuwe sessie, opnieuw echt opgenomen)
- Opname: `neem_op.sh` ongewijzigd (Blender 5.3.0 van download.blender.org, Pro-zip van main met `e2e/maak_zip.sh betaald`), 406 beelden 30/1, vangnet leeg, knie: stop 119,96°, rood 135,9° (13 vlakken), pose 0 botsingen (log `opname-hook-b3-c.log.gz`, delen `film-hook-b3-c.json`). Eén opname voor b3 en c.
- Montage: `hook_v8c.py` leest nu het plan uit `PLAN` (standaard plan.json): `PLAN=plan-b3.json` en `PLAN=plan-c.json`.
- **b3** = b2 (Daan ja 8 #721) met zijn kan-punt: het tweede stuk stopt 0,5 s eerder, zodat de uitzoom naar het paneel met 'No joint yet' (rond 9,1 s in b2) weg is. 14,23 s, 427 beelden, 0 tijdstempels buiten 1/30 s, geluid_check GOED (-13,4 dB, piek -2,5 dB). Vervangt `tiktok-rig-hook-b2.mp4`. Strook `strook-hook-b3.jpg`.
- **c** = hook-variant voor de knie-Short (lcUBuWMaJ_A, 1.316 weergaven), patroon 3 uit `marketing/hooks-onderzoek.md`: beeld 0 is de knie die al buigt, ingezoomd, met de vraag "How far can your printed knee bend?"; op 1,2 s gaat hij voorbij de stop en wordt rood ("+16° past limit", "Too far? Red shows where parts hit"). Dan "Check before you print: Figure from rig", "Every joint gets a hinge or a ball", het gekleurde figuur in pose ("Then pose your figure") en de studio-render uit v8c. 13,63 s, 409 beelden, 30/1, 0 tijdstempels buiten 1/30 s, geluid_check GOED (-13,5 dB, piek -2,5 dB). Strook `strook-hook-c.jpg`, eerste beeld groot bekeken.
- Stem c (voor Max): `stem-c.txt`, bestandsnaam `tiktok-knie-hook-c-elevenlabs.mp3`.
- Blinde test: `blindtest-set-hook-b3.json` en `blindtest-set-hook-c.json`, na 09:00 NL naar `organisatie/blindtest/sets/` (Gemini-quotum).

## Ronde 2 van c (c2), 1 dec ±04:33 NL, na Daan nee 7 (#724)
- Opnieuw echt opgenomen in een nieuwe sessie (`neem_op_c2.sh`: Blender 5.3.0, Pro-zip van main, echte muis; 406 beelden 30/1, vangnet leeg; knie stop 119,96°, rood 135,9° met 13 vlakken, pose 0 botsingen).
- M1 knie van opzij: nu de rechterknie (`CJ8_KNIE="Right knee"`) en na Exploded view sleept de muis 20 px in plaats van -300 (`CJ_DX2=20`), dus de weergave blijft ±80 graden gedraaid ten opzichte van voren: het onderbeen klapt zichtbaar naar achteren, de groene en rode boog staan naast het been. `CJ_DX3=-280` houdt de draai bij de kleur ongeveer gelijk aan c (2 beelden met een muis links buiten het scherm, xdotool sloeg die over; niet te zien).
- M2 'No joint yet': stuk 2 is nu alleen de weergave (uitsnede x 0 tot 687, het paneel begint op 687), dus geen paneel in de hele film tot de N-toets het dichtdoet. De klik op Figure from rig zelf is daardoor niet te zien; de muis gaat naar rechts uit beeld en de robot valt in delen.
- M3 meshnaam: het mesh heet nu Robot (`CJ_NAAM=Robot`, nieuwe regel in `regisseur-30b/verloop8.py`, alleen met die variabele). Pro noemt de delen dan Robot_A_A..., maar het paneel is nergens meer in beeld.
- Hook begint op het moment dat de muis de Bend-schuif pakt (knie plus 0,95 s): het been buigt al in beeld 1. Tekst in stuk 2 onder het figuur (niet over het hoofd).
- Controle (GEZIEN): 13,57 s, 407 beelden, 30/1, 0 tijdstempels buiten 1/30 s, geluid_check GOED (-13,5 dB, piek -2,5 dB). 20 beelden bekeken, eerste beeld groot. Strook `strook-hook-c2.jpg` (0; 0,7; 1,5; 3; 6; 10 s). Vervangt `tiktok-knie-hook-c.mp4`.
- Blinde test: `blindtest-set-hook-c2.json`, na 09:00 NL naar `organisatie/blindtest/sets/`.

## Variant d, 1 dec ±05:30 NL (nieuwe sessie, opnieuw echt opgenomen)
- Opname: `neem_op.sh` ongewijzigd (Blender 5.3.0 van download.blender.org, Pro-zip van main, echte muis; 406 beelden 30/1, vangnet leeg, knie stop 119,96°, rood 135,9°, pose 0 botsingen; log `opname-hook-d.log.gz`, delen `film-hook-d.json`).
- **d** = hook-variant voor de TikTok van 1 dec (rig naar figuur), patroon 1 uit `marketing/hooks-onderzoek.md` ("Stop doing X by hand"), plan `plan-d.json`. Beeld 0 is de robot 0,3 s na de klik op Figure from rig: al in gekleurde delen, de weergave draait vanaf beeld 2 en de delen gaan uit elkaar (Exploded view). Tekst "Stop cutting joints by hand" (0 tot 1,25 s), dan "Every joint gets a hinge or a ball". Dan de knie met eindstop en rood voorbij de stop, het hele figuur in beeld (uitsnede 720 breed, alleen een smalle rand paneel), tekst onder het figuur, "Too far?" valt samen met het eerste rood. Dan het gekleurde figuur in pose en de studio-render uit v8c. Alles in de volgorde van de opname. Kleuren blijven tot de tekst weg is (kan Daan #727).
- Controle (GEZIEN): 12,90 s, 387 beelden, 30/1, 0 tijdstempels buiten 1/30 s, geluid_check GOED (-13,5 dB, piek -2,5 dB). 20 beelden bekeken, eerste beeld groot. Strook `strook-hook-d.jpg` (0; 0,7; 1,5; 3; 6; 10 s).
- Stem d (voor Max): `stem-d.txt`, bestandsnaam `tiktok-rig-hook-d-elevenlabs.mp3`.
- Blinde test: `blindtest-set-hook-d.json`, na 09:00 NL naar `organisatie/blindtest/sets/` (Gemini-quotum).

## Ronde 2 van d (d2), 1 dec ±06:35 NL, na Daan nee 7 (#728)
- Opnieuw echt opgenomen in een nieuwe sessie: `neem_op.sh` ongewijzigd (Blender 5.3.0, Pro-zip van main, echte muis; 406 beelden 30/1, vangnet leeg, knie stop 119,96°, rood 135,9°, pose 0 botsingen; delen `film-hook-d2.json`).
- M1 (verhaal loopt terug): het grijze knie-stuk is eruit. Een lijn: klik, delen in kleur die uit elkaar gaan, dan meteen het gekleurde figuur (zelfde oranje en blauw als de studio-render) dat gaat lopen, dan de studio-render. Twee looks, de tweede is de eindlook.
- M2 (knie van voren): vervalt, er staat geen knie meer in d2. De knie van opzij zit al in c2 (#727).
- M3 (paneelrand): stuk 2 is uitgesneden op x 70 tot 930 van de weergave na de echte toets N: geen werkbalk links, geen assenkruis of knoppen rechts, geen kopregel boven (zelf nagekeken op ware maat, beelden 66, 95, 140, 160).
- Kan: tekst in de hook op y 1450 (was 1560). 'Right hip ±30°' staat er nog in (komt van Pro zelf in de opname).
- Plan `plan-d2.json`. Controle (GEZIEN): 10,87 s, 326 beelden, 30/1, 0 tijdstempels buiten 1/30 s, geluid_check GOED (-13,5 dB, piek -2,5 dB); mpdecimate 29 bijna gelijke beelden (rust in de studio-render). Strook `strook-hook-d2.jpg`, eerste beeld groot bekeken. Vervangt `tiktok-rig-hook-d.mp4`.
- Stem d2 (voor Max): `stem-d2.txt`, bestandsnaam `tiktok-rig-hook-d2-elevenlabs.mp3`.
- Blinde test: `blindtest-set-hook-d2.json`, na 09:00 NL naar `organisatie/blindtest/sets/`.

## Variant e, 1 dec ±09:35 NL (nieuwe opname, nieuw verloop)
- **e** = hook-variant voor de scharnier-Short met eindstop 115° (WqgDSDL5twg, 1.516 weergaven), patroon 3 uit `marketing/hooks-onderzoek.md` (vraag aan de kijker met het getal, beweging in beeld 0).
- Opname: echt, in deze sessie, nieuw verloop `verloop_e.py` (via `proces_e.py`, dat `regisseur-30b/proces8.py` laadt met dit verloop erachter); commando `neem_op_e.sh` (±2 min). Blender 5.3.0 van download.blender.org, Pro-zip van main (`e2e/maak_zip.sh betaald`), UI-schaal 1,6, 3D-weergave over het hele venster (Ctrl+Space, met kop en paneel). Een houten been (vorm uit `e2e/scherm_pro.py`) staat rechtop, de 3D-cursor op de knie; de echte muis klikt in het paneel op de knop "115°" onder "Or a hinge that bends up to:", klikt het onderbeen aan en sleept de echte Bend-schuif tot vlak onder de stop (houdt bijna 1 s stil, wit, geen rood), dan voorbij (rood van de add-on, "+14° past limit") en terug. Gemeten (GEZIEN, film.json): stand 115, bereik 114,96°, op de stop 114,4°, rood 128,7° (7 vlakken), vangnet leeg.
- Eerste opname-ronde: op de stop stond "+1° past limit" (de schuif ging 0,3° voorbij); nu remt de muis de laatste 14° af en stopt op 1,2° onder de stop.
- Montage: `hook_v8c.py` met `PLAN=plan-e.json`: hook 3,8 s (knie buigt al, "Want a knee that stops at 115°?", "It bends to 115° and stops there", "Past the stop? Red shows where it hits"), dan de klik op 115° in het paneel (2,5 s), dan terug naar 0 met "Print the Fit test strip first: every printer is different" (2,2 s) en de studio-render uit v8c (5,5 s).
- Controle (GEZIEN): 13,97 s, 419 beelden, 30/1, 0 tijdstempels buiten 1/30 s, geluid_check GOED (-13,5 dB, piek -2,5 dB); mpdecimate 60 bijna gelijke beelden (rust op de stop, op het rood en in de studio-render). 12 beelden in `strook-hook-e.jpg`, eerste beeld groot bekeken.
- Stem e (voor Max): `stem-e.txt`, bestandsnaam `tiktok-knie115-hook-e-elevenlabs.mp3`.
- Blinde test: `organisatie/blindtest/sets/tiktok-hook-e.json`.

## Ronde 2 van e (e2), 1 dec ±10:50 NL, na Daan nee 7 (#736)
- Opnieuw echt opgenomen in een nieuwe sessie: `neem_op_e.sh` ongewijzigd (Blender 5.3.0, Pro-zip van main, echte muis; 359 beelden, stand 115, stop 114,96°, op de stop 114,4°, rood 128,7° met 7 vlakken, vangnet leeg; `film-hook-e2.json`, log `opname-hook-e2.log.gz`).
- Montage `PLAN=plan-e2.json`; `hook_v8c.py` kan nu een korte rand om een knop tekenen (`markering`) en een donkere band achter de tekst (`band`).
- M1: stuk "One click on 115°" is ingezoomd op het paneel (uitsnede 480 breed, naar 440 op de klik): de knoppen 90°/115°/135° vullen ±80% van de breedte, de muis gaat zichtbaar naar 115°, gele rand van 0,8 tot 1,45 s op de echte klik, daarna "Hinge placed, Bends 0° to 115°" van de add-on in beeld. Geen been, geen werkbalk.
- M2: het label "Bends 0° to 115°" in de weergave (boven het been, schermregel ±210) valt in elk shot helemaal buiten de uitsnede; in het paneel staat de regel helemaal in beeld.
- M3: stuk "Print the Fit test strip first" blijft dichtbij op het been (zelfde uitsnede als de hook, langzaam 628 naar 600), begint 0,25 s later zodat er geen rood meer in staat; geen sprong naar het brede venster. Tekst bovenin zoals in de hook.
- Controle (GEZIEN): 13,27 s, 398 beelden, 30/1, 0 tijdstempels buiten 1/30 s, geluid_check GOED (-13,5 dB, piek -2,5 dB). Eerste beeld gelijk aan e (gemiddeld verschil 0,28), dus de blinde test blijft gelden. 16 beelden in `strook-hook-e2.jpg`, het klikmoment groot bekeken.

## Variant f, 1 dec ±11:45 NL (nieuwe sessie, opnieuw echt opgenomen)
- **f** = tweede hook-variant voor de scharnier-Short met eindstop 115° (WqgDSDL5twg), patroon 1 uit `marketing/hooks-onderzoek.md` ("Stop doing X by hand", hier "Stop guessing"). e2 is Daan ja 8 (#742).
- Opname: `neem_op_e.sh` ongewijzigd (Blender 5.3.0, Pro-zip van main, echte muis; 359 beelden, stand 115, stop 114,96°, op de stop 114,4°, rood 128,7° met 7 vlakken, vangnet leeg). Schermindeling gelijk aan e2.
- Montage `PLAN=plan-f.json`. Tekst per moment: "Stop guessing how far / your printed knee bends" (beeld 0, knie buigt al), "This one stops / right at 115°", "Past the stop? / Red shows where it hits", dan de echte klik op 115° met "Set the stop / with one click", dan "Print the Fit test strip first" en de studio-render uit v8c.
- Kan-punten Daan #742 verwerkt in `hook_v8c.py`: `pijl_schaal` (muispijl 2x groter), band `"breed"` over de hele breedte en dicht (geen "Diameter / Clearance" meer erdoorheen), `muis_tot` (geen muispijl in het Fit test-stuk).
- Controle (GEZIEN): 13,23 s, 397 beelden, 30/1, 0 tijdstempels buiten 1/30 s, geluid_check GOED (-13,5 dB, piek -2,5 dB). 16 beelden in `strook-hook-f.jpg`, eerste beeld en klikmoment groot bekeken.
- Stem f (voor Max): `stem-f.txt`. Blinde test: `organisatie/blindtest/sets/tiktok-hook-f.json`.

## Variant g, 1 dec ±12:45 NL (nieuwe sessie, opnieuw echt opgenomen)
- **g** = derde hook-variant voor de knie-Short (lcUBuWMaJ_A, 1.260 weergaven na ±48 uur, GEZIEN in `organisatie/meten/wat-werkt.md`), patroon 2 uit `marketing/hooks-onderzoek.md` (eindresultaat eerst, dan hoe), met een vraag aan de kijker.
- Opname: `neem_op_c2.sh` ongewijzigd (Blender 5.3.0 van download.blender.org, Pro-zip van main met `e2e/maak_zip.sh betaald`, echte muis; 406 beelden 30/1, vangnet leeg; rechterknie stop 119,96°, rood 135,9° met 13 vlakken, pose g_zwaai_achter_loop met 0 botsingen).
- Montage `PLAN=plan-g.json`. Beeld 0: het gekleurde figuur in loop-pose met gebogen knie, "Want knees that bend / like this?" (1,28 s). Dan "Here's how: one click, / Figure from rig" en "Every joint gets / a hinge or a ball" (alleen de weergave zoals c2: geen paneel, geen 'No joint yet'). Dan de rechterknie van opzij tot de stop ("The knee stops / at 120°", label van de add-on "Right knee 0–120°") en voorbij de stop rood ("+16° past limit"). Dan de studio-render uit v8c met "Print the Fit test strip first: / every printer is different" over de eerste 3 s (rustig beeld, vóór de eigen tekst van de render).
- `hook_v8c.py`: nieuw `render_tekst` in het plan (tekst over het begin van de studio-render); oude plannen bouwen gelijk.
- Eerste proef had de hook op het rechtop staande figuur (knie recht bij "like this?"): hook begint nu 1,15 s na het begin van de pose. Tweede proef had aan het eind van het knie-stuk een leeg beeld (weergave draait weg): knie-stuk 0,4 s korter.
- Controle (GEZIEN): 12,87 s, 386 beelden, 30/1, 0 tijdstempels buiten 1/30 s, geluid_check GOED (-13,5 dB, piek -2,5 dB). 16 beelden in `strook-hook-g.jpg`, eerste beeld groot bekeken.
- Stem g (voor Max): `stem-g.txt`. Blinde test: `organisatie/blindtest/sets/tiktok-hook-g.json`.

## Hernoemd 3 dec ±20:25 NL (issue #820)
- e2, f en g heten nu `tiktok-knie115-hook-e2-geluid.mp4`, `tiktok-knie115-hook-f-geluid.mp4` en `tiktok-knie-hook-g-geluid.mp4` (REGELS: video alleen uit `-geluid.mp4`). Zelfde beeld en geluid. Opnieuw gecontroleerd (GEZIEN): 398 / 397 / 386 beelden, 30/1, 0 tijdstempels buiten 1/30 s, geluid_check GOED (-13,5 dB, piek -2,5 dB), 15 beelden bekeken.
- Geen stem in deze drie: alleen de muziek van v8c. Het geluid is in de eerste 10 s bit voor bit gelijk bij alle drie, terwijl hun hooks verschillen. Daarom isAigc false op de -v2-kaarten in `marketing/wachtrij/`.
