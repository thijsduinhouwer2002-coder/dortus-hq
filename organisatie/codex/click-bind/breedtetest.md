# Click Bind in de praktijk

**GOK · verkoopadvies bij $14,99.** Laat vóór aankoop de [VRoid-proef](breedte/D.jpg) én de [mislukte Knight](breedte/Knight.jpg) zien. Verkoop een eerste gewichtsverdeling voor een bestaande rig. Wie kant-en-klare animatie verwacht, heeft hier reden om geld terug te vragen.

**GEZIEN · 16 december 2026.** Click Bind voltooide 13 van 13 bindings met 0 lege punten. In de pose waren er 2 goed, 3 matig en 8 fout. Bij de 8 modellen met de expliciete Bone Heat-fout waren er 3 matig en 5 fout. De 2 goede resultaten lukten ook met Blender. De grootste winst zat bij VRoid D, waar de arm en knie weer bewogen. Bij alle 6 KayKit-figuren ontstonden uitgerekte punten naast het hoofd.

Deze selectie bevat verwante modellen, zware gevallen en zelf gemaakte testrigs. De telling voorspelt geen retourpercentage. Geen klantgegevens of refunds gemeten.

## Wat de koper moet weten

**GOK · kopieerbaar voor de winkel**

> Getting “Bone Heat Weighting: failed to find solution”? Click Bind uses a temporary voxel surface to create starting weights for your existing rig. On our VRoid D test, it restored arm and knee movement. Expect to check the pose and paint corrections around shoes, skirts and shoulders. Hands close to large heads can stretch badly. We do not recommend it for rigid modular characters or fused statue scans.

**GOK · schrap** “fixes every Bone Heat error”, “animation-ready”, “works with all Mixamo rigs” en elke belofte dat alle kleding netjes meebeweegt. Geen automatische botplaatsing, geen garantie op vingerbeweging. Toon de brongroepen als referentie, zodat kopers weten wat verloren kan gaan bij opnieuw binden.

## Wat ik eerst zou veranderen

1. **GOK · controleer de pose vóór het opslaan van gewichten.** Beweeg op een tijdelijke kopie bovenarm en knie. Waarschuw als een hele keten stil blijft of als randen extreem rekken. Toon het getroffen gebied, bied annuleren met behoud van de oude groepen. GEZIEN · de bestaande melding vermeldt ongebruikte botten, maar de waarschuwingsstatus in `melding()` hangt af van lege punten en handen. Bij het monster staat er tegelijk “Bound” en “1 of 11 bones used”.
2. **GOK · voorkom dat gewichten overspringen tussen losse delen.** Probeer op de KayKit-set per los armdeel alleen de bijbehorende botketen toe te laten, met een kleine overgang bij de schouder. Gebruik dit als optie voor harde onderdelen. De huidige gezamenlijke voxelkopie en overdracht vanaf de dichtstbijzijnde huid zijn een mogelijke oorzaak. Test de oorzaak door dezelfde pose met en zonder beperking te vergelijken. Controleer ook of de VRoid-mouwen blijven volgen.

**GEZIEN · bruikbaar alarmsignaal.** Per rand gemeten hoeveel langer hij in de pose werd, gedeeld door de totale rusthoogte. Het maximum bij de 6 KayKit-modellen liep van 11,25% tot 16,58% met Click Bind en van 0,68% tot 1,75% met de brongewichten. Bij de danseres was het 16,72%. GOK · probeer 10% als waarschuwingsgrens en toets op nieuwe modellen. Een stilstaand model vergt een aparte controle.

## Uitkomsten per pose

GEZIEN · Alle tabelwaarden, rapportregels en beeldobservaties hieronder komen uit deze proef. Klik op een model voor de Blender-render. Links staan de oorspronkelijke gewichten in de pose, bij de scans de ruststand. In het midden staat Automatic Weights (AW), rechts Click Bind (CB). Goed betekent bruikbaar in deze pose, matig vraagt plaatselijk schilderwerk, fout betekent stilstand of ernstige vervorming.

