STATUS: GEKEURD (aparte keurder-agent: keuring plus nakeuring 11:17 NL, aanvulling 11:24 NL akkoord, keuring-2026-12-12-vindbaar-audit.md). dortus.com c2 tot c6 en c9, c10 live gezet door de maker (geplaatst.md); winkels b1 tot b4, b6, b7 plaatst de hoofdchat.

# Vindbaar-audit Click Joints: zoekmachines, winkels, dortus.com (za 12 dec 2026, audit-agent)

Opdracht van de hoofdchat (Thijs 12 dec: "nu moeten we echt vindbaar worden"). Webpagina's lees je met `curl` in Bash, nooit met WebFetch. Gemeten za 12 dec 11:05 tot 11:40 NL. Niet dubbel: de winkelzoek-plekken staan al in `commercie/vindbaar/meting-2026-12-11.md` en `meters/zoekplek.md` (12 dec 01:26), de winkelteksten in `meters/winkeltekst/` (12 dec 01:34). Deze kaart voegt toe: (1) waar we in een algemene zoekmachine staan, (2) wat er per winkel nog ontbreekt na de kaarten van 10 en 11 dec, (3) de technische stand van dortus.com.

Bron zoekmachine: de WebSearch-tool (één zoekmachine, VS-index, niet per se Google). "GEZIEN" hieronder = zo stond het in die uitslagen op 12 dec; voor Google zelf is de bron Search Console bij Thijs (11 dec, GEZIEN door de hoofdchat: 3 maanden 0 vertoningen op 3D-print- en Click Joints-woorden, `commercie/geplaatst.md` 11 dec 09:17).

## Kern in drie zinnen
1. **dortus.com staat niet in de index van de WebSearch-zoekmachine.** `site:dortus.com` geeft daar 0 eigen pagina's, en ook op "dortus click joints" en "click joints blender" staat dortus.com nergens (GEZIEN). Google: /avatar/ en /click-joints/ "Gevonden, niet geïndexeerd" (Search Console 11 dec, GEZIEN door de hoofdchat).
2. **Wat wel gevonden wordt, is wat anderen over ons schrijven en Superhive.** Het artikel van Digital Production (10 dec) staat 1 of 2 op 7 van de 20 termen; Superhive Click Joints Pro staat in de top 3 op 4 termen (GEZIEN).
3. **De Japanse termen zijn leeg.** Op 「可動フィギュア Blender」 en 「球体関節 Blender アドオン」 staat geen enkele tool die doet wat wij doen (GEZIEN); daar kan een Japanse pagina van ons snel bovenaan komen (GOK).

## 0. Punt 1: Google ziet dortus.com als een Confluence-site (aanvulling hoofdchat 12 dec)

Search Console, sc-domain dortus.com, 28 dagen van 13 nov tot 10 dec (GEZIEN door de hoofdchat): 1 klik, 375 vertoningen, gemiddelde plek 43,6. Geen enkele Click Joints-pagina staat bij de 32 pagina's met vertoningen; alles komt van oude Confluence- en Jira-pagina's en de home. Zoekwoorden: dortus, confluence mail, countdown timer, flowchart; niets over figuren.

Wat ik zag in de site-repo en met curl (GEZIEN, 12 dec):
| Vraag | Stand | Gevolg |
|---|---|---|
| Staan de oude pagina's nog in de index? | 71 oude pagina's hebben sinds **11 dec 10:41** `noindex, follow` en staan niet meer in de sitemap (site 5462ba8). De meetperiode eindigde 10 dec, dus de cijfers hierboven zijn van vóór die stap | Google haalt ze er in de komende weken uit (GOK hoe snel); dan valt het Confluence-beeld weg. Niets weghalen of omleiden: dat beslist Thijs (vriezer) |
| Waar linken de oude pagina's naar? | naar elkaar, atlassian.html, support.html, Atlassian Marketplace en Atlassian-docs; geen enkele oude pagina linkt naar Click Joints (alleen de home zelf). Logo linkt naar `/`. **155 links zijn dood**: `/#guides` ("Guides" in de kop en "All guides" onderaan) wijst naar een anker dat op de nieuwe home niet bestaat | de enige pagina's die Google kent, geven geen kracht door aan Click Joints, en de bezoeker loopt dood |
| Gaat de home over Click Joints? | ja: title `Click Joints: your VRoid avatar or 3D character as a poseable 3D printed figure · Dortus`, h1 `Turn any VRoid avatar or 3D character into a poseable, 3D-printed action figure. In 3 clicks.`, meta over Click Joints, schema SoftwareApplication met 0, 19 en 49 | goed |
| Interne links van de home | 3 naar /click-joints/, 2 naar /avatar/, docs, 6 gidsen en sinds vandaag de gidsenpagina | goed |
| Sitemap en lastmod | 49 URL's, alleen Click Joints, Click Cuts en tools; lastmod 8, 9 en 11 dec | goed |
| Staan de gidsen erin? | ja, alle 14 (7 Click Joints, 6 avatar, 1 JA) | goed |
| Linkt de gidsenpagina naar alle gidsen? | **nee**: /click-joints/gids/ toont alleen de 7 Click Joints-gidsen, niet de 6 avatar-gidsen. vrm-to-stl en mmd-model-3d-print (vanochtend "onbekend bij Google") krijgen alleen links van /avatar/ en van andere avatar-gidsen | die twee zijn moeilijk te vinden voor Google |

