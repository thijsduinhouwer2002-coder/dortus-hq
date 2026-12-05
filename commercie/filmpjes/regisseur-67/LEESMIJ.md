# Regisseur 67: Pro-Short "Your VRoid avatar as a poseable figure?" (#864), r6 na keuring Daan #912 (za 5 dec), naar keuring

## Stand r6 (za 5 dec ±12:00 NL), na keuring Daan #912
- Moet 2: nieuwe opname (`neem_op.sh`, nu met `CJ_DX4=-160`): de laatste draai eindigt van opzij (draai_eind -94,2), zodat de naar voren gestoken armen en de naar achter gebogen linkerknie lezen en de heupnaad niet frontaal staat. Hook uit het allerlaatste beeld (`eerste-beeld-r6.jpg`). Metingen gelijk: 8 gewrichten, 9 delen, knie stop 135,08, rood 150, pose 0 botsingen, vangnet leeg (GEZIEN, `film.json`, `opname.log.gz`).
- Moet 3: de lijst-stilstand (16,2 tot 25 s) is vier korte stukken (`plan67t.json`): lijst 1,7 s; figuur met gele ring om schouder, ellebogen, heup en knie op het woord van Max plus het vak in de lijst (2,9 s; woordtijden faster-whisper: shoulders 18,10, elbows 18,78, hips 19,50, knees 20,00); lijst met vak om de 8 rijen 1,9 s; zoom op hoofd en romp als één deel met ring bij de nek 2,3 s. `montage67s.py` kreeg een eigen plan als 5e argument en `ringen` (cirkel of vak op filmtijd).
- Eigen controle (GEZIEN): 43,30 s, 1299 beelden 30/1, 0 afwijkende stappen; geluid_check GOED (-16,3 dB, piek -1,3 dB); 18 beelden zelf bekeken.
- Moet 1: r6 bovenaan de blinde-testset; uitslag volgt na de push.
- Nog niet gedaan (Kan): eindbeeld met groter figuur.

## Stand r5 stemversie (za 5 dec ±10:45 NL)
- Stem: `../stem/avatar67-elevenlabs.mp3` (Max, ElevenLabs Eleven v4, voorleestekst versie 3, 42,8 s; geleverd door de hoofdchat).
- Opnieuw opgenomen (de ruwe r4-opname stond niet in de repo), zelfde `neem_op.sh`, echte Blender 5.3.0 met interface onder Xvfb, echte muis (xdotool), Pro 1.2.15 van main: 8 gewrichten, nek overgeslagen ("8 joints. Skipped: Neck"), knie stop 135,08, rood 150, pose 0 botsingen, vangnet leeg (GEZIEN, `opname.log.gz`, `film.json`).
- Montage `montage67s.py` met `plan67s.json`: beeld volgt de stem; waar een zin langer is dan het stuk, blijft het beeld staan op een rustig moment (geen muis, niets beweegt in Blender) met een langzame zoom. Ondertitels op de woordtijden van faster-whisper small.en. Geluid: alleen de stem, loudnorm -14 LUFS.
- Eindbeeld `eindbeeld67s.jpg` (`eindbeeld67s.py`): nette kaart uit het echte laatste beeld in plaats van de uitsnede (die gaf losse stukjes), labels Shoulder ball, Elbow hinge, Hip hinge, Knee hinge; $19 GEZIEN op de live pagina met curl.
- Eigen controle (GEZIEN): 43,30 s, 1299 beelden 30/1, 0 afwijkende stappen (ffprobe), geluid_check GOED (-16,3 dB, piek -1,3 dB), 27 beelden zelf bekeken. Eerste beeld `eerste-beeld-r5.jpg`, staat bovenaan de blinde-testset.
- Film: `marketing/wachtrij/yt-short-pro-avatar-geluid.mp4` met kaart `yt-short-pro-avatar.md` (een GitHub-release maken mag deze sessie niet: HTTP 403, zelfde route als regisseur-66).

