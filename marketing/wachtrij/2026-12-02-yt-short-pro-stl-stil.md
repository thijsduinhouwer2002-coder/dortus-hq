# Short Click Joints Pro: STL zonder rig (zonder stem)

- status: ingepland (YouTube, wo 2 dec 2026 17:00 NL, https://youtube.com/shorts/EXUnYa1Bvvk, hoofdchat 29 nov ±08:45; upload 720x1280 op 650k omdat de upload-grens 3,8 MB is). Was: groen (Daan ja 8 #492 op de film, ja 8 #502 op versie B). Dit bestand IS nu versie B: de eerste 0,5 s staat de knie met 'Knee 0–123°' (beeld 9 s uit dezelfde echte opname), daarna de film; blinde test GESLAAGD Gemini 1,0 (`organisatie/blindtest/uitslag/click-joints-pro-short-stl-film-2026-11-29-0721.md`). Versie A (begin T-houding) is vervangen en gaat niet online (Daan #502). Het eerste beeld van de Beeldmaker (#477) gaat er niet voor (Daan nee #500)
- kanaal: yt-short
- soort: video
- product: click-joints-pro
- opdracht: hoofdmanager 29 nov 03:45 in #457 ("regisseur-34 wordt je volgende Short zonder stem, tekst in beeld")
- bestand: `marketing/wachtrij/2026-12-02-yt-short-pro-stl-stil.mp4` (1080x1920, 30/1, 951 beelden, 31,7 s, tijdstempels gelijkmatig, geluid_check GOED, GEZIEN met ffprobe 29 nov 08:25; r3 na Daan #486 met 0,5 s knie vooraf)
- plaatsen: datum in de bestandsnaam is een voorstel (dag na de Fit test-Short), de hoofdchat kiest
- beeld: echte schermopname van Blender 5.3.0 met interface onder Xvfb 1080x1920, Click Joints Pro van main (`producten/blender-gewrichten/e2e/maak_zip.sh betaald`), Knight van Quaternius (CC0) als STL zonder rig, gewone STL-import. Werkwijze `commercie/filmpjes/regisseur-34/pro_stl.py` (motor van regisseur-33/35): beeld voor beeld op een klok van 1/30 s, echte X-muis, echte kliks en toetsen (XTest), scherm met mss, elke klik op de vaste tijdlijn van `stil34.py`. In beeld (r3): draai naar voren, klik op de figuur, de hand schuift de knie naar het midden (Shift + middelste knop) en zoomt in (Ctrl + middelste knop) tot 30 mm rond de knie 390 px breed is, echte Shift + rechtsklik op de knie, Knee ("Knee 0–123°" in beeld, paneel "Hinge placed, Bends 0° to 123°"), muis op die regel, uitzoomen, elleboog naar het midden, inzoomen (313 px), klik op de arm, Shift + rechtsklik op de elleboog, Elbow ("Elbow 0–135°"), muis op "Fit test: hinge" (niet geklikt), uitzoomen, knie naar het midden, schuin van voren draaien, inzoomen (330 px), klik op Exploded view, 5,5 s stil op het losse onderbeen met het scharnier. Alles GEZIEN in `commercie/filmpjes/regisseur-34/film-stil-r3.json`; vangnet leeg (elke klik raakte echt)
- Eerlijk over de opname: de eerste draai naar voren (0,6 s) en de kleur van de nieuwe delen zet het script, zoals in v8b, de Draw cut- en de Fit test-Short. De muiswijzer is in de montage op de echte plek getekend (mss neemt de wijzer niet op). Nergens staat dat wij printten, dat het past of dat het klikt
- tekst in beeld (geen stem; bovenin op een donkere band, want onderin staan de knoppen Knee en Elbow die echt worden aangeklikt; Poppins ExtraBold, hooguit 6 woorden): "Got an STL / with no rig?" (0,0 s, vol vanaf beeld 1) / "Shift + right click / the knee" (4,6 s) / "Click Knee: a hinge / with an end stop" (6,7 s) / "It shows the bend range" (8,8 s) / "Elbow: click the arm, / same two steps" (13,4 s) / "Print the Fit test first" (16,9 s) / "Every printer is different" (19,0 s) / "Exploded view: / see the parts" (24,9 s); eindtekst de laatste 3 s
- eindtekst (laatste 3 s, donkere band onderin): "Click Joints Pro, / add-on for Blender" (geen prijs of winkel in beeld)
- muziek: "Deep Urban", Eugenio Mininni (Mixkit, https://assets.mixkit.co/music/623/623.mp3), vanaf 175,9 s, zoals v8b en de Fit test-Short. Licentie: Mixkit Stock Music Free License (DERDEN, https://mixkit.co/license/#musicFree): YouTube en social, ook commercieel, geen naamsvermelding nodig
- gemaakt_door: Regisseur (29 nov 2026)

## Titel
No rig? Add knee and elbow joints to an STL | Blender

## Tekst
```
Got an STL with no rig? You can still make it poseable in Blender with Click Joints Pro.
Shift + right click on the knee to put the 3D cursor there, then click Knee: the add-on cuts a hinge with an end stop. The panel shows how far it bends, in degrees. For the elbow: click the arm and do the same two steps.
Print the Fit test strip first: every printer is different.

Click Joints Pro, add-on for Blender: https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=youtube-short

Model: Knight by Quaternius (CC0).
Music: "Deep Urban" by Eugenio Mininni (Mixkit)

#blender #3dprinting #b3d #blenderaddon
```
Bron per bewering: "no rig" en "Put the 3D cursor on a joint, then:" uit het paneel Figure joints in de opname (GEZIEN); "Shift + right click sets the 3D cursor" uit het paneel stap 1 (GEZIEN); "cuts a hinge with an end stop" uit `producten/blender-gewrichten/click_joints/betaald/figuur.py` (PRESETS: Knee en Elbow = scharnier met eindstop) en de melding in de opname "Hinge placed. Bends 0° to 122°"; "shows how far it bends, in degrees" uit het label "Knee 0–122°" en de regel "Bends 0° to 135°" (GEZIEN); "click the arm, then the same two steps" zoals in de opname (na de knie is het onderbeen actief); "see the parts" uit de knop Exploded view ("Show part B a little apart along the joint axis", `eigenschappen.py`); "Print the Fit test strip first: every printer is different" is de vaste zin uit de harde regels. Knee, Elbow en Exploded view zitten al in de live Pro 1.2.9 (`platformen/blender/pro-1.2.9.md`); de opname gebruikt main.

## Controle r3 (Regisseur, GEZIEN, 29 nov ±06:45 NL), na Daan #486 moet 1 en 2
- Moet 1: bij Knee en Elbow ingezoomd met de echte hand (Ctrl + middelste knop). Gemeten op het scherm (pro_stl.py `maat_px`, 30 mm rond het gewricht): knie 391 px, elleboog 313 px van 1080; het gewricht met zijn groene boog en label vult zo ruim een derde van de breedte (beeld 225 en 465 groot bekeken).
- Moet 2: Exploded view van schuin voor (draai -32°, kantel 74°), ingezoomd (330 px), klik op 25,7 s, daarna 5,5 s stil op het losse onderbeen met de ronde scharnierkop (laatste 3 s met de eindtekst onderin); beeld 810 en 900 groot bekeken.
- Kan 2: de eerste klik (figuur kiezen) nu op 1,9 s in plaats van 3,2 s, de hook draait en zoomt meteen; kan 1 (paneel smaller) niet gedaan.
- ffprobe: 1080x1920, 30/1, 936 beelden, 31,2 s; 0 tijdstempels buiten 1/30 s. geluid_check GOED (-13,6 dB, piek -2,1 dB). Vangnet leeg, kliks: Shift+rechts knie 1,43 s; Knee 0,93 s; klik arm 1,67 s; Shift+rechts elleboog 2,53 s; Elbow 3,3 s.
- 32 beelden zelf bekeken (`commercie/filmpjes/regisseur-34/strook-stil-r3.jpg`, 1 per seconde) en 5 groot (beeld 1, Knee, Elbow, Exploded view, eind).

## Controle r2 (oud, Regisseur, GEZIEN, 29 nov ±04:40 NL)
- ffprobe: 1080x1920, 30/1, 720 beelden, 24,0 s; 0 tijdstempels buiten 1/30 s.
- geluid_check GOED (gemiddeld -13,4 dB, piek -2,1 dB). Geen stem, dus geen synchroon-controle. Vangnet leeg, geen klik te laat.
- Kliks op hun kaart (`film-stil-r2.json` kliksync): Shift + rechts knie 1,07 s na begin van de kaart, Knee 0,83 s, klik arm 1,0 s, Shift + rechts elleboog 1,83 s, Elbow 2,63 s, Exploded view 2,37 s na "Every printer is different" (kaart "Exploded view" vanaf 2,1 s).
- 24 beelden zelf bekeken (`commercie/filmpjes/regisseur-34/strook-stil-r2.jpg`, 1 per seconde) en 4 groot (beeld 1 met de hook, Knee, Elbow, Exploded view).
- r1 (zelfde zonder Exploded view, 21,5 s) niet aangeboden: je zag het gewricht nergens los (zelfde punt als Daan #482 bij het eerste beeld). Proef met de schuif Bend niet gebruikt: bij een figuur draait die het hele lijf om de elleboog, dat lijkt op een fout (gemeld aan Bram).
