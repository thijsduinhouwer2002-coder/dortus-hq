# Regisseur 64: Pro-Short "How far will this elbow bend?" (houten tekenpop, elleboog, $19), vr 4 dec 2026

Geen open regisseur-issue. Pro-Shorts staan ingepland t/m wo 9 dec (tekenpop knie, DsQa64zp9eA); deze is voor de volgende Pro-plek, voorstel do 10 dec 21:00. Waarom dit onderwerp: de korte vraag over een buiging doet het het best ("How far will this knee bend?" tekenpop KCJsdsBxYXU 1.076 weergaven op de eerste dag, lcUBuWMaJ_A 1.325; GEZIEN, scorebord 4 dec). Nu dezelfde vraag voor de elleboog, met wat alleen Pro kan: de stop komt uit de rig.

Opgenomen in een cloudsessie: Blender 5.3.0 van download.blender.org met interface onder Xvfb 1080x1920, Click Joints Pro van main (`PRO_VERSIE=1.2.12 bash producten/blender-gewrichten/e2e/maak_zip.sh betaald`), xdotool, mss en python-xlib in /tmp/pylib, echte muis, beeld voor beeld 30 bps (`regisseur-30b/proces8.py`).

- `neem_op.sh` (±6 min): zoals 63 r2, maar `CJ8_KNIE="Right elbow"` en `CJ_PAN=0`. Eerste opname met PAN 140 (zoals 63): het label "Right elbow 0–140°" en de onderarm vielen onder het paneel; weggegooid.
- Uitkomst (`film.json`, `opname.log.gz`, GEZIEN): 9 gewrichten, 10 delen; weergave bij de elleboog -91,3 graden (van opzij); rechterelleboog stop 140,0°, bij de stop 139,8°, rood 150,0° (7 vlakken, "+10° past limit"); pose g_zwaai_achter_loop (rechterelleboog 135° gebogen, die staat op het eerste beeld) met 0 botsingen en 0 rode vlakken; vangnet leeg.
- `montage64.py` met `plan64.json`: `python3 montage64.py <opnamemap> 623.mp3 uit.mp4 ../regisseur-62/eindbeeld62.jpg` (muziek https://assets.mixkit.co/music/623/623.mp3 met curl). Eindbeeld = dat van 62 ($19, dortus.com/yt). Zoom op het elleboogstuk: [330, 860, 640]; hook en kleur 140 px naar links omdat PAN 0 is.
- Controle (GEZIEN): 567 beelden 30/1, 18,90 s, 0 stappen buiten 1/30 s, geluid_check GOED (-13,4 dB, piek -1,5 dB). Zelf bekeken: eerste beeld groot, ±30 beelden over de film, het elleboogstuk in `elleboogstuk.jpg` (7,8 / 8,4 / 9,6 s).
- Niet gedaan (kan uit #840): kerflijntjes in het hout bij heup en knie op het eerste beeld.
