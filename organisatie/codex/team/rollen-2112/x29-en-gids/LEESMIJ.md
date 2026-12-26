# X29: Engelse gidsen gelijk aan de Blender-metingen, 25 dec 2026
`en-gidsen.patch`: 9 pagina's plus sitemap, past op main 4d0d026 (`git apply --check` op een verse kopie, 13:39 NL). Nog niet apart gekeurd, niets geplaatst.

| Pagina | Stond er fout of niet | Staat er nu |
|---|---|---|
| avatar/gids/vrm-to-stl | Haar zou leeg of als draadjes komen; geen By Distance; schalen op Dimensions (toont maar één object); geen stand bij Solidify; samenvoegen vóór toepassen, waardoor dikte wegvalt | Rok en mouwen in flarden, haar te dun (70% onder 0,8 mm); By Distance eerst; hoogte meten op een kopie, dan 300 ÷ hoogte; haar Simple, rok Complex; eerst Convert to Mesh; kruimels weg; Scene Unit uit; meting erbij. Structuurgegevens gelijk |
| click-joints/gids/ball-joint-3d-print-blender | Twee valkuilen ontbraken | Cilinder 1 graad draaien (3 van 4 mislukten zonder); botsing controleren op een omgezette kopie |
| click-joints/gids/make-model-poseable-3d-print | Buigproef met levende booleans; vlakke snede zonder waarschuwing | Kopie omzetten, om het midden van de bal draaien, 1 graad; vlakke snede botst bij 1,5 graad (0,2 mm), ronde bij 26. Ook bij scharnier en structuurgegevens |
| click-joints/gids/make-manifold-deletes-object | Complex ook voor haar | Haar op Simple, met de reden; dateModified 25 dec |
| avatar/gids/vroid-vrm-to-3d-print en ja/avatar/gids/vroid-figure-3d-print | Haar "zonder dikte"; schalen op Dimensions; samenvoegen zonder toepassen | Rok zonder dikte, haar te dun; Simple; eerst toepassen; link naar hoogte meten |
| avatar/gids: vrchat, mmd, vtuber | Geen stand voor haar; samenvoegen zonder toepassen | Simple voor haar; eerst toepassen |

**Niet gevonden:** een vast getal 200 op andere pagina's. De twee Japanse gidsen van vandaag zijn al goed.
**Getoetst:** html, JSON, interne links, sitemap, check.py; m61 (kerst weg) blijft SCHOON na deze patch.
**Bron:** alle getallen uit X23, in Blender gemeten. Niet uit X23 maar uit kennis van Blender: Dimensions toont alleen het actieve object, en Ctrl J houdt alleen de modifiers van één object.
**Niet gedaan:** niet in een browser bekeken, niet opnieuw in Blender gelopen. Bij VRChat, MMD en VTuber is Simple niet apart gemeten (alleen op zes VRoid-modellen); daar staat "can give long spikes". Het Japans (3 zinnen) is niet door een tweede lezer bekeken.
