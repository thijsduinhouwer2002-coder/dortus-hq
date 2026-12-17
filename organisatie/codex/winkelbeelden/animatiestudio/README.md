# Click Joints Pro | animatiestudio

[MP4 op volle breedte](trio.mp4) · [GIF in een lus](trio.gif) · interne proef voor keuring

![Twee drietallen draaien, gaan uit elkaar en komen weer samen](trio.gif)

## Wat beweegt

GEZIEN in de tijdlijn en de export. Eerst VRoid F, de Dortus-robot en VRoid D. Dan VRoid E, de Quaternius-ridder en VRoid G. Samen 53 onderdelen. De beweging volgt de echte onderverdeling van de Pro-uitvoer. Bij F blijft het hoofd aan de romp. Bij de ridder blijven schouders en heupen aan het lijf. Zie de [eerdere modelcontrole](../trio-1712/README.md).

De vormen zijn vereenvoudigd voor de animatie. Kleuren, poses, groepsgrootte in beeld en afstanden bij het uit elkaar gaan zijn illustratief. Geen fysieke print, passingstest of bewijs dat een pose zelfstandig blijft staan. Geen winkelplaatsing.

## Modellen

- [VRoid Studio CC0 Models](https://opengameart.org/content/vroid-studio-cc0-models), bestaande STL-kits D, E, F en G.
- [Eigen robot](../../../../commercie/filmpjes/studio/figuur_robot.py) en [Quaternius Knight](https://quaternius.com/packs/knightcharacter.html), bestaande Pro-scènes.
- Achterin op de plank staan de [Cat Pilot](https://opengameart.org/content/cat-pilot-rigged-animated) en [Knight](https://opengameart.org/content/knight-rigged-mid-poly) van OpenGameArt. DERDEN CC0 volgens de bronpagina’s. Deze twee zijn decor. Hun geschiktheid voor Pro is nog niet getest.

## Opnieuw maken

GEZIEN met Blender 5.3 op Linux. De zware invoerbestanden staan buiten deze map. Gebruik voor het decor de originele bestanden CatPilot.blend als pilot.blend en Knight_0.blend als armor.blend. Voor de voorgrond verwacht export.py de mappen D, E, F, G met kit-STL’s en robot.blend en knight.blend met de hero_ objecten uit de eerdere proef. De posepunten en kleuren horen bij die specifieke invoer.

```sh
blender -b --factory-startup --python-exit-code 1 -P studio.py
blender -b --factory-startup --python-exit-code 1 -P export.py
blender -b --factory-startup --python-exit-code 1 -P timeline.py
g++ -O3 -ffast-math -fopenmp spin.cpp -o spin
bash run 720 480 64 20 master
bash pack
```

GEZIEN in de bewerkbare Blender-versie. De tijdlijn bevat losse vierkante shots met vaste kleuren. De eerste reeks begint op frames 1, 65 en 129, de tweede op 193, 257 en 321. Elk shot duurt 64 frames. De drie kolommen van de film gebruiken dezelfde beweging met een eigen CPU-renderer voor de driehoeken, een Cycles-achtergrond en een overgang van grijs naar kleur. Licht en materiaal wijken daardoor af van een rechtstreekse Blender-render. De montage gebruikt ImageMagick, FFmpeg en Open Sans.