Wat ik doe (na keuring live, c9 en c10 hieronder): op de 71 oude pagina's wordt de dode link "Guides" in de kop `Click Joints` (naar /click-joints/) en "All guides" onderaan `Click Joints guides` (naar /click-joints/gids/). Klein, geen opruimen: de pagina's blijven zoals ze zijn, alleen de dode link gaat ergens heen. En de gidsenpagina krijgt de 6 avatar-gidsen.

Voorstel aan Thijs (niet doen zonder zijn ja): over ±4 weken in Search Console kijken of de oude pagina's uit de index zijn. Staan er dan nog vertoningen op, dan kan een 301 van de drukste oude pagina's naar /click-joints/ (GOK of dat helpt; het zijn andere bezoekers).

## (a) Zoektermen: waar staan we, wie staat bovenaan, wat doen we

| # | Zoekterm | Wij (GEZIEN) | Bovenaan (GEZIEN) | Wat we doen |
|---|---|---|---|---|
| 1 | vroid 3d print | niet | pixiv-encyclopedie, VRoid Studio (App Store, Steam) | indexering /avatar/gids/vroid-vrm-to-3d-print/ (aangevraagd, wachten) |
| 2 | vrchat avatar figure | niet | BOOTH "DrawingActionFigure", itch-avatars, CGTrader | indexering /avatar/gids/vrchat-avatar-figure/ (c1, aangevraagd, wachten) |
| 3 | poseable action figure blender | Digital Production-artikel op 12 | TurboSquid (3 rigged action figures), 80.lv | DP-citaat inzetten (nr 1); 80.lv tippen (nr 8) |
| 4 | ball joint blender addon | **Superhive Pro 2 en 6, DP 3 en 5** | Superhive Ultimate Ball Rigger (geen print-tool) | Superhive is onze etalage in zoekmachines: tekst staat goed, alleen tag (nr 6) |
| 5 | print my avatar 3d figure | niet | MyMiniFactory, Adafruit (AI-figuur), MakerWorld, Tripo-blog | indexering /avatar/ (c1, aangevraagd, wachten) |
| 6 | vtuber figure 3d print | niet | CGTrader fan-figuren (Gawr Gura enz.), BOOTH | indexering /avatar/gids/vtuber-model-3d-print/ (c1, aangevraagd, wachten) |
| 7 | mixamo to 3d print | niet | Adobe-forum (vraag zonder goed antwoord), Mixamo-help | indexering /click-joints/gids/mixamo-character-3d-print/ (c1, aangevraagd, wachten); daar is het antwoord dat het forum mist |
| 8 | vrm to stl 3d print figure | niet | Tripo "Free VRM to STL Converter" (10 talen) | indexering /avatar/gids/vrm-to-stl/ (c1, aangevraagd, wachten) |
| 9 | make articulated figure from 3d model blender | **DP 3 en 4, Superhive Pro 7** | Instructables, Harvard-paper | geen extra werk |
| 10 | meshy model to poseable figure 3d print | niet | Meshy zelf: tutorial "3d printed action figures" met gewrichten in hun eigen app | concurrent; indexering /click-joints/gids/ai-3d-model-poseable/ (c1, aangevraagd, wachten) |
| 11 | turn my character into an action figure 3d print | niet | Meshy-tutorial, Yahoo/AOL (ChatGPT-figuur), Hasbro Selfie | idem; droomtekst "your own character" past precies op deze zoeker |
| 12 | action figure joint generator blender | **DP 1 en 2, Superhive Pro 3** | (wij) | geen extra werk |
| 13 | bjd ball jointed doll blender 3d print | niet | CGTrader BJD-modellen, Buy Me a Coffee-blog | niet op inzetten tot v1.3 (elastiek, besluit keuring 11 dec) |
| 14 | 3d print my vrchat avatar | niet | Google Docs-gids, itch-posts, CGTrader | indexering /avatar/gids/vrchat-avatar-3d-print/ (c1, aangevraagd, wachten) |
| 15 | click joints blender | **DP 1 en 2, Superhive 3 en 4** | (wij) | dortus.com en extensions.blender.org staan er niet bij: indexering (c1, aangevraagd, wachten) |
| 16 | dortus click joints | **DP 1 en 2**; dortus.com niet | (wij via DP) | idem |
| 17 | VRoid フィギュア | niet | AV Watch, ITmedia (pixivFACTORY-printdienst uit 2021) | indexering /ja/avatar/gids/vroid-figure-3d-print/ (c1, aangevraagd, wachten) |
| 18 | アバター 3Dプリント | niet | Tripo-blog JA, CGWORLD (VRChat-avatar als figuur) | idem |
| 19 | 可動フィギュア Blender | niet | TurboSquid JA, ascii.jp, 80.lv: **geen tool** | lege plek: titel /ja/avatar/ met 球体関節 (c4) en Japanse gids (nr 7) |
| 20 | 球体関節 Blender アドオン | **DP 7** (Engels artikel) | Blender-handleiding, BOOTH Rig Mechanist: **geen tool** | idem |
| 21 | VRoid 3Dプリント 可動 | niet | kai-you, MoguraVR, pixiv (oude printdienst) | idem |
| 22 | VTuber 自作 フィギュア 3Dプリント | niet | AV Watch, coconala (op maat), CGWORLD | idem |

