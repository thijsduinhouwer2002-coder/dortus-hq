# Pro-Short Click Joints Pro: "Will this elbow bend too far?" (robot met rig, Figure from rig, elleboog met eindstop 140°, rood voorbij de stop, pose, eindbeeld $19)

- status: Daan ja mits eindbeeld (#796 moet 1); eindbeeld r2 gedaan, nakeuring alleen het eindbeeld in het nieuwe keurissue
- kanaal: yt-short
- soort: video
- product: click-joints-pro
- opdracht: koerswijziging hoofdchat 3 dec 07:55 (minstens elke tweede Short Pro, eindbeeld "Click Joints Pro, $19", dortus.com/yt/ in de beschrijving)
- bestand: `marketing/wachtrij/yt-short-pro-elleboog.mp4` (1080x1920, 30/1, 521 beelden, 17,37 s; 0 stappen buiten 1/30 s; GEZIEN met ffprobe). sha256 begint met 846506b6b5b8987c (r2, nieuw eindbeeld vanaf beeld 431; beeld 0 tot 430 gelijk aan de gekeurde film, alleen opnieuw gecodeerd, gemiddeld verschil onder 0,4 per pixel, GEZIEN).
- geluid_check: GOED, gemiddeld -13,5 dB, piek -1,5 dB (GEZIEN). Alleen muziek (Mixkit 623, zoals regisseur-43 tot 55), geen stem, geen bromtoon.
- mpdecimate: 199 bijna gelijke beelden, waarvan 90 het stilstaande eindbeeld; de rest is echte rust in de opname (weergave staat stil terwijl de muis naar een knop gaat). Tijdstempels gelijkmatig, geen hapering.
- plaatsen: geen datum; de hoofdchat kiest de eerste vrije plek. Related video: 4-3l3MZZWPc (zoals de andere Shorts).
- eerste beeld: `commercie/filmpjes/regisseur-56/eerste-beeld.jpg` (gekleurde robot loopt, rechterhand omhoog met gebogen elleboog, vraag erboven). Blinde test niet nodig voor Shorts (visie 1 dec).
- beeld: echte schermopname van Blender 5.3.0 met interface onder Xvfb 1080x1920 (`commercie/filmpjes/regisseur-56/neem_op.sh`), Click Joints Pro van main. De robot van Dortus (eigen werk) met rig en huid. In beeld met de echte muis: klik op Figure from rig, Exploded view (delen in kleur), klik op de rechteronderarm, echte sleep op Bend tot de stop (140,3°) en voorbij (150°, onderarm rood), terug, N verbergt de zijbalk, kleur en pose terwijl de muis de weergave draait. Vangnet leeg.
- eerlijk: het paneel in beeld zegt "Right elbow · Hinge · 0–140° · mirror" en "Bends 0° to 140°"; de zin "Elbows and knees get a hinge with a stop" klopt met de lijst (elleboog 0–140°, knie 0–120°). De hook en het poseerstuk komen uit het einde van dezelfde opname (montage, geen nagebouwd beeld). Muiswijzer in de montage getekend op de echte plek (muis.txt). Nergens staat dat wij printten, dat het past of dat het klikt; wel "Print the Fit test strip first: every printer is different".
- lengte: 17,4 s, korter dan de 30 tot 50 s uit de brief; het verloop is echt en snel (zoals Thijs vroeg), uitrekken zou slepen. Zeg het als het langer moet.

## Tijdlijn (GEZIEN)
| film | wat | tekst |
|---|---|---|
| 0 tot 1,5 s | gekleurde robot loopt, elleboog gebogen | Will this elbow / bend too far? |
| 1,5 tot 3,2 s | echte klik op Figure from rig | Your rig in Blender. / One click: Figure from rig |
| 3,2 tot 5,4 s | Exploded view, delen in kleur | Elbows and knees get / a hinge with a stop |
| 5,4 tot 7,65 s | klik op de onderarm, sleep tot 140° | The elbow stops / at 140° |
| 7,65 tot 10,2 s | voorbij de stop, onderarm rood | Too far? Red shows / where parts hit |
| 10,2 tot 12,0 s | kleur | Then pose it / before you print |
| 12,0 tot 14,4 s | pose | Print the Fit test strip first: / every printer is different |
| 14,4 tot 17,4 s | eindbeeld r2 (`commercie/filmpjes/regisseur-56/eindbeeld56-r2.jpg`) | CLICK JOINTS PRO $19, labels Neck ball, Elbow hinge, Hip ball, Knee hinge, inzet 'stop' en 0°, LINK IN RELATED VIDEO |

## Titel en beschrijving (YouTube)
Titel: `Will this elbow bend too far? Blender figure joints with a stop #blender #3dprinting`

Beschrijving:
```
Click Joints Pro ($19): https://dortus.com/yt/
Figure from rig turns your rigged figure into printable parts in one click. Elbows and knees get a hinge with an end stop; bend past it and Blender shows red where the parts hit.
Print the Fit test strip first: every printer is different.
Free version (ball and pin joints): search "Click Joints" in Blender > Get Extensions.
```

## Ronde 2 eindbeeld (do 3 dec ±10:45 NL, Daan #796 moet 1)
Het eindbeeld van #514 zei "Hinge 0–135°" bij elleboog en knie en "135°" in de knie-inzet; de film zegt 140° en de knie is in Pro 0–120°. Gekozen voor Daans tweede optie: **de getallen weg**, zodat het eindbeeld met geen enkele versie of film botst. De render zelf komt uit 1.2.9 (knie in de inzet op 135° gebogen), dus een nieuw getal als 120° naast die boog zou niet kloppen. Labels nu "Neck ball", "Elbow hinge", "Hip ball", "Knee hinge"; in de inzet "stop" in plaats van "135°" (0° blijft). `commercie/filmpjes/regisseur-56/eindbeeld56_r2.py`. Film: 521 beelden, 30/1, 17,367 s, 0 stappen buiten 1/30 s, geluid_check GOED (-13,5 dB, piek -1,5 dB), geluid ongewijzigd gekopieerd (GEZIEN). 10 beelden bekeken (0, 60, 170, 230, 265, 330, 400, 430, 431, 520).