| Pose | Punten | Niet-manifold randen | AW Bone Heat-fout | AW leeg | CB bindt | CB leeg | CB pose |
|---|---:|---:|---|---:|---|---:|---|
| [VRoid D](breedte/D.jpg) | 25152 | 15091 | ja | 23024 | ja | 0 | **matig** |
| [VRoid E, losse kleding](breedte/E.jpg) | 18743 | 10108 | ja | 11619 | ja | 0 | **matig** |
| [VRoid F, FBX in Mixamo-stijl](breedte/F.jpg) | 19086 | 10404 | ja | 9822 | ja | 0 | **matig** |
| [Knight](breedte/Knight.jpg) | 3716 | 2962 | ja | 1147 | ja | 0 | **fout** |
| [Mage](breedte/Mage.jpg) | 3348 | 2445 | ja | 1275 | ja | 0 | **fout** |
| [Rogue](breedte/Rogue.jpg) | 3511 | 2557 | ja | 1136 | ja | 0 | **fout** |
| [Barbarian, FBX](breedte/Barbarian.jpg) | 2095 | 105 | nee | 0 | ja | 0 | **fout** |
| [Skeleton Mage](breedte/Skeleton_Mage.jpg) | 3716 | 2722 | ja | 1165 | ja | 0 | **fout** |
| [Skeleton Warrior](breedte/Skeleton_Warrior.jpg) | 5048 | 4280 | nee | 117 | ja | 0 | **fout** |
| [Kneeling Winged Monster](breedte/Scan.jpg) | 81340 | 12433 | nee | 3 | ja | 0 | **fout** |
| [Figure of a Dancer](breedte/Dancer.jpg) | 86835 | 22938 | ja | 86835 | ja | 0 | **fout** |
| [Cesium Man](breedte/CesiumMan.jpg) | 3273 | 1894 | nee | 0 | ja | 0 | **goed** |
| [Rigged Figure, low-poly](breedte/RiggedFigure.jpg) | 370 | 374 | nee | 0 | ja | 0 | **goed** |

## Werkwijze en beperkingen

