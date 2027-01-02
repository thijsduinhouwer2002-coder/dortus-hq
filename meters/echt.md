# Hoe echt is het bezoek op dortus.com?

Gemaakt door `meters/echt.py`. De aantallen komen van Amami (GEZIEN); de verdeling is een schatting (GOK) met de regels onderaan. De onderkant is geen harde ondergrens: een automaat kan ook uit een gewoon land komen.

| Dag | Bezoekers | Waarschijnlijk echt | Waarschijnlijk wij | Automaat | Niet te zeggen | Methode |
|---|---|---|---|---|---|---|
| 2027-01-01 | 16 | 2 tot 8 | 0 | 8 | 6 | sessie |
| 2026-12-31 | 42 | 10 tot 17 | 1 | 24 | 7 | sessie |
| 2026-12-30 | 23 | 5 tot 14 | 3 | 6 | 9 | sessie |
| 2026-12-29 | 28 | 12 tot 19 | 5 | 4 | 7 | sessie |
| 2026-12-28 | 14 | 6 tot 11 | 1 | 2 | 5 | sessie |
| 2026-12-27 | 15 | 2 tot 7 | 2 | 6 | 5 | sessie |
| 2026-12-26 | 19 | 6 tot 9 | 1 | 9 | 3 | sessie |
| 2026-12-25 | 29 | 13 tot 16 | 5 | 8 | 3 | sessie |
| 2026-12-24 | 19 | 6 tot 7 | 3 | 9 | 1 | sessie |
| 2026-12-23 | 32 | 10 tot 12 | 4 | 16 | 2 | sessie |
| 2026-12-22 | 61 | 7 tot 21 | 3 | 37 | 14 | sessie |
| 2026-12-21 | 44 | 3 tot 5 | 1 | 38 | 2 | sessie |
| 2026-12-20 | 21 | 3 tot 7 | 0 | 14 | 4 | sessie |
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
Bezoek met een verwijzer tilt de onderkant op, behalve van: bing.com, gumroad.com, shop.dortus.com, github.com, com.slack, mail.google.com, com.google.android.gm.

## Land per bron en per pagina, alle gemeten dagen samen

