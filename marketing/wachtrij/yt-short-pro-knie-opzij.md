# Pro-Short Click Joints Pro: "Where will this knee stop?" (knie van opzij tot de stop en rood voorbij, echte klik op Figure from rig, eindbeeld $19)

- status: ingepland zo 6 dec 21:00, https://youtube.com/shorts/x2EPCddHnPc (hoofdchat 3 dec)
- kanaal: yt-short
- soort: video
- product: click-joints-pro
- opdracht: koerswijziging hoofdchat 3 dec 07:55 (minstens elke tweede Short Pro, eindbeeld "Click Joints Pro, $19", dortus.com/yt/ op de eerste regel). Vult de Pro-plek van zo 6 dec 21:00 (3, 4 en 5 dec zijn 56, 57 en 58). Nieuw tegenover 56 en 58: de buiging **van opzij**, zoals Daan in #807 vroeg ("het sterkste moment; geef het de beste hoek").
- bestand: `marketing/wachtrij/yt-short-pro-knie-opzij.mp4` (1080x1920, 30/1, 476 beelden, 15,87 s; 0 stappen buiten 1/30 s; GEZIEN met ffprobe). sha256 begint met 1e190169a3e8b396.
- geluid_check: GOED, gemiddeld -13,5 dB, piek -1,5 dB (GEZIEN). Alleen muziek (Mixkit 623 vanaf 175,9 s, zoals 43 tot 58), geen stem, geen bromtoon.
- mpdecimate: 177 bijna gelijke beelden, waarvan 90 het stilstaande eindbeeld; de rest is echte rust in de opname (muis onderweg). Tijdstempels gelijkmatig, geen hapering (GEZIEN).
- plaatsen: voorstel zo 6 dec 21:00; de hoofdchat kiest. Related video: 4-3l3MZZWPc (zoals de andere Shorts).
- eerste beeld: `commercie/filmpjes/regisseur-59/eerste-beeld.jpg` (gekleurde robot loopt, vraag erboven; zelfde hoek als 58). Blinde test niet nodig voor Shorts (visie 1 dec).
- beeld: echte schermopname van Blender 5.3.0 met interface onder Xvfb 1080x1920 (`commercie/filmpjes/regisseur-59/neem_op.sh`), Click Joints Pro van main (label 1.2.12; Figure from rig, grenzen uit de rig en spiegelen zitten ook in de live Pro, zie 58 en wnbd8g0cFg8). Vooraf (geen beeld nagebouwd): de rig van de robot heeft een Limit Rotation op de linkerknie van 0 tot 120°. In beeld met de echte muis: echte klik op Figure from rig, de lijst, weergave echt rond gesleept tot zijaanzicht, echte klik op het rechteronderbeen, echte sleep op Bend tot de stop (119,8°, groen) en voorbij (rood "+17° past limit"), terug, dan kleur en pose terwijl de muis de weergave draait. Vangnet leeg (GEZIEN, `film.json`).
- inzoomen: alleen uitsnijden in de montage (lijst in het paneel, knie en figuur).
- eerlijk: "A hinge with a stop at every knee": de lijst toont Left knee en Right knee als Hinge 0–120°. "It stops at 120°, like my rig": de rig heeft 0 tot 120° op de linkerknie; de rechterknie in beeld krijgt die grens gespiegeld ("mirror" in de lijst, `rig.spiegel_stops`), stap 3 zegt "Bends 0° to 120°" en de sleep blijft groen op 119,8°. "Too far? Red shows where parts hit" = de rode vlakken voorbij de stop (gelijk aan 56 en 58, gekeurd). Nergens staat dat wij printten, dat het past of dat het klikt; wel "Print the Fit test strip first: every printer is different". Eindbeeld is het gekeurde eindbeeld56-r2 (Daan ja #802).
- kan-punten Daan #807 verwerkt: zijaanzicht bij de buiging; donkere band achter "It stops at 120°" en "Too far?"; geen heuplabel tijdens de knietekst (knie begint na de klik op het onderbeen, labels op Selected).
- lengte: 15,9 s, korter dan de 30 tot 50 s uit de brief; zoals 58 (15,8 s, Daan: "kort loopt beter rond").

## Tijdlijn (GEZIEN, `commercie/filmpjes/regisseur-59/tijdlijn.json`)
| film | wat | tekst |
|---|---|---|
| 0 tot 1,5 s | gekleurde robot loopt | Where will this / knee stop? |
| 1,5 tot 5,4 s | echte klik op Figure from rig, delen krijgen kleur, inzoomen op de lijst (Left knee 0–120° from rig, Right knee mirror) | Knee limit in my rig: 120°. / One click: Figure from rig, dan A hinge with a stop / at every knee |
| 5,4 tot 8,7 s | van opzij: rechterknie geselecteerd, sleep op Bend tot 120° (groen), voorbij rood "+17° past limit", terug | It stops at 120°, / like my rig, dan Too far? Red shows / where parts hit (met band) |
| 8,7 tot 12,9 s | kleur en pose | Then pose it / before you print, dan Print the Fit test strip first: / every printer is different |
| 12,9 tot 15,9 s | eindbeeld r2 (`commercie/filmpjes/regisseur-56/eindbeeld56-r2.jpg`) | CLICK JOINTS PRO $19, LINK IN RELATED VIDEO |

## Titel en beschrijving (YouTube)
Titel: `Where will a 3D printed knee stop? Blender rig to printable hinge joints #blender #3dprinting`

Beschrijving:
```
Click Joints Pro ($19): https://dortus.com/yt/
Figure from rig puts a hinge with an end stop at every knee and elbow. The knee here stops at 120 degrees, the limit from the rig. Drag past the stop and red shows where the parts would hit.
Print the Fit test strip first: every printer is different.
Free version (ball and pin joints): search "Click Joints" in Blender > Get Extensions.
```
