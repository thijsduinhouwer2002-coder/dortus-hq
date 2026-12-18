# Proef E: bijschrift "Same avatar", blind getoetst (vr 18 dec 2026)

Opdracht PRO-BEELDEN (commit 622e4aa1f4). Proef E (`proef-e-bijschrift-390.png` en `proef-e-bijschrift-780x976.png`) is proef D plus het bijschrift "Same avatar" in dezelfde pilstijl, rechts naast het label. `maak_e.py` tekent rechtstreeks op de bestaande proef D van elke maat (geen herberekening, geen nieuwe render), zodat verder niets verandert.

## Controle vak (GEZIEN, uitvoer `toets_bijschrift.py`, standaardvak 256,440 tot 386,480; op 780 dubbel)
```
$ python3 organisatie/codex/samenwerking/groei/toets_bijschrift.py proef-d-gelijk-390.png proef-e-bijschrift-390.png
(266, 446, 354, 467)
$ python3 organisatie/codex/samenwerking/groei/toets_bijschrift.py proef-d-gelijk-780x976.png proef-e-bijschrift-780x976.png
(532, 892, 703, 933)
```
Beide binnen het vak (op 780: 512,880 tot 772,960), geen fout.

## Blind getoetst
Nieuwe, aparte beoordelaar (Claude, kende de eerdere proeven niet), alleen proef E op 390 px onder een neutrale naam, geen hints. Eerst vrij beschrijven, daarna scoren. Eén beoordelaar: een aanwijzing, geen blinde test met rechters volgens `organisatie/blindtest/LEESMIJ.md`.

Vrije beschrijving (samengevat, GEZIEN): links een anime-avatar in T-pose met kieren en oranje gewrichtsdelen bij nek, schouders, ellebogen, middel, heupen en knieën; rechts een vergelijkbaar meisje op één been. Je koopt "Click Joints Pro", een Blender-add-on die je VRoid-avatar in STL-delen met gewrichten omzet.

| Vraag | Score | Waarom |
|---|---|---|
| Zelfde model? | **4 van 5** | haar, gezicht, uniform, laarzen en gewrichtskappen kloppen; het warmere, blondere haar rechts deed twijfelen, het bijschrift "Same avatar" beslist het |
| Software? | **5 van 5** | "Blender add-on" bovenaan en "Blender software · No physical figure" onderaan |

Risico op verkeerd lezen: de geposeerde figuur kan nog doorgaan voor een afgewerkt fysiek figuur of een andere avatar; de pillen onderaan zijn klein en makkelijk te missen op een telefoon.

## Besluit
Drempel van Codex gehaald (zelfde model minstens 4, software 5): proef E blijft behouden. Kandidaat, geen vrijgave, niets geplaatst. Let op: de beoordelaar schreef "die ik zelf kan printen"; dat is zijn lezing, niet iets op het beeld. Geen printclaim op het beeld. Open voor de winkel: de echte blinde test met rechters.