| Soort | Naam | Bezoekers | Uit gewone landen | VS | Nederland | China, Hongkong, Singapore |
|---|---|---|---|---|---|---|
| bron | vrm-dev | 10 | 0 | 10 | 0 | 0 |
| bron | blender | 5 | 4 | 1 | 0 | 0 |
| bron | yt-knip-besch | 5 | 2 | 1 | 2 | 0 |
| bron | extensions-gids | 4 | 2 | 2 | 0 | 0 |
| bron | partner-j23 | 4 | 4 | 0 | 0 | 0 |
| bron | youtube-cuts-lang-comment | 4 | 3 | 0 | 1 | 0 |
| bron | yt-cuts-helm-besch | 4 | 1 | 1 | 2 | 0 |
| bron | youtube-kanaal | 3 | 1 | 0 | 2 | 0 |
| bron | yt-articulated-besch | 3 | 0 | 1 | 2 | 0 |
| bron | chatgpt.com | 2 | 0 | 2 | 0 | 0 |
| bron | itch-split-top | 2 | 1 | 1 | 0 | 0 |
| bron | joint-check | 2 | 0 | 0 | 2 | 0 |
| bron | joint-check-ja | 2 | 0 | 0 | 2 | 0 |
| bron | thangs | 2 | 0 | 0 | 0 | 2 |
| bron | youtube | 2 | 0 | 0 | 2 | 0 |
| bron | youtube-cuts-lang | 2 | 2 | 0 | 0 | 0 |
| bron | yt-articulated-reactie | 2 | 0 | 0 | 2 | 0 |
| bron | yt-cuts-helm-reactie | 2 | 0 | 0 | 2 | 0 |
| bron | yt-demo-pro-besch | 2 | 0 | 0 | 2 | 0 |
| bron | yt-demo-pro-reactie | 2 | 0 | 0 | 2 | 0 |
| bron | yt-demo-pro-reactie-ja | 2 | 0 | 0 | 2 | 0 |
| bron | yt-hinge-besch | 2 | 1 | 0 | 1 | 0 |
| bron | yt-hinge-reactie | 2 | 0 | 0 | 2 | 0 |
| bron | yt-hinge-reactie-ja | 2 | 0 | 0 | 2 | 0 |
| bron | yt-knie-2312 | 2 | 2 | 0 | 0 | 0 |
| bron | yt-knip-reactie | 2 | 0 | 0 | 2 | 0 |
| bron | yt-lang-samoerai | 2 | 0 | 0 | 2 | 0 |
| bron | yt-neck-d | 2 | 0 | 2 | 0 | 0 |
| bron | yt-ridder-short | 2 | 0 | 0 | 2 | 0 |
| bron | yt-rig-figuur-reactie | 2 | 0 | 0 | 2 | 0 |
| bron | yt-rig-figuur-reactie-ja | 2 | 0 | 0 | 2 | 0 |
| bron | yt-touch-besch | 2 | 0 | 0 | 2 | 0 |
| bron | yt-touch-reactie-ja | 2 | 0 | 0 | 2 | 0 |
| bron | yt-zoek-hinge-besch | 2 | 0 | 0 | 2 | 0 |
| bron | yt-zoek-hinge-reactie | 2 | 0 | 0 | 2 | 0 |
| bron | billybeige | 1 | 0 | 1 | 0 | 0 |
| bron | blendhub | 1 | 0 | 1 | 0 | 0 |
| bron | cgdive-check | 1 | 1 | 0 | 0 | 0 |
| bron | creatorsfirst3d | 1 | 0 | 1 | 0 | 0 |
| bron | digitalproduction.com | 1 | 1 | 0 | 0 | 0 |
| bron | eigen-proef | 1 | 0 | 0 | 1 | 0 |
| bron | film-proef | 1 | 0 | 1 | 0 | 0 |
| bron | gratis-hulp | 1 | 1 | 0 | 0 | 0 |
| bron | itch | 1 | 0 | 1 | 0 | 0 |
| bron | itch-free-feedback | 1 | 1 | 0 | 0 | 0 |
| bron | madewithvrm | 1 | 1 | 0 | 0 | 0 |
| bron | o2912-m2 | 1 | 1 | 0 | 0 | 0 |
| bron | partner-j05 | 1 | 1 | 0 | 0 | 0 |
| bron | partner-j08 | 1 | 1 | 0 | 0 | 0 |
| bron | partner-j09 | 1 | 1 | 0 | 0 | 0 |
| bron | partner-j11 | 1 | 1 | 0 | 0 | 0 |
| bron | partner-j31 | 1 | 1 | 0 | 0 | 0 |
| bron | partner-p09 | 1 | 1 | 0 | 0 | 0 |
| bron | partner-p38 | 1 | 1 | 0 | 0 | 0 |
| bron | partner-q14 | 1 | 1 | 0 | 0 | 0 |
| bron | superhive-docs | 1 | 1 | 0 | 0 | 0 |
| bron | x401 | 1 | 0 | 1 | 0 | 0 |
| bron | x508 | 1 | 1 | 0 | 0 | 0 |
| bron | youtube-cuts-helm | 1 | 0 | 0 | 1 | 0 |
| bron | yt-community-2212 | 1 | 0 | 0 | 1 | 0 |
| bron | yt-demo-pro | 1 | 1 | 0 | 0 | 0 |
| bron | yt-rig-figuur-besch | 1 | 0 | 0 | 1 | 0 |
| bron | yt-touch-reactie | 1 | 0 | 0 | 1 | 0 |
| pagina | /click-joints | 57 | 31 | 8 | 15 | 3 |
| pagina | / | 51 | 17 | 17 | 13 | 4 |
| pagina | /click-cuts | 23 | 11 | 3 | 9 | 0 |
| pagina | /ja/avatar | 19 | 2 | 8 | 6 | 3 |
| pagina | /avatar | 18 | 2 | 9 | 4 | 3 |
| pagina | /click-joints/docs | 15 | 6 | 3 | 2 | 4 |
| pagina | /click-joints/free | 10 | 5 | 3 | 2 | 0 |
| pagina | (anders) | 9 | 4 | 3 | 0 | 2 |
| pagina | /tools/split | 9 | 3 | 4 | 1 | 1 |
| pagina | /ja/click-joints/joint-check | 8 | 4 | 0 | 2 | 2 |
| pagina | /yt | 8 | 4 | 3 | 1 | 0 |
| pagina | /ja/click-joints/vroid | 7 | 4 | 0 | 2 | 1 |
| pagina | /slack-questions-to-confluence.html | 7 | 0 | 0 | 0 | 7 |
| pagina | /touch | 7 | 0 | 1 | 5 | 1 |
| pagina | /click-joints/gids/make-model-poseable-3d-print | 6 | 1 | 1 | 4 | 0 |
| pagina | /klopt/prijs.html | 6 | 0 | 0 | 0 | 6 |
| pagina | /latex-math-confluence-cloud.html | 6 | 0 | 0 | 0 | 6 |
| pagina | /mailview-confluence.html | 6 | 0 | 0 | 0 | 6 |
| pagina | /tools/split/bambu-lab-a1-mini | 6 | 4 | 2 | 0 | 0 |
| pagina | /click-joints/joint-check | 5 | 0 | 1 | 3 | 1 |
| pagina | /click-joints/try | 5 | 2 | 1 | 2 | 0 |
| pagina | /avatar/free-kit | 4 | 0 | 1 | 0 | 3 |
| pagina | /avatar/gids/vroid-vrm-to-3d-print | 4 | 2 | 1 | 0 | 1 |
| pagina | /click-joints/gids/articulated-figure-3d-print-blender | 4 | 2 | 0 | 1 | 1 |
| pagina | /es/click-bind/gids/bone-heat-weighting-failed | 4 | 0 | 0 | 0 | 4 |
| pagina | /ja/avatar/free-kit | 4 | 4 | 0 | 0 | 0 |
| pagina | /ja/avatar/gids/avatar-figure-cost | 4 | 3 | 0 | 0 | 1 |
| pagina | /markdown-confluence-cloud.html | 4 | 1 | 1 | 0 | 2 |
| pagina | /tools/weight | 4 | 0 | 1 | 0 | 3 |
| pagina | /avatar/vroid-figure | 3 | 0 | 1 | 0 | 2 |
| pagina | /click-bind/bone-heat-check | 3 | 1 | 0 | 0 | 2 |
| pagina | /click-joints/gids/ai-3d-model-poseable | 3 | 2 | 0 | 0 | 1 |
| pagina | /click-joints/gids/hinge-joint-3d-print-blender | 3 | 1 | 0 | 2 | 0 |
| pagina | /ebb/privacy.html | 3 | 0 | 1 | 1 | 1 |
| pagina | /migrate-questions-for-confluence-to-cloud.html | 3 | 1 | 0 | 0 | 2 |
| pagina | /mind-map-confluence-cloud.html | 3 | 1 | 0 | 0 | 2 |
| pagina | /support.html | 3 | 1 | 2 | 0 | 0 |
| pagina | /tools/repair | 3 | 0 | 1 | 0 | 2 |
| pagina | /touch/help | 3 | 0 | 0 | 1 | 2 |
| pagina | /archive/sitemap_index.xml | 2 | 0 | 1 | 0 | 1 |
| pagina | /atlassian.html | 2 | 2 | 0 | 0 | 0 |
| pagina | /avatar/gids/vrchat-avatar-3d-print | 2 | 0 | 0 | 0 | 2 |
| pagina | /avatar/gids/vrchat-avatar-figure | 2 | 0 | 0 | 0 | 2 |
| pagina | /avatar/gids/vrm-to-stl | 2 | 0 | 0 | 0 | 2 |
| pagina | /build-faq-confluence-cloud.html | 2 | 0 | 1 | 0 | 1 |
| pagina | /click-bind/gids/bone-heat-weighting-failed | 2 | 0 | 0 | 0 | 2 |
| pagina | /click-bind/help | 2 | 0 | 0 | 0 | 2 |
| pagina | /click-cuts/gids/cosplay-prop-3d-print-blender | 2 | 0 | 0 | 2 | 0 |
| pagina | /click-cuts/gids/split-model-3d-print-blender | 2 | 0 | 0 | 2 | 0 |
| pagina | /click-joints/feedback | 2 | 2 | 0 | 0 | 0 |
| pagina | /click-joints/gids | 2 | 1 | 0 | 0 | 1 |
| pagina | /click-joints/gids/ball-joint-3d-print-blender | 2 | 2 | 0 | 0 | 0 |
| pagina | /click-joints/gids/export-posed-character-stl | 2 | 1 | 0 | 0 | 1 |
| pagina | /click-joints/gids/mixamo-character-3d-print | 2 | 1 | 0 | 0 | 1 |
| pagina | /forum-discussion-board-confluence-cloud.html | 2 | 0 | 0 | 0 | 2 |
| pagina | /gantt-chart-confluence-cloud.html | 2 | 0 | 0 | 0 | 2 |
| pagina | /house-and-rooms | 2 | 0 | 0 | 1 | 1 |
| pagina | /ja/avatar/gids/vroid-figure-3d-print | 2 | 0 | 0 | 0 | 2 |
| pagina | /ja/click-bind/gids/bone-heat-weighting-failed | 2 | 0 | 0 | 0 | 2 |
| pagina | /ja/click-cuts | 2 | 0 | 0 | 1 | 1 |
| pagina | /ko/avatar | 2 | 0 | 0 | 0 | 2 |
| pagina | /ko/click-bind/gids/bone-heat-weighting-failed | 2 | 0 | 0 | 0 | 2 |
| pagina | /math.html | 2 | 0 | 1 | 0 | 1 |
| pagina | /mermaid.html | 2 | 0 | 0 | 1 | 1 |
| pagina | /open-msg-eml-in-jira.html | 2 | 0 | 0 | 0 | 2 |
| pagina | /paste-chatgpt-answer-into-confluence.html | 2 | 1 | 0 | 0 | 1 |
| pagina | /plantuml-confluence-cloud.html | 2 | 0 | 0 | 0 | 2 |
| pagina | /plantuml.html | 2 | 0 | 0 | 0 | 2 |
| pagina | /privacy.html | 2 | 0 | 1 | 0 | 1 |
| pagina | /stack-internal-vs-confluence-qa.html | 2 | 0 | 1 | 0 | 1 |
| pagina | /tools/joint | 2 | 0 | 2 | 0 | 0 |
| pagina | /tools/maze-puzzle-box | 2 | 0 | 1 | 0 | 1 |
| pagina | /tools/scale | 2 | 0 | 1 | 0 | 1 |
| pagina | /zh-hans/avatar | 2 | 0 | 0 | 0 | 2 |
| pagina | /zh-hans/click-bind/gids/bone-heat-weighting-failed | 2 | 0 | 0 | 0 | 2 |
| pagina | /zh-hant/avatar | 2 | 0 | 0 | 0 | 2 |
| pagina | /305 | 1 | 0 | 0 | 0 | 1 |
| pagina | /308 | 1 | 0 | 0 | 0 | 1 |
| pagina | /333 | 1 | 0 | 0 | 0 | 1 |
| pagina | /334 | 1 | 0 | 0 | 0 | 1 |
| pagina | /339 | 1 | 0 | 0 | 0 | 1 |
| pagina | /340 | 1 | 0 | 0 | 0 | 1 |
| pagina | /447 | 1 | 0 | 0 | 0 | 1 |
| pagina | /450 | 1 | 0 | 0 | 0 | 1 |
| pagina | /455 | 1 | 0 | 0 | 0 | 1 |
| pagina | /457 | 1 | 0 | 0 | 0 | 1 |
| pagina | /459 | 1 | 0 | 0 | 0 | 1 |
| pagina | /462 | 1 | 0 | 0 | 0 | 1 |
| pagina | /61 | 1 | 0 | 0 | 0 | 1 |
| pagina | /62 | 1 | 0 | 0 | 0 | 1 |
| pagina | /64 | 1 | 0 | 0 | 0 | 1 |
| pagina | /67 | 1 | 0 | 0 | 0 | 1 |
| pagina | /69 | 1 | 0 | 0 | 0 | 1 |
| pagina | /70 | 1 | 0 | 0 | 0 | 1 |
| pagina | /askspace-vs-questions-for-confluence.html | 1 | 0 | 0 | 0 | 1 |
| pagina | /attach-outlook-email-to-jira.html | 1 | 0 | 0 | 0 | 1 |
| pagina | /avatar/gids/pose-vroid-blender | 1 | 0 | 0 | 0 | 1 |
| pagina | /bison-flex | 1 | 0 | 0 | 0 | 1 |
| pagina | /click-bind | 1 | 0 | 0 | 0 | 1 |
| pagina | /click-bind/gids/automatic-weights-alternatives | 1 | 0 | 0 | 0 | 1 |
| pagina | /click-cuts/gids/3d-print-connectors-blender | 1 | 1 | 0 | 0 | 0 |
| pagina | /click-cuts/gids/cut-mesh-in-half-blender | 1 | 0 | 0 | 0 | 1 |
| pagina | /click-cuts/gids/model-parts-missing-in-slicer | 1 | 0 | 0 | 0 | 1 |
| pagina | /click-cuts/gids/model-too-big-for-3d-printer | 1 | 0 | 0 | 0 | 1 |
| pagina | /click-flex | 1 | 0 | 0 | 1 | 0 |
| pagina | /click-joints/creators | 1 | 0 | 0 | 0 | 1 |
| pagina | /click-joints/gids/action-figure-joints-3d-print | 1 | 0 | 0 | 0 | 1 |
| pagina | /click-joints/gids/make-manifold-deletes-object | 1 | 0 | 0 | 0 | 1 |
| pagina | /click-joints/gids/print-in-place-joints | 1 | 0 | 0 | 0 | 1 |
| pagina | /click-joints/merch | 1 | 0 | 0 | 0 | 1 |
| pagina | /click-joints/press | 1 | 1 | 0 | 0 | 0 |
| pagina | /click-joints/prints | 1 | 0 | 0 | 0 | 1 |
| pagina | /confluence-cloud-qa-options.html | 1 | 0 | 0 | 0 | 1 |
| pagina | /confluence-cloud-storage-full.html | 1 | 0 | 0 | 0 | 1 |
| pagina | /countdown.html | 1 | 0 | 0 | 0 | 1 |
| pagina | /de/email-anhaenge-nach-jira-migration.html | 1 | 0 | 0 | 0 | 1 |
| pagina | /de/phishing-meldungen-jira-service-management.html | 1 | 0 | 0 | 0 | 1 |
| pagina | /de/winmail-dat-jira-service-management.html | 1 | 0 | 0 | 0 | 1 |
| pagina | /diagrams-as-code-confluence-cloud.html | 1 | 0 | 0 | 0 | 1 |
| pagina | /docs/askspace | 1 | 0 | 0 | 0 | 1 |
| pagina | /email-attachments-missing-jira-service-management.html | 1 | 0 | 0 | 0 | 1 |
| pagina | /email-replies-new-request-jira-service-management.html | 1 | 0 | 0 | 0 | 1 |
| pagina | /email-to-confluence-cloud.html | 1 | 0 | 0 | 0 | 1 |
| pagina | /en/sitemap.xml | 1 | 0 | 0 | 0 | 1 |
| pagina | /en/sitemap_index.xml | 1 | 0 | 0 | 0 | 1 |
| pagina | /equation-editor-confluence-cloud.html | 1 | 0 | 0 | 0 | 1 |
| pagina | /es/sitemap_index.xml | 1 | 0 | 0 | 0 | 1 |
| pagina | /export-questions-for-confluence-cloud.html | 1 | 0 | 0 | 0 | 1 |
| pagina | /forwarding-email-jira-service-management.html | 1 | 0 | 0 | 0 | 1 |
| pagina | /fr/sitemap.xml | 1 | 0 | 1 | 0 | 0 |
| pagina | /fr/sitemap_index.xml | 1 | 0 | 0 | 0 | 1 |
| pagina | /hc/sitemap.xml | 1 | 0 | 1 | 0 | 0 |
| pagina | /import-faq-spreadsheet-confluence.html | 1 | 0 | 0 | 0 | 1 |
| pagina | /index.php/sitemap.xml | 1 | 0 | 0 | 0 | 1 |
| pagina | /index.php/sitemap_index.xml | 1 | 0 | 0 | 0 | 1 |
| pagina | /ja/avatar/gids/vrm-to-stl | 1 | 0 | 0 | 0 | 1 |
| pagina | /ja/avatar/gids/vroid-figure-after-pixivfactory | 1 | 0 | 0 | 0 | 1 |
| pagina | /ja/click-joints/free | 1 | 0 | 0 | 0 | 1 |
| pagina | /ja/click-joints/gids/ball-joint-3d-print-blender | 1 | 0 | 0 | 0 | 1 |
| pagina | /jsm-not-creating-requests-from-email.html | 1 | 0 | 1 | 0 | 0 |
| pagina | /jsm-shared-mailbox-microsoft-365.html | 1 | 0 | 0 | 0 | 1 |
| pagina | /klopt/privacy.html | 1 | 0 | 0 | 0 | 1 |
| pagina | /ko/click-joints | 1 | 0 | 0 | 0 | 1 |
| pagina | /limit-who-answers-questions-for-confluence.html | 1 | 0 | 0 | 0 | 1 |
| pagina | /location | 1 | 0 | 0 | 0 | 1 |
| pagina | /mailview-security.html | 1 | 0 | 0 | 0 | 1 |
| pagina | /mailview-vs-msg-eml-email-viewer.html | 1 | 0 | 0 | 0 | 1 |
| pagina | /maker-pack | 1 | 1 | 0 | 0 | 0 |
| pagina | /markdown.html | 1 | 0 | 0 | 0 | 1 |
| pagina | /media | 1 | 0 | 0 | 0 | 1 |
| pagina | /mermaid-diagrams-confluence-cloud.html | 1 | 1 | 0 | 0 | 0 |
| pagina | /mermaid-examples-confluence.html | 1 | 0 | 0 | 0 | 1 |
| pagina | /msg-vs-eml.html | 1 | 0 | 0 | 0 | 1 |
| pagina | /open-msg-eml-in-confluence.html | 1 | 0 | 0 | 0 | 1 |
| pagina | /open-msg-on-mac-jira-confluence.html | 1 | 0 | 0 | 0 | 1 |
| pagina | /original-email-jira-service-management.html | 1 | 0 | 0 | 0 | 1 |
| pagina | /partners.html | 1 | 0 | 0 | 0 | 1 |
| pagina | /phishing-reports-jira-service-management.html | 1 | 0 | 0 | 0 | 1 |
| pagina | /pie-chart-confluence-cloud.html | 1 | 0 | 0 | 0 | 1 |
| pagina | /pt/click-bind/gids/bone-heat-weighting-failed | 1 | 0 | 0 | 0 | 1 |
| pagina | /ru/sitemap_index.xml | 1 | 0 | 0 | 0 | 1 |
| pagina | /sequence-diagram-confluence-cloud.html | 1 | 0 | 0 | 0 | 1 |
| pagina | /sitemap-1.xml | 1 | 0 | 0 | 0 | 1 |
| pagina | /sitemap-news.xml | 1 | 0 | 0 | 0 | 1 |
| pagina | /sitemap/sitemap.xml | 1 | 0 | 0 | 0 | 1 |
| pagina | /state-diagram-confluence-cloud.html | 1 | 0 | 0 | 0 | 1 |
| pagina | /support/sitemap.xml | 1 | 0 | 0 | 0 | 1 |
| pagina | /support/sitemap_index.xml | 1 | 0 | 0 | 0 | 1 |
| pagina | /tag/sitemap_index.xml | 1 | 0 | 0 | 0 | 1 |
| pagina | /talk-pace/privacy.html | 1 | 0 | 0 | 1 | 0 |
| pagina | /terms.html | 1 | 0 | 0 | 0 | 1 |
| pagina | /timeline-confluence-cloud.html | 1 | 0 | 0 | 0 | 1 |
| pagina | /tools | 1 | 0 | 1 | 0 | 0 |
| pagina | /tools/fit | 1 | 0 | 1 | 0 | 0 |
| pagina | /tools/hinge-box | 1 | 0 | 1 | 0 | 0 |
| pagina | /tools/mirror | 1 | 0 | 1 | 0 | 0 |
| pagina | /tools/split/bambu-lab-p1s | 1 | 0 | 0 | 0 | 1 |
| pagina | /touch/gids/holding-hands-blender | 1 | 0 | 0 | 0 | 1 |
| pagina | /webshop/herroepingsknop-shopify.html | 1 | 0 | 0 | 0 | 1 |
| verwijzer | youtube.com | 19 | 14 | 4 | 1 | 0 |
| verwijzer | thijs-dortus.itch.io | 5 | 3 | 2 | 0 | 0 |
| verwijzer | com.google.android.gm | 4 | 3 | 1 | 0 | 0 |
| verwijzer | duckduckgo.com | 4 | 2 | 2 | 0 | 0 |
| verwijzer | google.com | 4 | 1 | 3 | 0 | 0 |
| verwijzer | blendernation.com | 2 | 2 | 0 | 0 | 0 |
| verwijzer | mail.google.com | 2 | 2 | 0 | 0 | 0 |
| verwijzer | marketplace.atlassian.com | 2 | 0 | 2 | 0 | 0 |
| verwijzer | reddit.com | 2 | 2 | 0 | 0 | 0 |
| verwijzer | bing.com | 1 | 0 | 1 | 0 | 0 |
| verwijzer | com.google.android.googlequicksearchbox | 1 | 1 | 0 | 0 | 0 |
| verwijzer | com.reddit.frontpage | 1 | 1 | 0 | 0 | 0 |
| verwijzer | digitalproduction.com | 1 | 1 | 0 | 0 | 0 |
| verwijzer | facebook.com | 1 | 1 | 0 | 0 | 0 |
| verwijzer | gumroad.com | 1 | 0 | 0 | 1 | 0 |
| verwijzer | madewithvrm.vrm-consortium.org | 1 | 1 | 0 | 0 | 0 |
| verwijzer | meta.ai | 1 | 1 | 0 | 0 | 0 |
| verwijzer | noai.duckduckgo.com | 1 | 0 | 1 | 0 | 0 |
| verwijzer | perplexity.ai | 1 | 1 | 0 | 0 | 0 |
| verwijzer | qpqint.atlassian.net | 1 | 1 | 0 | 0 | 0 |
| verwijzer | search.brave.com | 1 | 1 | 0 | 0 | 0 |