Wat opvalt (GEZIEN, bronnen in de tabel): op 7 van de 22 staat iets van ons, en altijd via Digital Production of Superhive, nooit via dortus.com, BOOTH of itch. Bij Bing/DuckDuckGo stond dortus.com op 8 dec wel op 5 voor "articulated figure blender 3d print" (`commercie/vindbaar/2026-12-08-site-en-booth.md`), dus dortus.com is niet overal onzichtbaar. Meshy biedt sinds kort zelf gewrichten in hun app (DERDEN, https://www.meshy.ai/tutorials/3d-printed-action-figures): onze AI-gids moet het verschil laten zien (eigen rig, scharnier met eindstop, testje vooraf), niet ontkennen dat het bestaat.

## (b) Winkels: wat er nog ontbreekt, klaar om te plakken

Na de kaarten van 10 en 11 dec staan titels en openingen goed: alle Pro-pagina's openen met de droom ("Your character. On your desk. In your hand." / 「あなたのキャラクターが、机の上に立つ。」, GEZIEN in `meters/winkeltekst/` 12 dec 01:34). We staan 1 op bijna elk Engels woord op itch en Superhive (`meters/zoekplek.md`). Titels die plek 1 geven raak ik niet aan. Wat overblijft:

### b1. Superhive Click Joints Pro (tags, mag zonder keuring)
Nu 12 tags (het maximum, GEZIEN): `3d-printing, action-figure, articulated, articulated-figure, ball-joint, hinge, joint-generator, joints, mixamo, poseable, vrchat-avatar, vroid`.
Nr 1 op "Mixamo 3D print", Pose to Print, heeft `vrm` en `stl` (GEZIEN 10 dec). "articulated" staat al in de titel, dus die tag is dubbel.
| Veld | Nieuw |
|---|---|
| Tag eruit | `articulated` |
| Tag erin | `vrm` |
Titel en tekst niet aanraken. Terugval: geeft `vrm` na 2 dagen geen plek op "vrm" of "vroid 3d print", dan `articulated` terug. Concurrenten die nieuw opvallen: JointLab ($30, early access) en ARTICULATOR staan ook in de zoekmachine op "ball joint blender addon" (GEZIEN).

### b2. itch Click Joints (gratis): korte tekst (besluit Thijs 12 dec: "één klik" is Pro, gratis is "één gewricht tegelijk in je eigen sculpt")
| Veld | Nu (GEZIEN 12 dec 01:34) | Nieuw (114 tekens, max 120) |
|---|---|---|
| Korte tekst | `Click where it should bend: a printable ball joint that fits, with the bend range in degrees` | `Free: one 3D-printable ball joint at a time in your own sculpt. Your whole avatar as a figure in one click is Pro.` |
Titel en tags niet aanraken (geven plek 1 op "ball joint"). Terugval: zakt "ball joint" onder 2, oude tekst terug. Pro noemen mag hier: het is onze eigen winkel, niet extensions.blender.org.

### b3. BOOTH gratis Click Joints 9296940 (tags, mag zonder keuring)
Nu 25 tags, zonder één avatarwoord (GEZIEN `booth.pm/ja/items/9296940.json`). Pro heeft er 36, dus er is ruimte (GEZIEN). Erbij:
`アバター`, `VRoid`, `VRChat`, `フィギュア化`
(De gratis versie zet een gewricht in elk model, dus ook in een VRoid- of VRChat-avatar; dat klopt met de beschrijving 「あなたのアバターを、ポーズが取れるフィギュアに」.)

### b4. BOOTH VRoid-kit 9318023 (tags, mag zonder keuring)
Nu 11 tags (GEZIEN). Op BOOTH beslist ♡ (kit 4, Pro 2, gratis 2) en de kit heeft de meeste: hij is onze beste deur in Japan. Erbij:
`アバター`, `フィギュア化`, `VRoidフィギュア`, `可動`, `3Dプリンタ`

### b5. BOOTH Pro 9296907, Gumroad, Blender Extensions
Geen nieuwe wijziging. BOOTH Pro zit op 5942 van 6000 tekens en 36 tags; Gumroad Discover blijft dicht tot $100 saldo (DERDEN, https://gumroad.com/help/article/79-gumroad-discover); Blender Extensions is vandaag 10:23 geplaatst (`commercie/geplaatst.md`). Superhive-nameting op "vrchat" en "mixamo" staat al op 13 dec (`2026-12-11-vindbaar-2.md`, punt 2).

### b6. Digital Production als bewijs op de winkelpagina's (tekst, keuring nodig)
Het artikel staat in de zoekmachine boven onze eigen pagina's (GEZIEN, tabel a). Eén regel onderaan de beschrijving van Superhive, Gumroad en itch Pro, boven de prijsregel:
`Featured in Digital Production: "The Pro edition reads the rig, adds hinge stops and settles the clearance question with five small test joints." Read the article: https://digitalproduction.com/2026/12/10/click-joints-blender-3d-printed-figures/`
Het citaat is de inleiding van het artikel, letterlijk, en gaat over Pro (GEZIEN, curl 12 dec op de .md-versie). Het is een artikel, geen test door de schrijver: daarom "article", niet "review".

### b7. Overstapcode op de gratis downloadpagina's (tekst, keuring nodig)
Nu: op Gumroad click-joints-free en itch click-joints staat de code FREE2PRO **nergens** (GEZIEN, curl 12 dec; op itch staat hij alleen in een devlog). De code is geldig: 25% op Pro, alle varianten, tot en met 17 dec 23:59 PST (`commercie/geplaatst.md` 10 dec 22:24; curl 12 dec: `"valid":true,"code":"FREE2PRO"`). Een gratis gebruiker heeft de add-on al open: dat is de warmste koper die we hebben.
Blok bovenaan de beschrijving, boven de eerste zin, op beide pagina's. Alleen de utm verschilt.

Gumroad click-joints-free:
```
Your own avatar as a figure on your desk, in one click: that is Click Joints Pro. It reads your VRoid, VRChat or Mixamo rig and gives the whole figure hinges and ball joints to 3D print. This free version does one joint at a time, in your own sculpt.
Got the free version? 25% off Pro with code FREE2PRO, until December 17: https://duinhouwer8.gumroad.com/l/click-joints-pro/FREE2PRO?utm_source=gumroad-free-code
```
itch click-joints: hetzelfde blok, link `https://duinhouwer8.gumroad.com/l/click-joints-pro/FREE2PRO?utm_source=itch-free-code`.
Elke bewering staat al op de gekeurde Pro-pagina's (rig lezen, scharnier bij elleboog en knie, kogel bij schouder en nek, "Pro does your whole rigged figure in one click" op Gumroad gratis, GEZIEN). Op 18 dec de tweede regel weghalen (code verlopen); de eerste regel blijft.

## (c) dortus.com: fouten en oplossing

Wat goed is (GEZIEN, curl 12 dec): robots.txt `Allow: /` met sitemap; sitemap 49 URL's, alle Click Joints-pagina's en gidsen erin; elke pagina 200, eigen title (43 tot 69 tekens) en description (138 tot 157), één h1, canonical naar zichzelf, og-beeld; hreflang EN/JA goed op /avatar/, /avatar/free-kit/ en de VRoid-gids; schema SoftwareApplication met Offer op home, /click-joints/ en /avatar/, HowTo op de gidsen, TechArticle op docs; HTML 6 tot 50 kB, antwoord in 0,04 tot 0,5 s; alle img met alt; video's met poster en preload none of metadata.

| # | Fout (GEZIEN) | Gevolg | Oplossing | Wie |
|---|---|---|---|---|
| c1 | Niet geïndexeerd: 0 pagina's in de WebSearch-index; Google "Gevonden, niet geïndexeerd" | niemand vindt dortus.com op een koperwoord | Sitemap en indexering van de hoofdpagina's en gidsen deed de hoofdchat al op 11 en 12 dec (`commercie/geplaatst.md`). Open: indexering van de hub /click-joints/gids/ (na c5) en Bing Webmaster Tools via "import uit Search Console" | hoofdchat |
| c2 | /click-joints/ og:title is nog de oude techniekzin `Click Joints for Blender: see how far it bends, before you print`, og:description begint met "Making an articulated action figure?" | wie de link deelt (Discord, X, Reddit) ziet techniek in plaats van de droom | og:title `Your character as a poseable figure on your desk · Click Joints`; og:description gelijk aan de meta description | maker, live na keuring |
| c3 | /click-joints/ schema noemt Pro $19 maar niet Studio $49 (home wel) | Google kent de Studio-prijs van deze pagina niet | Offer `Click Joints Pro, Studio (commercial licence)`, 49 USD, zelfde url als op home | maker |
| c4 | /ja/avatar/ title mist 球体関節, het woord dat Japanse kopers tikken (BOOTH-top op 「球体関節」, meting 11 dec) | lege Japanse plek (tabel a, 19 tot 22) blijft leeg | title `VRoid・VRMアバターを3Dプリントの可動フィギュアに（球体関節）｜Click Joints Pro Blenderアドオン` | maker |
| c5 | Geen link van home of /click-joints/ naar de gidsenpagina /click-joints/gids/ (wel naar losse gidsen) | de hub met 14 gidsen krijgt geen interne kracht | link `All guides` achter de gidsenregel op home en /click-joints/ | maker |
| c6 | Geen enkel extern bewijs op /click-joints/; het DP-artikel linkt naar ons, wij niet terug | koper ziet niet dat een vakblad het besprak | regel `Featured in Digital Production` met het citaat uit b6 en link | maker, na keuring |
| c7 | /ja/click-joints/ en /ja/ geven 404 | Japanse koper van de add-on komt op /ja/avatar/ uit (ok), maar /ja/ zelf is dood | niet bouwen nu; /ja/avatar/ is de Japanse landing. Zie top 10 nr 8 | later |
| c8 | 71 oude Confluence/Jira-pagina's trekken alle Google-vertoningen (Search Console 13 nov tot 10 dec) | Google ziet dortus.com als Confluence-site | staan sinds 11 dec op noindex en uit de sitemap; afwachten. Weghalen of 301 alleen na een ja van Thijs (punt 0) | Thijs |
| c9 | 155 dode links `/#guides` op de oude pagina's; geen enkele oude pagina linkt naar Click Joints (alleen de home zelf) | de pagina's die Google kent, geven geen kracht door aan Click Joints | kop `Guides` wordt `<a href="/click-joints/">Click Joints</a>`, voet `All guides` wordt `<a href="/click-joints/gids/">Click Joints guides</a>` (77 bestanden: 71 in de root met 404.html, 5 in de/ (Duitse 'Anleitungen' ook naar Click Joints), docs/askspace) | maker, na keuring |
| c10 | /click-joints/gids/ mist de 6 avatar-gidsen | vrm-to-stl en mmd-model-3d-print zijn moeilijk te vinden ("onbekend bij Google") | 6 regels erbij met de titel en de eerste zin uit de meta description van elke gids, boven de Meshy-gids | maker, na keuring |

## (d) Top 10 op verwacht effect op verkoop

| # | Wat | Wie | Maat | Bron |
|---|---|---|---|---|
| 1 | **Overstapcode FREE2PRO met droomregel op Gumroad- en itch-gratis (b7)**: de warmste kopers, en de code loopt af op 17 dec | hoofdchat, vandaag | verkopen met code FREE2PRO per utm_source | GEZIEN (code geldig, staat er niet); effect GOK |
| 2 | **Confluence-beeld weg (punt 0, c8 tot c10)**: dode links op 71 oude pagina's naar Click Joints, gidsenpagina compleet, daarna indexering aanvragen voor /click-joints/gids/, /avatar/gids/vrm-to-stl/ en /avatar/gids/mmd-model-3d-print/ en Bing Webmaster Tools importeren | maker (site), hoofdchat (Search Console) | vertoningen op Click Joints-pagina's in Search Console | GEZIEN (stand); effect GOK |
| 3 | **Digital Production-citaat op Superhive, Gumroad en itch Pro (b6)**; op dortus.com al live (c6) | hoofdchat | verkopen per utm_source | GEZIEN dat het artikel bovenaan staat; effect GOK |
| 4 | **dortus.com fixes c2 tot c5** (og droom, Studio in schema, 球体関節 in JA-title, link naar gidsen) | maker, live 12 dec | og-beeld en tekst bij delen; Search Console | GEZIEN (live, curl) |
| 5 | **BOOTH-tags gratis en kit (b3, b4)**: de kit heeft de meeste ♡ en is onze beste deur in Japan | hoofdchat | plek op 「VRoid フィギュア」 en 「アバター 3Dプリント」 in BOOTH-zoek | GEZIEN (tags, ♡); effect GOK |
| 6 | **itch gratis korte tekst (b2)**: gratis is één gewricht tegelijk, de hele avatar in één klik is Pro | hoofdchat | kliks gratis naar Pro (utm) | GEZIEN (oude tekst); effect GOK |
| 7 | **Meshy-kopers opvangen**: Meshy toont zelf gewrichten (DERDEN, meshy.ai/tutorials/3d-printed-action-figures). Onze AI-gids krijgt bovenaan één regel wat Pro anders doet (scharnier met eindstop, uit je eigen rig, testje vooraf), zonder Meshy af te kraken | maker, volgende run, keuren | kliks AI-gids naar Pro | DERDEN (Meshy); effect GOK |
| 8 | **Japanse lege plek**: een Japanse gids 「Blenderで球体関節の可動フィギュアを作る」 (niemand staat er, tabel a 19 tot 22) | maker, aparte run, keuren | Search Console JA-vertoningen | GEZIEN (lege plek); effect GOK |
| 9 | **Vakbladen tippen met de perskit** (/click-joints/press/): 80.lv en BlenderNation staan op "poseable action figure blender"; CG Channel schrijft over Blender-tools | hoofdchat (naar buiten onder naam Thijs) | links naar dortus.com, verkopen per utm_source | GEZIEN (zij staan in de uitslagen); of ze schrijven GOK |
| 10 | **Superhive: tag `articulated` naar `vrm` (b1) en nameten op 13 dec** ("vrchat", "mixamo", `2026-12-11-vindbaar-2.md` punt 2) | hoofdchat | plek in Superhive-zoek | GEZIEN (nu niet gevonden); effect GOK |

Geen v1.3-functies, geen AI in titels, nergens dat wij printten of dat het klikt, geen Pro-reclame in de add-on op extensions.blender.org.

## Bronnen zoekmachine (GEZIEN 12 dec via WebSearch)
- https://digitalproduction.com/2026/12/10/click-joints-blender-3d-printed-figures/
- https://superhivemarket.com/products/click-joints-pro
- https://www.meshy.ai/tutorials/3d-printed-action-figures
- https://www.tripo3d.ai/3d-tools/convert/vrm/to/stl
- https://superhivemarket.com/products/jointlab-
- https://superhivemarket.com/products/articulator---easy-figure-joint-generator
- https://community.adobe.com/t5/mixamo-discussions/downloading-a-frame-as-an-obj-file/td-p/11838833
- https://booth.pm/en/items/6719403
- https://www.cgtrader.com/3d-print-models/games-toys/toy/inugami-vtuber
- https://ascii.jp/elem/000/004/427/4427351/
- https://cgworld.jp/special-feature/202603-mimaki-tenju.html