## Eerdere kop: Regisseur 67: Pro-Short "Your VRoid avatar as a poseable figure?" (#864, vr 4 dec 2026), CONCEPT r4, WACHT OP DE STEM

Issue #864 (hoofdlijn Thijs 4 dec): van VRoid-avatar naar beweegbare printfiguur. Avatar AvatarSample_D (CC0, https://opengameart.org/sites/default/files/avatarsample_d_0.zip, `.vrm` hernoemd naar `.glb`, niet in de repo).

## Stand r4 (za 5 dec ±03:45 NL)
- Opnieuw opgenomen met **Pro 1.2.15 van main** (`PRO_VERSIE=1.2.15 bash producten/blender-gewrichten/e2e/maak_zip.sh betaald`, verder `neem_op.sh` ongewijzigd): **8 gewrichten** (schouders, ellebogen, heupen 0 tot 60, knieën 0 tot 135), **9 delen**, nek overgeslagen, knie stopt op 135,08, rood tot 150, pose 0 botsingen, vangnet leeg (GEZIEN, `opname.log.gz`).
- Ondertitels in `plan67.json` aangepast ("9 separate parts", "8 joints in one go: shoulders, elbows, hips, knees"). Voorleestekst versie 2 (zin 4 tot 6) in `voorlees67.md`.
- Eigen controle concept r4 (muziek, `/tmp`): 21,20 s, 636 beelden 30/1, 0 afwijkende stappen, geluid_check GOED (-13,4 dB, piek -1,5 dB), 18 beelden zelf bekeken. Eerste beeld `eerste-beeld-r4.jpg` (zelfde hook als r2, nu met groene heupbanden).
- Deze versie past alleen bij een live Pro 1.2.15. Plaatsen pas als 1.2.15 op Gumroad staat.