- GEZIEN · [ZIP](../../../producten/bind-to-rig/dist/click_bind-0.1.0.zip) uit commit `0ae6632`, SHA-256 `381eb9bb38affdd6a4693a93d292a10dcd8ff0d2109ec8a5922fa3ee8341aa00`. Extensie gevalideerd, uitgepakt en ongewijzigd geregistreerd. [Blender 5.3.0](https://download.blender.org/release/Blender5.3/) Linux x64, build `02f0899d78e3`, headless met fabrieksinstellingen. De opgegeven Windows-installatie was hier niet bereikbaar. Runtijden zijn logwaarden bij parallel werk.
- GEZIEN · Downloads met curl. Per methode opnieuw geïmporteerd in rust, animatie verwijderd, oorspronkelijke gewichten en Armature-modifiers gewist. Alleen aan de rig gekoppelde meshes geselecteerd, rig actief. Voor Cesium en FBX eerst de ouderkoppeling met behoud van wereldpositie losgemaakt. Zonder die stap kantelde AW bij beide Cesium-modellen en Barbarian. Die runs telden niet mee. Bij de andere GLB-kits en VRM bleef de ouderkoppeling staan. Een losse herhaling zonder die koppeling gaf bij D en E dezelfde aantallen lege punten.
- GEZIEN · `parent_set(type='ARMATURE_AUTO')` en `object.click_bind()` met standaardinstellingen. AW-fout betekent letterlijk de waarschuwing “Bone Heat Weighting: failed to find solution” tijdens AW. Alle operators meldden FINISHED. Leeg betekent geen positief gewicht op enig vervormend bot, onafhankelijk nageteld. Een open rand of een rand met meer of minder dan 2 aangrenzende vlakken telt via BMesh mee. Ook importnaden tellen, dus dit is geen diagnose van een defect bronbestand.
- GEZIEN · Links bovenarm 65° omhoog, rechts bovenbeen 40° en knie 80° gebogen, draairichting aangepast aan de oriëntatie. Voor de Smithsonian-beelden zelf een eenvoudige rig geplaatst. Monster 115°, 20°, 35° en danseres 100°, 30°, 65° in dezelfde volgorde. Dit test ook mijn geschatte botplaatsing. De digitaliseringstechniek is niet vastgesteld. Cycles-renders van de geëvalueerde geometrie met neutrale materialen, zonder bronteksturen of logo's.
- GEZIEN · D en E zijn de oorspronkelijke VRM-bestanden met alleen de extensie veranderd naar GLB voor de glTF-importer met TEMPERANCE. Bij E is Body op materiaal gesplitst om losse kleding te testen. F is een eigen FBX-export van de derde VRM met `mixamorig:`-namen op de hoofdketens, zonder Adobe-bestand. Barbarian is een rechtstreeks gedownloade FBX. De [winkelmeting](../../../producten/bind-to-rig/winkel/meting/avatar-meting.json) vermeldt voor D 25152 lege punten bij AW, hier 23024. De oorzaak is niet vastgesteld. Gebruik het aantal uit de getoonde proef.
- GEZIEN · Licenties op de gelinkte bronpagina's of in de pakketlicenties. [CC0](https://creativecommons.org/publicdomain/zero/1.0/) geldt bij VRoid uitsluitend voor de vermelde oude samples volgens OpenGameArt. Voor de Cesium-modellen geldt [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). De renders tonen nieuw geposeerde en opnieuw gewogen versies. De bronnen en makers staan hieronder.

## Bronnen en originele meldingen

### VRoid D · matig

GEZIEN · [Model](https://opengameart.org/sites/default/files/avatarsample_d_0.zip) · [VRoid Project · CC0](https://opengameart.org/content/vroid-studio-cc0-models) · [Pose](breedte/D.jpg)

Arm en knie bewegen weer. De rok en de opgeheven voet volgen de bronpose minder goed. De bronrok heeft zelf al een opening bij het been.

GEZIEN · `Bound 3 mesh(es) in 4.35 s|0 of 25152 vertices without weight|110 of 121 bones used (+18 tip bones)|No weight: HairJoint-07972c93-5c49-440c-aab6-666d97f53896, HairJoint-b6fab7f2-19e4-4f4c-9184-b1dfe71f0e31, HairJoint-09341a53-cba3-4835-b2d0-91b5066b5dda, HairJoint-051a7dfd-721e-44bf-9ceb-3b2117bf45c1 ...|Hands: J_Bip_L_Hand refined, J_Bip_R_Hand refined`

### VRoid E, losse kleding · matig

GEZIEN · [Model](https://opengameart.org/sites/default/files/avatarsample_e.zip) · [VRoid Project · CC0](https://opengameart.org/content/vroid-studio-cc0-models) · [Pose](breedte/E.jpg)

De losse mouw volgt de arm. De rok buigt minder ver mee dan de bron en de schoen trekt uit. De melding noemt ongebruikte rokbotten.

GEZIEN · `Bound 6 mesh(es) in 6.62 s|0 of 18743 vertices without weight|121 of 134 bones used (+22 tip bones)|No weight: J_Sec_L_SkirtSide1, J_Sec_L_SkirtSide2, J_Sec_R_SkirtSide1, J_Sec_R_SkirtSide2 ...|Hands: J_Bip_L_Hand refined, J_Bip_R_Hand refined`

### VRoid F, FBX in Mixamo-stijl · matig

GEZIEN · [Model](https://opengameart.org/sites/default/files/avatarsample_f.zip) · [VRoid Project · CC0](https://opengameart.org/content/vroid-studio-cc0-models) · [Pose](breedte/F.jpg)

Beide handen zijn herkend. Bij de gebogen knie trekt de schoen tot een punt en de rok volgt anders dan in de bron. Geen vingerpose getest.

GEZIEN · `Bound 3 mesh(es) in 23.11 s|0 of 19086 vertices without weight|128 of 147 bones used (+12 tip bones)|No weight: J_Sec_L_SkirtSide1, J_Sec_L_SkirtSide2, J_Sec_R_SkirtSide1, J_Sec_R_SkirtSide2 ...|Hands: mixamorig:LeftHand refined, mixamorig:RightHand refined`

### Knight · fout

GEZIEN · [Model](https://github.com/KayKit-Game-Assets/KayKit-Character-Pack-Adventures-1.0/blob/672074b73ba276876a19e8816ecdc5241817ab47/addons/kaykit_character_pack_adventures/Characters/gltf/Knight.glb) · [KayKit · CC0](https://github.com/KayKit-Game-Assets/KayKit-Character-Pack-Adventures-1.0/blob/672074b73ba276876a19e8816ecdc5241817ab47/LICENSE.txt) · [Pose](breedte/Knight.jpg)

Spitsen naast de wang. De riem trekt op bij de knie. Het hoofd verschuift plaatselijk tot 5,4% van de modelhoogte terwijl de bronkop stilstaat.

GEZIEN · `Bound 6 mesh(es) in 6.46 s|0 of 3716 vertices without weight|36 of 41 bones used|No weight: root, kneeIK.l, kneeIK.r, elbowIK.l ...|Hands: not found, fingers use the coarse skin`

### Mage · fout

GEZIEN · [Model](https://github.com/KayKit-Game-Assets/KayKit-Character-Pack-Adventures-1.0/blob/672074b73ba276876a19e8816ecdc5241817ab47/addons/kaykit_character_pack_adventures/Characters/gltf/Mage.glb) · [KayKit · CC0](https://github.com/KayKit-Game-Assets/KayKit-Character-Pack-Adventures-1.0/blob/672074b73ba276876a19e8816ecdc5241817ab47/LICENSE.txt) · [Pose](breedte/Mage.jpg)

De hand vormt scherpe punten naast het gezicht. De onderrand van de jas trekt omhoog bij de knie.

GEZIEN · `Bound 6 mesh(es) in 7.28 s|0 of 3348 vertices without weight|40 of 41 bones used|No weight: root|Hands: not found, fingers use the coarse skin`

### Rogue · fout

GEZIEN · [Model](https://github.com/KayKit-Game-Assets/KayKit-Character-Pack-Adventures-1.0/blob/672074b73ba276876a19e8816ecdc5241817ab47/addons/kaykit_character_pack_adventures/Characters/gltf/Rogue.glb) · [KayKit · CC0](https://github.com/KayKit-Game-Assets/KayKit-Character-Pack-Adventures-1.0/blob/672074b73ba276876a19e8816ecdc5241817ab47/LICENSE.txt) · [Pose](breedte/Rogue.jpg)

Haar en hand trekken uit naast het gezicht. De grootste verplaatsing op het stil bedoelde hoofd is 8,7% van de modelhoogte.

GEZIEN · `Bound 6 mesh(es) in 13.4 s|0 of 3511 vertices without weight|39 of 41 bones used|No weight: root, kneeIK.l|Hands: not found, fingers use the coarse skin`

### Barbarian, FBX · fout

GEZIEN · [Model](https://github.com/KayKit-Game-Assets/KayKit-Character-Pack-Adventures-1.0/blob/672074b73ba276876a19e8816ecdc5241817ab47/addons/kaykit_character_pack_adventures/Characters/fbx/Barbarian.fbx) · [KayKit · CC0](https://github.com/KayKit-Game-Assets/KayKit-Character-Pack-Adventures-1.0/blob/672074b73ba276876a19e8816ecdc5241817ab47/LICENSE.txt) · [Pose](breedte/Barbarian.jpg)

De geïmporteerde rig staat 90° om X gedraaid. Beide methoden rekken de hand naast het hoofd uit. De bronpose blijft heel.

GEZIEN · `Bound 6 mesh(es) in 31.73 s|0 of 2095 vertices without weight|37 of 41 bones used|No weight: kneeIK.l, kneeIK.r, elbowIK.l, elbowIK.r|Hands: not found, fingers use the coarse skin`

### Skeleton Mage · fout

GEZIEN · [Model](https://github.com/KayKit-Game-Assets/KayKit-Character-Pack-Skeletons-1.0/blob/15b62b9bad122f72926c10fb14d622c73819fa54/addons/kaykit_character_pack_skeletons/Characters/gltf/Skeleton_Mage.glb) · [KayKit · CC0](https://github.com/KayKit-Game-Assets/KayKit-Character-Pack-Skeletons-1.0/blob/15b62b9bad122f72926c10fb14d622c73819fa54/LICENSE.txt) · [Pose](breedte/Skeleton_Mage.jpg)

De hand vormt dunne uitlopers naast de kaak en het gewaad bolt op. Ook de losse kaak beweegt mee.

GEZIEN · `Bound 8 mesh(es) in 11.02 s|0 of 3716 vertices without weight|40 of 41 bones used|No weight: root|Hands: not found, fingers use the coarse skin`

### Skeleton Warrior · fout

GEZIEN · [Model](https://github.com/KayKit-Game-Assets/KayKit-Character-Pack-Skeletons-1.0/blob/15b62b9bad122f72926c10fb14d622c73819fa54/addons/kaykit_character_pack_skeletons/Characters/gltf/Skeleton_Warrior.glb) · [KayKit · CC0](https://github.com/KayKit-Game-Assets/KayKit-Character-Pack-Skeletons-1.0/blob/15b62b9bad122f72926c10fb14d622c73819fa54/LICENSE.txt) · [Pose](breedte/Skeleton_Warrior.jpg)

Geen Bone Heat-melding, wel 117 lege punten bij Blender. Met Click Bind trekt de arm bij de schedel uit en vervormt de losse mantel.

GEZIEN · `Bound 9 mesh(es) in 13.43 s|0 of 5048 vertices without weight|38 of 41 bones used|No weight: root, kneeIK.l, kneeIK.r|Hands: not found, fingers use the coarse skin`

### Kneeling Winged Monster · fout

GEZIEN · [Model](https://smithsonian-open-access.s3.amazonaws.com/3d/0dc68216-3651-44c7-99cf-18e5d4d1eb9f/kneeling-winged-monster-150k-1024-low.glb) · [Smithsonian · CC0](https://3d.si.edu/object/3d/kneeling-winged-monster:0dc68216-3651-44c7-99cf-18e5d4d1eb9f) · [Pose](breedte/Scan.jpg)

De hele scan blijft in rust. Slechts 1 van 11 botten krijgt gewicht. Geen enkel punt verplaatst zichtbaar bij de testrotaties. De sokkel en de knielende houding maken dit een zware proef.

GEZIEN · `Bound 1 mesh(es) in 1.48 s|0 of 81340 vertices without weight|1 of 11 bones used|No weight: spine, base, arm.L, forearm.L ...|Hands: not found, fingers use the coarse skin`

### Figure of a Dancer · fout

GEZIEN · [Model](https://smithsonian-open-access.s3.amazonaws.com/3d/88de08dd-b8ab-470a-b987-ed6fe35def04/figure-of-a-dancer-150k-1024-low.glb) · [Smithsonian · CC0](https://3d.si.edu/object/3d/figure-of-a-dancer:88de08dd-b8ab-470a-b987-ed6fe35def04) · [Pose](breedte/Dancer.jpg)

De mouw komt omhoog, maar trekt de hals en het bovenlijf tot een lang vlak uit. De zoom wijkt ver uit. De knieën zitten onder de jurk en hun positie is geschat.

GEZIEN · `Bound 1 mesh(es) in 13.84 s|0 of 86835 vertices without weight|10 of 10 bones used|Hands: not found, fingers use the coarse skin`

### Cesium Man · goed

GEZIEN · [Model](https://github.com/KhronosGroup/glTF-Sample-Assets/tree/main/Models/CesiumMan/glTF-Binary) · [© 2017 Cesium · CC BY 4.0](https://github.com/KhronosGroup/glTF-Sample-Assets/tree/main/Models/CesiumMan#legal) · [Pose](breedte/CesiumMan.jpg)

Arm en knie volgen de bron zonder zichtbare losse delen. Automatic Weights doet het hier ook goed.

GEZIEN · `Bound 1 mesh(es) in 4.39 s|0 of 3273 vertices without weight|19 of 19 bones used|Hands: not found, fingers use the coarse skin`

### Rigged Figure, low-poly · goed

GEZIEN · [Model](https://github.com/KhronosGroup/glTF-Sample-Assets/tree/main/Models/RiggedFigure/glTF-Binary) · [© 2017 Cesium · CC BY 4.0](https://github.com/KhronosGroup/glTF-Sample-Assets/tree/main/Models/RiggedFigure#legal) · [Pose](breedte/RiggedFigure.jpg)

De blokvormige kop blijft op zijn plaats en de ledematen buigen herkenbaar. Ook Blender slaagt.

GEZIEN · `Bound 1 mesh(es) in 4.14 s|0 of 370 vertices without weight|19 of 19 bones used|Hands: not found, fingers use the coarse skin`
