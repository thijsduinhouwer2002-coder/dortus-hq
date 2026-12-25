# X45 · Pro 1.2.30 op AI-figuren met een eigen skelet · vr 25 dec 2026
**Uitslag: Meshy-figuur 4 van 9, Tripo-figuur 5 van 9, op 30 cm in Blender 5.3. Niets wat een gebruiker zelf kan doen leverde een extra gewricht op.** Alle cijfers GEZIEN. Niets is geprint.
**Advies: laat de film draaien om het voorbeeldfiguur. Het AI-figuur is een eerlijke proef daarnaast, geen hoofdrol.** Volgens de grens van X42 (3 tot 5): de maker stuurt ons eerst het bestand.

| | Meshy_Survivor (man, jas, rugzak) | Tripo_Ranger (elf, schouderstukken) |
|---|---|---|
| Rechtop, maat | ja; 1800 mm, wordt 300 mm. **Komt binnen in een aanvalshouding** (animatie in het bestand) | ja; 977 mm, wordt 300 mm |
| Skelet | alle 9 botnamen herkend | alle 9 herkend |
| Gelukt | beide knieën, rechterelleboog, rechterschouder (25 graden) | beide knieën, beide ellebogen, rechterheup (20 graden) |
| Alleen lijmnaad | rechterheup (los deel, beweegt niet) | linkerheup |
| Gemist | nek, linkerschouder, linkerelleboog, linkerheup | nek, beide schouders |
| Tijd van Figure from rig | 230 en 393 s | 841 en 344 s |
| Delen dicht | ja, 6 van 6. Romp bestaat uit 5 losse schillen | ja, 7 van 7, elk uit een stuk (tweede run) |

- **Instelling:** Voxel 1 mm, niet de standaard 0,5. Met 0,5 was Meshy (680.000 vlakken) na 15 minuten niet klaar en heb ik gestopt. Tripo met 0,5 is niet gedraaid. De HP had weinig vrij geheugen, dus de tijden lopen uiteen.
- **Afwijking van opdracht A en B:** ik draaide de stappen van `maak.py` via een eigen script, met de animatie weg en 1 mm. In de drie runs A1, A2 en B1 kwamen de heupen als laatste aan de beurt.

## Waarom gemist, en wat ik probeerde
| Gewricht | Melding van Pro | Oorzaak | Geprobeerd |
|---|---|---|---|
| Nek (beide) | "no room on this 12 / 15 mm bone" | kort nekbot; de kogel vraagt 78 tot 100 mm afstand tot een ander gewricht | knop Neck met de hand, 6 plekken Meshy en 4 Tripo: geen |
| Linkerarm Meshy | "joined to another part of the mesh" | tas en jas zitten aan de arm vast (gezien in beeld) | arm 20 graden naar buiten: weer 4 van 9 |
| Schouders Tripo | "no room on this 6 mm bone" | schouderstuk over de arm, en een extra hulpbot maakt de bovenarm 6 mm lang | hulpbotten weg (bot 40 mm) en knop Shoulder, 8 pogingen: geen |
| Heupen | "legs touch", "no room next to the knee" | brede dijen, weinig plek boven de knie | Tripo benen 10 graden gespreid: weer 5 van 9 |

Niet geprobeerd: 35 cm, Make watertight overslaan, kleinere buiging van elleboog of knie. Linkerheup Meshy met de hand: mijn cursorplek lag buiten het figuur, dus niet gemeten.

## Wat de maker moet weten
1. **Lelijk op Tripo (gezien in beeld):** de voorkant van de schouderstukken en een stuk borst zijn vlak weggesneden, waarschijnlijk om de elleboog 135 graden te laten buigen. Bij Meshy zitten vlakke sneden achter de knieën. Eerst elk deel bekijken, dan pas printen.
2. **Animatie uitzetten:** staat er een animatie in het bestand, dan snijdt Pro het figuur in die houding. Laad het bestand zonder animatie, of zet het skelet eerst in rusthouding.
3. **Kies een kaal figuur:** armen los van het lijf, benen los van elkaar, langere nek, strakke kleding. Geen rugzak, tas, jas of schouderstukken. Dit volgt uit de oorzaken; een kaal AI-figuur is niet getest.
4. **Zet Voxel op 1 mm** (iets minder detail) en reken op 4 tot 15 minuten. Blender lijkt dan vast te zitten.

## Zin die we mogen schrijven
> We ran two AI characters with their own skeletons through Click Joints Pro in Blender at 30 cm: the Meshy one got 4 of 9 joints and the Tripo one got 5, with both knees working in the software each time but no neck joint, and we haven't printed either.

- **Grens van deze proef:** twee figuren van openbare projecten, geen verse export uit Meshy of Tripo. `pakket.md` en `vragen.md` van X42 (vraag 2) zeggen nog dat we dit nooit deden: aanpassen.
- **Opdracht C (voorbeeldfiguur tot het eind):** niet gehaald. Import en schaal goed (296,7 mm), daarna was Pro na 800 s met Voxel 0,5 nog bezig; bij de start was er weinig vrij geheugen (vlak ervoor 2,1 GB). Eerder kostte dit figuur 264 s. Schrijf in het pakket dus niet "about 5 minutes" zonder erbij: op een pc met weinig vrij geheugen meer dan 13 minuten. Opnieuw draaien met 4,5 GB vrij.
- Beelden en logs staan alleen lokaal, in de kladmap `x45/` (A1, A2, B0, B1). Niets in de repo.
