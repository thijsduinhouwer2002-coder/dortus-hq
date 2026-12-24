# Hoe echt is het bezoek op dortus.com?

Gemaakt door `meters/echt.py`. De aantallen komen van Amami (GEZIEN); de verdeling is een schatting (GOK) met de regels onderaan. De onderkant is geen harde ondergrens: een automaat kan ook uit een gewoon land komen.

| Dag | Bezoekers | Waarschijnlijk echt | Waarschijnlijk wij | Automaat | Niet te zeggen | Methode |
|---|---|---|---|---|---|---|
| 2026-12-22 | 61 | 5 tot 24 | 3 | 34 | 19 | land |
| 2026-12-21 | 44 | 3 tot 5 | 1 | 38 | 2 | land |
| 2026-12-20 | 21 | 3 tot 6 | 0 | 15 | 3 | land |
| 2026-12-19 | 34 | 7 tot 18 | 2 | 14 | 11 | sessie |
| 2026-12-18 | 21 | 5 tot 14 | 1 | 6 | 9 | sessie |
| 2026-12-17 | 24 | 5 tot 14 | 2 | 8 | 9 | land |
| 2026-12-16 | 24 | 6 tot 17 | 0 | 7 | 11 | land |
| 2026-12-15 | 40 | 10 tot 40 | 0 | 0 | 40 | geen land |
| 2026-12-14 | 47 | 21 tot 33 | 4 | 10 | 12 | land |
| 2026-12-13 | 33 | 9 tot 23 | 0 | 10 | 17 | land |
| 2026-12-12 | 12 | 5 tot 9 | 1 | 2 | 4 | land |
| 2026-12-11 | 25 | 5 tot 10 | 7 | 8 | 5 | land |
| 2026-12-10 | 28 | 7 tot 19 | 1 | 8 | 12 | land |
| 2026-12-09 | 15 | 7 tot 13 | 2 | 0 | 6 | land |
| 2026-12-08 | 92 | 5 tot 82 | 8 | 2 | 77 | land |
| 2026-12-07 | 45 | 10 tot 40 | 4 | 1 | 30 | land |
| 2026-12-06 | 30 | 5 tot 21 | 0 | 9 | 16 | land |
| 2026-12-05 | 61 | 19 tot 54 | 0 | 7 | 35 | land |
| 2026-12-04 | 28 | 6 tot 27 | 1 | 0 | 24 | land |
| 2026-12-03 | 58 | 7 tot 52 | 4 | 2 | 45 | land |
| 2026-12-02 | 19 | 7 tot 12 | 1 | 6 | 5 | land |
| 2026-12-01 | 36 | 6 tot 33 | 1 | 2 | 27 | land |
| 2026-11-30 | 35 | 5 tot 33 | 2 | 0 | 28 | land |
| 2026-11-29 | 15 | 6 tot 14 | 0 | 1 | 8 | land |
| 2026-11-28 | 17 | 1 tot 17 | 0 | 0 | 16 | land |
| 2026-11-27 | 4 | 3 tot 3 | 0 | 1 | 0 | land |

Methode "sessie" kijkt per bezoeker naar land, browser, scherm en kliks. "land" is grover: oude dagen, alleen het land. "geen land": die dag is het land niet bewaard, dus bijna alles is onzeker.

## De regels, van boven naar beneden

| Regel | Bak | Wanneer |
|---|---|---|
| A1 | automaat | Browser is de oude Edge (naam "edge"). Die versie is sinds 2021 uit dienst; de gewone Edge heet "edge-chromium". |
| A2 | automaat | Geen schermmaat, of 0x0, of 800x600 (de standaard van een browser zonder venster). |
| W1 | wij | Land is Nederland. Een echte Nederlander telt hier dus ook bij ons. |
| A3 | automaat | China, Hongkong of Singapore, met Chrome op een computer, en nergens op geklikt. |
| O1 | onzeker | China, Hongkong of Singapore, maar dan met een andere browser, een telefoon of een klik. |
| O2 | onzeker | Verenigde Staten: echte Amerikanen, automaten die links nakijken en onze eigen servers zijn niet te scheiden. |
| O3 | onzeker | Land onbekend. |
| E1 | echt | Al het andere. |

