# Ladder zonder hikje (Olaf, 28 nov ±23:45 NL, #333, automatische keurder C1)

**Wat de speler ziet:** een held die de ladder af gaat of terug omhoog klimt, zet nu elk beeld één stap. Eerst stond om de 6 beelden één beeld stil (klimklok 0,1 s tegen 12 beelden per s), hetzelfde soort hikje als bij "het lagt" (Thijs 28 nov). Afdalen en klimmen gaan daardoor 20% sneller (12 in plaats van 10 spelpx per s); per stap zet elke soort evenveel hele spelpixels als eerst.

**Bewijs (GEZIEN, Godot 4.3 Linux onder Xvfb, `--fixed-fps 12`, hoogte 96, vers=1 zaad=11):**
- `afdalen-voor-boven-na-onder-3x.png`: beeld 24 tot 43, de eerste held (Geert) op de ladder. Boven main: beeld 26, 32 en 38 staan stil (rood). Onder na: elk beeld een stap.
- `voor-main.txt` en `na.txt` (`systemen/toetsen/meet_klim.gd`, 240 beelden met ±3 ms wiebel): op 12 per s 1 px in 200 van 240 beelden (83%), nu 230 van 240 (96%; de 10 andere komen van de wiebel, die hier als vrije optelling pessimistisch is). Op 24 per s eerst een onregelmatig patroon (0 1 0 0 1 0 1), nu precies om het andere beeld.
- `toetsen.txt`: 11 toetsen 0 FOUT. De sneller klimmende held liet zien dat een held die in de eerste 0,2 s van een val bewaard werd, na herstel niet naar het midden van de put schoof (`val_x` stond niet in de save). Nu wel (`held_opslag.gd`).
- Films van 80 s op 96 en 200 px: 0 SCRIPT ERROR (`film-96-na.log`, `film-200-na.log`; `film-96-voor-main.log` ter vergelijking). Eerste vangst 7,1 s (was 8,2 in de film van main; de namen verschillen tussen runs, dus GOK hoeveel daarvan door het klimmen komt).
