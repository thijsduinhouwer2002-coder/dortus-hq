# M34 · Harnas dat metaal blijft · 23 dec 2026, 07:24 tot 07:41

**Advies: schrappen, geen dagproef. Nieuw cijfer 4,8 (was 6,3).** De maker van Adaptive Auto Skinning verkoopt de kern al als knop "Rigid" in een zusterproduct. Minstens drie andere hulpmiddelen beloven hetzelfde, en die verkopen weinig.
Niets zelf gebruikt. GEZIEN = zelf met curl gelezen. ZOEK = alleen via een zoekresultaat van Superhive, want die winkel weigert curl (403). Verkoop en prijs komen van Addon Radar (DERDEN).

## Per hulpmiddel: blijft een harde plaat stijf?
| Hulpmiddel | Stijf? | Bewijs | Handwerk dat overblijft |
|---|---|---|---|
| [Adaptive Auto Skinning](https://jessyleite.dev/posts/autoskin-documentation/), $29,75, 1.300+ | **Nee, geen stand gevonden** | GEZIEN: handleiding, FAQ en productpagina noemen geen stijve delen. De maker toont wel een Spartaan van 28 delen die in een keer bindt | harde delen los behandelen, of het zusterproduct erbij |
| [Voxel Weight Transfer](https://jessyleite.dev/posts/voxel-weight-transfer-documentation/), zelfde maker, $25, 50+ in 45 dagen | **Ja** | GEZIEN: "puts a hard prop at 1.0 on one bone per side, so a helmet or a pauldron follows the rig without bending". De FAQ noemt ook "an armour plate". Bot wordt zelf gekozen | vinkje en klik per voorwerp. Veel platen in een mesh: eerst splitsen (afgeleid, niet getest) |
| [Weight Pilot](https://superhivemarket.com/products/weightpilot/docs), $14,50, 2 sterren uit 1 | **Ja, belofte** | ZOEK: "Each connected part gets one set of weights (its average), so it never bends". Bij al gewogen harnas "Rigid fix" op automatisch | soort kiezen per stuk. Riemen in dezelfde mesh: onbekend |
| [Wardrobe Retarget](https://superhivemarket.com/products/wardrobe-retarget/docs), $22,49, 20+ | **Onbekend bij bewegen** | ZOEK: de pin houdt de vorm vast bij het passend maken. De gewichten komen daarna uit Data Transfer. M7 las hier meer in dan er staat | pin per mesh, gewichten nakijken |
| [Voxel Heat](https://blenderartists.org/t/696066/22), $30, 13.300+ | **Nee** | Gebruiker, 2017 (via M7): weet niet wat hard of zacht is. Of dat nu nog zo is: niet gevonden | per plaat gewicht 1 geven |
| [Auto-Rig Pro](https://www.lucky3d.fr/auto-rig-pro/doc/auto_rig.html), $50, 72.900+ | **Nee, geen stand gevonden** | GEZIEN: "Split Parts" bindt losse delen beter, maar belooft geen stijfheid. Kan Adaptive Auto Skinning en Voxel Heat als motor gebruiken | per plaat gewicht 1, of aan een bot hangen |
| Gratis: elk los deel aan een bot, of [gewicht 1 per plaat](https://blender.stackexchange.com/questions/121542) | **Ja** | Volgt uit de werking: een bot met gewicht 1 kan niet buigen | per plaat kiezen; ongeveer 5 tot 20 minuten voor 20 platen (GOK) |
| Gratis: Data Transfer | **Nee** | Neemt de buigende gewichten van de huid over | daarna elke plaat herstellen |

**Ook gevonden:** [Instant Rigger](https://addonradar.com/addon/instant-rigger-and-animator-auto-rig-animate-and-export-humanoid-characters-/) ($39, 30+) herkent aan de vorm zelf "rigid armour pieces". [Weight Forge Pro](https://superhivemarket.com/products/weight-forge-pro-voxel-skinning-clothing-weight-transfer/docs) ($45, 10+) heeft "Rigid Bind" voor platen (ZOEK). [SkinReady](https://superhivemarket.com/products/skinready-auto-skinning-weight-painting/docs) ($20, verkoop niet getoond) heeft een stand "robots and armour" (ZOEK). SkinKit ($19, 10+) houdt kleine delen als gespen stijf (ZOEK). Buiten Blender hangt [AccuRIG](https://www.reallusion.com/Character-Creator/auto-rig.html) harde delen zelf aan een bot, "preventing deformations" (GEZIEN).

## Drie recente vragen: geen van drie noemt een betaling
1. [Unreal-forum, 29 aug 2026](https://forums.unrealengine.com/t/2747277), 139 weergaven: stijve kraag draait mee met het hoofd. "It's rigid geometry, so any deformation at all reads as broken". Op 2 sep meldt een tweede hetzelfde bij schouderplaten. **Sterkste klacht**, maar in Unreal: de automatische overdracht overschrijft daar het handwerk. Een Blender-add-on lost dat niet op.
2. [Blender Artists, 3 jun 2026](https://blenderartists.org/t/1643268), 583 weergaven: harnas, kleding en losse delen, "every piece moves some other part" of "it deforms chaotically". Beginner, een dag later grotendeels geholpen met gratis uitleg.
3. [Blender Artists, 12 jan 2026](https://blenderartists.org/t/1626595), 730 weergaven: ongeveer 200 losse delen elk met gewicht 1 aan een bot, "incredibly tedious". Geen harnas dat buigt, wel hetzelfde handwerk. Kreeg een gratis script.
De CK3-klus van M7 (4 nov) telt hier niet mee: die vraagt vooral passend maken en doorsteken oplossen, en geen gunning gezien. Op Stack Exchange, Godot en Roblox vond ik geen passende klacht. Unity weigerde curl: niet gekeken.

## Cijfer
| | Betaling (3) | Gat (2) | Tien sec. (1,5) | Verkoopt zelf (1,5) | Haalbaar (1) | Vindbaar (1) | Totaal |
|---|---|---|---|---|---|---|---|
| M7 | 1,7 | 1,0 | 1,2 | 1,0 | 0,8 | 0,6 | 6,3 |
| Nu | 1,4 | 0,3 | 1,2 | 0,6 | 0,8 | 0,5 | **4,8** |

**Eerlijk over de vervalregel:** letterlijk doet de goed verkopende Adaptive Auto Skinning het zelf niet. Het zusterproduct wel, van dezelfde maker en samen te koop. Die kan de knop overzetten (GOK).
**Wat misschien nog openligt:** een samengevoegd harnas van platen en riemen in een klik goed. Niet bewezen: Weight Pilot en Instant Rigger zeggen dit deels te doen en wij gebruikten ze niet. Een proef tegen alleen gratis Blender, zoals M7 voorstelde, zegt daarover niets.
**Alleen heropenen als** twee mensen met een samengevoegd harnas laten zien dat een van deze hulpmiddelen faalt en ervoor willen betalen. Het proefplan met drie harnassen is niet gemaakt, omdat het advies schrappen is.