Bij "land" gelden alleen de landen: Nederland is wij; China, Hongkong en Singapore automaat; de VS en onbekend onzeker; de rest echt.
Bezoek met een verwijzer tilt de onderkant op, behalve van: bing.com, gumroad.com, github.com, com.slack, mail.google.com, com.google.android.gm.

## Land per bron en per pagina, alle gemeten dagen samen

| Soort | Naam | Bezoekers | Uit gewone landen | VS | Nederland | China, Hongkong, Singapore |
|---|---|---|---|---|---|---|
| bron | blender | 1 | 1 | 0 | 0 | 0 |
| bron | digitalproduction.com | 1 | 1 | 0 | 0 | 0 |
| bron | itch-split-top | 1 | 0 | 1 | 0 | 0 |
| bron | thangs | 1 | 0 | 0 | 0 | 1 |
| bron | youtube-cuts-lang | 1 | 1 | 0 | 0 | 0 |
| bron | youtube-cuts-lang-comment | 1 | 1 | 0 | 0 | 0 |
| pagina | / | 9 | 1 | 2 | 3 | 3 |
| pagina | /click-joints | 8 | 5 | 1 | 0 | 2 |
| pagina | /mailview-confluence.html | 6 | 0 | 0 | 0 | 6 |
| pagina | /click-joints/docs | 4 | 0 | 0 | 0 | 4 |
| pagina | /avatar | 3 | 0 | 2 | 0 | 1 |
| pagina | /archive/sitemap_index.xml | 2 | 0 | 1 | 0 | 1 |
| pagina | /avatar/gids/vroid-vrm-to-3d-print | 2 | 0 | 1 | 0 | 1 |
| pagina | /click-cuts | 2 | 2 | 0 | 0 | 0 |
| pagina | /yt | 2 | 2 | 0 | 0 | 0 |
| pagina | /atlassian.html | 1 | 1 | 0 | 0 | 0 |
| pagina | /avatar/free-kit | 1 | 0 | 0 | 0 | 1 |
| pagina | /avatar/gids/vrchat-avatar-3d-print | 1 | 0 | 0 | 0 | 1 |
| pagina | /avatar/gids/vrm-to-stl | 1 | 0 | 0 | 0 | 1 |
| pagina | /avatar/vroid-figure | 1 | 0 | 0 | 0 | 1 |
| pagina | /click-joints/merch | 1 | 0 | 0 | 0 | 1 |
| pagina | /click-joints/prints | 1 | 0 | 0 | 0 | 1 |
| pagina | /ebb/privacy.html | 1 | 0 | 1 | 0 | 0 |
| pagina | /fr/sitemap.xml | 1 | 0 | 1 | 0 | 0 |
| pagina | /hc/sitemap.xml | 1 | 0 | 1 | 0 | 0 |
| pagina | /ja/avatar | 1 | 0 | 0 | 0 | 1 |
| pagina | /ja/click-joints/vroid | 1 | 0 | 0 | 0 | 1 |
| pagina | /ko/avatar | 1 | 0 | 0 | 0 | 1 |
| pagina | /math.html | 1 | 0 | 0 | 0 | 1 |
| pagina | /mermaid.html | 1 | 0 | 0 | 0 | 1 |
| pagina | /migrate-questions-for-confluence-to-cloud.html | 1 | 1 | 0 | 0 | 0 |
| pagina | /partners.html | 1 | 0 | 0 | 0 | 1 |
| pagina | /sitemap/sitemap.xml | 1 | 0 | 0 | 0 | 1 |
| pagina | /support.html | 1 | 1 | 0 | 0 | 0 |
| pagina | /support/sitemap.xml | 1 | 0 | 0 | 0 | 1 |
| pagina | /tools/split | 1 | 0 | 1 | 0 | 0 |
| verwijzer | youtube.com | 4 | 4 | 0 | 0 | 0 |
| verwijzer | blendernation.com | 1 | 1 | 0 | 0 | 0 |
| verwijzer | com.google.android.googlequicksearchbox | 1 | 1 | 0 | 0 | 0 |
| verwijzer | digitalproduction.com | 1 | 1 | 0 | 0 | 0 |
| verwijzer | duckduckgo.com | 1 | 0 | 1 | 0 | 0 |
| verwijzer | qpqint.atlassian.net | 1 | 1 | 0 | 0 | 0 |
| verwijzer | thijs-dortus.itch.io | 1 | 0 | 1 | 0 | 0 |
