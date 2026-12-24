# Keuring D38 interne links en sitemap, wo 23 dec 2026, aparte keurder
Wat ik keurde: `d38-links-2312.patch` op een kopie van live 335b00f (kopie, GitHub main en de 9 live bestanden zijn gelijk, GEZIEN).
**Akkoord: nee, cijfer 7.** Na moet 1 en 2 is het een ja (8), zonder nieuwe keuring. Techniek is goed.
## Moet
1. **avatar/gids/vrm-to-stl: nieuwe regel weg.** Wie VRM naar STL zoekt, heeft al een .vrm; de regel staat bovendien onderaan, na alle stappen. Alleen voor Google. Schrap de hele `<p>No .vrm file yet? ... first.</p>`.
2. **articulated-figure-gids: alinea "Does Blender say Bone Heat..." weg.** Hij staat onder "One joint at a time", dat begint met "No rig?". Daar parent niemand een mesh aan een rig. Schrap de hele `<p>`. De zin "New to the free version? ..., in 9 steps." erboven blijft.
3. **lastmod op de plaatsdag.** Op 23 dec klopt alles. Wordt het 24 dec of later, zet dan die datum bij deze 7: `/`, `/click-joints/`, `/click-joints/gids/`, de articulated-gids, **de kogelgids (staat niet in de sitemapwijziging van de patch)**, `/avatar/gids/vroid-vrm-to-3d-print/` en `/tools/joint/`. `/click-joints/vroid/` en `vrm-to-stl` blijven 23 dec.
4. **Plaatsen voor 27 dec 07:00.** Na het kerstscript past de patch niet meer op de kogelgids (de kerstregel ernaast is dan weg).
## Goed (GEZIEN)
- Nuttig voor de bezoeker: VRoid-gids stap 1, kogelgids, gidsenlijst, /tools/joint/, "the free fixes" op de voorpagina en /click-joints/. De voetteksten zijn gidsenlijsten, daar horen ze bij.
- Zinnen kloppen met de doelpagina's: 9 steps, twee knieen, sample character uit de add-on, VRoid Studio gratis. Gewoon Engels, geen reclametoon.
- 4 doeladressen geven 200; de nieuwe links gebruiken geen ankers. HTML van alle 8 pagina's sluit, geen link in een link. Sitemap geldig, 75 adressen, geen dubbele of verdwenen.
- lastmod: 7 van de 8 hebben hun laatste commit op 23 dec. /tools/joint/ is van 21 dec en klopt door de patch zelf. Bij /vroid/, vrm-to-stl en twee andere gidsen was dat alleen de kerstregel; de tekst zelf is van 22 dec.
- Kerstscript m61: met en zonder patch hetzelfde logboek, 33 pagina's, 2 scripts weg, SCHOON, HTML sluit.
## Kan
- Voorpagina, kaart "VRoid avatars", na "sample avatar.": `No character yet? <a href="/click-joints/vroid/">Make one in VRoid Studio</a>.` Helpt meer dan de voettekst.
## CGDive: NEE zoals hij er staat, wel met deze tekst
Fout: "All the free fixes in order" botst met het artikel. Dat begint met doubles, onze gids met losse delen. De gids eindigt ook met Click Bind; dat moet erbij. De meetlink ontbrak. (// is een witregel)
> Hi, // One small addition, if there's still room. This line could go at the end of "Three free fixes": // "More free fixes, including what to do with eyes, buttons and other small parts: https://dortus.com/click-bind/gids/bone-heat-weighting-failed/?utm_source=cgdive-article" // It's our own guide and it mentions Click Bind at the end, so leave it out if you'd rather not. // Thijs
Na 28 dec, een keer, en dit telt als de enige herinnering. Eerst de draad lezen: is er al antwoord of staat het artikel online, dan de tekst daarop aanpassen. Aanvulling: in het Word-bestand (`dortus-uitgaven/winkelset-2212/cgdive/`, 23 dec 13:45) staan het kopje "Three free fixes" en de volgorde doubles, losse delen, voxelkopie (GEZIEN).
**Niet gecontroleerd:** de draad (niet in de gekoppelde Gmail gevonden) en of precies dit Word-bestand is verstuurd, hoe de pagina's er in een browser uitzien, en of Google er iets mee doet.
