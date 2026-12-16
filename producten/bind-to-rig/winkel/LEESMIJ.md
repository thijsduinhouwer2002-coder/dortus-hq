# Winkelbeelden Click Bind (gratis), 16 dec 2026

Echte renders uit Blender 5.3.0 (achtergrond, `--factory-startup`), gemaakt met `maak.py` (Blender) en `opmaak.py` (Pillow en ffmpeg) in deze map. Het binden gebeurt met de echte extensie uit `../dist/click_bind-0.1.0.zip` (geïnstalleerd, `bpy.ops.object.click_bind()`, daarna weer verwijderd) en links met Blender's eigen Ctrl+P > With Automatic Weights (`parent_set(type="ARMATURE_AUTO")`). Daarna zet `opmaak.py` alleen tekst, kaders en (bij het 2:1-beeld) een achtergrond rond de renders; de figuren zelf zijn niet bewerkt. Geen gegenereerde beelden, geen AI. Het oranje staafje is een gewone mesh die van gewricht naar gewricht van de echte posebotten loopt (bovenarm, onderarm, hand) en staat alleen links, zodat je ziet dat het bot omhoog ging terwijl de mesh bleef staan.

Modellen: VRoid AvatarSample_D (CC0, het bestand staat bij Thijs, `dortus-uitgaven/werk-droomvideo/avatar_d.glb`) en CesiumMan (Khronos glTF-voorbeelden, CC BY 4.0, "CesiumMan by Cesium", naamsvermelding staat in beeld 5).

| bestand | wat erop staat |
|---|---|
| `1-hoofdbeeld-1200x600.jpg` en `-2400x1200.jpg` | **Hoofdbeeld voor Superhive (2:1, zelfde maat als de concurrenten).** Links "Click Bind", "Free Blender add-on" en de belofte; rechts dezelfde vergelijking als hieronder, met de foutzin wit op een rood vlak onder "Automatic Weights". Blinde test GESLAAGD (Gemini, 2 rondes plek 1) en gekeurd door Daan (8/8/8). Daarna alleen Daans kan-punten: ondertitels wit en groter, en meer lucht tussen het oranje staafje en het foutvlak (figuren iets kleiner; de opmaak meldt de afstand: 83 px op 2400x1200). Figuren gerenderd op een doorzichtige achtergrond (Eevee, 1800x1200); het donkere verloop met lichte gloed achter elke figuur is alleen achtergrond uit `opmaak.py`. |
| `1-hoofdbeeld-1920x1080.jpg` | 16:9 in dezelfde donkere stijl, voor extensions.blender.org. Naam en belofte links, vergelijking rechts. |
| `1-hoofdbeeld-1200x1200.jpg` | Vierkant in dezelfde donkere stijl, voor de Gumroad-thumbnail: "Click Bind" en "Free Blender add-on" boven, daaronder de vergelijking met de foutzin. Zelf bekeken op 300 px: naam, "Free" en de twee koppen leesbaar. |
| `oud/` | De eerdere lichte 1920x1080 en 1200x1200 (niet meer gebruiken als eerste beeld). |
| `2-clip-arm-omhoog.mp4` | 6,5 s, 1920x1080, 30 fps, H.264, 174 KB, in de donkere stijl van het 16:9-hoofdbeeld. Beide armen tegelijk omhoog (0,5 s stil, 4,5 s omhoog, 1,5 s stil). 195 doorzichtige Eevee-renders (zelfde kader als het 16:9-beeld), staafje per beeld bijgewerkt; ffmpeg legt ze op de achtergrond en de tekstlaag erover. |
| `3-meetbewijs.jpg` | Zelfde render, rechts de tekstplaat met de getallen hieronder, de Blender-waarschuwing en de regel uit het Click Bind-rapport. |
| `4-handen.jpg` | Click Bind, één hand van AvatarSample_D groot, schuin van voren en iets van onder (Eevee), vingers 60 graden gebogen in Pose Mode, duim recht. |
| `5-grenzen.jpg` | Links: Click Bind met gebogen knie (dij 60, knie 85 graden); de schoen van dat been vervormt (uitsnede rood). Rechts: CesiumMan bij beide methoden in een rustige pose, allebei goed. |
| `blindtest-set.json` | Klaargezet voor de blinde test met de 1200x600-versie tegen Voxel Heat Diffuse Skinning, SkinKit en Adaptive Auto Skinning, **niet gestart**: hoort in `organisatie/blindtest/sets/` (een push daar start de workflow). |
| `keuring-2026-12-16.md` | Keuring van de aparte keurder (ronde 1 en nakeuring). |
| `meting/` | De meting van deze run (json) en de regels uit het Blender-log. |

