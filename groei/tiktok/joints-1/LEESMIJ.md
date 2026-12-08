# TikTok: "Joints you can print? Part 1" (issue #1171)

Film: `film-stil.mp4` (19,1 s, 1080x1920, 30 bps, stil). Eerste beeld: `eerste-beeld.png`.

## Wat je ziet (alles echt)
1. 0 tot 1,5 s: hook "Want your print to move?" + PART 1 op het kantelbeeld uit stap 4.
2. 1,5 tot 6,5 s: echte opname van de live gewricht-maker (dortus.com/tools/joint/, bestanden md5 gelijk aan live, GEZIEN): voorbeeldarm laden, op de arm klikken, Make joint. 1,35 keer versneld.
3. 6,5 tot 9,3 s: de twee delen in de kijker van de tool (2x scherpe schermafdrukken, model gedraaid met de muis).
4. 9,3 tot 16,3 s: de twee echte STL's die de tool gaf (`example-arm_ball.stl`, `_socket.stl`) in het midden doorgesneden: bal zakt in de kom en kantelt 25 graden heen en terug. Vorm niet veranderd (`bewijs.mjs`).
5. 16,3 tot 19,1 s: eindbeeld dortus.com/tools/joint.

Uitslag van de tool (GEZIEN): "Ball joint: 7.0 mm ball, 0.20 mm clearance. Room to tilt 30 degrees in every direction before the parts meet (that is the stop). Socket opening 6.0 mm."

Model: voorbeeldarm van Dortus (95 mm), CC0, staat in de tool zelf. Meetverzoeken naar analytics zijn tijdens de opname geblokkeerd (vervuilt de cijfers niet).

## Opnieuw maken
`node opname.mjs && node bewijs.mjs && python3 maak_film.py` (vraagt de site-repo dortus in /home/claude/dortus).

## Plaatsen (hoofdchat of Roep)
- Posttekst: `Part 1: add a ball joint to any STL, free in your browser. Click where it should bend, get a ball part and a socket part. Print one joint first and check the fit. #3dprinting #3dprint #articulated #stl`
- Link in bio of eerste commentaar: https://dortus.com/tools/joint/?utm_source=tiktok&utm_campaign=joints
- AI-vraag van TikTok: eerlijk ja aanvinken als de stem van ElevenLabs eronder staat (besluit 3 dec 15:48).

## Voorleestekst (ElevenLabs, Max), zin voor zin
1. Want your print to move?
2. Load your STL and click where it should bend.
3. Hit Make joint.
4. You get a ball on one part and a socket on the other.
5. Cut in half, you can see the ball sitting in the socket.
6. Point two millimeter clearance, and room to tilt thirty degrees each way.
7. Free in your browser at dortus dot com slash tools slash joint.
