# Bind to rig (prototype, 15 dec 2026)

Prototype, geen product: niet uitbrengen, niets naar buiten. Achtergrond: kans 1 in `organisatie/onderzoek-2026-12-16/volgend-product.md`.

## Wat het doet
Eén knop, **Object > Parent > Bind to rig** (selecteer de mesh of meshes, dan de armature als actief object):
1. alle gekozen meshes samen naar een tijdelijke kopie, door een voxel-remesh (OpenVDB) tot één gesloten huid zonder dubbele punten;
2. alleen het grootste aaneengesloten stuk van die huid blijft (losse binnenbellen zoals ogen en mondholte laten anders de hele heat-oplossing mislukken);
3. Blender Automatic Weights op die schone huid (daar lukt het wel);
4. gewichten terug op elk origineel met Data Transfer (vertex groups, nearest face interpolated);
5. hooguit 4 botten per punt, normaliseren, kopie weg, parent en Armature-modifier erop.

Bestanden: `bind_to_rig.py` (de add-on, ±200 regels), `proef/proef.py` (rommelig testfiguur van eigen geometrie), `proef/vroid.py` (VRoid-proef).

## Cijfers (GEZIEN, Blender 5.3.0 in de achtergrond op de HP, 15 dec)
**Proef 1, VRoid AvatarSample_D (CC0)**, eigen gewichten eruit gehaald, zelfde rig van 139 botten (`proef/vroid-verslag.json`, `proef/vroid-voor-na.png`):

| | Automatic Weights (Ctrl+P) | Bind to rig |
|---|---|---|
| melding van Blender | `Warning: Bone Heat Weighting: failed to find solution for one or more bones` (2 keer) | geen |
| punten zonder gewicht | **17.575 van 25.152** (Face 2.148 van 2.148, Hair 15.206 van 15.206, Body 221) | **0 van 25.152** |
| tijd | 0,73 s | 2,82 s (remesh 0,21 s, heat 2,15 s) |
| piek-RAM van het proces | 258,6 MB | 395,0 MB |

Op het beeld: links blijven gezicht en haar stilstaan als het hoofd schuin gaat (een tweede hoofd ernaast) en de laars scheurt; rechts gaan hoofd, gezicht en haar mee.

**Proef 2, rommelig testfiguur** (losse overlappende schillen, jas en mouwen als open schil, haar als platte kaartjes, hoofd dubbel; `proef/rommelig-verslag.json`, `proef/rommelig-voor-na.png`):

| | Automatic Weights | Bind to rig |
|---|---|---|
| melding | geen: Blender faalt hier stil | geen |
| punten zonder gewicht | **224 van 1.884** (beide mouwen en al het haar) | **0 van 1.884** |
| tijd | 0,03 s | 1,25 s |
| piek-RAM | 178,6 MB | 332,6 MB |

Zelfde proef in Blender 4.2.23 LTS: dezelfde uitkomst (224 tegenover 0). De operator zelf (`bpy.ops.object.bind_to_rig`) is apart getest: FINISHED, 0 lege punten, parent en Armature-modifier gezet.

## Wat nog niet werkt (GEZIEN op de beelden, of GOK waar aangegeven)
- **Vingers**: de huid is grof (voxel 10,8 mm op een figuur van 1,6 m), vingers smelten samen tot een want. 131 van de 139 botten krijgen gewicht; de vingerbotten krijgen dan het gewicht van de hand (GOK, vingers niet apart bekeken).
- **Laarzen en rok**: op de VRoid scheurt de laars van het gebogen been licht en gaat de rok door de opgetrokken dij. Gladstrijken en een rok-/kledinglaag ontbreken nog.
- **Delen die elkaar raken**: armen die tegen het lijf hangen of benen tegen elkaar worden in de voxelhuid één stuk; dan lekt gewicht van been naar been (GOK, in A-pose of met armen omlaag nog niet getest; de proeven staan in T-pose).
- Shape keys op het origineel blijven staan (Data Transfer als operator), maar dat is alleen op de VRoid-Face getest.
- Geen rapport per bot in de interface, geen voortgangsbalk; heat op een huid van 120.000 vlakken kan tientallen seconden duren (16 s gezien bij 60.572 vlakken in een eerdere run met een losse bol in het bestand).

## Wat een eerste verkoopbare versie nog nodig heeft
1. Tien rommelige testmodellen (VRoid, Meshy, Tripo, Mixamo, MPFB, gekochte kits), elk met een voor-en-nabeeld; stopregel uit het onderzoek: niet beter dan Blender zelf, dan stoppen.
2. Fijnere huid waar het telt: per lichaamsdeel een eigen voxelmaat, of vingers en tenen apart binden (Pro).
3. Armen en benen los houden in de huid (de figuur even in T-pose zetten, of de huid per bot-zone snijden).
4. Gladstrijken (Smooth op de gewichten, een paar keer) en een rapport: welke botten niets kregen, welke punten twijfelachtig zijn.
5. Kleding als tweede laag: kleding de gewichten van het lijf eronder laten volgen (Pro).
6. Paneel in de N-balk, undo-vriendelijk, Blender 4.2 tot 5.3, en een extensiepakket (manifest) voor de gratis versie.
7. Winkelbeeld en Short: de VRoid-proef hierboven is al een goed voor-en-na, zelf gemaakt van een CC0-model.
