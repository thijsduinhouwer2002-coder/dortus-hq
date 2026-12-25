# Keuring X30: Engelse gidsen en-gidsen.patch, 25 dec 2026
**JA na herstel: alle 10 pagina's mogen live met de nieuwe `en-gidsen.patch`.** Zoals X29 hem aanleverde was het nee: 3 stappen gingen mis.
Alles GEZIEN, zelf gedraaid in Blender 5.3.0 (deels 4.2.23) zonder scherm, 13:52 tot 14:06, tenzij anders vermeld. Past op bind-kijk 4d0d026 (verse kopie).

| Pagina | X29 | Nu | Hersteld |
|---|---|---|---|
| avatar/gids/vrm-to-stl | nee | ja | zie 1 tot 5 |
| click-joints/gids/make-model-poseable-3d-print | nee | ja | Snede liep door het midden van de bal: mond 8,4 mm, bal 8,0 valt eruit. Nu 2 mm voorbij het midden: mond 7,4 mm, botsing bij 1,5 graad (0,2 mm spleet) en 15 (2 mm) |
| click-joints/gids/ball-joint-3d-print-blender | ja | ja | Origineel verbergen en draaipunt toegevoegd |
| avatar/gids/vtuber-model-3d-print | nee | ja | Dikte in mm stond vóór het schalen; volgorde en hoogte meten hersteld |
| avatar/gids: vroid-vrm, vrchat, mmd | nee | ja | Skelet mee schalen; bij VRChat ook hoogte meten |
| click-joints/gids/make-manifold-deletes-object | ja | ja | Alt+A vóór kruimels weghalen |
| ja/avatar/gids/vroid-figure-3d-print | ja | ja | Japans goed en termen kloppen; Dimensions-zin gladder, skelet mee schalen |
| ja/avatar/gids/vrm-to-stl (nieuw in de patch) | n.v.t. | ja | Alleen Alt + A vóór kruimels |

## Nagespeeld op AvatarSample_G
1. Eindstand: 1,737 m, factor 172,7, 299,9 mm hoog (er stond 300,0), 0 open randen, massief. Zelf bekeken: rok heel en van onderen open, haar blijft maar is ruw. 19 kruimels (X23: 23), er staat nu "about 20".
2. Alleen de meshes schalen laat de botten op 1,5 mm staan: de route met gewrichten was stuk. Met het skelet erbij klopt het (hoofdbot 258,5 mm).
3. De Remesh-modifier rekent meteen met 0,1 mm, naar schatting 15 miljoen vlakken (GOK uit 1,0 en 0,5 mm). Nu de knop in de Data-tab, eerst 0,5 mm invullen.
4. De startkubus van Blender telde mee (hoogte 2,74 in plaats van 1,74): eerst weg. Zonder Alt A blijven kruimels soms staan.
5. Complex gaf op de jurk 2 pieken van 7,4 mm bij de oksels, Simple geen. Staat er nu bij.

**Kogelgewricht:** zonder 1 graad draaien 3 van 4 stuk, met 1 graad 4 van 4 goed; ook met de 60%-maten van de pagina (10, 16, 20 mm) goed. Levend botst nooit, omgezette kopie wel (25 vrij, 26 raakt). In 4.2 gelijk.
**Getoetst:** html, JSON, interne links en ankers, m61 (kerst weg) SCHOON.
**Niet gedaan:** VRM-add-on (alleen .glb-route), klikken in een scherm, slicer, printen, MMD- of VRChat-bestand. In 4.2 liep de VRM-route tot en met de remesh, daarna tijdslimiet. "70% van het haar dunner dan 0,8 mm" en "vijf van zes modellen" komen van X23. Geen oordeel van een Japanse moedertaalspreker.
