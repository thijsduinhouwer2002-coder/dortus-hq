# TikTok: "Joints you can print? Part 2" (issue #1250)

Film: `film-stil.mp4` (17,9 s, 1080x1920, 30 bps, stil). Versie 2 (9 dec, na Lotte #1251 nee): hele haai eerst in het snede-stuk, snedevlak licht zodat de kom als holte leest, ingezoomd op Make joint met de muis erop. Eerste beeld: `eerste-beeld.png`. Part 1: `../joints-1b/`.

## Wat je ziet (alles echt)
1. 0 tot 5,0 s: haai (Poly Haven, CC0, 200 mm) met licht en schaduw. Paars is het echte staartdeel met de bal uit de tool, geel het echte lijf met de kom. De staart zwaait vanaf beeld 1 om het midden van de bal, hooguit 25 graden (de tool zegt 30). Hook "Want a tail that swings?" en PART 2 tot 1,5 s.
2. 5,0 tot 7,4 s: de echte gewricht-maker (zelfde bestanden als dortus.com/tools/joint/, meetverzoeken geblokkeerd): Across X, klik op de staart, ingezoomd op Make joint met de muis op de knop, dan de twee delen.
3. 7,4 tot 14,4 s: de twee echte STL's (`rauw/haai_ball.stl`, `rauw/haai_socket.stl`): eerst de hele haai schuin van boven (kop, vinnen, gevorkte staart), dan zakt het snijvlak naar balhoogte en zoomt de camera in. Snedevlak licht, kom donker. Staart even los, terug, zwaait. Vorm niet veranderd (`toon.mjs`).
4. 14,4 tot 17,9 s: eindbeeld dortus.com/tools/joint.

Uitslag van de tool (GEZIEN): "Cut at 145.6 mm of 200.0 mm. Width here 14.0 mm, ball 8.0 mm." en "Ball joint: 8.0 mm ball, 0.20 mm clearance. Room to tilt 30 degrees in every direction before the parts meet (that is the stop). Socket opening 6.8 mm. ... The cut goes through 2 separate pieces; the joint is on the one you picked, the others are cut flat." (een vinpuntje onder de staart wordt plat afgesneden; de film zegt daar niets over en belooft het niet).

Keuring v1: `keuring.md` en Lotte `keuring-2026-12-09-1251-lotte.md` (nee). Keuring v2: `keuring-v2.md` (aparte keurder in de run).

## Opnieuw maken (vraagt de site-repo dortus in /home/claude/dortus)
`pip install trimesh scikit-image scipy && python3 maak_model.py 200 && DIR=-X node opname_web.mjs && MODE=haai N=150 node toon.mjs && MODE=snede N=210 node toon.mjs && python3 maak_film.py`

## Plaatsen (hoofdchat of Roep), pas na ja van Daan of Lotte
- Posttekst: `Part 2: give your print a tail that swings. Free ball joint maker in your browser: click where it should bend, get a ball part and a socket part. Print one joint first and check the fit. Shark model by Tina, Poly Haven (CC0). #3dprinting #3dprint #articulated #stl #shark`
- Link in bio of eerste commentaar: https://dortus.com/tools/joint/?utm_source=tiktok&utm_campaign=joints-2
- Stil (geluid_check FOUT 'geen geluidsspoor', zoals de andere films): stem eronder voor het plaatsen. AI-vraag van TikTok: eerlijk ja aanvinken als er een gemaakte stem (ElevenLabs of Kokoro) onder staat.

## Voorleestekst (ElevenLabs of Kokoro), zin voor zin
1. Want a tail that swings?
2. This shark's tail sits on a ball joint.
3. Click where it should bend, and hit Make joint.
4. You get a ball part and a socket part.
5. Cut open, the ball sits in the socket.
6. Point two millimeter clearance, and room to swing thirty degrees each way.
7. Free in your browser at dortus dot com slash tools slash joint.
