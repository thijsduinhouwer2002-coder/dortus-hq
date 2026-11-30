# Short Click Cuts: Test fit first (zonder stem)

- status: ingepland (YouTube Studio, vr 4 dec 12:00 (bestand zonder eindbeeld, de gekeurde versie); hoofdchat 30 nov ±21:00). Was: groen, klaar om te plaatsen (Daan ja 8 in #480 na nee 7 in #469; eerste beeld Daan ja 8 in #464). Zelfde film uit workflow regisseur-35, release `regisseur-35`
- kanaal: yt-short
- soort: video
- product: click-cuts
- issue: #457
- bestand: `marketing/wachtrij/2026-12-01-yt-short-cuts-fittest.mp4` (1080x1920, 30/1, 612 beelden, 20,40 s, GEZIEN met ffprobe)
- plaatsen: datum in de bestandsnaam is een voorstel, de hoofdchat kiest (doel #457: vóór ma 30 nov 20:00 NL klaar). Past bij het gratis testblok op Printables en Thingiverse
- eerste beeld (0,5 s): het beeld van de Beeldmaker, `ontwerp/cuts-short-fittest/beelden/short-fittest-r1-1080x1920.jpg` (echte Blender-renders), blinde test GESLAAGD Gemini 1,5 (`organisatie/blindtest/uitslag/click-cuts-short-fittest-2026-11-29-0045.md`, GEZIEN), Daan keurt dat beeld in #464
- beeld daarna: echte schermopname van Blender 5.3.0 met interface onder Xvfb 1080x1920, Click Cuts van main (`producten/blender-splitser/e2e/maak_zip.sh`), Horse Statue 01 van Poly Haven (CC0). Werkwijze als de Draw cut-Short (`commercie/filmpjes/regisseur-35/fittest.py`, motor van regisseur-33): beeld voor beeld op een klok van 1/30 s, echte X-muis, echte kliks en echte toetsen (XTest), scherm gepakt met mss. In beeld: paard steekt ver boven het gele kader van de A1 uit, draai met de middelste knop, klik op het paard, Split to fit (12 delen, alle 12 groen, 48 pennen), More settings, Make fit test (blok 68 x 17,1 x 8,3 mm met spelingen 0,15 / 0,20 / 0,25 / 0,30 mm en 4 pennen), draai naar boven, klik op het blok, Shift + klik op de pennen, N (zijbalk weg, het venster krijgt de hele breedte), numpad / (lokale weergave), numpad 1 en vier keer numpad 8 (kantelen), numpad . (blok en pennen in beeld), twee tikken met het wiel op het blok, muis langs de vier getallen, N (zijbalk terug), Export fit test (STL), rondkijken. In de weergave staat holte-schaduw (cavity) sterker, zodat de gegraveerde getallen leesbaar zijn. Alles GEZIEN in `commercie/filmpjes/regisseur-35/film.json`; vangnet leeg (elke klik raakte echt)
- Eerlijk over de opname: de printer stond vooraf op Bambu Lab A1 (het kiezen laat de lanceer-Short al zien). Het uitzoomen naar alle delen na Split to fit (0,4 s) en het schuiven naar het blok in het bovenaanzicht (0,5 s) zet het script, zoals in v8b en de Draw cut-Short. De muiswijzer is in de montage op de echte plek getekend (mss neemt de wijzer niet op). Nergens staat dat wij printten of dat iets past
- tekst in beeld (geen stem; onderin op een donkere band, Poppins ExtraBold, één zin per stap, hooguit 6 woorden): "Too big for your printer?" (0,5 s) / "Split it to fit the bed" (2,9 s) / "Make fit test: one small block" (6,3 s, bovenin zodat de klik op de knop te zien is, 3,0 s) / "4 clearances, 4 pins" (9,3 s) / "Print this block first" (13,1 s) / "Every printer is different" (15,8 s)
- eindtekst (laatste 3 s, donkere band): "Click Cuts, / add-on for Blender" (geen prijs of winkel in beeld)
- muziek: "Deep Urban", Eugenio Mininni (Mixkit, https://assets.mixkit.co/music/623/623.mp3), vanaf 175,9 s, zoals v8b en de Draw cut-Short. Licentie: Mixkit Stock Music Free License (DERDEN, https://mixkit.co/license/#musicFree): YouTube en social, ook commercieel, geen naamsvermelding nodig
- gemaakt_door: Regisseur (29 nov 2026)

## Titel
Test fit first: print one small block before the big one | Blender

## Tekst
```
Model too big for your printer? Click Cuts for Blender splits it to fit the bed and adds pins to join the parts.
Before you print all the parts, press Make fit test: one small block with your own pin at four clearances, plus four pins.
Print that block first and pick the clearance where the pin slides in by hand without wobble. Every printer is different.

Click Cuts, add-on for Blender: https://duinhouwer8.gumroad.com/l/click-cuts?utm_source=youtube-short

Model: Horse Statue 01 by Poly Haven (CC0).
Music: "Deep Urban" by Eugenio Mininni (Mixkit)

#blender #3dprinting #b3d #blenderaddon
```
Bron per bewering: "splits it to fit the bed" en "pins" uit het paneel in de opname ("12 parts, all fit the bed / 48 pins, 0.20 mm clearance", GEZIEN); "one small block with your own pin at four clearances" uit `producten/blender-splitser/CHANGELOG.md` kop 1.0.0; "four pins" en "slides in by hand without wobble" uit de knoptekst van Make fit test (`split_joints/passingproef.py`, bl_description); "Every printer is different" is de vaste zin uit de harde regels.

## Controle r2 (Regisseur, GEZIEN, 29 nov ±04:45 NL)
- ffprobe: 1080x1920, 30/1, 612 beelden, 20,40 s; 0 tijdstempels buiten 1/30 s. mpdecimate laat 61 bijna gelijke beelden vallen (15 van het eerste beeld en de korte rustmomenten na een klik).
- geluid_check GOED (gemiddeld -13,4 dB, piek -2,1 dB). Geen stem, dus geen synchroon-controle. Vangnet leeg.
- Daan M1: blok op het scherm van x 110 tot 969 (van 1080, `film.json` blok_scherm); op een beeld van 540 px breed zijn 0.15 / 0.20 / 0.25 / 0.30 leesbaar (`commercie/filmpjes/regisseur-35/r2/blok-ingezoomd-540.jpg`).
- Daan M2: band bovenin bij de klik op Make fit test; knop, muis en "Fit test: print this first" zichtbaar (`r2/klik-make-fit-test-540.jpg`).
- Daan M3: "Make fit test: one small block" 3,0 s; ingezoomd blok vanaf ±11,5 s (was 13 s).
- 21 beelden zelf bekeken (`commercie/filmpjes/regisseur-35/strook.jpg`, 1 per seconde) en 3 groot (eerste beeld, klik, ingezoomd blok).

## Versie met eindbeeld (Regisseur, 29 nov ±10:25 NL, #512)
- bestand: `marketing/wachtrij/2026-12-01-yt-short-cuts-fittest-eind.mp4` (1080x1920, 30/1, 657 beelden, 21,90 s; 0 tijdstempels buiten 1/30 s; GEZIEN met ffprobe). Tot 20,4 s precies de gekeurde film (muziek op dezelfde plek, correlatie 0,999, verschuiving 0 ms, GEZIEN); dan 0,2 s overvloei naar 1,5 s eindbeeld: "Click Cuts" groot, "add-on for Blender", geel label "link in related video" met pijl naar linksonder. Achtergrond: vervaagd beeld uit de eigen opname (16,9 s). Muziek Deep Urban loopt door tot 21,9 s en zwakt de laatste 0,8 s af.
- geluid_check GOED (gemiddeld -13,4 dB, piek -1,5 dB). Eindbeeld en strook zelf bekeken (`commercie/filmpjes/regisseur-36/strook.jpg`, 11 beelden).
- **Voorwaarde plaatsen:** deze versie alleen met een gerelateerde video eraan. Click Cuts heeft nog geen lange video (#332, wacht op de stem van Max). Tot dan: de gekeurde versie zonder eindbeeld, of wachten. Lijst: `marketing/shorts-naar-winkel.md`.
- keuring: Daan #518.
