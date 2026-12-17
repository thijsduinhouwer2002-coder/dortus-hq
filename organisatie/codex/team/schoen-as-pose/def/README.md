# SCHOEN-AS-POSE: dijas tegen wereld-z bij gebogen knie (VRoid D, E, F, beide benen)

Opdracht van Codex, 17 dec. Niets in `producten/` gewijzigd, niets geplaatst. Gebouwd op [schoen_bot.py](../../schoen-bot/README.md) (zelfde laden, pose, sets en maten).

## Varianten
- **v1** Click Bind 0.2.3 (`git archive HEAD`, commit 58add6dcaa), kern.py op LF.
- **v2** v1 plus `team/schoen-bot/schoen-los.patch` (patch -p4).
- **v3** v2 plus `click-bind/schoen-as/as.patch` (patch -p1): hoogte langs de dijas in plaats van wereld-z.

Het script legt per variant vast of kern.py `schoen_los` en `aslijn` bevat (json `kern_bevat`): v1 geen van beide, v2 alleen schoen_los, v3 beide. GEZIEN.

## Eén commando per model
```
"C:/Users/thijs/Tools/blender/blender-5.3.0-windows-x64/blender.exe" -b --factory-startup --python-exit-code 1 -P as_pose.py -- C:/Users/thijs/Projects/dortus-uitgaven/click-bind-modellen/D.glb uit <map v1> <map v2> <map v3>
```
Elke map bevat een eigen `click_bind`. Het script bindt drie keer (een keer per variant), meet beide kanten en plakt het beeld. Duur GEZIEN: ongeveer 3 min per model.

Pose per kant: dij 60 graden naar voren, knie 85 graden naar achteren, het andere been in rust. Sets uit de eigen VRoid-gewichten van het gebogen been: schoen = voet+tenen >= 0,5; enkel = onderbeen >= 0,5 en geen schoen; **grens = randen met één punt in schoen en één in enkel** (nieuw). Rek = randverlenging in % van rust (max/p99), afw = verplaatsing tegen de eigen VRoid-gewichten in % van de modelhoogte (max/p95).

