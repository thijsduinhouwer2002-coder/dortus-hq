# Pro-Short Click Joints Pro: "How far will this dog's knee bend?" (houten speelgoedhond, echte klik Figure from rig, achterknie van opzij tot de stop uit de rig en rood voorbij, hout en draf-pose, eindbeeld $19 met dortus.com/yt)

- status: in nakeuring (Daan #863, alleen 1,8 tot 2,3 s; r2 Regisseur vr 4 dec ±16:45 na moet 1 van #857: gele klikrand van 'More bones' naar 'Figure from rig', beelden 58 tot 64, de echte muis staat er vanaf beeld 61 op, klik tussen 64 en 66). Voorstel za 12 dec 21:00 (Pro-plek), $19. Verkleinen met crf 26 zoals 61 tot 65.
- kanaal: yt-short
- soort: video
- product: click-joints-pro
- opdracht: koerswijziging hoofdchat 3 dec 07:55 (minstens elke tweede Short een Pro-Short). Pro-Shorts staan klaar t/m vr 11 dec (65, Daan ja #854); **voorstel za 12 dec 21:00**.
- waarom: de korte buigvraag haalt het meeste bereik: "How far will this knee bend?" (KCJsdsBxYXU) 1.076 weergaven, lcUBuWMaJ_A 1.325 (GEZIEN, scorebord 4 dec). Zelfde vraag, nu op de hond (nieuw beeld, Daan #854). Effect op weergaven: GOK.
- bestand: `marketing/wachtrij/yt-short-pro-hond-knie.mp4` (1080x1920, 30/1, 504 beelden, 16,80 s; 0 stappen buiten 1/30 s; GEZIEN met ffprobe). sha256 begint met 99f74f929117912f. 6,5 MB: voor de upload verkleinen met crf 26.
- geluid_check: GOED, gemiddeld -13,5 dB, piek -1,5 dB (GEZIEN). Alleen muziek (Mixkit 623, zoals 43 tot 65), geen stem, geen bromtoon.
- eerste beeld: `commercie/filmpjes/regisseur-66/eerste-beeld.jpg` (houten hond in een draf-stap, achterknie duidelijk gebogen, voorpoot naar voren, vraag erboven). Blinde test niet nodig voor Shorts (visie 1 dec).
- beeld: echte schermopname van Blender 5.3.0 met interface onder Xvfb 1080x1920 (`commercie/filmpjes/regisseur-66/neem_op.sh`, montage met `plan66.json`), Click Joints Pro van main (label 1.2.12). Echte muis: klik op **Figure from rig** (gele rand op het moment van de klik, nu meteen ingezoomd op de knop: kan-punt 1 van Daan #854), de lijst, Exploded view en de weergave echt rond tot van opzij, echte shift-middelmuis 300 px naar rechts (bij -160 liepen label en rode pil links uit beeld), klik op de rechterachterpoot, sleep op Bend tot de stop (109,6°, groen) en voorbij (rood "+17° past limit"), terug, toets N, hout en messing, pose.
- figuur: `commercie/filmpjes/studio/figuur_hond.py` (door ons gemaakt, eigen rig), nu met Limit Rotation 0 tot 110 graden op de achterknieën (CJ_STOP_KNIE=110), 120 op de ellebogen.
- eerlijk: "10 parts, 9 joints, made from the rig": film.json 10 delen en 9 gewrichten (GEZIEN). "The knee stops where your rig stops": label in beeld "Right knee 0–110°", rig heeft Limit Rotation 110°, gemeten stop 110,04°. "Too far? Red shows where parts hit": rood bij 127,1° met 262 rode vlakken. Fit test-zin staat erin. Geen zin over printen of klikken. Hout en messing zijn alleen de kleur in Blender. Pose hond_knie met 0 botsingen (botsingscheck).

## Tijdlijn (GEZIEN, `commercie/filmpjes/regisseur-66/tijdlijn.json`)
| film | wat | tekst |
|---|---|---|
| 0 tot 1,5 s | houten hond in draf-stap, achterknie gebogen | How far will this / dog's knee bend? |
| 1,5 tot 3,3 s | ingezoomd op de knop, echte klik op Figure from rig, inzoomen op de lijst | One click: / Figure from rig |
| 3,3 tot 6,6 s | klik Exploded view, delen uit elkaar, weergave echt rond | 10 parts, 9 joints, / made from the rig |
| 6,6 tot 9,6 s | rechterachterpoot van opzij: tot 110° (groen), voorbij rood (+17°) | The knee stops / where your rig stops, dan Too far? Red shows / where parts hit |
| 9,6 tot 13,8 s | hout en messing deel voor deel, dan de pose | Then pose it / before you print, dan Print the Fit test strip first: / every printer is different |
| 13,8 tot 16,8 s | eindbeeld (dat van 62) | CLICK JOINTS PRO $19, POSABLE JOINTS FOR 3D PRINTING, dortus.com/yt |

## Titel en beschrijving (YouTube)
Titel: `How far will this dog's knee bend? #blender #3dprinting`

Beschrijving:
```
Click Joints Pro: https://dortus.com/yt/
"Figure from rig" turns a rigged character into printable parts with joints: hinges with an end stop where the rig has a rotation limit, balls at the neck, shoulders and hips. It works on animals too: here a wooden-style toy dog with its own rig, 10 parts and 9 joints in one click. The back knee stops where the rig stops (0 to 110 degrees); drag it past and red shows where the parts would hit.
Print the Fit test strip first: every printer is different.
#blender #3dprinting #b3d #articulated
```
- plaatsen: voorstel za 12 dec 21:00; de hoofdchat kiest. Related video: 4-3l3MZZWPc (zoals de andere Shorts).
