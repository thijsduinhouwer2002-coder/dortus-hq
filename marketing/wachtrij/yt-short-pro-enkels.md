# Pro-Short Click Joints Pro: "Want the ankles to bend too?" (echte klik More bones (ankles too), 11 gewrichten, linkerenkel tot de stop en rood voorbij, kleur en pose, eindbeeld $19 met dortus.com/yt)

- status: ingepland di 8 dec 21:00, https://youtube.com/shorts/ZdIBfrARKwc (hoofdchat 4 dec 03:10; Daan ja #835; verkleind crf 26; related 4-3l3MZZWPc). More bones zit in de live zip 1.2.12 (GEZIEN, betaald/figuur.py).
- kanaal: yt-short
- soort: video
- product: click-joints-pro
- opdracht: koerswijziging hoofdchat 3 dec 07:55 (minstens elke tweede Short een Pro-Short). De ingeplande Pro-Shorts lopen tot ma 7 dec; **voorstel di 8 dec 21:00** (vaste Pro-plek), eerste Pro-Short na de introweek, dus $19.
- bestand: `marketing/wachtrij/yt-short-pro-enkels.mp4` (r2: 1080x1920, 30/1, 521 beelden, 17,37 s; 0 stappen buiten 1/30 s; GEZIEN met ffprobe). sha256 begint met 7a1c0bda244a141b. 8,8 MB: voor de upload verkleinen met crf 26 zoals bij 61.
- geluid_check: GOED, gemiddeld -13,5 dB, piek -1,5 dB (GEZIEN). Alleen muziek (Mixkit 623, zoals 43 tot 61), geen stem, geen bromtoon.
- eerste beeld: `commercie/filmpjes/regisseur-62/eerste-beeld.jpg` (r2: gekleurde robot in een loopstap, de rechtervoet op de tenen met de enkel 40° gebogen, vraag erboven). Blinde test niet nodig voor Shorts (visie 1 dec).
- beeld: echte schermopname van Blender 5.3.0 met interface onder Xvfb 1080x1920 (`commercie/filmpjes/regisseur-62/neem_op.sh`), Click Joints Pro van main (label 1.2.12). Echte muis: klik op **More bones (ankles too)** (gele rand op het moment van de klik), de lijst, klik op Exploded view en de weergave echt rond gesleept, klik op de linkervoet, sleep op Bend tot de stop (89,6°, groen) en voorbij (rood "+17° past limit", 107,1°), terug, dan kleur en pose. Vangnet leeg (GEZIEN, `commercie/filmpjes/regisseur-62/film.json`).
- nieuw tegenover 56 tot 61: de enkels (knop More bones), en het eindbeeld noemt het korte adres **dortus.com/yt** in de gele pil in plaats van "LINK IN RELATED VIDEO" (advies Meter in `organisatie/meten/wat-werkt.md`: onder een Short is de link niet aanklikbaar). dortus.com/yt geeft 200 (GEZIEN, curl 4 dec ±00:30 NL).
- eerlijk: "12 parts, 11 joints, ankles included": film.json 12 delen en 11 gewrichten, lijst in beeld "11 joints · 2 rig · 2 mirror · 7 preset" met "Left ankle · Hinge · 0–90° · preset" en "Right ankle · Hinge · 0–90° · preset" (GEZIEN). "The ankle stops at 90°": label in beeld "Left ankle 0–90°", gemeten stop 89,96°, sleep groen op 89,6°. "Too far? Red shows where parts hit" gelijk aan 56 tot 61 (rode vlakken: 6, label "+17° past limit"). Eindbeeld $19 = de prijs na zo 6 dec (besluiten 3 dec 19:21). Nergens staat dat wij printten, dat het past of dat het klikt; wel "Print the Fit test strip first: every printer is different". Geen AI.
- let op: de enkels zijn een preset (0–90°), niet uit de rig gelezen; daarom zegt de film "ankles included" en niet "from the rig".
- lengte: 17,4 s, zoals 58 tot 61.

## r2 na Daan #831 (vr 4 dec ±03:20 NL)
- Moet 1: nieuwe echte opname (`neem_op.sh`, zelfde verloop) met in de pose ook de rechterenkel 40° gebogen (`CJ8_ENKEL_POSE`, nieuw in `regisseur-30b/verloop8.py`; `studio/figuur_robot.py` poseer() buigt de voet nu om de eigen enkel). Pose 0 botsingen, 0 rode vlakken (GEZIEN, film.json; "reserve" in pose_naam betekent alleen dat de pose g_zwaai_achter_loop plus enkel is). De weergave eindigt van opzij (draai -90,8°, `CJ_DX3 -120`), zodat je de voet op de tenen in profiel ziet: eerste beeld en 10,2 tot 14,4 s.
- Moet 2: shot "12 parts, 11 joints, ankles included" begint 0,4 s vóór de klik op Exploded view, ingezoomd op benen en voeten (beide voeten met de enkelgewrichten in beeld), tekst bovenin; de delen gaan op ±3,7 s zichtbaar uit elkaar (gekleurde delen, voeten los van het onderbeen). Het label "Right hip ±30°" staat er nog bij: dat zet de add-on zelf bij het gekozen gewricht.
- Kan: inzoom op de lijst 0,4 s eerder. Label "Ankle hinge" op het eindbeeld niet gedaan: het figuur in dat eindbeeld heeft geen enkelgewricht, dus het label zou niet kloppen.
- Montage: `PLAN=plan62b.json python3 montage62.py <opnamemap> 623.mp3 uit.mp4 eindbeeld62.jpg`.

## Tijdlijn (GEZIEN, `commercie/filmpjes/regisseur-62/tijdlijn.json`)
| film | wat | tekst |
|---|---|---|
| 0 tot 1,5 s | gekleurde robot in loopstap, rechtervoet op de tenen | Want the ankles / to bend too? |
| 1,5 tot 3,3 s | echte klik op More bones (ankles too), inzoomen op de lijst met beide enkels | One click: / More bones |
| 3,3 tot 6,6 s | benen en voeten groot: klik Exploded view, delen gaan uit elkaar, weergave echt rond | 12 parts, 11 joints, / ankles included |
| 6,6 tot 10,2 s | linkerenkel tot 90° (groen), voorbij rood, terug | The ankle stops / at 90°, dan Too far? Red shows / where parts hit |
| 10,2 tot 14,4 s | kleur en pose, eindigt van opzij met de gebogen enkel | Then pose it / before you print, dan Print the Fit test strip first: / every printer is different |
| 14,4 tot 17,4 s | eindbeeld | CLICK JOINTS PRO $19, POSABLE JOINTS FOR 3D PRINTING, dortus.com/yt |

## Titel en beschrijving (YouTube)
Titel: `Want the ankles of your 3D print to bend too? #blender #3dprinting`

Beschrijving:
```
Click Joints Pro: https://dortus.com/yt/
"More bones (ankles too)" turns a rigged character into printable parts with joints, ankles included: hinges with an end stop at the knees, elbows and ankles, balls at the neck, shoulders and hips. Here: 12 parts and 11 joints in one click. Drag an ankle past its stop and red shows where the parts would hit.
Print the Fit test strip first: every printer is different.
Free version (ball and pin joints): search "Click Joints" in Blender > Get Extensions.
```
Related video: 4-3l3MZZWPc (zoals 60 en 61).
