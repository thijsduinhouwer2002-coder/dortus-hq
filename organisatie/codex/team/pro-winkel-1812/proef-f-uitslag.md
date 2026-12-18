# Proef F: proef E plus "Render", blind getoetst (vr 18 dec 2026, start 22:09 NL)

Opdracht PRO-BEELDEN (commit 037a29dae8), synthese regel 42: "een render herkenbaar als render". Proef F (`proef-f-render-390.png` en `proef-f-render-780x976.png`) is proef E met alleen een pil "Render" rechtsboven, in lichtgrijs, naast de bovenregel. `maak_f.py` tekent rechtstreeks op de bestaande proef E; proef E zelf is niet gewijzigd (git status: alleen nieuwe bestanden). Compositie, figuren, kop en pillen staan op dezelfde plek.

## Controle vak (GEZIEN)
Vak op 390: 300,10 tot 388,44 (op 780: 600,20 tot 776,88). In proef E staat daar alleen achtergrond (afwijking 0 tegen de rechterrand). Rechts van de bovenregel (die eindigt op x 286), boven de kop van de geposeerde D.
```
$ python3 organisatie/codex/samenwerking/groei/toets_bijschrift.py proef-e-bijschrift-390.png proef-f-render-390.png 300 10 388 44
(316, 18, 372, 40)
$ python3 organisatie/codex/samenwerking/groei/toets_bijschrift.py proef-e-bijschrift-780x976.png proef-f-render-780x976.png 300 10 388 44
(632, 36, 742, 78)
```
Beide binnen het vak, geen fout.

## Blind getoetst
Nieuwe, onafhankelijke beoordelaar (Claude, kende de eerdere proeven niet), alleen proef F op 390 px onder een neutrale naam, geen hints. Eerst vrij beschrijven, daarna scoren. Eén beoordelaar: een aanwijzing, geen blinde test met rechters.

Vrije beschrijving (samengevat): twee renders van hetzelfde anime-meisje op paars; links in T-pose in delen met zichtbare kogels bij nek, schouders, ellebogen, heupen en knieën, rechts op één been in pose. Je koopt een Blender-add-on die je avatar in delen met gewrichten snijdt.

| Vraag | Score | Waarom |
|---|---|---|
| Software | **5 van 5** | "Blender add-on" bovenaan en "Blender software · No physical figure" |
| Zelfde avatar | **4 van 5** | haar, gezicht en kleding kloppen, "Same avatar" bevestigt; rechts kleiner en schuin, dus twee keer kijken |
| Digitaal beeld, geen foto | **4 van 5** | beide figuren ogen computergemaakt en er staat "Render", maar die pil is klein en bleek in de hoek en makkelijk te missen op een telefoon |

Verkeerd lezen: de geposeerde figuur rechts kan nog doorgaan voor een afgewerkte, geprinte pop die je ontvangt; de gewrichten zijn daar slecht te zien en "No physical figure" is klein.

## Besluit
Alle drie duidelijk (5, 4, 4), geen score onder 4. "Render" wordt gezien maar is zwak (klein en bleek). Mogelijke kleine verbetering, niet gedaan zonder opdracht: "Render" in goud in plaats van grijs, of iets groter binnen hetzelfde vak. Proef E is ongewijzigd bewaard. Geen printclaim, niets geplaatst.