## Stand r3 (vr 4 dec ±21:40 NL)
- **Ogen opgelost:** `figuur_vroid._ogen` leest nu per laag (oogwit, iris, glans, huid, lijn, wimpers, wenkbrauw) het plaatje zelf op het punt dat het dichtst bij elk vlak van de gesloten mesh ligt; de bovenste laag die daar niet doorzichtig is, wint. Vlakken die eerst een doorzichtig stuk van een laag pakten, worden huid (weg: de donkere vlek op het voorhoofd). Iris kleurt naar het plaatje (mediaan). Mond niet: dat plaatje bevat ook de open monden. Uit te zetten met `CJ_VROID_OGEN=0`.
- Opnieuw opgenomen (echte Blender 5.3.0 met interface, Xvfb, echte muis, Pro van main): 6 gewrichten, pose 0 botsingen, vangnet leeg (GEZIEN, `opname.log.gz`).
- Eigen controle concept r3 (muziek, nog geen stem, `/tmp`): 21,20 s, 636 beelden 30/1, 0 afwijkende stappen, geluid_check GOED (-13,4 dB, piek -1,5 dB), 16 beelden zelf bekeken plus het gezicht uitvergroot. Nieuw eerste beeld `eerste-beeld-r3.jpg`.
- Blinde test r2 (eerste beeld zonder ogen): GESLAAGD, Gemini gemiddeld plek 1,0 (`organisatie/blindtest/uitslag/click-joints-pro-short-avatar-2026-12-04-2119.md`). r3 staat erbij in de set, draait na deze push.
- Wacht nog op: de mp3 van Max (`commercie/filmpjes/stem/avatar67-elevenlabs.mp3`, tekst in `voorlees67.md` en in #864). Daarna: plan rekken naar 30 tot 40 s op de stem, ondertitels op de stem, Exploded view korter, keuring.

## Stand r2 (vr 4 dec ±21:00 NL)
Opnieuw opgenomen met **Pro 1.2.14 van main zonder kniegrens** (`CJ_VROID_KNIEGRENS=0`, nu standaard in `neem_op.sh`): de knie buigt naar achter en stopt op 135,08 graden, rood tot 150 (GEZIEN, opname 2, 3 en 4). Lijst: "Left knee · Hinge · 0–135° · preset" (niet meer "from rig"). 6 gewrichten, 7 delen, vangnet leeg, pose 0 botsingen.
Opgelost uit de lijst hieronder: 1 en 2 (knie), 4 (eigen eindbeeld `eindbeeld67.jpg` met `eindbeeld67.py`: echte avatar uit de opname, Shoulder ball, Elbow hinge, Knee hinge), 7 (laatste draai `CJ_DX3=170`, `CJ_DX4=40` (nieuw in verloop8): eindigt schuin van voren, gezicht in beeld), 8 (cavity uit voor vroid en glad tot 35 graden in `figuur_vroid.kleuren`: geen strepen meer), 9 (label en rode pil staan nu los), 10 deels (linkerelleboog 75 graden, zichtbaar gebogen; schouders blijven ±20 graden, dat is de grens van Pro).
Eigen controle concept r2 (`/tmp`, niet in de repo): 21,20 s, 636 beelden 30/1, 0 afwijkende stappen, geluid_check GOED (-13,4 dB, piek -1,5 dB), 26 beelden zelf bekeken, eerste groot (`eerste-beeld-r2.jpg`).
Nog open:
- Stem: voorleestekst `voorlees67.md` staat voor de hoofdchat in een reactie op #864 (berichten/hoofdchat.md zit boven de omvanggrens); met `avatar67-elevenlabs.mp3` het plan rekken naar 30 tot 40 s (elk stuk zo lang als zijn zin) en de ondertitels op de stem zetten.
- Ogen: zien er leeg uit (huidkleur met donkere rand). De iris valt weg bij Make watertight en de kleur per dichtstbijzijnd vlak pakt het gezicht; "eyewhite" donker maken hielp niet (opname 4). Probeer: vlakken binnen de oogkassen kleuren op afstand tot de oude EyeIris-mesh in plaats van dichtstbijzijnd vlak.
- Exploded view: nog maar een paar mm; de tekst "7 separate parts" leunt op de kleuren per deel. Stuk korter maken bij de stemversie.
- Blinde test: set `organisatie/blindtest/sets/click-joints-pro-short-avatar.json` (draait na de push).

## Waarom r1 nog niet naar Daan
**De knieën van een VRoid-avatar buigen in Pro naar voren** (GEZIEN in twee echte opnames, 4 dec ±18:30 en ±18:45). Ook nadat de avatar 180 graden gedraaid is (kijkt dan naar -Y, zoals Blenders vooraanzicht). Oorzaak (GOK): knie zonder grens uit de rig neemt de buigkant uit de rol van het bot, en die is bij Bone Dir Temperance willekeurig. Gemeld aan Bram in issue #872 (4 dec ±18:50). Een Short die laat zien dat het werkt terwijl een koper met dezelfde avatar knieën naar voren krijgt, is niet eerlijk. Dus: dit concept wacht op die reparatie in een uitgebrachte Pro.

Om de rest van de film nu al goed te krijgen zet de lader tijdelijk een kniegrens 0 tot 135 graden in de rig (`CJ_VROID_KNIEGRENS=1`, Limit Rotation, lokaal X). Pro leest die (grens_x) en buigt dan naar achter; in de lijst staat dan "Left knee · Hinge · 0–135° · from rig". Na de reparatie: opnieuw opnemen met `CJ_VROID_KNIEGRENS=0`, verder alles gelijk.

## Opname (GEZIEN)
Echte Blender 5.3.0 met interface onder Xvfb 1080x1920, echte muis (xdotool), beeld voor beeld op 1/30 s (`regisseur-30b/proces8.py`), Click Joints Pro van main.
- `neem_op.sh`: CJ_FIGUUR=vroid (nieuw: `studio/figuur_vroid.py`, haakje in `studio/figuur_laden.py`): glTF-import Bone Dir Temperance, 180 graden om Z, alles 300 mm hoog, één mesh, Make watertight van Pro (open randen 15091 naar 0), rig als Armature-modifier. Kleuren na Figure from rig per dichtstbijzijnd vlak van de mesh van vóór Make watertight (huid, haar, wit shirt, donkere schoenen).
- Nieuw in `regisseur-30b/verloop8.py` (standaard ongewijzigd): CJ_MIDDEN_Z, CJ_ZICHT, CJ8_KLIK_MEDIAAN (klikpunt op het onderbeen = mediaan van de punten boven de voet), tak "vroid" voor de kleuren. Nieuwe pose "avatar" in `regisseur-29/poses7.py`.
- Uitslag Figure from rig: 6 gewrichten (ellebogen, knieën, schouders), 7 delen; nek en heupen overgeslagen. De rok valt weg bij Make watertight (dunne stof).
- Eerdere opnames: 1 (kijkt naar +Y, knie naar voren), 2 (gedraaid, knie nog naar voren), 3 en 4 (kniegrens, maar de echte klik op het rechteronderbeen raakte het linkerbeen dat ervoor staat; vangnet 'onderbeen'), 5 met de linkerknie.

## Montage
`python3 montage67.py <opnamemap> 623.mp3 uit.mp4 ../regisseur-62/eindbeeld62.jpg` met `plan67.json` (muziek https://assets.mixkit.co/music/623/623.mp3 met curl). Vorm van de best lopende Pro-Shorts (±20 s, muziek, geen stem). Stukken: hook met de gekleurde avatar in pose, echte klik Figure from rig, Exploded view, lijst met de 6 gewrichten, knie tot de stop en rood voorbij, kleur en pose, Fit test-zin, eindbeeld $19 met dortus.com/yt.

## Nog te doen voor keuring
1. Pro buigt de knie zonder grens naar achter, uitgebracht (Bram).
2. Opnieuw opnemen zonder kniegrens; lijst en kniestuk zelf bekijken.
3. Exploded view gaat bij deze avatar maar een paar mm uit elkaar: een langere of andere hoek kiezen, of het stuk korter.
4. Eindbeeld: het gekeurde beeld noemt Neck ball en Hip ball; bij deze avatar zijn die er niet. Eigen eindbeeld met de avatar (labels Shoulder ball, Elbow hinge, Knee hinge).
5. Eerste beeld door de blinde test.
6. Issue vroeg 30 tot 45 s met de stem van Max: voorleestekst pas leveren als de beelden vastliggen, anders neemt de hoofdchat twee keer op.

## Eigen controle concept (opname 5, GEZIEN)
Film `/tmp/concept67.mp4` (niet in de repo): 21,20 s, 636 beelden 30/1, 0 stappen buiten 1/30 s, geluid_check GOED (-13,4 dB, piek -1,5 dB), vangnet leeg (alle kliks echt: Figure from rig, Exploded view aan en uit, linkeronderbeen, Bend-schuif tot 134,9 graden en rood tot 150 met 7 vlakken). 16 beelden zelf bekeken, eerste groot (`eerste-beeld-concept.jpg`).
Oordeel: nog niet aanbieden. Zou iemand die scrolt stoppen? Nee:
7. Eerste beeld staat van achteren (avatar met de rug naar de kijker): hook-moment kiezen waar haar gezicht te zien is, of de laatste draai korter.
8. Lichte strepen over benen en shirt (randen van de lage-polymesh in solid met cavity): cavity uit voor de vroid-tak of smooth shading op de delen.
9. Kniestuk: het label "Left knee 0–135°" valt over de rode pil "+15° past limit": weergave iets anders schuiven (CJ_PAN) of inzoomen zodat beide heel zijn.
10. Pose: armen staan nog bijna in T-houding (schouders mogen maar ±20 graden); elleboog duidelijker buigen.
