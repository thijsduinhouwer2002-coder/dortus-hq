# Droomvideo VRoid (Cleave-stijl), za 12 dec

STATUS: NIET GOEDGEKEURD (nakeuring: alle moet-punten van ronde 1 opgelost, eerlijkheid in orde, maar cijfers 6/6/7 onder de lat van 8). Niet plaatsen zonder besluit van de hoofdchat.

Bestand: `marketing/wachtrij/2026-12-12-droom-vroid.mp4` (1080x1920, 16 s, 30 fps), poster `marketing/wachtrij/2026-12-12-droom-vroid.jpg`.

## Wat je ziet
- 0 tot 1,6 s: de VRoid-voorbeeldavatar AvatarSample_D (CC0, VRoid Studio) met haar eigen textuur op een snijmat, warm licht. Tekst "Your VRoid avatar."
- 1,6 s: dezelfde figuur na Click Joints Pro 1.2.21 "Figure from rig" (Blender 5.3, 300 mm), in plastic kleuren uit haar eigen textuur. "Made posable."
- 2,9 s: de 10 delen zweven uit elkaar, gewrichtsvlakken in geel. "9 joints"
- 5,5 s: de delen gaan terug op hun plek. "Back together."
- 6,4 tot 12,4 s: drie poses: "Arm up.", "Take a step.", "Tilt the head."
- 12,4 tot 16 s: eindkaart "Click Joints Pro / Blender add-on / No Blender experience needed / link in bio".
- De hele video links in beeld: "Render".

## Eerlijkheid (GEZIEN in de bouwlog, scratch `droom/bouw.py`)
- Uitslag van Figure from rig op deze avatar: 9 gewrichten. Ellebogen en knieën scharnier 0 tot 135, heupen scharnier 0 tot 60 (alleen naar voren), schouders en nek kogel ±20. Niets overgeslagen.
- Poses blijven daarbinnen: elleboog hooguit 115, knie hooguit 70, heup hooguit 50 naar voren, kogels hooguit 18 kantelen plus draaien om de eigen as van de kogel (zo buigt de elleboog omhoog of omlaag). Die draai om de as is niet apart gemeten in de add-on (Pro toetst de zwaai van ±20); een bol in een kom draait wel om zijn as.
- Ogen: de oogtextuur van de avatar is als dunne laag op de kop gelegd (zoals geverfde ogen); de rest van de kleuren komt per vlak uit haar eigen textuur, rok in één donkerblauw.
- Geen claim dat het geprint is of dat het klikt; geen klikgeluid. Geen AI-beelden, geen v1.3-functies.
- Muziek: zelfgemaakt in Python (zachte akkoorden en tokkel), eigen werk, geen rechten van derden.

## YouTube Short
Titel:
> Your VRoid avatar as a posable figure #shorts

Beschrijving:
> Turn your VRoid avatar into a posable figure with 9 joints: hinges at the elbows, knees and hips, ball joints at the shoulders and neck. Click Joints Pro is a Blender add-on, no Blender experience needed.
> Render, not a print.
> https://dortus.com/click-joints/?utm_source=yt-droom1
> Sample avatar: AvatarSample_D by VRoid (CC0). Music: our own.

## TikTok-bijschrift
> Your VRoid avatar, as a posable figure with 9 joints. Click Joints Pro, Blender add-on, no Blender experience needed. Link in bio. (Render) #vroid #vtuber #3dprinting #blender #bjd

## TikTok-bio
Link in de bio voor deze video: https://dortus.com/click-joints/?utm_source=tt-droom1 (los te meten van YouTube).

## Keuring
- Ronde 1 (aparte keurder): akkoord nee, zie `keuring-2026-12-12-droomvideo.md`. Verwerkt: ogen terug op de kop, rok dicht in één kleur, warme muur met plint en houten blad, lagere camera en figuur groter, beweging vanaf beeld 1 (camera zwaait in), grotere stap (heup 50, knie 70), tekst bovenin zodat hij geen gewricht bedekt, eindkaart lichter.
- Nakeuring: akkoord nee. Over voor een 8: (1) spanning in seconde 0, bijv. haak "Your VRoid avatar, as a figure?"; (2) haar donkerblauw zoals de avatar (een haartextuur mist de tint) en vest egaal; (3) bij "9 joints" de gewrichten of delen fel laten oplichten. Alle drie zijn kleine wijzigingen in scene.py en tekst.py plus een nieuwe render van ±22 min.
