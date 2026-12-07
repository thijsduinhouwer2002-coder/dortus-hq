# Proef digitigrade benen en staart (#1073, ma 7 dec, Bram)

Vraag: werken Figure from rig en `levering/maak_kit.sh` op een VRChat-achtige furry-avatar met digitigrade benen (knie naar voren, scheen naar achteren, extra lid) en een staart? Tot nu toe alleen VRoid getest (rechte benen, geen staart).

## Model: zelf gebouwd, geen download
Geen gratis Rexouium-achtig model gezocht (de opdracht liet dat toe; zoeken kost meer tijd dan bouwen). `maak_figuur.py` bouwt in Blender een eenvoudige testfiguur: lijf, kop met oren, armen, staart van 3 botten, benen met dij, scheen, middenvoet en teen. Botnamen zoals een VRChat-FBX na CATS: Hips, Spine, Chest, Neck, Head, Tail, Tail.001, Tail.002, Left/Right shoulder, arm, elbow, wrist, leg, knee, ankle, toe. Vlees met Skin + Subdivision + Remesh, gewichten automatisch, export .glb. Licentie: van ons, geen derden. Opnieuw maken: `blender -b --factory-startup --python maak_figuur.py -- uit.glb`.

Zijaanzicht van de invoer: `invoer_zij.jpg` (knie tussen dij en scheen in rust 110 graden, GEZIEN uit de botten).

**Let op:** dit is geen echte Rexouium. Echte furry-rigs hebben vaak extra botten (digi-hulpbotten, IK) en andere namen. De echte test op een Rexouium-rig blijft nodig voordat de kitdienst iets belooft.

## Uitslag op 30 cm (Blender 5.2.3 lokaal, GEZIEN, exploded.jpg en zijaanzicht zelf bekeken)

| | voor (main) | na (deze run) |
|---|---|---|
| gewrichten | 7 van 9 | **9 van 9** |
| knieën | allebei overgeslagen: "the cut left a loose piece" | scharnier 0 tot 60 graden, allebei |
| delen | 8 (dij en scheen één deel) | 10, alle gesloten |
| tijd | 282 s | 316 tot 389 s |

Beeld: `exploded_voor_na.jpg` (links voor, rechts na), `kit_zij.jpg`, `knie_zij.jpg`.

Gewrichten na: ellebogen scharnier 0 tot 135, knieën scharnier 0 tot 60, heupen, schouders kogel ±30, nek kogel ±25.

**Oorzaak van de fout:** het snijvlak van de knie stond haaks op de scheen. Bij een schuine knie (110 graden) snijdt dat vlak ook de onderkant van de dij, dus bleef er een los stuk over en sloeg Pro de knie eerlijk over. Dan zat het hele been in één deel.

**Reparatie (`betaald/rig.py`, `knie_schuin`):** staat de scheen in rust meer dan 35 graden schuin op de dij, dan probeert Pro na de gewone plekken dezelfde knie met het snijvlak op de middellijn van de hoek tussen dij en scheen, als scharnier 0 tot 60 graden (zelfde vorm als de VRoid-heup, kleinere zwaai-uitsnede). Het scharnier buigt de hoek dicht (zoals een hondenknie). In rust zit achter de knie een open V: dat is de ruimte voor het buigen (`knie_zij.jpg`).

**Wat niet beweegt (staat nu in klantentaal in README.txt van de kit, kop "Parts that don't move", zie `kit_README.txt`, na de laatste tekstwijziging opnieuw geschreven uit `uitslag_na.json` met `leesmij` van maak_kit.py):**
- de staart zit vast aan het lijf ("The tail is part of the body: it doesn't move.");
- de middenvoet en voet zitten vast aan de scheen: het tweede beenlid (de hak die naar achteren wijst) beweegt niet ("The lower leg and the foot below it are one part: the ankle doesn't move."). Een enkel komt alleen met "More bones" en dat gebruikt de kit niet.

## Leverregel Daan (#942)
Elk lid een eigen deel, niets van nek en schouders overgeslagen, alle delen gesloten: **leveren**, met de twee regels hierboven in README.txt. Wel: voor elke levering kijkt iemand naar exploded.jpg, en op een echte Rexouium eerst zelf proberen.

## VRoid blijft gelijk
De nieuwe weg komt alleen aan de beurt bij een knie die in rust meer dan 35 graden schuin staat, en pas na de gewone plekken. Op AvatarSample_D, E en F staat de knie 3,6 graden schuin (GEZIEN, gemeten na glTF-import met Temperance), dus daar loopt Pro precies dezelfde weg als voor deze wijziging (D 9 van 9, E 8 van 9, F 8 van 9, uitslag #1071). De e2e-toetsen op AvatarSample_D zijn na de push groen ("Blender gewrichten e2e", run 47882770177 op 413aedc, GEZIEN).

Eerlijk: dit is een digitale proef. Niet geprint, niets beweerd over passen of klikken.

Lokaal ook toetsen_rig.py, toetsen_robot_meer.py en toetsen_delen.py met de nieuwe zip: alle drie KLAAR 0 FOUT (GEZIEN, Blender 5.2.3).
