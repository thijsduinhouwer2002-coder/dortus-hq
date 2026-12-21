# V5 Kooproute: alle Pro-ingangen naar Gumroad (rol 6 Site, ma 21 dec 2026 21:15 NL)

Vraag: komt een koper via deze link op de Gumroad Pro-pagina met een licentie gekozen, of op "Choose an option"? Niets besteld.

## Hoe gemeten (GEZIEN)
- Links: curl op alle 65 pagina's uit https://dortus.com/sitemap.xml plus https://dortus.com/yt/ (noindex), BOOTH (dortus.booth.pm/items/9296907 en 9296940, plus `booth.pm/ja/items/<id>.json` van alle 4 items) en itch (thijs-dortus.itch.io/click-joints-pro en /click-joints).
- Aankomst: losse headless Edge zonder inlog (leeg profiel, daarna gewist), iPhone-user-agent, 390 x 844, `--dump-dom`, met `utm_source=intern-v5-test`. Zonder `option`: Personal en Studio allebei niet gekozen, knop "Choose an option", geen prijs bovenaan. Met `option=<Personal>`: Personal gekozen, "$19" bovenaan, knop "I want this!". Met `option=<Studio>`: Studio gekozen, knop "I want this!", "Choose an option" 0. De keuze hangt alleen af van `option` (zie `organisatie/codex/samenwerking/groei/toets_licentiekeuze.py`).
- Optie-id's (curl, data-page van https://duinhouwer8.gumroad.com/l/click-joints-pro): Personal `1mHrvgaPRTHFGYM4QWZSCA==` ($19), Studio `Lzd8uGgbNKd3Wcu8rV1RBQ==` ($49), Supporter uitverkocht.

## Telling dortus.com (alle Gumroad Pro-links)

| Aankomst | Aantal |
|---|---|
| Personal gekozen | 60 |
| Studio gekozen | 17 |
| Geen keuze ("Choose an option") | 5 |

/click-joints/, /click-joints/docs/, /click-joints/vroid/, /avatar/ (en vroid-figure, gidsen), /ja/ en /yt/: alle links hebben al een optie. De 5 zonder:

| Pagina | Link (utm_source) | Nu | Na `pro-optie.patch` |
|---|---|---|---|
| /click-joints/merch/ | merch_page ("Click Joints Pro on Gumroad", regel "Studio and Pro licence") | geen keuze | Studio (merch-pagina gaat over verkopen) |
| /ja/click-joints/merch/ | merch_page, utm_content=ja ("Gumroad", regel 「Studio と Pro のライセンス」) | geen keuze | Studio |
| /tools/joint/ | jointtool ("Click Joints Pro for Blender") | geen keuze | Personal |
| /tools/mirror/ | mirrortool ("Click Joints Pro") | geen keuze | Personal |
| /click-joints/press/ | press-kit ("Gumroad") | geen keuze | niet aangeraakt: in de werkmap van dortus-site heeft iemand anders ongecommitte wijzigingen in dit bestand. Eigenaar: zet `option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&amp;` vóór `utm_source=press-kit` |

Patch: `organisatie/codex/team/rollen-2112/site/pro-optie.patch` (alleen `option=` toegevoegd, alle utm-velden, ankerteksten en data-umami-velden gelijk).

## Vervangtabel winkels (plaatst de hoofdchat)

Elke oude link staat 1 keer in de beschrijving (curl, 21 dec rond 21:13 NL). Alleen `option=...&` toevoegen, de rest blijft gelijk.

| # | Winkel en plek | Oud (exact) | Nieuw | Waarom |
|---|---|---|---|---|
| 1 | BOOTH Pro (items/9296907), blok 無料版・Pro・Studio, regel 「Studio は Gumroad で購入できます：」 | `https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=booth-ja-pro` | `https://duinhouwer8.gumroad.com/l/click-joints-pro?option=Lzd8uGgbNKd3Wcu8rV1RBQ%3D%3D&utm_source=booth-ja-pro` | tekst belooft Studio, nu landt de koper zonder keuze |
| 2 | BOOTH Free (items/9296940), regel 「海外カード・ドル払いの方：Gumroad（$19）」 | `https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=booth-free-cj&utm_medium=free-addon&utm_campaign=pro-link` | `https://duinhouwer8.gumroad.com/l/click-joints-pro?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&utm_source=booth-free-cj&utm_medium=free-addon&utm_campaign=pro-link` | tekst belooft $19 (Personal) |
| 3 | itch Free (thijs-dortus.itch.io/click-joints), anker "Click Joints Pro, $19" (alinea "See the difference.") | `https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=itch-free-gif&utm_medium=conversie` | `https://duinhouwer8.gumroad.com/l/click-joints-pro?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&utm_source=itch-free-gif&utm_medium=conversie` | zelfde fout als de GIF-link op Gumroad Free |
| 4 | itch Free, regel "Click Joints Pro: duinhouwer8.gumroad.com/l/click-joints-pro" | `https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=itch-free&utm_medium=conversie&utm_campaign=pro` | `https://duinhouwer8.gumroad.com/l/click-joints-pro?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&utm_source=itch-free&utm_medium=conversie&utm_campaign=pro` | Pro-link zonder keuze; Personal is de gewone Pro |

Goed, niets doen:
- itch Pro (thijs-dortus.itch.io/click-joints-pro): koop gaat via itch zelf; de enige Gumroad-link (Studio) heeft al `option=Lzd8...` (utm_content=studio).
- BOOTH Pro zelf: één variatie (¥3,000), geen keuze nodig. BOOTH Free, sample-kit en Click Cuts: één variatie.

Controle na plaatsen (curl, html-unescaped, en `\u0026` als `&` meetellen): in de HTML staat elke link even vaak als nu, dus oud van 2 naar 0 en nieuw van 0 naar 2 bij BOOTH Pro (een blok, mobiel plus desktop), oud van 3 naar 0 en nieuw van 0 naar 3 bij BOOTH Free (hoofdbeschrijving plus een JSON-blok), en oud 1 naar 0, nieuw 0 naar 1 bij elk van de twee itch-links. In de editor staat elke link 1 keer. Op itch alleen de href aanpassen, de ankertekst laten staan. BOOTH maakt pas in de browser een link van de kale URL: na plaatsen één keer op de telefoon tikken en kijken of `option=` in de adresbalk van Gumroad staat.

## Gezien, buiten deze taak
- BOOTH Free: 「Click Joints Pro（有料）はリグを読み取り、ひじとひざにはストッパー付きのヒンジ…を配置します」 zonder 「結果はモデルによって違います」 (A1).
- itch Free, GIF-alinea: "Pro: one button for all of them (all 9 joints on the VRoid sample avatar)" (A1/A3), net als op Gumroad Free.
