# Vindbaar: dortus.com en BOOTH (di 8 dec 2026)

**Gemeten:** di 8 dec 2026, ±18:20 tot 19:00 NL, alles met curl (browser-user-agent), niets op de site of in winkels veranderd. Ruwe uitslagen en scripts staan alleen in de kladmap van deze run (niet in de repo).

**Labels:** GEZIEN = zelf met curl gezien op de genoemde URL op dit tijdstip. DERDEN = bron van een ander, met link. GOK = eigen inschatting.

**Wat niet kon:** Bing via curl geeft een robotcontrole ("challenge" in de pagina) en daarna uitslagen die niets met de vraag te maken hebben (bij "split stl for 3d printer free": Wikipedia over de stad Split, IMDb over de film; GEZIEN, https://www.bing.com/search?q=%22split+stl%22+for+3d+printer+free&mkt=en-US). Niet omzeild, Bing overgeslagen. DuckDuckGo html werkte zonder controle, behalve `site:dortus.com` (geen uitslagen, overgeslagen). De nieuwspagina van VRoid zit achter een Cloudflare-controle: alleen de titel uit DuckDuckGo gezien. Google niet geprobeerd (captcha).

---

## 1. Technische SEO van dortus.com

### 1a. Wat goed is (GEZIEN)
- `https://dortus.com/robots.txt`: `Allow: /` en verwijst naar de sitemap.
- Elke 3D-pagina geeft 200, heeft een eigen title, meta description, één h1, een canonical die naar zichzelf wijst, `lang` op de html en een viewport. Niet-bestaande pagina geeft echt 404 (`https://dortus.com/nietbestaand/`). `www.` en `http://` sturen met 301 naar `https://dortus.com/`; zonder slash 301 naar met slash.
- Licht: HTML 7 tot 38 kB per pagina, `styles.css` 8,9 kB, `tools/split/app.js` 8,3 kB, gzip aan, server GitHub Pages met cache 600 s. Alleen three.js komt van jsdelivr (`three@0.170.0`, grootte niet gemeten). Antwoordtijd 0,19 tot 0,24 s.
- Gidsen hebben HowTo- of Article-data, tools hebben WebApplication en FAQPage, /click-joints/ en /click-cuts/ hebben SoftwareApplication, home heeft Organization, WebSite en ItemList. Alle JSON-LD is geldige JSON.
- Alle koopknoppen naar Gumroad, Superhive en BOOTH hebben een `utm_source`.
- Google Search Console is geverifieerd (18 nov, `organisatie/toegang.md`).

### 1b. Fouten en gaten (alles GEZIEN, op volgorde van belang)

| # | Wat | Waar | Waarom het telt |
|---|---|---|---|
| 1 | **Geen enkele `og:`-tag en geen twitter-kaart** | alle 12 toolpagina's: `/tools/`, `/tools/split/` (en de 3 printerpagina's), `/tools/pins/`, `/tools/scale/`, `/tools/joint/`, `/tools/hinge-box/`, `/tools/repair/`, `/tools/fit/`, `/tools/weight/`, `/tools/mirror/`. `/tools/split/split-stl-in-slicer/` heeft og:title maar geen og:image | Juist de gratis tools worden gedeeld op Reddit, Discord en fora. Zonder og:image is een gedeelde link een kale regel tekst. |
| 2 | **Split Pro heeft geen link die een zoekmachine kan volgen** | `/tools/split/`: de knop "Get Split Pro, $19 once" heeft `href="#"` en krijgt de echte link pas via JavaScript. Alleen `/tools/fit/` linkt in de HTML naar `duinhouwer8.gumroad.com/l/split-pro`. Geen eigen pagina: `https://dortus.com/split-pro/` en `/tools/split/pro/` geven 404 | Split Pro is in geen enkele zoekmachine als product te vinden, en niet in de structured data (`offers` van de knipper noemt alleen prijs 0). |
| 3 | **/click-cuts/ staat niet in de sitemap** | `https://dortus.com/sitemap.xml` (118 URL's): /click-cuts/ ontbreekt, terwijl de Japanse /ja/click-cuts/ er wel in staat | De hoofdpagina van een betaald product moet erin. |
| 4 | **Gidsen zonder ingang (wees-pagina's)** | Binnen de 40 bekeken pagina's: `/click-joints/gids/make-model-poseable-3d-print/` 0 interne links naar zich toe, `/ja/click-cuts/gids/cosplay-prop-3d-print/` 0. Met 1 inkomende link: 5 EN-gidsen (vrchat-avatar-figure, vtuber-model, cosplay-prop, model-too-big, mixamo, print-in-place) en 4 tools (hinge-box, mirror, weight, split-stl-in-slicer) | **/avatar/ linkt naar geen enkele van de 6 EN-avatargidsen**; /click-joints/ linkt niet naar /avatar/ en niet naar mixamo, print-in-place of poseable; er is geen gidsenoverzicht. Zoekmachines vinden ze alleen via de sitemap en geven ze weinig gewicht (GOK). |
| 5 | **Interne links met utm** | o.a. `/tools/split/?utm_source=tool-weight`, `?utm_source=tool-repair`, `?utm_source=mirrortool`, `?utm_source=hingebox...`, `/tools/pins/?utm_source=split-clearance`, `/click-cuts/?utm_source=tool-pins`, `/avatar/free-kit/?utm_source=dortus...` | Maakt voor een crawler losse URL's van dezelfde pagina (canonical vangt het grotendeels op) en vervuilt Amami: een bezoek binnen de site telt als bron. CLAUDE.md wil utm voor links naar buiten, niet binnen. Binnen de site: `data-umami-event` gebruiken. |
| 6 | **hreflang half of niet wederzijds** | `/ja/avatar/gids/vroid-figure-3d-print/` wijst naar `/avatar/gids/vroid-vrm-to-3d-print/`, maar die EN-pagina wijst niet terug. `/avatar/free-kit/` en `/ja/avatar/free-kit/`: geen hreflang. `/click-cuts/gids/cosplay-prop-3d-print-blender/` en `/ja/click-cuts/gids/cosplay-prop-3d-print/`: geen hreflang | Google negeert hreflang die niet van beide kanten komt (DERDEN, https://developers.google.com/search/docs/specialty/international/localized-versions). |
| 7 | **SoftwareApplication zonder prijs, /avatar/ zonder structured data** | /click-cuts/: `SoftwareApplication` zonder `offers`. /avatar/, /ja/avatar/, /avatar/free-kit/, /ja/avatar/free-kit/, /tools/, /tools/pins/, /tools/joint/, /tools/hinge-box/: geen JSON-LD. /click-cuts/ heeft een FAQ-blok op de pagina maar geen FAQPage | Google wil bij software `offers.price` plus een beoordeling voor een rijk resultaat (DERDEN, https://developers.google.com/search/docs/appearance/structured-data/software-app). Beoordelingen hebben we niet (0 overal, `organisatie/meten/stand.md`), dus geen sterren beloven; prijs en FAQ helpen wel bij begrip en Bing (GOK). |
| 8 | **Titles te lang** | 23 van de 40 titels zijn langer dan 65 tekens, de langste: /click-cuts/ 100, split-stl-in-slicer 96, /tools/mirror/ 94, /tools/scale/ 93, /tools/split/ 92, print-in-place 92 | Wordt in uitslagen afgekapt; de concurrenten bovenaan zitten op 45 tot 60 (zie 2b). |
| 9 | **h1 zonder zoekwoord** | /click-joints/: "See how far it bends, before you print." /avatar/: "Your avatar, as a poseable figure on your desk" (geen VRoid, geen 3D print). /tools/weight/: "STL weight and filament cost" is goed, /tools/fit/: "Will it fit my printer?" is goed | De h1 van de twee belangrijkste productpagina's zegt niet wat het is. |
| 10 | **Gidsen slaan h2 over** | Alle EN-gidsen: h1 en dan alleen h3 (bv. ball-joint: "The three things that go wrong", "Step by step"...). Geen `datePublished`/`dateModified`/auteur in de HowTo/Article | Kopstructuur en datum helpen bij gidsen (GOK). |
| 11 | **Geen BreadcrumbList** | nergens | Elke concurrent bovenaan bij de tools heeft er een (zie 2b). |
| 12 | **sameAs alleen GitHub, lastmod oud** | home: `sameAs` alleen github.com; YouTube, BOOTH, Superhive, itch, Extensions ontbreken. Sitemap: home `lastmod 2026-11-02`, /click-joints/ 2026-11-21, terwijl beide sindsdien zijn veranderd | Klein. |
| 13 | **Gemengde site** | 78 van de 118 URL's in de sitemap gaan over Jira, Confluence en mail (Mailview, AskSpace), 40 over 3D | Het onderwerp van het domein is voor een zoekmachine gemengd (GOK op het effect). Niet aan werken (vriezer), alleen weten. |
| 14 | **Bing Webmaster Tools en IndexNow ontbreken** | geen verificatie-meta op home, `https://dortus.com/BingSiteAuth.xml` 404 | Bing is onze grootste zoekverwijzer (ma 7 dec: bing 6, rest 1 per stuk; GEZIEN door de Meter in `organisatie/meten/stand.md`) en DuckDuckGo haalt zijn uitslagen grotendeels bij Bing (DERDEN, https://duckduckgo.com/duckduckgo-help-pages/results/sources). Gratis, kan via import uit Search Console (GOK dat het daar zo heet). |

**Prijs-check (GEZIEN):** site, Gumroad (`price_cents 1900` op https://duinhouwer8.gumroad.com/l/click-cuts) en JSON-LD zeggen allemaal Click Cuts $19 en Pro $19, avatar-kit $29, Split Pro $19. CLAUDE.md noemt Click Cuts $24: dat klopt niet met wat live staat. Introprijs-script `/intro-prijs.js` staat nog op home (zou ma 7 dec weg, staat in de eigen opmerking van het script).

### 1c. Tabel per pagina (GEZIEN, https://dortus.com + pad)

T = lengte title, D = lengte description. Pro-links = links naar een betaalde productpagina (Gumroad/Superhive/BOOTH) in de HTML.

| Pagina | T | D | h1 | LD | og | Pro-links |
|---|---|---|---|---|---|---|
| / | 58 | 183 | goed | Organization, WebSite, ItemList | ja | 4 (Pro 2, Cuts 1, kit 1); geen link naar /tools/split/ |
| /tools/ | 47 | 271 | goed | **geen** | **nee** | **0**, wel /click-cuts/ |
| /tools/split/ | 92 | 257 | goed | WebApplication, FAQPage | **nee** | Cuts 4; Split Pro **alleen via JS** |
| /tools/split/bambu-lab-a1-mini/, creality-ender-3/, prusa-mk4/ | 79 tot 87 | 245 tot 268 | goed | WebApplication, FAQPage | **nee** | Cuts 4 |
| /tools/split/split-stl-in-slicer/ | 96 | 208 | goed | FAQPage | half | Cuts 1 |
| /tools/pins/ | 65 | 168 | goed | **geen** | **nee** | Cuts 1 |
| /tools/scale/ | 93 | 252 | goed | WebApplication, FAQPage | **nee** | Cuts 1 |
| /tools/joint/ | 81 | 149 | goed | **geen** | **nee** | Pro 1 |
| /tools/hinge-box/ | 75 | 152 | goed | **geen** | **nee** | Cuts 1 (past niet bij een doos) |
| /tools/repair/ | 74 | 210 | goed | WebApplication, FAQPage | **nee** | Cuts 1 |
| /tools/fit/ | 70 | 231 | goed | WebApplication, FAQPage | **nee** | Cuts 1, Split Pro 1 |
| /tools/weight/ | 70 | 220 | goed | WebApplication, FAQPage | **nee** | Cuts 1 |
| /tools/mirror/ | 94 | 231 | goed | WebApplication, FAQPage | **nee** | Pro 1 |
| /click-cuts/ | 100 | 173 | "Click Cuts guide: ..." | SoftwareApplication **zonder prijs** | ja | Cuts 1; **niet in sitemap** |
| /click-joints/ | 76 | 178 | **geen zoekwoord** | SoftwareApplication, 2 Offers | ja | Pro 3, Superhive 1; **geen link naar /avatar/** |
| /avatar/ | 66 | 214 | **geen VRoid** | **geen** | ja | Pro 3, kit 1; **geen link naar de 6 avatargidsen** |
| /ja/avatar/ | 61 | 140 | goed | **geen** | ja | BOOTH 4, Gumroad 3 |
| /avatar/free-kit/ en /ja/avatar/free-kit/ | 79 / 57 | 118 / 79 | goed | **geen** | ja | BOOTH, Gumroad; **geen hreflang** |
| 7 click-joints-gidsen | 64 tot 92 | 166 tot 213 | goed | HowTo (print-in-place: Article) | ja | ball, hinge, articulated: 0 directe, wel "/click-joints/#pro"; overige 1 |
| 4 click-cuts-gidsen | 63 tot 78 | 182 tot 226 | goed | HowTo | ja | Cuts 1 elk, /tools/split/ 3 elk |
| 6 avatar-gidsen (EN) | 61 tot 77 | 200 tot 272 | goed | HowTo (vrchat-figure: Article) | ja | Pro 1 (vrchat-figure: 3) |
| /ja/avatar/gids/vroid-figure-3d-print/, /ja/click-cuts/, /ja/click-cuts/gids/cosplay-prop-3d-print/ | 40 tot 52 | 92 tot 114 | goed | HowTo / SoftwareApplication | ja | BOOTH 1 of 2 |

---

## 2. Zoektermen: waar staan wij (DuckDuckGo)

**Methode:** `https://html.duckduckgo.com/html/` met POST, regio `us-en` voor Engels en `jp-jp` voor Japans, eerste 3 pagina's (37 tot 40 uitslagen per term), advertenties eruit. "Wij" = dortus.com, onze BOOTH-items, onze Gumroad, itch (thijs-dortus), Jinxxy (Dortus), Blender Extensions click-joints, Superhive click-joints-pro. Gemeten di 8 dec ±18:30 tot 18:57 NL. DuckDuckGo verschilt van Google; het is de beste meting die zonder captcha kon. Alles in de tabel is GEZIEN.

| Zoekterm | Regio | Bekeken | Wij (plek: URL) | Nr 1 | Nr 2 | Nr 3 |
|---|---|---|---|---|---|---|
| split stl for 3d printer free | us-en | 39 | **niet in top 39** | splitstl.com/en/ | printpal.io/tools/3d-model-splitter | stl-splitter.com/ |
| stl splitter online | us-en | 40 | **niet in top 40** | stl-splitter.com/ | stlsplitter.com/split | stlsplitter.net/ |
| split stl online | us-en | 40 | **niet in top 40** | stlsplitter.com/split | splitstl.com/en/ | split3d.app/ |
| stl too big for printer | us-en | 40 | **niet in top 40** | stleditor.com/why-is-stl-file-large-or-small | 3dprinterly.com/how-to-3d-print-large-models-too-big-for-a-3 | devtoolsdaily.com/3d/how-to/split-large-stl-for-3d-printer/ |
| model too big for 3d printer | us-en | 40 | **niet in top 40** | splicestl.com/print-bigger-than-build-plate | 3dprinterly.com/how-to-3d-print-large-models-too-big-for-a-3 | toobig3d.com/ |
| stl weight calculator | us-en | 39 | **niet in top 39** | grandpacad.com/en/tools/stl-weight-calculator | 3dweightcalculator.com/ | omnvert.com/en/tools/stl-analyzer |
| filament cost calculator stl | us-en | 40 | **niet in top 40** | stlsplitter.com/print-cost-calculator | grandpacad.com/en/tools/stl-weight-calculator | tools.creative3dp.com/tools/stl-cost-calculator/ |
| mirror stl online | us-en | 40 | **niet in top 40** | stlsplitter.com/mirror | grandpacad.com/en/tools/mirror-stl | any3d.cc/en-US/tools/model-mirror |
| scale stl online | us-en | 40 | **niet in top 40** | stlsplitter.com/scale | justfixstl.com/stl-scale-converter-online/ | stlscale.eu.pythonanywhere.com/ |
| stl repair online free | us-en | 40 | **niet in top 40** | formware.co/onlinestlrepair | justfixstl.com/ | stl-repair.com/ |
| will it fit my 3d printer | us-en | 40 | **niet in top 40** | open3d.app/print-bed-fit-checker | viewer.fabrilox.com/tools/printer-fit-checker | 3d-editor.com/tools/printability-checker |
| ball joint generator stl | us-en | 40 | **niet in top 40** | owlcad.com/customizers/ball-joint | printables.com/tag/balljoint | makerworld.com/en/search/models |
| hinge box generator stl | us-en | 40 | **niet in top 40** | alpaco.it/generators/hingebox/ | obloid.app/tools/hinged-box | 3dmakerbench.com/box-generator |
| 3d print alignment pin generator | us-en | 40 | **niet in top 40** | mylasertools.com/learn/guides/3d-dowel-pin-generator | mylasertools.com/3d-dowel-pin-generator | makerworld.com/en/search/models |
| split model for 3d printing blender | us-en | 39 | **niet in top 39** | youtube.com/watch | blenderartists.org/t/how-to-split-a-large-model-for-3d-printing | youtube.com/watch |
| blender ball joint 3d print | us-en | 40 | 4: 3dxdev.com/assets/click-joints-printable-ball-joints-blender; 5: www.printables.com/model/1931596-click-joints-free-blender-a; 9: extensions.blender.org/add-ons/click-joints/ | makerworld.com/en/search/models | youtube.com/watch | printables.com/tag/balljoint |
| articulated figure blender 3d print | us-en | 40 | 5: dortus.com/click-joints/ | instructables.com/Articulated-Figure-3D-Print/ | makerworld.com/en/search/models | crealitycloud.com/blog/tutorials/how-to-make-articulated-3d-mo |
| split stl bambu studio | us-en | 40 | **niet in top 40** | wiki.bambulab.com/en/software/bambu-studio/split-to-objects-pa | splitstl.com/en/guides/split-stl-bambu-studio.html | wiki.bambulab.com/en/bambu-studio/manual/3d-print-large-files |
| print in place joints | us-en | 40 | **niet in top 40** | printforgehq.com/print-in-place-3d-printing/ | sovol3d.com/blogs/news/print-in-place-3d-printing-how-to | thingiverse.com/blog |
| 3d print connectors blender | us-en | 40 | **niet in top 40** | extensions.blender.org/add-ons/easy-print/ | github.com/makin38/3D-Print-Connector | extensions.blender.org/add-ons/easy-slice-print/ |
| vroid to 3d print | us-en | 40 | **niet in top 40** | vroid.com/en/studio | reddit.com/r/VRoid/comments/zxpik7/potential_for_3d_pri | youtube.com/watch |
| vroid 3d print figure | us-en | 40 | 38: dortus.com/avatar/gids/vroid-vrm-to-3d-print/ | vroid.com/en/studio | yeggi.com/q/vroid+studio/ | yeggi.com/q/vroid+3d/ |
| vrm to stl | us-en | 39 | **niet in top 39** | innerscene.com/tools/vrm-to-stl | 101convert.com/convert/vrm-to-stl | imagetostl.com/convert/file/vrml/to/stl |
| vrchat avatar 3d print | us-en | 40 | **niet in top 40** | yeggi.com/q/vrchat+avatar/ | youtube.com/watch | cults3d.com/en/tags/vrchat |
| mmd model 3d print | us-en | 40 | **niet in top 40** | learnmmd.com/http:/learnmmd.com/3d-printing-mmd-models/ | learnmmd.com/http:/learnmmd.com/category/3d-printing-mmd- | reddit.com/r/3Dprinting/comments/18rzxvp/newbie_3d_mode |
| vtuber model 3d print | us-en | 40 | **niet in top 40** | makerworld.com/en/search/models | printables.com/tag/vtuber | cults3d.com/en/tags/vtuber |
| mixamo character 3d print | us-en | 40 | **niet in top 40** | mixamo.com/ | yeggi.com/q/mixamo/ | image-to-3d.com/ja/blog/image-to-3d-mixamo-fbx-printable-stl |
| cosplay prop split 3d print blender | us-en | 40 | 1: jinxxy.com/Dortus/click-cuts | jinxxy.com/Dortus/click-cuts | meshy.ai/tutorials/3d-printed-cosplay-props | superhivemarket.com/products/cleave |
| VRoid フィギュア 3Dプリント | jp-jp | 40 | 4: booth.pm/ja/items/9318023 | vroid.com/news/1NsgNINdAH9yWAJNLWSv4f | factory.pixiv.net/archive/vroid | vroid.com/en/news/1NsgNINdAH9yWAJNLWSv4f |
| VRoid 3Dプリント | jp-jp | 40 | **niet in top 40** | vroid.com/news/1NsgNINdAH9yWAJNLWSv4f | factory.pixiv.net/archive/vroid | blogs.koneko-wakusei.com/2221 |
| VRM 3Dプリント | jp-jp | 40 | **niet in top 40** | booth.pm/ja/items/9149635 | 3d-modely.com/blog/product-service/about-vrm/ | blogs.koneko-wakusei.com/2221 |
| VRChat アバター フィギュア | jp-jp | 39 | **niet in top 39** | booth.pm/ja/items/3438836 | trend-3d.com/3dprinter-guide/1948/ | vrc-world-guide.hatenablog.com/entry/world-becomeafigure |
| アバター 3Dプリント 可動 | jp-jp | 40 | 4: booth.pm/ja/items/9318023 | tripo3d.ai/ja/blog/explore/avatar-printing | tripo3d.ai/ja/blog/explore/avatar-3d-print | blogs.koneko-wakusei.com/2221 |
| STL 分割 Blender | jp-jp | 40 | **niet in top 40** | 3dsplitter.online/ja/how-to-split-3d-model-for-printing/ | to3d.co/ja/blog/split-stl-for-printing | cgbox.jp/2022/06/17/blender-stl/ |
| コスプレ 小�-具 3Dプリント 分割 | jp-jp | 39 | **niet in top 39** | skhonpo.com/blogs/faq/how-to-cosplay-3d-printing-beginne | 3dstarter.com/howto/cosplay-weapon-armor-3d-print | tripo3d.ai/ja/blog/cosplay-props-ai-3d-printing |
| dortus click cuts | us-en | 40 | 1: dortus.com/; 2: jinxxy.com/Dortus/click-cuts; 3: dortus.com/click-joints/; 4: thijs-dortus.itch.io/click-cuts | dortus.com/ | jinxxy.com/Dortus/click-cuts | dortus.com/click-joints/ |
| click joints pro blender | us-en | 40 | 1: extensions.blender.org/add-ons/click-joints/; 2: superhivemarket.com/products/click-joints-pro; 3: dortus.com/click-joints/; 4: blendatlas.com/products/click-joints-pro | extensions.blender.org/add-ons/click-joints/ | superhivemarket.com/products/click-joints-pro | dortus.com/click-joints/ |
| dortus.com stl splitter | us-en | 39 | **niet in top 39** | vertessia.com/stl-splitter | stlsplitter.net/ | splicestl.com/stl-splitter/ |
| dortus stl weight calculator | us-en | 39 | **niet in top 39** | drawcad.org/stl-weight-calculator | grandpacad.com/en/tools/stl-weight-calculator | stlcalc.com/ |
| free stl splitter pins magnets | us-en | 40 | **niet in top 40** | stl-splitter.com/guides/split-stl-with-connectors | splicestl.com/stl-splitter/ | split.actionbox.ca/ |
| split stl into parts with pins | us-en | 40 | **niet in top 40** | splicestl.com/stl-splitter/ | stlsplitter.com/split | splitstl.com/en/ |
| stl splitter with connectors | us-en | 40 | **niet in top 40** | split.actionbox.ca/ | splicestl.com/stl-splitter/ | stl-splitter.com/ |
| split large stl for ender 3 | us-en | 40 | **niet in top 40** | stlsplitter.com/split/large-files | stlsplitter.com/split | stlsplitter.net/ |
| split stl for bambu a1 mini | us-en | 40 | **niet in top 40** | split.actionbox.ca/printers/bambu-a1-mini | partfit3d.com/printers/bambu-a1-mini | stl-splitter.com/printers/bambu-a1-mini |

**Twee rondes, niet stabiel.** Een eerste ronde (zelfde termen, ±18:30 NL) gaf op een paar plekken iets anders: "vroid to 3d print" onze gids /avatar/gids/vroid-vrm-to-3d-print/ op 15 (ronde 2: niet in top 40), "vroid 3d print figure" op 35 (ronde 2: 38), "アバター 3Dプリント 可動" onze gratis BOOTH-figuur op **1** (ronde 2: 4), "articulated figure blender 3d print" /click-joints/ op 4 (ronde 2: 5). De tabel is ronde 2 (18:40 tot 18:57 NL). In ronde 2 stond `youtube.com/watch` als drie verschillende filmpjes.

### 2b. Wat opvalt
- **Op geen van de 21 tool- en knippertermen staan we in de eerste 40**, ook niet op "dortus.com stl splitter" en "dortus stl weight calculator" (met onze naam erin). Dat wijst erop dat DuckDuckGo (en dus Bing) /tools/ nog nauwelijks kent (GOK). De plekken 1 tot 3 zijn allemaal kleine, gespecialiseerde toolsites: stlsplitter.com (split, scale, mirror, print-cost), stl-splitter.com, splitstl.com, grandpacad.com (weight, mirror), open3d.app (fit), owlcad.com (ball joint), alpaco.it (hinge box). Ze zijn niet groot of oud: het zijn sites zoals de onze, maar met een title die precies de zoekterm is en een kort woord erna (GEZIEN, zie onder). Dat wij er helemaal niet in staan, ook niet op plek 40, wijst eerder op te weinig vertrouwen in het domein of te weinig links naar /tools/ dan op de tekst (GOK).
- **Hun titles (GEZIEN, curl op de pagina):** "Split STL Into Parts Online / Free STL Cutter" (stlsplitter.com/split; hun streep hier als /), "STL Weight Calculator - Filament Grams & Cost from File | GrandpaCAD", "Mirror STL Online - Flip 3D Models Left/Right | GrandpaCAD", "Will It Fit My 3D Printer? Build Plate Size Checker | Open3D". De zoekterm staat vooraan, 45 tot 60 tekens. stlsplitter.com, stl-splitter.com, open3d.app en owlcad.com hebben BreadcrumbList, FAQPage en WebApplication/SoftwareApplication; splicestl.com (nr 1 bij "model too big") is een gids van 2.562 woorden met 13 h2's.
- **Avatar in het Engels: hooguit laag zichtbaar.** "vroid to 3d print": onze gids /avatar/gids/vroid-vrm-to-3d-print/ op 15 in ronde 1, weg in ronde 2; "vroid 3d print figure" op 35 en 38. Bovenaan staan YouTube-filmpjes en yeggi. "vrm to stl": nr 1 is een gratis browsertool (innerscene.com/tools/vrm-to-stl, "Convert VRM to STL Online (Free, No Upload)").
- **Japans: VRoid zelf staat bovenaan.** Bij "VRoid フィギュア 3Dプリント" en "VRoid 3Dプリント" is nr 1 het nieuwsbericht "�-�VRoid Studio�-�3Dプリントフィギュア出力機能リリース!" (vroid.com/news/1NsgNINdAH9yWAJNLWSv4f) en nr 2 pixivFACTORY (factory.pixiv.net/archive/vroid). VRoid Studio heeft dus een eigen functie voor een 3D-geprinte figuur (titel GEZIEN in DuckDuckGo; inhoud niet gelezen, Cloudflare). Wat die functie precies doet (beeld of beweegbaar) moet iemand met Chrome nalezen voor we ons ernaast zetten.
- **Onze gratis BOOTH-figuur staat bij DuckDuckGo Japan op 1 tot 4** voor "アバター 3Dプリント 可動" en op 4 voor "VRoid フィギュア 3Dプリント" (booth.pm/ja/items/9318023). Bij "VRM 3Dプリント" staat de BOOTH-mesh-export van tkgss op 1. BOOTH-pagina's scoren in Japan beter dan dortus.com/ja/ (geen van onze /ja/-pagina's in de eerste 40 op de 7 Japanse termen).
- **Concurrenten hebben al printerpagina's die scoren**: bij "split stl for bambu a1 mini" staan split.actionbox.ca/printers/bambu-a1-mini, partfit3d.com/printers/bambu-a1-mini en stl-splitter.com/printers/bambu-a1-mini op 1 tot 3; onze /tools/split/bambu-lab-a1-mini/ staat niet in de eerste 40.
- **Onze winkels scoren op onze eigen naam, niet op het probleem.** "dortus click cuts": 1 dortus.com, 2 Jinxxy, 3 dortus.com/click-joints/, 4 itch. "click joints pro blender": 1 Extensions, 2 Superhive, 3 dortus.com/click-joints/, 4 blendatlas. "cosplay prop split 3d print blender": nr 1 is onze Jinxxy-pagina, niet dortus.com.

---

## 3. BOOTH

**Methode:** `https://booth.pm/ja/search/<term>?page=1..5` (standaardvolgorde van BOOTH, 60 per pagina, tot 300), daarna `https://booth.pm/ja/items/<id>.json` voor naam, tags, -�� en beschrijving. Gemeten di 8 dec ±18:35 NL. Alles GEZIEN. robots.txt van BOOTH sluit alleen /terms, /carts en /cart uit.

### 3a. Onze plek per zoekterm

| Zoekterm | Uitslagen | Wij (plek) | Nr 1 |
|---|---|---|---|
| VRoid 3Dプリント | 137 | gratis figuur 2, Pro 6 | Olive Belle (avatar, vroidlabid) |
| VRM 3Dプリント | 101 | gratis figuur 4, Pro 12 | STG-F No.03 (model, smg0120) |
| Blender アドオン 3Dプリント | 82 | gratis Click Joints 2, Click Cuts 5, Pro 10, gratis figuur 27 | 干渉チェックツール (tamausa-product, ¥980) |
| Click Joints | 31 | gratis CJ 1, Pro 4, figuur 16, Cuts 19 | wij |
| Dortus | 4 | alle 4 | wij |
| Blender 関�- | 346 | gratis CJ 12, Pro 19 | 3Dアバター AZAMIA |
| Blender 分割 | 981 | Click Cuts 13 | cvELD Edit Paint (cveld) |
| ボールジョイント | 539 | gratis CJ 16, Pro 58 | 6mmボールジョイント�-� 髪パーツ (kitfox3d) |
| VRoid フィギュア | 279 | gratis figuur 26, Pro 35 | �-�VRoid�-�スケート靴セット (VRoid-kleding) |
| 3Dプリント 分割 | 638 | Click Cuts 33 | Cornix パームレスト |
| STL 分割 | 291 | Click Cuts 39, Pro 286 | DOLLs-��Me / DEER (verdeelde STL) |
| VRoid figure (EN) | 46 | Pro 45 | NEEDY GIRL OVERDOSE |
| アバター フィギュア | 646 | Pro 73, figuur 109 | アバターフィギュア表示ギミック (suzufactory) |
| 3Dプリント 可動 | 718 | figuur 77, gratis CJ 81, Pro 152 | coreco フル可動 (tamahiga) |
| アバター 3Dプリント | 500 | Pro 78 | VRC想定アバター Canista |
| 3Dプリント フィギュア, 可動フィギュア, フィギュア化, 3Dプリント, Blender アドオン, 3D print, poseable figure, ball joint | 2 tot 13.594 | niet in de eerste 300 (of alle) | |

### 3b. Wie staat naast ons en wat doen ze anders

| Item | Prijs | -�� | Beelden | Tags | Naam begint met |
|---|---|---|---|---|---|
| **Ons Pro** https://booth.pm/ja/items/9296907 | ¥3.000 | **0** | 6 | 20 | "Click Joints Pro｜リグから3Dプリント�-�の可動フィギュアを作成�-�Blenderアドオン�-�" |
| Ons gratis CJ https://booth.pm/ja/items/9296940 | ¥0 | 2 | 4 | 14 | "Click Joints｜可動フィギュアの3Dプリント�-�ボールジョイント..." |
| Ons Click Cuts https://booth.pm/ja/items/9304014 | ¥3.000 | 1 | 8 | 20 | "Click Cuts｜3Dプリント�-�にモデルをベッドに収まるパーツへ分割�-�Blenderアドオン�-�" |
| Ons gratis figuur https://booth.pm/ja/items/9318023 | ¥0 | 3 | **2** | 11 | "�-�無料・CC0�-�VRoidサンプルアバター 可動フィギュア STL..." |
| **Pose to Print** (zemia) https://booth.pm/ja/items/9089234 | ¥3.500 | 3 | 6 | 20 | "Pose to Print｜リグ付きキャラを3Dプリント�-�ミニチュア・フィギュアに�-�Blenderアドオン�-�" |
| Mesh-export (tkgss) https://booth.pm/ja/items/9149635 | ¥300 | 6 | 2 | 10 | "�-�VRChat/VRM�-�メッシュ書き出し｜OBJ / STL（3Dプリント対応・Unity不要）" |
| Vormio (transpose) https://booth.pm/ja/items/9235909 | ¥0 | 24 | 7 | 10 | "�-�無料・商�-�OK�-�Vormio 0.4.0 ..." |
| **Mendbox BedSplit Lite** https://booth.pm/ja/items/9324469 | ¥0 | 1 | 3 | 10 | "�-�無料�-�Mendbox BedSplit Lite｜3Dプリント�-�モデル分割 Blenderアドオン" |

- **Pose to Print is de directe concurrent van Pro op BOOTH.** Zelfde prijsklasse (¥3.500), zelfde categorie (3Dツール・システム), bijna dezelfde tags (VRM, VRChat, VRoid, アバター, フィギュア制作), sinds 3 nov. Maakt een **vaste** figuur of miniatuur op een voetstuk met magneetgat, geen gewrichten (beschrijving, GEZIEN). Staat bij "VRoid 3Dプリント" op 4, wij op 6. Verschil dat telt: zij hebben "リグ付きキャラ" in de naam en 3 -��, wij 0 -��. Ons voordeel om te noemen: beweegbaar (ストッパー付きヒンジ, ボールジョイント), dat doen zij niet.
- **Ons Pro noemt VRoid en VRM niet in de naam.** De tags hebben het wel. De gratis figuur heeft "VRoid" in de naam en staat bij "VRoid 3Dプリント" op 2 en bij "VRM 3Dプリント" op 4, Pro op 6 en 12 (GOK dat de naam zwaarder weegt dan tags, het patroon past erbij).
- **Mendbox BedSplit Lite (gratis, sinds 7 dec 22:12 JST)** is een nieuwe Japanse concurrent van Click Cuts: Blender, knippen op bedgrootte, 18 printers, Engelse knoppen, geen pinnen, geen 3MF, geen eigen snijlijn (hun eigen beschrijving, GEZIEN). Een betaalde versie in hun winkel. Bij "Blender アドオン 3Dプリント" staat hij op 3, Click Cuts op 5. Ons verschil staat in hun eigen lijst met beperkingen: pinnen en magneten, 3MF, zelf de snede trekken.
- **-�� (wishlist) bij ons bijna nul**: Pro 0, Cuts 1, gratis CJ 2, figuur 3. Vormio heeft 24. Dat BOOTH -�� en verkoop meetelt in de volgorde is GOK, niet gecontroleerd.
- **Gratis figuur heeft maar 2 beelden** (Pro 6, Cuts 8). Het is de pagina die het best scoort op BOOTH en bij DuckDuckGo Japan; daar zit de trechter naar Pro.

---

## 4. Voorstellen per pagina

Alle teksten Engels voor de EN-pagina's, Japans voor BOOTH en /ja/. Eerlijk volgens CLAUDE.md regel 5: geen "print tested", geen sterren of reviews die er niet zijn. Elke tekst die een klant ziet gaat eerst langs Daan of Lotte (skill `keuren`).

### Home `https://dortus.com/`
- Title (54): `Dortus: free STL tools and Blender add-ons for 3D printing`
- Description (151): `Free browser tools to split, scale, repair and weigh an STL, plus Blender add-ons for poseable figures (Click Joints Pro) and big models (Click Cuts).`
- h1: houden.
- Links: een rij "Free tools" met directe links naar /tools/split/, /tools/fit/, /tools/weight/ (nu alleen /tools/). Split Pro noemen bij de knipper.
- JSON-LD: `sameAs` aanvullen met YouTube-kanaal, dortus.booth.pm, Superhive-winkel, itch, extensions.blender.org/add-ons/click-joints/. Introprijs-script weghalen.

### /tools/ `https://dortus.com/tools/`
- Title (55): `Free STL tools: split, scale, repair, mirror, weigh · Dortus`
- Description (149): `Free 3D printing tools that run in your browser: split an STL to fit your bed, scale it in mm, repair holes, mirror, weigh it. Nothing is uploaded.`
- og:title, og:description, og:image (een beeld van de knipper met gekleurde delen), twitter:card.
- JSON-LD: `ItemList` met elke tool, `BreadcrumbList`.
- Blok onderaan "When the free tool is not enough": Split Pro ($19, magneten en plat leggen, in deze browser), Click Cuts ($19, Blender, eigen sneden, nummers), Click Joints Pro ($19, figuren). Elke link een eigen `utm_source` (bv. `utm_source=tools-hub`).

### /tools/split/ `https://dortus.com/tools/split/`
- Title (59): `Free STL Splitter: cut an STL to fit your printer · Dortus`
- Description (150): `Split an STL, 3MF or OBJ that is too big for your 3D printer into numbered parts with pin holes. Free, runs in your browser, nothing is uploaded.`
- h1: houden.
- **Split Pro-knop een echte href** naar `https://duinhouwer8.gumroad.com/l/split-pro?utm_source=dortus&utm_medium=tools-split&utm_campaign=pro-vak` in de HTML; JavaScript mag hem daarna blijven aanpassen.
- JSON-LD: in `WebApplication` een tweede Offer `Split Pro`, price 19, USD, url Gumroad. `BreadcrumbList` (Home > Tools > STL Splitter).
- og-tags met een beeld van een verdeeld model.
- Onder de tool links naar /tools/scale/, /tools/fit/, /tools/repair/ en /tools/ (nu niet).
- Zelfde voor de 3 printerpagina's: title bv. `Split an STL for the Bambu Lab A1 mini (free) · Dortus` (54).

### Overige tools
| Pagina | Nieuwe title | Extra |
|---|---|---|
| /tools/weight/ | `STL Weight Calculator: grams and filament cost · Dortus` (55) | og; link naar Split Pro niet nodig, wel naar /tools/split/ zonder utm |
| /tools/mirror/ | `Mirror STL online: flip, left and right, free · Dortus` (54) | og; nu link naar Click Joints Pro, beter Split Pro of Click Cuts (wie spiegelt, maakt onderdelen: GOK) |
| /tools/scale/ | `STL Scaler: resize an STL to an exact size in mm · Dortus` (57) | og |
| /tools/repair/ | `Free STL Repair: close holes, lay it flat · Dortus` (49) | og |
| /tools/fit/ | `Will It Fit My 3D Printer? Free STL size check · Dortus` (54) | og |
| /tools/pins/ | `Pin and connector maker for 3D printing (free) · Dortus` (55) | og; JSON-LD WebApplication |
| /tools/joint/ | `Ball joint generator for STL, free in your browser · Dortus` (58) | og; JSON-LD WebApplication; link naar /click-joints/gids/ball-joint-3d-print-blender/ en andersom |
| /tools/hinge-box/ | `Hinge box generator: STL box with a hinged lid · Dortus` (54) | og; JSON-LD; de link naar Click Cuts past niet, liever naar /tools/ |
| /tools/split/split-stl-in-slicer/ | `Split an STL in Bambu Studio, PrusaSlicer, Orca · Dortus` (56) | og:image |

Op alle tools: utm weg uit interne links (punt 5), `data-umami-event` gebruiken.

### /click-cuts/ `https://dortus.com/click-cuts/`
- In de sitemap zetten.
- Title (59): `Click Cuts: split models for 3D printing in Blender · Dortus`
- Description (154): `Blender add-on that cuts a model into parts that fit your printer bed, with connector pins or magnet holes, part numbers and a fit test. $19, paid once.`
- h1: `Click Cuts: split a model into parts for 3D printing in Blender`
- JSON-LD: `offers` (price 19, USD, url Gumroad), `FAQPage` van het FAQ-blok dat er al staat, `image`.
- Link naar Split Pro: "No Blender? Split Pro does magnets in your browser."

### /click-joints/ `https://dortus.com/click-joints/`
- Title (58): `Click Joints: poseable 3D print figures in Blender · Dortus`
- h1: `Click Joints: poseable 3D print figures from your Blender rig`; de huidige zin "See how far it bends, before you print." als regel eronder.
- Links erbij: /avatar/ ("Made in VRoid? Start here"), /tools/joint/, de gidsen mixamo, print-in-place en make-model-poseable (nu 0 of 1 ingang).
- JSON-LD: `image` en `BreadcrumbList`; geen aggregateRating zolang er 0 reviews zijn.

### /avatar/ `https://dortus.com/avatar/`
- Title (59): `VRoid avatar to poseable 3D print figure · Click Joints Pro`
- Description (153): `Turn your VRoid or VRChat avatar (.vrm) into a poseable figure you can 3D print: hinges at elbows and knees, ball joints at shoulders and neck. Blender.`
- h1: `Your VRoid avatar as a poseable figure on your desk`
- **Blok "Guides" met de 6 EN-avatargidsen** (vroid-vrm-to-3d-print, vrchat-avatar-3d-print, vrchat-avatar-figure, vrm-to-stl, mmd-model-3d-print, vtuber-model-3d-print). Nu linkt /avatar/ naar geen enkele.
- JSON-LD: `SoftwareApplication` (Click Joints Pro, offers $19) en `Product`/`Offer` voor de kit ($29), `FAQPage` als er vragen op komen.
- /ja/avatar/: zelfde JSON-LD; Japanse BOOTH-prijs ¥3.000 als Offer in JPY.

### /avatar/free-kit/ en /ja/avatar/free-kit/
- Wederzijdse hreflang (en, ja, x-default).
- JSON-LD: `CreativeWork` of `Product` met `offers` price 0 en `license` CC0.

### Gidsen (alle EN-gidsen)
- h3 naar h2.
- `datePublished`, `dateModified` en `author` (Organization Dortus) in de HowTo/Article.
- ball-joint, hinge en articulated: onderaan een directe Gumroad-link met eigen utm naast de bestaande "/click-joints/#pro" (nu 0 directe links naar een winkel).
- hreflang op `/avatar/gids/vroid-vrm-to-3d-print/` terug naar de JA-gids; cosplay EN en JA aan elkaar koppelen.
- Een gidsenpagina `/guides/` (of per product `/click-joints/gids/`, `/click-cuts/gids/`, `/avatar/gids/`), gelinkt vanaf home en de productpagina's.

### BOOTH (teksten in het Japans, eerst keuren)
- **Pro 9296907, naam:** `Click Joints Pro｜VRoid・VRMやリグ付きキャラを3Dプリント�-�の可動フィギュアに�-�Blenderアドオン�-�` (VRoid, VRM en "リグ付きキャラ" in de naam; "可動" blijft het verschil met Pose to Print).
- **Pro, eerste regel beschrijving**: het verschil met een vaste figuur vooraan, met wat getest is: "ひじとひざはストッパー付きのヒンジ�-�肩と首はボールジョイント�-�" (staat al verderop; naar boven halen).
- **Gratis figuur 9318023:** meer beelden (de 10 delen apart, de fit test, de figuur in 3 houdingen als render; geen foto van een print, die is er niet). Tags erbij: `アバター`, `VRChat`, `フィギュア化`, `3Dプリントデータ` (nu 11 van de 20 plekken gebruikt). Bovenaan de beschrijving één regel naar Pro: "自分のアバターで作るには Click Joints Pro".
- **Click Cuts 9304014:** in de beschrijving een korte rij "�-ン・マグネット穴・3MF・カット位置を自分で決められる" vooraan; dat zijn precies de punten die BedSplit Lite als beperking noemt. Tag `STL分割` erbij als er een plek vrijkomt (nu 20 van 20: GOK welke eruit kan, voorstel `胸像`).
- **-��:** in de mail of README van de gratis add-on en de gratis figuur één zin "BOOTHで-��を押していただけると励みになります" (vragen, niet belonen; GOK dat het helpt).

---

## 5. Nieuwe pagina's met de meeste kans

1. **Gratis VRM to STL in de browser** (`/tools/vrm-to-stl/`). Bij "vrm to stl" staat een gratis browsertool op 1 (innerscene.com, GEZIEN); wij hebben al de gids en de three.js-basis van de knipper (GLTFLoader leest .vrm als glb, GOK dat het zonder veel werk kan). Eindigt bij "Make it poseable: Click Joints Pro". Beste trechter van een gratis tool naar het avatarproduct (GOK). Japanse versie `/ja/tools/vrm-to-stl/` met titel "VRMをSTLに変換（無料・ブラウザ）".
2. **Japanse knipper** `/ja/tools/split/` ("STL 分割 無料・ブラウザで"), staat al in `organisatie/voorraad/vindbaar.md`. Bij "STL 分割 Blender" staan in Japan alleen blogs bovenaan, geen gratis browsertool (GEZIEN). Link naar Click Cuts op BOOTH.
3. **Japanse vergelijking** `/ja/avatar/gids/vroid-3d-print-hikaku/`: VRoid Studio 3Dプリント出力, pixivFACTORY en Click Joints Pro naast elkaar (vast beeld tegen beweegbaar, prijs, wat je zelf doet). Die twee staan op 1 en 2 bij "VRoid 3Dプリント" (GEZIEN); een eerlijke vergelijking vangt mensen die net daar kijken. Eerst moet iemand met Chrome de VRoid-pagina lezen (Cloudflare).
4. **Split Pro-pagina** `/tools/split/pro/`: wat het extra doet (magneten, plat leggen), $19, met de echte knop. Nu bestaat Split Pro alleen als knop in een tool.
5. **Meer printerpagina's** (Bambu P1S/X1C/A1 256 mm, Prusa Core One, Creality K1) staan al in de voorraad met de voorwaarde "alleen als de eerste drie bezoek krijgen": eerst Amami en Search Console bekijken.

---

## Samenvatting: de 5 wijzigingen die het meeste opleveren, op volgorde
1. **Bing Webmaster Tools aanzetten (import uit Search Console) en IndexNow**: Bing is onze grootste zoekverwijzer en voedt DuckDuckGo, waar wij op 0 van 21 tool- en knippertermen in de eerste 40 staan, ook niet met "dortus" erbij. Gratis, hoofdchat in Chrome.
2. **BOOTH Pro: VRoid, VRM en "リグ付きキャラ" in de naam**, voordeel "可動" vooraan. Pose to Print (¥3.500, vaste figuur) staat met die woorden op 4, wij op 6; de gratis figuur met "VRoid" in de naam op 2.
3. **Split Pro vindbaar maken**: echte href en Offer op /tools/split/, een eigen pagina, en een blok "When the free tool is not enough" op /tools/. Nu is de enige betaalde vervolgstap van onze grootste trekker alleen via JavaScript te zien.
4. **og-tags op alle 12 toolpagina's, /click-cuts/ in de sitemap, titles onder 60 tekens met de zoekterm vooraan**, utm uit interne links. Klein werk, één tak.
5. **Links tussen hubs en gidsen**: /avatar/ naar de 6 avatargidsen, /click-joints/ naar /avatar/, gidsenoverzicht, hreflang heel maken. Daarna de eerste nieuwe pagina: gratis VRM to STL in de browser.
