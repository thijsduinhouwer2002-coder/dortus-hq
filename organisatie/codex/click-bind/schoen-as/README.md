# Click Bind | Dezelfde schoen na draaien

GEZIEN · Blender 5.3.0 met Click Bind 0.2.3 en [schoen-los](../../team/schoen-bot/schoen-los.patch) op een losse kopie. De proef hergebruikt exact dezelfde invoergewichten en roteert alleen de wereldmatrices van mesh en rig samen tijdens de schoencorrectie. De hoogte langs de wereldas verandert dan. [Mijn proefpatch](as.patch) meet langs de gemiddelde richting van knie naar heup in rust.

| GEZIEN · punten met meer dan 1% verschoven gewicht | Wereldas 90° | Wereldas 180° | Dijas 90° | Dijas 180° |
|---|---:|---:|---:|---:|
| VRoid D | 655 | 829 | 0 | 0 |
| VRoid E | 518 | 727 | 0 | 0 |
| Knight | 0 | 0 | 0 | 0 |
| Barbarian FBX | 0 | 0 | 0 | 0 |

GEZIEN · De controle op 360° geeft overal nul verschillen boven de grens. Bij Knight en Barbarian verandert de schoencorrectie ook rechtop respectievelijk 82 en 13 punten boven die grens vergeleken met de oorspronkelijke gewichten van Click Bind. Het effect op hun beweging moet nog worden beoordeeld. Bij D verandert de selectie rechtop van 1103 naar 1104 punten. Houd de patch buiten de uitgave tot een vergelijking met gebogen knieën en controle van de naad. De proef meet alleen de laatste gewichtsaanpassing, geen volledige binding vanuit een andere beginstand.

## Herhalen

Gebruik [deze invoer](invoer.txt) uit de [breedtetest](../breedtetest.md). Neem een kopie van click_bind met LF in kern.py. Pas in die map de eerste patch toe met patch -p4. Draai het commando hieronder en herhaal na toepassing van as.patch met patch -p1.

```
blender -b --factory-startup --python-exit-code 1 -P rotatie.py -- /map/met/addon Knight.glb Barbarian.fbx D.glb E.glb
```

GEZIEN · [Wereldas](wereld.txt) en [dijas](dij.txt). PROEF toont per mesh het aantal punten, daarna per vergelijking het aantal boven de grens en het maximum van de halve som van absolute gewichtsverschillen. Volgorde is correctie tegenover invoer, daarna 90°, 180° en 360° tegenover rechtop. RESULT geeft het gerapporteerde aantal lege punten.
