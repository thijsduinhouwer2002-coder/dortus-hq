# M60 · Lange VRoid-film zonder stem · wo 23 dec 2026 · CONCEPT, niets geplaatst
**Oordeel: kleine reparatie, dan te gebruiken.** Zoals hij nu ligt niet: vijf zinnen kloppen niet meer met de winkel en twee stappen gaan zonder stem te snel. Alles is met tekst en knippen op te lossen, geen nieuwe opname nodig.
**Hoofdchat:** `bash ontwerp/winkelset/lang_vroid_zonder_stem.sh maak`. Haalt de film op, maakt `commercie/filmpjes/yt-lang/zonderstem/vroid-zonderstem.mp4` (5:23, geen geluid) plus hoofdstukken en .srt. Daarna helemaal bekijken en laten keuren.
GEZIEN: 40 stilstaande beelden, alle 51 zinnen, live Gumroad en dortus.com (curl). **Niet gezien:** de film in beweging. **Niet gedraaid:** `maak`. Wel getest: `proef` (tijden, leestijd, tekstvakken over 12 oude beelden) en de ffmpeg-regel op een testbeeld van 2 s.

## Per hoofdstuk (oude tijd)
| Deel | Oordeel | Reparatie |
|---|---|---|
| 0:00 opening | 39 s lang de grijsgroene T-pose; "places every joint for you" belooft te veel | korter: 25 s, tekst "adds the joints from the rig" |
| 0:39 gratis versie | klopt met 0.1.14. "Orange is tight" is nu "yellow" op de site. "Place joint" te kort | tekst vervangen, 1,3 s vastgehouden |
| 1:27 import | 25 s leeg raster; Pro installeren ontbreekt; "dot VRM" is spreektaal | 18 s, installatiestap erbij, ".vrm to .glb" |
| 2:11 schaal | goed, S en 0.2 staan in beeld | geen |
| 2:39 passtrook | strook verdwijnt terwijl je er nog over leest | 4,5 s vastgehouden, daarna pas verbergen |
| 3:15 watertight | knop Make watertight 1,1 s in beeld | 2,5 s vastgehouden |
| 3:47 Figure from rig | Pro sloeg hier de **nek** over (8 gewrichten), de tekst zegt van wel; "a little while" is minuten; afgekapte gele melding | eerlijk in beeld: nek overgeslagen, rekentijd weggeknipt; melding eruit |
| 4:24 buigen | rood te kort; "turn in every direction" te ruim | 2,5 s vastgehouden; "tilt about 20 degrees" |
| 5:05 export | 3MF genoemd | alleen STL |
| 5:16 einde | prijs in beeld veroudert; "Pro always tells you why" spreekt de winkel tegen; 4.5 is nu een advies | prijs eruit, "check every joint", "we recommend 4.5 or newer" |

**Versie:** opgenomen met Pro 1.2.29, de winkel heeft 1.2.30. Die zoekt extra plekken voor de nek; de film toont dus eerder te weinig dan te veel. Staat in de beschrijving.
**Oude stijl:** ja, het grijsgroene model is de oude look. In een uitleg van echte Blender-stappen vind ik dat goed, als verkoopbeeld niet. Dus **niet** als miniatuur en niet `free-vroid-figure-1200.png` (gehavend haar). Miniatuur: beeld 3 uit de winkelset (VRoid G), met "VROID TO FIGURE" en klein "3D render"; eerst de blinde test.
**Geluid:** stil. Upload eerst als niet openbaar, zet in Studio (Editor, Audio) een rustig nummer zonder verplichte naamsvermelding eronder, dan pas openbaar.

## Titel
VRoid to 3D Print: Make Your Avatar a Poseable Figure in Blender

## Beschrijving (regel 2 alleen als hij voor 27 dec 06:59 NL live gaat, daarna weghalen)
```
Click Joints Pro for Blender: https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=yt-lang-vroid&utm_medium=video&utm_campaign=vroid-3d-print
30% off Personal and Studio through December 26. Already applied at checkout.

Your VRoid avatar, in parts that move. This video takes a .vrm from VRoid Studio to STL files for your 3D printer: import, scale to about 30 cm, make it watertight, add the joints, check how far they bend, export. Every step is written on screen. No Blender experience needed.

Start free with one ball joint at a time: https://dortus.com/click-joints/?utm_source=yt-lang-vroid&utm_medium=video&utm_campaign=free#quick-start
The VRoid steps in text: https://dortus.com/click-joints/vroid/?utm_source=yt-lang-vroid&utm_medium=video&utm_campaign=gids#blender
Not sure it works on your character? Email your model to thijs@dortus.com, subject "Pro demo". You get pictures of the joints Pro placed and what it skipped. Free.

HOOFDSTUKKEN

Good to know
Recorded in Blender 5.3 with Pro 1.2.29. Processing time cut. Pro placed 8 joints on this avatar and skipped the neck. Since 1.2.30 it tries extra spots for the neck. Results vary by model, so check every joint before you print, even if you see no warning.
VRoid models are open meshes, so Click Joints rebuilds them in steps of about 0.5 mm: faces and hair tips come out coarser.
Print one joint from your own model first. Every printer is different.
Avatar: AvatarSample_D, CC0. Printing your own avatar? Check its license.

#vroid #3dprinting #blender
```

## Hoofdstukken (op de plek HOOFDSTUKKEN; het script schrijft ze ook in hoofdstukken.txt)
```
0:00 Your avatar as a poseable figure
0:25 Free add-on: your first ball joint
1:14 Import your VRoid avatar (VRM)
1:51 Scale to about 30 cm
2:18 Fit test for your printer
2:53 Make it watertight
3:27 Figure from rig
3:59 How far each joint bends
4:36 Export STL, free and Pro download
```
## Tags
vroid 3d print, vroid to 3d print, vroid studio, vrm to stl, 3d print vroid model, vroid blender, vrm blender, 3d print anime figure, poseable figure, 3d printed action figure, ball joint blender, blender 3d printing, vtuber figure, vrchat avatar 3d print, click joints

## Vastgezette reactie
```
Which avatar would you put on your desk? If you're stuck on a step, tell me the time in the video and what you see.
Pro: https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=yt-lang-vroid&utm_medium=video&utm_campaign=vast
```
## Voor het plaatsen
1. Kijken op: 1:20 (Pro installeren op leeg raster), 3:27 (klik op Figure from rig), 4:12 (rood zichtbaar), 4:26 (uit en weer aan).
2. `yt-lang-vroid` toevoegen aan `meters/bronnen.py`.
3. Geen stem meer, dus de regels over een stem in `commercie/plaatsrij/2026-12-12-youtube-lang.md` vervallen. Eindscherm: de laatste 12 s zijn vrij van tekst.
