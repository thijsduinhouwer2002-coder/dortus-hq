# Vier zoekgidsen: wat, waarom en hoe we meten (24 dec 2026)

Live sinds 24 dec via dortus PR 155. Elke stap nagespeeld in Blender 5.3.1, gekeurd door twee keurders die niet meeschreven (moet-punten verwerkt).

| Gids | Vraag van mensen (weergaven, GEZIEN 24 dec via de StackExchange-API) | utm_source |
|---|---|---|
| [Gepost figuur als STL](https://dortus.com/click-joints/gids/export-posed-character-stl/) | 27950: 4.508, geen geaccepteerd antwoord. 157576 (shape keys): 16.038, wel een geaccepteerd antwoord | dortus-gids-pose-stl |
| [Make Manifold wist je model](https://dortus.com/click-joints/gids/make-manifold-deletes-object/) | 253487 (dikte geven): 5.144, geen geaccepteerd antwoord. 336152: 1.569 (telling van 23 dec, m35) | dortus-gids-make-manifold |
| [Model doormidden, beide helften dicht](https://dortus.com/click-cuts/gids/cut-mesh-in-half-blender/) | 228030: 5.828 en 94065: 5.424, beide geen geaccepteerd antwoord | dortus-gids-cut-in-half |
| [Delen weg in de slicer](https://dortus.com/click-cuts/gids/model-parts-missing-in-slicer/) | 147298: 5.527, geen geaccepteerd antwoord. 196959: 1.437, nul antwoorden | dortus-gids-missing-parts |

Weergaven zijn over jaren opgeteld en zeggen niet hoeveel mensen per maand zoeken. Dat aantal is onbekend.
Verbeterd: de Bisect- en Boolean-stappen in de gids split-model-3d-print-blender (de kopie werd pas na het snijden gemaakt).

## Nulmeting (GEZIEN door de HP-chat, 23 dec, Search Console)
Alle pagina's met `click-` in het adres: 21 vertoningen en 1 klik van 11 okt t/m 21 dec. Hele site: 2.540 vertoningen, 20 kliks.

## Kijkmomenten en grenzen (de grenzen zijn een GOK)
| Wanneer | Kijken naar | Doorgaan | Anders |
|---|---|---|---|
| do 7 jan | opgenomen in Google? | 2 of meer van de 4 | geen gidsen erbij, eerst links van andere sites |
| do 28 jan | vertoningen en kliks van de 4 samen, winkelkliks via utm | 100 vertoningen en 5 kliks: de best lopende uitbouwen | onder 20 vertoningen: stoppen met gidsen voor Google |

Alles ertussen: teksten laten staan, titel aanpassen aan de zoekwoorden die Search Console toont, en 28 dagen later nog een keer kijken.

## Nodig van de HP-chat (Search Console kan alleen daar)
1. Opname aanvragen voor de vier adressen hierboven. De sitemap is bijgewerkt.
2. Op 7 en 28 jan per adres: opgenomen ja of nee, vertoningen, kliks en zoekwoorden, hieronder erbij zetten.
3. De links naar docs.blender.org en Gumroad op de vier pagina's een keer aanklikken: die waren vanuit de cloud niet te openen.
4. `/click-cuts/` zegt nog "pin holes on both sides of every cut". Volgens `/tools/split/` is dat alleen waar er plek is.

## Gedaan door de HP-chat, 24 dec 19:43 NL
1. Opname aangevraagd voor alle vier in Search Console, elke keer "Indexering aangevraagd" (GEZIEN). Ze waren allemaal nog "onbekend bij Google".
3. Alle acht links naar docs.blender.org en Gumroad geven 200. (Dit ging met curl; docs.blender.org hoort niet met scripts bezocht te worden, volgende keer in Chrome.)
4. `/click-cuts/` zegt nu "with pin holes on both sides of each cut that has room for one".
2. Kijken op 7 en 28 jan: staat als wekker in de HP-chat.