## Getallen in beeld (GEZIEN, deze run, 16 dec 2026 ca. 04:00)
Opdracht: `blender -b --factory-startup --python-exit-code 1 -P maak.py -- binden <avatar_d.glb> ../dist/click_bind-0.1.0.zip <werkmap> avatar` (en hetzelfde met `CesiumMan.glb ... cesium`). Uitkomst in `meting/avatar-meting.json` en `meting/cesium-meting.json`:
- AvatarSample_D, glTF-import met `bone_heuristic="TEMPERANCE"`, 3 meshes, 25.152 punten, 139 vervormende botten, eigen gewichten eerst weg.
- Automatic Weights: **25.152 van 25.152** punten zonder gewicht, 0 botten met gewicht. Blender gaf 3 keer "Warning: Bone Heat Weighting: failed to find solution for one or more bones" (`meting/binden-avatar-log.txt`).
- Click Bind: **0 van 25.152**. Rapport: "Bound 3 mesh(es) in 11.9 s | 0 of 25152 vertices without weight | 111 of 121 bones used (+18 tip bones) | ... | Hands: J_Bip_L_Hand refined, J_Bip_R_Hand refined".
- CesiumMan: 3.273 punten, 19 botten; Automatic Weights 0 en Click Bind 0 punten zonder gewicht, allebei 19 botten met gewicht.
- Zelfde getallen als de testset van 15 dec (`../proef/testset/avatar_d-verslag.json`: 25.152 / 0).

## Opnieuw maken
```
W=<werkmap>; B=<blender 5.3.0>
$B -b --factory-startup -P maak.py -- binden <avatar_d.glb> ../dist/click_bind-0.1.0.zip $W avatar  > $W/binden-avatar.log
$B -b --factory-startup -P maak.py -- binden <CesiumMan.glb> ../dist/click_bind-0.1.0.zip $W cesium > $W/binden-cesium.log
$B -b $W/avatar.blend --factory-startup -P maak.py -- beelden $W
$B -b $W/cesium.blend --factory-startup -P maak.py -- cesium $W
$B -b $W/avatar.blend --factory-startup -P maak.py -- clip $W      # ca. 3 minuten
python3 opmaak.py $W .
```

## Eerlijk
- "0 punten zonder gewicht" zegt niets over hoe goed de vervorming is; dat staat ook in beeld 3. Arm-naar-lijf lekken (655 punten in de testset) is niet in beeld.
- De schoen bij een diepe kniebuiging blijft een zwakke plek (beeld 5).
- Beeld 2 uit het beeldplan (bediening in het paneel) is niet gemaakt: een paneel in de interface kan Blender in de achtergrond niet renderen.

## Laatste ronde (16 dec, opdracht hoofdchat, zonder nieuwe keuring)
Opbouw en inhoud gelijk aan de gekeurde beelden; alleen de kan-punten van nakeuring 2: in het vierkant heet de kolomkop "With Click Bind" (naam niet twee keer) en staat de foutzin op twee regels binnen de linkerhelft; "arm bone" blijft minstens 80 px (op 2400 breed) van de middenstreep en heeft een rand van 1 px in plaats van 2 tot 3; de clip is opnieuw gemaakt in de donkere stijl. Zelf nagekeken op 300 px (vierkant) en 480 px (2:1, 16:9, clip).
