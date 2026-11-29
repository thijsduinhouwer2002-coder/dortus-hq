# Short Click Joints Pro: STL zonder rig (zonder stem)

- status: open, keuring Daan (issue "Keur: Short Pro STL zonder rig, zonder stem", label daan). Eerste beeld: wacht op de Beeldmaker (#477, ronde 2 na Daan nee in #482); pas met GESLAAGD gaat het als eerste 0,5 s vooraan (workflow met `EERSTE=<pad>`)
- kanaal: yt-short
- soort: video
- product: click-joints-pro
- opdracht: hoofdmanager 29 nov 03:45 in #457 ("regisseur-34 wordt je volgende Short zonder stem, tekst in beeld")
- bestand: `marketing/wachtrij/2026-12-02-yt-short-pro-stl-stil.mp4` (1080x1920, 30/1, 720 beelden, 24,0 s, GEZIEN met ffprobe)
- plaatsen: datum in de bestandsnaam is een voorstel (dag na de Fit test-Short), de hoofdchat kiest
- beeld: echte schermopname van Blender 5.3.0 met interface onder Xvfb 1080x1920, Click Joints Pro van main (`producten/blender-gewrichten/e2e/maak_zip.sh betaald`), Knight van Quaternius (CC0) als STL zonder rig, gewone STL-import. Werkwijze `commercie/filmpjes/regisseur-34/pro_stl.py` (motor van regisseur-33/35): beeld voor beeld op een klok van 1/30 s, echte X-muis, echte kliks en toetsen (XTest), scherm met mss, elke klik op de vaste tijdlijn van `stil34.py`. In beeld: draai naar voren, klik op de figuur, echte Shift + rechtsklik op de knie, Knee ("Knee 0–122°" in beeld, paneel "Hinge placed, Bends 0° to 122°"), muis op die regel, schuiven met Shift + middelste knop, klik op de arm, Shift + rechtsklik op de elleboog, Elbow ("Elbow 0–135°"), muis op "Fit test: hinge" (niet geklikt), klik op Exploded view (onderbeen los met het scharnier zichtbaar), rondkijken. Alles GEZIEN in `commercie/filmpjes/regisseur-34/film-stil-r2.json`; vangnet leeg (elke klik raakte echt)
- Eerlijk over de opname: de eerste draai naar voren (0,6 s) en de kleur van de nieuwe delen zet het script, zoals in v8b, de Draw cut- en de Fit test-Short. De muiswijzer is in de montage op de echte plek getekend (mss neemt de wijzer niet op). Nergens staat dat wij printten, dat het past of dat het klikt
- tekst in beeld (geen stem; bovenin op een donkere band, want onderin staan de knoppen Knee en Elbow die echt worden aangeklikt; Poppins ExtraBold, hooguit 6 woorden): "Got an STL / with no rig?" (0,0 s, vol vanaf beeld 1) / "Shift + right click / the knee" (3,6 s) / "Click Knee: a hinge / with an end stop" (5,9 s) / "It shows the bend range" (8,1 s) / "Elbow: click the arm, / same two steps" (10,4 s) / "Print the Fit test first" (14,0 s) / "Every printer is different" (16,3 s) / "Exploded view: / see the parts" (18,4 s)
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

## Controle r2 (Regisseur, GEZIEN, 29 nov ±04:40 NL)
- ffprobe: 1080x1920, 30/1, 720 beelden, 24,0 s; 0 tijdstempels buiten 1/30 s.
- geluid_check GOED (gemiddeld -13,4 dB, piek -2,1 dB). Geen stem, dus geen synchroon-controle. Vangnet leeg, geen klik te laat.
- Kliks op hun kaart (`film-stil-r2.json` kliksync): Shift + rechts knie 1,07 s na begin van de kaart, Knee 0,83 s, klik arm 1,0 s, Shift + rechts elleboog 1,83 s, Elbow 2,63 s, Exploded view 2,37 s na "Every printer is different" (kaart "Exploded view" vanaf 2,1 s).
- 24 beelden zelf bekeken (`commercie/filmpjes/regisseur-34/strook-stil-r2.jpg`, 1 per seconde) en 4 groot (beeld 1 met de hook, Knee, Elbow, Exploded view).
- r1 (zelfde zonder Exploded view, 21,5 s) niet aangeboden: je zag het gewricht nergens los (zelfde punt als Daan #482 bij het eerste beeld). Proef met de schuif Bend niet gebruikt: bij een figuur draait die het hele lijf om de elleboog, dat lijkt op een fout (gemeld aan Bram).
