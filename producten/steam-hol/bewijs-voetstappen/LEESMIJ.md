# Voetstapjes waar helden lopen (Sanne, #497, Iris #533 tweede punt), alleen op tak `hol2-proef`

Iris speelde als nieuwe speler en haalde verdieping 3 pas op 1023 s: haar eerste 5 vallen stonden links, bijna alle helden namen de ladders rechts. "Een nieuwe speler ziet niet waar de helden lopen." Dat was nergens te zien.

Wat er veranderde voor de speler:
- **Op een lege plek waar helden langskomen staan voetstapjes** in de looprichting (een rijtje van 3 lichte stapjes per kant waarvan helden komen). (`hol2/lus_teken.gd` `_teken_voetstappen`)
- **Een lege plek waar niemand komt wordt donker**, zodat je hem vanzelf overslaat.
- Zakt de schat (verdieping 3), dan lopen helden anders en rekenen de voetstapjes opnieuw (`hol2/lus.gd` `kant_cached`).

Meting (GEZIEN, `systemen/toetsen/koper_hol2.gd`, 12 zaden, 1500 s, Godot 4.3 headless op Linux). Twee nieuwe kopers, allebei als koper n (eerste 42 s niets, daarna elke 10 s):

| koper | wat hij doet | verdieping 3 mediaan (s) | snelste en traagste | gestolen goud mediaan |
|---|---|---|---|---|
| n | nieuwe val op de beste plek | 542 | 492 tot 682 | 5 |
| s | nieuwe val op een lege plek op de gok | 691,5 | 502 tot 812 | 18,5 |
| v | op de gok, maar alleen plekken met voetstapjes | 542 | 472 tot 702 | 4,5 |

Wie alleen op voetstapjes bouwt, komt dus even snel als de beste koper (GEZIEN in de meting). Dat een echte speler de voetstapjes ziet en volgt is een GOK; Iris speelt het na als nieuwe speler. CSV in `platformen/steam/data/hol2-voetstappen/`.

Beelden (GEZIEN): Godot 4.3 onder Xvfb, `--write-movie --fixed-fps 2 -- hoogte=240 film=2 zaad=11 duur=95 schaal=1`, beeld 380 (95 s), scherm 2000 breed. `strook-95s-ware-maat.png`, `links-95s-2x.png`, `rechts-95s-2x.png`, en 6x: `plek-met-voetstappen-6x.png`, `plek-zonder-helden-6x.png`. Log `film2-zaad11-95s.log`, 0 SCRIPT ERROR.

Toetsen (GEZIEN, Linux): toets_hol2 0 FOUT met 3 regels erbij (`hol2_voet.gd`), de 11 van main 0 FOUT.