## Uitslag (GEZIEN, [D.json](D.json), [E.json](E.json), [F.json](F.json))
| model | kant | variant | schoen rek | enkel rek | grens rek (randen) | been_r rek | been_l rek | alles rek | schoen afw | enkel afw |
|---|---|---|---|---|---|---|---|---|---|---|
| D | r | eigen | 0/0 | 46/23 | 0/0 (38) | 199/48 | 46/0 | 320/2,8 | 0 | 0 |
| D | r | v1 | 322/172 | 139/120 | 84,5/84,0 | 322/160 | 95/10 | 509/27 | 7,0/6,1 | 4,9/3,6 |
| D | r | v2 | 0/0 | 0,7/0,1 | 0/0 | 321/101,2 | 95/0 | 509/9,5 | 0/0 | 1,91/0,58 |
| D | r | v3 | 0/0 | 0,6/0,1 | 0/0 | 321/100,6 | 95/0 | 509/9,5 | 0/0 | 1,92/0,58 |
| D | l | eigen | 0/0 | 46/23 | 0/0 (38) | 107/0 | 114/47 | 333/2,4 | 0 | 0 |
| D | l | v1 | 318/184 | 140/122 | 84,4/83,8 | 328/12 | 318/165 | 501/27 | 7,2/6,3 | 5,0/3,9 |
| D | l | v2 | 0/0 | 0,8/0,1 | 0/0 | 328/0 | 288/95,1 | 501/9,0 | 0/0 | 1,91/0,58 |
| D | l | v3 | 0/0 | 0,7/0,1 | 0/0 | 328/0 | 288/94,7 | 501/9,0 | 0/0 | 1,92/0,58 |
| E | r | eigen | 0/0 | 33/16 | 0/0 (72) | 90/34 | 53/0,5 | 126/3,5 | 0 | 0 |
| E | r | v1 | 574/210 | 104/90 | 117/115 | 574/184 | 268/1,7 | 574/44 | 10,0/6,9 | 3,2/2,1 |
| E | r | v2 | 0/0 | 0,9/0 | 0/0 | 222,7/81,2 | 268/1,7 | 512,7/10,1 | 0/0 | 1,90/0,52 |
| E | r | v3 | 0/0 | 0,8/0 | 0/0 | 221,8/80,6 | 268/1,7 | 510,0/10,1 | 0/0 | 1,90/0,52 |
| E | l | eigen | 0/0 | 33/16 | 0/0 (72) | 54/0 | 90/36 | 126/3,5 | 0 | 0 |
| E | l | v1 | 577/213 | 116/96 | 112/110 | 139/0 | 577/203 | 577/44 | 10,1/6,9 | 3,5/2,4 |
| E | l | v2 | 0/0 | 0,9/0 | 0/0 | 199,7/0 | 274,2/117,6 | 294,7/9,4 | 0/0 | 1,90/0,52 |
| E | l | v3 | 0/0 | 0,8/0 | 0/0 | 195,9/0 | 274,2/**118,0** | 288,4/9,3 | 0/0 | **1,91**/0,52 |
| F | r | eigen | 0/0 | 41/21 | 0/0 (72) | 78/35 | 57/0 | 113/3,5 | 0 | 0 |
| F | r | v1 | 646/233 | 148/122 | 132/131 | 646/215 | 42/0 | 646/46 | 11,6/8,3 | 5,2/3,7 |
| F | r | v2 | 0/0 | 0,7/0 | 0/0 | 245,7/70,8 | 42/0 | 301,1/9,1 | 0/0 | 1,77/0,50 |
| F | r | v3 | 0/0 | 0,6/0 | 0/0 | 241,5/**71,5** | 42/0 | 300,8/9,1 | 0/0 | 1,77/0,50 |
| F | l | eigen | 0/0 | 41/21 | 0/0 (72) | 65/0 | 78/37 | 113/3,5 | 0 | 0 |
| F | l | v1 | 586/235 | 149/120 | 126/126 | 167/0 | 586/217 | 586/49 | 11,5/8,3 | 5,2/3,7 |
| F | l | v2 | 0/0 | 0,8/0 | 0/0 | 251,8/0 | 206,7/93,1 | 292,3/9,6 | 0/0 | 1,77/0,50 |
| F | l | v3 | 0/0 | 0,7/0 | 0/0 | 247,2/0 | 206,7/**93,4** | 291,6/9,6 | 0/0 | 1,77/0,50 |

Vet = v3 slechter dan v2 (alle verschillen hooguit 0,7 procentpunt p99 of 0,01 afw).

Gewichtsverschil v3 tegen v2 (GEZIEN, halve som van absolute verschillen per punt, zoals Codex):
| model | punten | > 1% | max | in schoen/enkel (r, l) | v2 tegen v1 > 1% |
|---|---|---|---|---|---|
| D | 25152 | 0 | 0,0025 | 0 / 0 | 1103 |
| E | 18743 | 0 | 0,0097 | 0 / 0 | 1967 |
| F | 19086 | 1 | 0,0100 | 0 / 0 | 1978 |

Controle: de v1- en v2-regels voor het rechterbeen zijn gelijk aan de SCHOEN-BOT-tabel (D v1 schoen 322/172, E v2 been_r 223/81, F v2 alles 301/9,1). GEZIEN.

## Beelden (zelf bekeken)
[D](D-vergelijk.png), [E](E-vergelijk.png), [F](F-vergelijk.png). Boven het rechterbeen gebogen, onder het linker. Van links naar rechts: eigen VRoid, v1, v2, v3.
- v1: de schoen scheurt open op alle zes (zool blijft bij de vloer, schoen en kous los bij de enkel).
- v2 en v3: schoen, enkel en de naad schoen/kous heel op alle zes; v2 en v3 zijn met het oog niet te onderscheiden.
- In alle drie de varianten (ook v1) zit een knik in de knie en een rok die bij het dijbeen naar binnen klapt. Dat is geen schoenprobleem en niet door v3.

## Oordeel
- **D, E, F: v3 niet afwijzen, maar ook geen winst in deze pose.** Geen nieuwe scheur (grensrek 0 op alle zes, beeld heel). De gewichten verschillen bijna niet van v2 (0, 0 en 1 punt boven 1%, geen enkel in schoen of enkel). De kleine verschillen in rek gaan beide kanten op: slechter E l been_l p99 117,6 naar 118,0, F r been_r p99 70,8 naar 71,5, F l been_l p99 93,1 naar 93,4, E l enkel afw max 1,90 naar 1,91; beter E l alles max 294,7 naar 288,4 en been_r max op vier van zes (twee gelijk). Dit ligt binnen wat ik als ruis lees (niet gemeten: v2 twee keer binden om de ruis te kennen).
- Dat v3 hier niets uitmaakt is te verwachten: bij het binden staat het model rechtop, en dan liggen dijas en wereld-z bijna gelijk. De pose komt pas na het binden. De winst van as.patch zit alleen bij een model dat bij het binden niet rechtop staat (de rotatieproef van Codex), en dat toetst deze proef niet.
- **Nieuw, voor v2 (schoen-los), niet voor v3:** bij een gebogen linkerbeen wordt de rek aan het staande rechterbeen hoger dan bij v1: E been_r max 139 naar 200, F 167 naar 252 (p99 blijft 0, dus enkele randen, bij het kruis of de rok GOK). Rechts gebogen speelde dat niet. Moet bekeken worden voor schoen-los het product in gaat.

## Grenzen
- Drie VRoid-modellen, één pose, beide kanten. Geen Knight, Mixamo of Barbarian, en geen model dat scheef staat bij het binden.
- Geen herhaalde binding per variant, dus de ruis van het binden zelf is niet bekend.
- De grensset telt alleen randen tussen schoenpunten en enkelpunten volgens de eigen VRoid-gewichten (38 op D, 72 op E en F); een naad die anders loopt valt erbuiten.
- Beelden alleen vanaf één zijkant per been.
