# TikTok: "Joints you can print? Part 1" versie 2 (issue #1171)

Na nee Lotte #1172 (eerste beeld plat en onherkenbaar, webstuk te lang en te klein). Film: `film-stil.mp4` (15,1 s, 1080x1920, 30 bps, stil). Eerste beeld: `eerste-beeld.png`. Versie 1 staat in `../joints-1/`.

## Wat je ziet (alles echt)
1. 0 tot 4,5 s: eigen ledenpop (`figuur.stl`, 122 mm, CC0 Dortus, met code gemaakt: `maak_figuur.mjs`) met licht en schaduw. Het paarse hoofd is het echte baldeel uit de tool, het lijf het echte komdeel. Het hoofd kantelt vanaf beeld 1 om het midden van de bal, hooguit 25 graden (de tool zegt 30). Hook "Want your print to move?" en PART 1 tot 1,5 s.
2. 4,5 tot 6,8 s (2,3 s, Moet 3): de echte gewricht-maker (zelfde bestanden als dortus.com/tools/joint/, meetverzoeken geblokkeerd), scherpe schermafdrukken 2x, ingezoomd: klik op de nek, Make joint, de twee delen.
3. 6,8 tot 12,3 s: de twee echte STL's (`figuur_ball.stl`, `figuur_socket.stl`) in het midden doorgesneden: hoofd zakt met de bal in de kom en kantelt. Vorm niet veranderd (`toon.mjs`).
4. 12,3 tot 15,1 s: eindbeeld dortus.com/tools/joint.

Uitslag van de tool (GEZIEN): "Cut at 97.7 mm of 122.0 mm. Width here 14.0 mm, ball 8.0 mm." en "Ball joint: 8.0 mm ball, 0.20 mm clearance. Room to tilt 30 degrees in every direction before the parts meet (that is the stop). Socket opening 6.8 mm."

## Opnieuw maken
`npm i && node maak_figuur.mjs`, STL in de tool (of de twee STL's hier naar `rauw/` kopiëren), `node opname_web.mjs && MODE=pop N=135 node toon.mjs && MODE=snede N=165 node toon.mjs && python3 maak_film.py` (vraagt de site-repo dortus in /home/claude/dortus).

## Plaatsen (hoofdchat of Roep), pas na ja van Daan of Lotte
- Posttekst: `Part 1: add a ball joint to any STL, free in your browser. Click where it should bend, get a ball part and a socket part. Print one joint first and check the fit. #3dprinting #3dprint #articulated #stl`
- Link in bio of eerste commentaar: https://dortus.com/tools/joint/?utm_source=tiktok&utm_campaign=joints
- AI-vraag van TikTok: eerlijk ja aanvinken als de stem van ElevenLabs eronder staat (besluit 3 dec 15:48).

## Voorleestekst (ElevenLabs, Max), zin voor zin
1. Want your print to move?
2. This head tilts on a ball joint.
3. Click where it should bend, and hit Make joint.
4. You get a ball part and a socket part.
5. Cut in half, the ball sits in the socket.
6. Point two millimeter clearance, and room to tilt thirty degrees each way.
7. Free in your browser at dortus dot com slash tools slash joint.
