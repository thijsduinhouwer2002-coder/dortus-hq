# Click Bind v0.1 (map bind-to-rig, 15 dec 2026)

Eerste versie die als gratis extensie kan, nog niet uitgebracht en niets naar buiten. Naam van de hoofdchat: Click Bind (familie van Click Joints en Click Cuts). Tagline: "Fixes Bone Heat Weighting: failed to find solution". Achtergrond: kans 1 in `organisatie/onderzoek-2026-12-16/volgend-product.md` (de foutmelding heeft één Stack Exchange-vraag met 320.007 weergaven, DERDEN: https://blender.stackexchange.com/questions/15964, geteld 15 dec).

## Wat het doet
Selecteer de mesh of meshes en de armature, dan **N-balk > tab Click Bind > Bind to rig** (of Object > Parent > Click Bind: bind to rig). Opties in het paneel van de laatste actie: Smooth (3), Fine hands (aan), Keep limbs apart (aan).
1. Alle meshes samen door een voxel-remesh tot één gesloten huid. Losse stukken blijven alleen als er een bot in zit en ze niet binnen een groter stuk liggen (ogen en mondholte weg; een los hoofd blijft, v0 gooide dat weg).
2. Blender's eigen heat weighting op die huid, daarna 3 keer gladstrijken.
3. Per hand (een zijbot met minstens 3 vingerketens) een tweede, fijnere huid (VRoid: 2,9 tot 3,8 mm in plaats van 10,8 mm). De hand wordt recht door de pols afgesneden en dichtgemaakt; mislukt heat toch, dan nog twee andere voxelmaten, en lukt dat ook niet dan de grove huid **met een waarschuwing in de melding** ("Fine hands failed, coarse used: ...").
4. Gewichten terug op elk origineel (dichtstbijzijnde punt op de huid), rond de handen overvloeiend naar de fijne huid.
5. Links blijft links: een punt duidelijk links van het midden krijgt geen gewicht van rechtse botten (en andersom).
6. Eerst voor alle meshes rekenen, pas daarna schrijven: hooguit 4 botten per punt, normaliseren, parent (ook als de mesh eerst aan een bot hing: parent_type wordt OBJECT) en Armature-modifier.
7. Melding na afloop (en in het paneel, niet in het .blend bewaard): tijd, punten zonder gewicht, botten met gewicht (eindbotjes op `_end` apart geteld), welke botten niets kregen.
Bij een fout: melding "Click Bind failed: ...", hulpobjecten weg, geen model half gebonden.

Bestanden: `click_bind/` (de extensie: `__init__.py` paneel en operator, `kern.py` rekenkern, `botten.py`, `strikt.py` een proef die standaard uit staat, `blender_manifest.toml`), `dist/click_bind-0.1.0.zip` (gebouwd met `blender --command extension build`), `bind_to_rig.py` (prototype v0, alleen ter vergelijking), `proef/meet.py` (testset), `proef/paneel.py` (extensietest), `proef/fouten.py` (randgevallen), `proef/tabel.py`, keuring in `keuring/`.

Afgekeken (curl): Voxel Heat Diffuse Skinning (mesh-online.net/voxel.html: voxel-"standbeeld" plus Blender's eigen heat voor vingers en tenen), Surface Heat Diffuse Skinning op GitHub (zelfde maker, MIT: opties resolutie, invloed-botten, falloff), Robust Skin Weights Transfer (Abdrashitov 2023: zeker overzetten, onzeker invullen vanuit buren; als proef in `strikt.py`).

## Cijfers (GEZIEN, Blender 5.3.0 in de achtergrond, 15 dec, `proef/testset/*-verslag.json`)
Zelfde rig, eigen gewichten van het model eerst weg. "Lekken" = punten met meer dan 0,1 gewicht op een arm of been waar het model zelf (gewichten van de maker) minder dan 0,01 heeft; bij ons eigen figuur: lijfpunten met armgewicht plus beenpunten met gewicht van het andere been.

| model (bron, licentie) | punten | botten | punten zonder gewicht Ctrl+P / v0 / v0.1 | botten met gewicht | lekken | tijd v0.1 |
|---|---|---|---|---|---|---|
| VRoid AvatarSample_D, T-pose (CC0) | 25.152 | 139 | **25.152** / 0 / **0** | 0 / 110 / 117 | - / 691 / 655 | 14,9 s |
| VRoid AvatarSample_D, zelf in A-pose gezet | 25.152 | 139 | **25.152** / 0 / **0** | 0 / 109 / 115 | - / 733 / 691 | 27,4 s |
| eigen rommelig figuur in A-pose (armen 1 cm van de jas, benen tegen elkaar, open jas en mouwen, dubbel hoofd) | 1.876 | 11 | 264 / 0 / 0 | 11 / 10 / 11 | 0 / 98 / 62 | 5,4 s |
| RobotExpressive (Quaternius, CC0, losse delen) | 1.108 | 43 | 8 / 0 / 0 | 24 / 9 / 24 | 0 / 554 / 0 | 1,2 s |
| CesiumMan (Khronos, CC-BY 4.0, schoon model) | 3.273 | 19 | 0 / 0 / 0 | 19 / 17 / 19 | 11 / 190 / 9 | 4,3 s |
| Fox (Khronos, CC0/CC-BY, schoon) | 1.728 | 24 | 0 / 0 / 0 | 23 / 23 / 23 | 164 / 297 / 244 | 7,2 s |
| RiggedFigure (Khronos, CC-BY 4.0, schoon) | 370 | 19 | 0 / 0 / 0 | 19 / 19 / 19 | 13 / 18 / 18 | 3,7 s |

- Piek-RAM van het Blender-proces bij VRoid (na alle drie de methodes): 483,0 MB (T-pose) en 442,5 MB (A-pose); voor het binden 255,5 en 258,0 MB.
- Fijne handen op VRoid: T-pose links 2,1 s en rechts 2,2 s, A-pose links 9,4 s en rechts 3,3 s; alle vier zonder lege punten op de fijne huid, geen terugval. (In de eerste versie die gekeurd werd faalde de rechterhand stil; opgelost met de rechte snede door de pols.)
- Botten zonder gewicht op VRoid: T-pose 22 van 139, namelijk 14 eindbotjes (`_end`, horen niets te krijgen), 7 haarbotten en 1 rokbot (`J_Sec_L_SkirtBack`); A-pose 24, namelijk 12 eindbotjes, 11 haarbotten en dezelfde rokbot. Alle vingerbotten krijgen gewicht.
- RobotExpressive: Ctrl+P en v0.1 gebruiken allebei 24 van de 43 botten; v0.1 heeft 8 lege punten minder (0 tegen 8). Bij v0.1 krijgen onder meer Hips, Torso, Head, UpperArm en UpperLeg geen gewicht (het model bestaat uit losse stijve delen); geen bruikbaar beeld.
- VRoid is ingeladen met de glTF-import en `bone_heuristic="TEMPERANCE"` (botten wijzen naar hun kind). Daarmee faalt Ctrl+P op alle 25.152 punten. In de proef van v0 (standaard-import, botten recht omhoog) liet Ctrl+P er 17.575 leeg. Dat TEMPERANCE lijkt op wat de VRM-add-on of Mixamo geven is een GOK (niet met die twee getest).

**Stopregel uit de opdracht:** op schone modellen (CesiumMan, Fox, RiggedFigure) is Blender zelf al goed (0 lege punten) en is Click Bind niet beter: gelijk of iets slechter (Fox 244 tegen 164 lekkende punten, RiggedFigure 18 tegen 13). Beter dan Blender alleen op rommelige modellen: VRoid (alles tegen niets), ons eigen rommelig figuur (264 lege punten bij Ctrl+P) en RobotExpressive (8 lege punten). Daar zit de vraag.

**Tegen het prototype v0:** VRoid 110 naar 117 botten met gewicht (het oude getal 131 kwam uit de standaard-import, niet vergelijkbaar); been-naar-been-lekken op het eigen figuur 40 naar 0; CesiumMan 190 naar 9 lekkende punten; RobotExpressive 554 naar 0; los hoofd blijft nu heel.

## Beelden (zelf bekeken)
- `proef/testset/avatar_d-voor-na.jpg`: armen omhoog, been gebogen, vingers gekromd. Links Ctrl+P (staat stil), midden v0, rechts v0.1. De schoen van het gebogen been scheurt bij v0 en v0.1.
- `proef/testset/avatar_d-apose-voor-na.jpg`: VRoid eerst in A-pose gezet, dan armen naar buiten. Shirt en armen gaan mee; de schoen van het gebogen been scheurt bij v0 en v0.1.
- `proef/testset/avatar_d-handen.jpg` en `avatar_d-apose-handen.jpg`: bovenste rij linkerhand, onderste rij rechterhand; links Ctrl+P (hand staat elders, niet in beeld), midden v0, rechts v0.1. Vingers buigen bij beide los; bij v0.1 zijn wijsvinger, middelvinger en duim duidelijker van elkaar gescheiden. Kader niet gecentreerd.
- `proef/testset/rommelig-a-voor-na.jpg`: v0.1 hoofd heel (v0 vervormd); jas waaiert mee met de armen; het gebogen onderbeen draait bij v0 en v0.1 tot een lint.
- `proef/testset/cesiumman-voor-na.jpg`, `riggedfigure-voor-na.jpg`: v0 scheurt (CesiumMan: punt uit de hand, voet), v0.1 net zo schoon als Ctrl+P.
- Fox en RobotExpressive: beeld onbruikbaar (camera achter de vos, robot op schaal 100 buiten beeld), alleen de cijfers.

## Extensie en randgevallen getest (GEZIEN)
- `proef/paneel.py` in Blender 5.3.0 en 4.2.23 LTS: zip installeren als extensie, paneel in tab "Click Bind", `bpy.ops.object.click_bind()` FINISHED met melding "Bound 1 mesh(es) in 3.02 s | 0 of 1884 vertices without weight | 11 of 11 bones used" (5.3.0; 4.2.23: 3.64 s), Armature-modifier gezet, geen hulpobjecten over, daarna weer verwijderd.
- `proef/fouten.py` (5.3.0): lege mesh en rig zonder botten geven CANCELLED met "Click Bind failed: need an armature with bones and a mesh with vertices", niets blijft over, niets aangeraakt. Een hoed die met Ctrl+P > Bone aan het hoofd hing: daarna parent_type OBJECT, geen parent_bone, en bij 30 graden hoofd draaien wijkt de hoed 0,0 mm af van waar het hoofdbot hem heen draagt (dus niet dubbel).
- **Ongedaan maken (Ctrl+Z): niet getest.** De operator heeft de UNDO-vlag, maar in de achtergrond kan undo niet, en een script in een echt Blender-venster (timer met `ed.undo`) kwam na undo op een lege scène uit, dus die meting zegt niets. Met de hand proberen.

## Wat nog niet werkt
- **Arm tegen lijf**: been-naar-been is opgelost (zijregel), arm-naar-lijf niet: eigen figuur 62 lijfpunten met armgewicht (Ctrl+P 0), VRoid 655 en 691 lekkende punten. De proef "strikt" (zicht-regel plus invullen) gaf 58 op het eigen figuur maar scheurde VRoid, dus staat uit.
- **Kleding tussen arm en lijf** (open jas): waaiert mee met de arm, net als bij v0.
- **Schoenen** van een sterk gebogen been scheuren nog (VRoid); onderbeen van het eigen figuur draait tot een lint.
- Handen alleen bij een rig met vingerketens; of het bij een Mixamo-FBX (rig 90 graden gedraaid) de handen vindt is niet getest.
- Trager dan v0: 15 tot 27 s op VRoid.
- `kern.py` is 422 regels, net boven de richtlijn van 400.

## Wat een verkoopbare versie nog nodig heeft
1. Arm-naar-lijf lekken oplossen (bijvoorbeeld de huid per ledemaat snijden langs de botten), schoenen als "hand" behandelen.
2. Ctrl+Z en het paneel met de hand testen in de interface.
3. Meer echte rommelige modellen (Meshy, Tripo, Mixamo met het account van Thijs).
4. Winkelbeeld uit `avatar_d-voor-na.jpg`, maar met een betere hoek en zonder de scheurende schoen.
5. Kleding als tweede laag (Pro).
