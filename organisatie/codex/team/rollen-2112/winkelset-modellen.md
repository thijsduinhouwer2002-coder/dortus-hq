# Winkelset: acht figuren die niet op elkaar lijken (V3, di 22 dec 2026, 12:18 tot 12:48 NL)

Alles gedownload zonder account, in `C:\Users\thijs\Projects\dortus-uitgaven\winkelset-2212\modellen\<naam>\`, elk met `licentie.txt` (bron, licentie, exacte naamsvermelding). Blender niet gedraaid. Vlakken en botten uit de bestanden gelezen. **"Pro" = hoeveel van de 9 standaardgewrichten onze eigen botnaamcode (`kern/botten.py`) in het skelet herkent.** Dat zegt nog niet dat de sneden lukken. Beeld zelf bekeken, cijfer = zou ik dit op mijn bureau willen.

**Uitslag:** acht bruikbare figuren gevonden. Begin met de TPS-robot: sterk van vorm, één bestand, 9 van 9. **Niet gevonden zonder account: een figuur met vleugels of cape, en een rechtop lopende draak.** Qua detail winnen we hiermee nog niet van Cleave; de betere modellen staan op Sketchfab, achter een gratis account (onderaan).

## De acht, in volgorde
| # | Map | Wat | Licentie | Vlakken | Botten | Pro | Bestand | Cijfer |
|---|---|---|---|---|---|---|---|---|
| 1 | `tps-soldaat` | robot met tonvormig hoofd, pantserplaten, zuigers | [CC BY 3.0](https://github.com/godotengine/tps-demo/blob/master/LICENSE.md) | 19.516 driehoeken | 145 | 9 | `player.glb` | **8** |
| 2 | `einar` | oude zwerver met mechanische arm, jas, muts | [CC BY 4.0](https://studio.blender.org/characters/einar/v1/) | 220.930 | 799 | 9 | `bron\einar_release_v1.blend` | **9** |
| 3 | `dwerg` | dwerg in zwaar harnas, hoornhelm: onze ridder | [CC BY 3.0](https://opengameart.org/content/rigged-textured-dwarf-model) | 6.380 | 116 | 9 | `dwerg.blend` | **7** |
| 4 | `bosmonster` | rotsreus met een boom op zijn rug | [CC0](https://opengameart.org/content/forest-monster) | 3.340 | 76 | 9 | `bron\forest-monster-final.blend` | **8** |
| 5 | `scifi-soldaat` | ruimtesoldaat met kanonarm, drie hoofden | [CC0](https://opengameart.org/content/sci-fi-soldier) | 2.457 | 63 | 9 | `bron\Sci-fi Soldiers 2\Mesh.blend` | **6** |
| 6 | `trol` | brede trol, lendendoek | [CC BY 3.0](https://opengameart.org/content/troll-mauler) | 6.278 | 33 | 8, geen nek | `trol.blend` | **7** |
| 7 | `seed-san` | anime-figuur met grote robotarm en rugzak | [VRM Public License 1.0](https://github.com/vrm-c/vrm-specification/tree/master/samples/Seed-san) | 45.058 driehoeken | 128 | 9 | `Seed-san.vrm` | **7** |
| 8 | `phileas` | vis op twee benen met rugzak, grappig | [CC BY 4.0](https://studio.blender.org/characters/phileas/v3/) | 5.211 | 664 | 9 | `phileas.blend` | **6** |

**Letterlijke regels:** Einar: "free to use, provided that the you respect the CC-BY license and include the credit: Einar Rig (CC-BY) Blender Foundation | studio.blender.org". TPS: "All assets Copyright (c) 2018 Juan Linietsky, Fernando Miguel Calabró [...] CC-BY 3.0". Dwerg: "You must include a link to http://opengameart.org". Seed-san, in het bestand: "commercialUsage": "corporation", "creditNotation": "required". Alleen 4 en 5 hebben geen naamsvermelding nodig.

## Waar het mis kan gaan
- **Detail zit deels in de textuur, niet in de vorm:** dwerg, trol, bosmonster en ruimtesoldaat. Grijs geprint worden ze gladder dan op de foto. Eerst een grijze render bekijken.
- **Einar** bestaat uit 240 losse onderdelen met een zwaar besturingsskelet. Mooiste mens van de set, meeste werk. Niet als eerste proberen.
- **Bosmonster:** de boom heeft dunne bladeren. Laat hem weg of maak hem dikker.
- **Dwerg en trol:** verberg het reservelijf en de achtergrond die in het bestand zitten.

## Spectaculair, maar Pro leest het skelet niet
- `security-bot` ([CC BY 4.0](https://studio.blender.org/characters/security-bot/v1/)), 108.823 vlakken, 206 botten, Pro 0: **cijfer 10, het mooiste model van allemaal.** Gewrichten met de hand plaatsen.
- `tps-rode-robot` (CC BY 3.0), 12.836 driehoeken, Pro 0: 8. `unit-666` ([CC BY 4.0](https://opengameart.org/content/unit-666-mech)), 30.606 vlakken, **geen skelet**: 9.
- `mech-cc0` ([CC0](https://opengameart.org/content/mech-character-model)), 15.434 driehoeken volgens de pagina, Pro 0: 7. De botten heten "Bip001 L Thigh". **Dat is een gat in Pro:** de code kent "bip01" maar niet "Bip001", de gewone naam uit 3ds Max.
- Reserve: `barbaar` (9 van 9, 7), `imp` (8, gehoornde duivel, 6), `beul` (9, 5), `golem` (2, 846 vlakken, 6), `draak-3-koppen` (op vier poten, 3, 6). Afgevallen: `ridder` (geen skelet), `alien` (alleen een buste), Mixamo (mocht niet). Niet bekeken: KayKit en Quaternius (GOK: te simpel) en Poly Haven. itch.io weigerde curl (403).

## Beter, met een gratis Sketchfab-account (alle CC BY, daar gemarkeerd als "rigged")
[Vos met zwaard en harnas](https://sketchfab.com/3d-models/fox-run-animation-plus-armor-2ab1edaeb9134617972c79da71252505) (21.922) · [The Forgotten Knight](https://sketchfab.com/3d-models/the-forgotten-knight-d14eb14d83bd4e7ba7cbe443d76a10fd), ridder, op het voorbeeld met cape (223.719) · [Shadowflame Samurai](https://sketchfab.com/3d-models/shadowflame-samurai-03def921ed814b3a9de5c5962b86a45c) (74.032) · [T200-mech](https://sketchfab.com/3d-models/t200-dieselpunk-mech-freebie-a439a90d35274f94888f46a138f30615) (194.560) · [European Dragon](https://sketchfab.com/3d-models/european-dragon-82f393a2e6c048ad80c171ce3b3a7b87) met vleugels (42.338). Botnamen niet te lezen zonder download. De vos kan dezelfde zijn als die van Cleave: eerst vergelijken.
