# X25 · Keuring Japanse YouTube-teksten van X24 · vr 25 dec 2026
UITSLAG: alle vijf **ja**, na mijn eigen verbeteringen in dezelfde bestanden. Niets geplaatst. Let op: keurder is geen Japanstalige moedertaalspreker.

| Video | Oordeel | Voor | Na | Wat ik veranderde |
|---|---|---|---|---|
| 1 Yte--ysR1ZI | ja | 7,5 | 8,5 | titel: "VRM対応" weg (Blender opent .vrm niet zelf), "3Dプリント用" vooraan; blok 1 en 2 |
| 2 UtrFjU8r1aY | ja | 6 | 8 | titel natuurlijker (手をつながせる); 38 van 74 blokken te snel, nu 71 blokken; blok 55 zei "deze 2", moet "een ander paar" zijn; "testversie" en tip over grijze bollen erbij |
| 3 4-3l3MZZWPc | ja | 7,5 | 8,5 | titel korter; eerste regel is nu het figuur op je bureau; 5 snelle blokken; tag over 球体関節人形 weg (dit is geen BJD) |
| 4 J8pO7x3YKdE | ja | 6,5 | 8,5 | eerste regel verkoopt nu het resultaat; 17 van 34 blokken te snel, nu 28 blokken |
| 5 m3sNvDOJYQ0 | ja | 8 | 8,5 | titel zegt alleen nog knie (elleboog is niet in beeld); eerste regel; blok 17 zelfde woord voor kogelgewricht |

## Nagekeken
- Links: alle 7 geven 200 op dortus.com, elk met eigen utm (GEZIEN met curl).
- Ondertitels: `python controle-x25.py` geeft 0 fouten: hooguit 6,8 tekens per seconde (gemiddeld per video 4,2 · 5,5 · 4,4 · 5,4 · 3,1; alleen 5 haalt de norm van 4, bij 2 en 4 praat de stem te snel daarvoor), regels hooguit 18 breed, tijden binnen de film.
- `controle.py` van X24 geeft nu FOUT op 2 en 4 en op eindtijden: die eist dezelfde blokken als het Engels. Gebruik `controle-x25.py`.
- Beeld: vijf blokken per video naast het filmbestand gelegd voor 1, 3, 4 en 5: kloppen. **Van video 2 staat geen filmbestand op de HP:** alleen vergeleken met `touch-lang/film.json` en `ondertitels.srt` (Engelse bron is letterlijk gelijk).
- Video 4: het bestand op dortus.com stopt bij 1:35,7. De laatste twee blokken (1:35,6 tot 1:40,9) vallen binnen de film van 102,5 s, maar die twee zag ik niet met beeld.
- Beweringen gelijk aan /ja/avatar/, /ja/click-joints/vroid/, /ja/click-cuts/ en /touch/. Nergens staat dat wij printten.
- In 1, 3 en 5 staat onderin beeld al Engelse tekst; YouTube legt het Japans daar deels overheen. Geen fout.

## Engelse hoofdstukken m3sNvDOJYQ0: X24 heeft gelijk
Gemeten in `click-joints-pro-uitleg-3-geluid.mp4` (127,0 s, het bestand dat volgens de wachtrij is geplaatst): titelkaarten beginnen tussen 0:35,8 en 0:36,2 · 0:50,3 en 0:50,7 · 1:08,3 en 1:08,7 · 1:37,8 en 1:38,2 · 1:48,3 en 1:48,7. Vervang het hele blok door:
```
0:00 What it does
0:10 Place a hinge
0:36 Bend to the stop
0:50 Past the stop
1:08 90°, 115° or 135°
1:38 Ball joints too
1:48 Where to get it
```
## Voor de hoofdchat
- Video 2 noemt in het Japans de computerstem, maar niet dat de add-on met hulp van AI is gebouwd; het Engels en /touch/ zeggen dat wel. Niet onwaar, wel een verschil: jouw keuze.
