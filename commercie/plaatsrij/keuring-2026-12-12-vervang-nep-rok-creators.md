# Keuring creator-kit zonder nep-rok, 2026-12-12 20:43, Daan
Wat ik keurde: ongepushte wijziging in dortus-site, click-joints/creators/ (index.html, 4 mp4 weg, 4 nieuwe of vervangen stills 9x16 en 1x1, 2 vervangen 16x9, 4 posters, zip). Bekeken met Read: alle 6 stills en 2 posters; oud live naast elkaar (blad_click-joints_creators_click-joints-clip-en-9x16.jpg in dortus-uitgaven/concurrentie/2026-12-12/nep-rok/live/).
Akkoord: ja als eerlijkheidsfix

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | De vier mp4's zijn weg (git status: D). Geen verwijzing meer in de site naar click-joints-clip-*: grep over dortus-site geeft niets. Ook in dortus-hq alleen nog de nep-rok-check als logregel. | feit | hoog | |
| A2 | Alle zes stills tonen dezelfde render: rok met dikte en plooien zoals de hero van /click-joints/, niet de donkere platte rok uit de oude clips. | feit (gezien) | hoog | |
| A3 | Label "Render" (en) en "レンダー" (ja) linksonder zichtbaar in alle 6 stills en in de posters. | feit | hoog | |
| A4 | Figuur heel in alle formaten: hoofd tot schoenen in beeld, niets afgesneden. In 9x16 staat "No Blender experience needed" vlak boven het haar (ca. 30 px), raakt het niet. | feit | hoog | |
| A5 | Japanse tekst zonder tofu: あなたのアバターを、その手に。, Blender未経験でもOK, レンダー, in 9x16, 1x1 en 16x9 netjes. | feit | hoog | |
| A6 | Maten kloppen met html: 9x16 1080x1920, 1x1 1200x1200, 16x9 1920x1080 (PIL). Zip bevat precies de zes stills (1,8 MB, zoals de link zegt). | feit | hoog | |
| A7 | Alt-teksten kloppen: "hands on hips, on a cutting mat" klopt met het beeld; ja-alt noemt de juiste kop. | feit | hoog | |
| A8 | De pagina blijft logisch: titel, meta, og, lede ("Pick an image"), kop "2. Pick an image", dan "Or a wide image", posttitel "Short, for TikTok, Reels or Shorts" en 短め（TikTok・リールに）. Geen "clip", "8 seconds" of "waves, walks" meer. | feit | hoog | |
| A9 | De vier posters (poster-*.jpg) zijn vervangen maar worden nergens meer gebruikt (geen video meer, grep vindt geen verwijzing). Onschuldig, wel dode bestanden. | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Niets wat print of test suggereert: "Blender renders, not photos of prints", "Render, not a print" in de posttekst, label op elk beeld. De woorden "the real printable parts" zijn waar (render uit Pro 1.2.25 van de delen zelf) en beweren geen print. | feit | hoog | regel 5 |
| B2 | Geen AI-beeld, geen persoonsgegevens nieuw toegevoegd (thijs@dortus.com stond er al, is het zakelijke adres). | feit | hoog | regel 2, 5 |
| B3 | "No Blender experience needed" mag volgens het masterplan. | feit | hoog | CLAUDE.md |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Een creator die "pick a clip" verwachtte krijgt nu stills; voor TikTok en Reels is een still zwakker dan een clip. Eerlijk nu, maar het kit verliest kracht. | Zodra een eerlijke clip kan (delen met dikte, Thijs beslist), terug als stap 2. | groot |
| C2 | Alle zes beelden tonen dezelfde pose en dezelfde scène. Een creator die twee keer post heeft niets nieuws. | Later een tweede pose of de losse delen op de snijmat als tweede set. | midden |
| C3 | Stap 2 heeft geen downloadlink voor alles; de zip staat pas onder "Or a wide image". | Zip-link ook in stap 2 zetten. | klein |
| C4 | 映像はBlenderのレンダリングです in ja-1: 映像 klinkt naar video. | 画像 of "※画像はBlenderのレンダリングです". | klein |

## Deel C: is het goed genoeg?
Blinde test: deze render is als hero en winkelbeeld al door de blinde test en keuring gegaan (keuring-2026-12-12-vervang-nep-rok-hero.md en -winkels.md). Deze pagina is geen eerste beeld in een winkel maar een downloadkit voor affiliates; ik keur hem als eerlijkheidsfix, net als de hero.
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit? | 7 | Mooie warme desk-scène, sterke kop, goed leesbaar in alle formaten. Maar de figuur is facetachtig (lowpoly-vlakken op vest en benen) en de gewrichten zie je nauwelijks; de oude clip liet 9 joints en beweging zien. |
| Zou ik het posten als creator? | 7 | Ja voor X en Bluesky; voor TikTok liever een clip. |
| Zou Thijs er trots op zijn? | 8 | Eerlijk: wat je ziet zit in de delen. Dat was het doel. |
Cijfers onder 8 betekenen normaal nee; ik geef ja als eerlijkheidsfix, omdat de oude live clips een rok tonen die niet in de printbare delen zit. Het nieuwe is beter dan wat nu live staat, en er gaat niets mis aan eerlijkheid.

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later)
- K1: posters (poster-*.jpg) weghalen of laten staan; ze worden niet meer gebruikt (opmaak_creators.py maakt ze nog).
- K2: in ja-1 映像 vervangen door 画像.
- K3: zip-link ook in stap 2.
- K4: `<figure lang="ja">` maakt ook de Engelse figcaption ("Japanese, 9:16.") en dimensie Japans; lang="ja" liever alleen op de img.
- K5: id="clips" en clips-title mogen blijven (ankers), maar heten nu verkeerd; alleen hernoemen als niets naar #clips linkt.
- K6: een eerlijke clip of tweede pose zodra het kan (C1, C2).
