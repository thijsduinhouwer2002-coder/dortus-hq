# Pro-Short Click Joints Pro: "Will your print bend like your rig?" (kniegrens 0 tot 90° in de rig, echte klik op Figure from rig, lijst "from rig" en "mirror", knie tot de stop en rood voorbij, kleur en pose, eindbeeld $19)

- status: ingepland za 5 dec 21:00, https://youtube.com/shorts/igoHA3L2bf8 (hoofdchat 3 dec)
- kanaal: yt-short
- soort: video
- product: click-joints-pro
- opdracht: koerswijziging hoofdchat 3 dec 07:55 (minstens elke tweede Short Pro, eindbeeld "Click Joints Pro, $19", dortus.com/yt/ op de eerste regel). Recept van de Meter (`organisatie/meten/wat-werkt.md`): korte vraag over één probleem vóór het printen, Pro-functie in beeld. Nieuw: Pro leest de grenzen uit je eigen rig (56 was de eindstop, 57 de Fit test strip).
- bestand: `marketing/wachtrij/yt-short-pro-rig-grens.mp4` (1080x1920, 30/1, 473 beelden, 15,77 s; 0 stappen buiten 1/30 s; GEZIEN met ffprobe). sha256 begint met f13d385f2461c23f.
- geluid_check: GOED, gemiddeld -13,5 dB, piek -1,5 dB (GEZIEN). Alleen muziek (Mixkit 623 vanaf 175,9 s, zoals 43 tot 57), geen stem, geen bromtoon.
- mpdecimate: 168 bijna gelijke beelden, waarvan 90 het stilstaande eindbeeld; de rest is echte rust in de opname (muis onderweg). Tijdstempels gelijkmatig, geen hapering (GEZIEN).
- plaatsen: geen datum; de hoofdchat kiest de eerste vrije plek. Related video: 4-3l3MZZWPc (zoals de andere Shorts).
- eerste beeld: `commercie/filmpjes/regisseur-58/eerste-beeld.jpg` (gekleurde robot loopt, vraag erboven). Blinde test niet nodig voor Shorts (visie 1 dec).
- beeld: echte schermopname van Blender 5.3.0 met interface onder Xvfb 1080x1920 (`commercie/filmpjes/regisseur-58/neem_op.sh`), Click Joints Pro van main (label 1.2.12; Figure from rig, grenzen uit de rig en spiegelen zitten ook in de live Pro: de gekeurde rig-Short wnbd8g0cFg8 en de elleboog-Short 56 tonen al "from rig" en "mirror" in de lijst). Vooraf (geen beeld nagebouwd): de rig van de robot heeft een Limit Rotation op de linkerknie van 0 tot 90° (zoals een rigger die zet). In beeld met de echte muis: echte klik op Figure from rig, de lijst, klik op het linkeronderbeen, echte sleep op Bend tot de stop en voorbij (rood), terug, dan kleur en pose terwijl de muis de weergave draait. Vangnet leeg (GEZIEN, `film.json`).
- inzoomen: alleen uitsnijden in de montage (lijst in het paneel ±2,3x, knie en figuur).
- eerlijk: "Pro reads the limit and mirrors it" = `rig.grens_x` (Limit Rotation om X, eigen ruimte, of IK-grens) en `spiegel_stops` ("from rig" en "mirror" staan echt in de lijst). "The knee stops at 90°, like the rig": stap 3 zegt "Bends 0° to 90°", de sleep stopt op 89,96° en daarna wordt het rood. "Knee limit in my rig: 90°" klopt met de rig in de opname. Nergens staat dat wij printten, dat het past of dat het klikt; wel "Print the Fit test strip first: every printer is different". Eindbeeld is het gekeurde eindbeeld56-r2 (Daan ja #802).
- lengte: 15,8 s, korter dan de 30 tot 50 s uit de brief; het verloop is echt en snel (56 was 17,4 s).

## Tijdlijn (GEZIEN, `commercie/filmpjes/regisseur-58/tijdlijn.json`)
| film | wat | tekst |
|---|---|---|
| 0 tot 1,5 s | gekleurde robot loopt | Will your print bend / like your rig? |
| 1,5 tot 5,4 s | echte klik op Figure from rig, delen krijgen kleur, inzoomen op de lijst (Left knee 0–90° from rig, Right knee mirror) | Knee limit in my rig: 90°. / One click: Figure from rig, dan Pro reads the limit / and mirrors it |
| 5,4 tot 8,6 s | klik op het onderbeen, sleep op Bend tot 90°, voorbij de stop rood "+N° past limit", terug | The knee stops / at 90°, like the rig, dan Too far? Red shows / where parts hit |
| 8,6 tot 12,8 s | kleur en pose | Then pose it / before you print, dan Print the Fit test strip first: / every printer is different |
| 12,8 tot 15,8 s | eindbeeld r2 (`commercie/filmpjes/regisseur-56/eindbeeld56-r2.jpg`) | CLICK JOINTS PRO $19, LINK IN RELATED VIDEO |

## Titel en beschrijving (YouTube)
Titel: `Will your 3D print bend like your rig? Blender rig limits to printable joints #blender #3dprinting`

Beschrijving:
```
Click Joints Pro ($19): https://dortus.com/yt/
Already set joint limits in your rig? Figure from rig reads them. A knee limited to 90 degrees in the rig gets a hinge that stops at 90 degrees, and a knee without a limit of its own gets the same range from the other side. Drag past the stop and red shows where the parts would hit.
Print the Fit test strip first: every printer is different.
Free version (ball and pin joints): search "Click Joints" in Blender > Get Extensions.
```
