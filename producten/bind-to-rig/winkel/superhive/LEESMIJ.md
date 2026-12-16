# Superhive-galerij Click Bind (2:1), 16 dec 2026

Vier galerijbeelden van 2400x1200 naast het hoofdbeeld `../1-hoofdbeeld-2400x1200.jpg` (samen 5, het minimum van Superhive). Donkere stijl van het hoofdbeeld. Geen prijs en geen "free" in beeld.

| bestand | wat |
|---|---|
| `g2-arm-omhoog.jpg` | drie echte frames uit de clip (15, 83, 195), alleen de Click Bind-figuur: T-pose, arm halverwege, arm omhoog |
| `g3-meetbewijs.jpg` | getallen uit `../meting/avatar-meting.json` en de foutzin uit het log; rechts een eigen close-up van het bovenlijf van beide figuren (niet de render van het hoofdbeeld) |
| `g4-handen.jpg` | één hand van AvatarSample_D, vingers 60 graden gebogen, duim recht; reportregels uit de meting |
| `g5-grenzen.jpg` | grens (knie 85, dij 60 graden, schoen vervormt) en CesiumMan met 0 en 0 punten zonder gewicht (`../meting/cesium-meting.json`) |
| `keuring.md` | keuring Daan (ronde 1 nee om g3, nakeuring ja, 8/8/8) |

Opnieuw maken (W = werkmap van `../maak.py`, met avatar.blend, cesium.blend, clip/ en meting):
```
$B -b $W/avatar.blend --factory-startup -P render_2x1.py -- avatar $W/sh
$B -b $W/avatar.blend --factory-startup -P render_2x1.py -- schouder $W/sh
$B -b $W/cesium.blend --factory-startup -P render_2x1.py -- cesium $W/sh
python3 opmaak_2x1.py $W $W/sh .
```
`opmaak_2x1.py` zet alleen achtergrond, tekst en kaders; figuren gelijkmatig geschaald of bijgesneden, nooit uitgerekt. Alleen bij g3 lopen de afgesneden armen aan de zijkant zacht uit (alfa aan de rand).
