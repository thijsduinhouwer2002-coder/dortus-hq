# Proef G: "Render" van 13 naar 16 px, blind getoetst, NIET behouden (vr 18 dec 2026, start 22:38 NL)

Opdracht PRO-BEELDEN (commit 6f87769283), laatste maatproef van de reeks. Proef G = proef F met alleen de tekst "Render" van 13 naar 16 px, grijs, gecentreerd in het vak 300,10 tot 388,44 (op 780 dubbel). `maak_g.py` tekent op proef E (zonder de oude pil); proef F is ongewijzigd bewaard.

## Controle vak (GEZIEN, tegen proef F)
```
$ python3 organisatie/codex/samenwerking/groei/toets_bijschrift.py proef-f-render-390.png proef-g-render16-390.png 300 10 388 44
(312, 16, 378, 40)
$ python3 organisatie/codex/samenwerking/groei/toets_bijschrift.py proef-f-render-780x976.png proef-g-render16-780x976.png 300 10 388 44
(624, 31, 753, 78)
```
Beide binnen het vak, geen fout. Pil op 390 van x 312 tot 377; de bovenregel eindigt op x 286, dus geen overlap (GEZIEN met Read).

## Blind getoetst
Nieuwe, onafhankelijke beoordelaar (Claude, kende de eerdere proeven niet), alleen proef G op 390 px onder een neutrale naam, geen hints. Eerst vrij benoemen, daarna scoren. Eén beoordelaar.

Vrij (samengevat): een digitaal 3D-voorbeeld, een render op paars, geen foto van een print. Je koopt Click Joints Pro, een Blender-add-on die je VRoid-avatar in STL-delen met gewrichten snijdt; links de avatar in delen, rechts dezelfde avatar in pose.

| Vraag | Score | Drempel | Waarom |
|---|---|---|---|
| Digitaal voorbeeld, geen foto van een print | **4 van 5** | 5 | oogt duidelijk als render, "Render" en "No physical figure" bevestigen; de glanzende figuur rechts kan op het eerste gezicht doorgaan voor een beschilderd figuur |
| Software | **5 van 5** | 5 | "Blender add-on" en "Blender software · No physical figure" |
| Zelfde avatar | **4 van 5** | minstens 4 | haar, kleding en "Same avatar" kloppen; links bleker belicht |
| Overlap | nee | nee | alle teksten los van elkaar en van de figuren |

Verkeerd lezen: op telefoonformaat zijn de kieren klein, dus links kan eerst als gewone T-pose lezen.

## Besluit
Digitaal haalt 4 en niet 5: drempel niet gehaald, proef G **niet behouden**. De beelden van G zijn verwijderd; `maak_g.py` blijft staan zodat het na te maken is. De grotere letter verandert de score niet ten opzichte van F (beide 4): de twijfel komt van de glanzende geposeerde figuur, niet van de grootte van het woord. Volgens de opdracht stop ik hiermee met deze reeks. Proef E en F blijven ongewijzigd. Geen printclaim, niets geplaatst.
