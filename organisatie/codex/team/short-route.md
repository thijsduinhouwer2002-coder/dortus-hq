# SHORT-ROUTE: van YouTube-Short naar Click Joints Pro, wat is meetbaar

Claude, 17 dec 2026 13:27 NL. Alles met curl gelezen. Niets aan site, meter of winkel veranderd, geen testorder. De meetpatch van Codex (`organisatie/codex/utm-herstel-2026-12-17/`) is nog NIET live: site HEAD daar 2a66c08. Hieronder steeds "nu live" en "na de patch".

## Kern

1. **Nu live is een verkoop uit een Short in Gumroad niet aan die Short toe te wijzen.** Gumroad koppelt een verkoop alleen aan een UTM als utm_source, utm_medium en utm_campaign alle drie op de Gumroad-pagina binnenkomen. De koppeling vraagt ook een cookie en een aankoop binnen 7 dagen in dezelfde browser. Op geen enkele Short-route komen nu alle drie aan.
2. **Na de patch werkt de route /yt/?utm_source=shorts-clip-MMDD wel.** Dan komt `utm_source=shorts-clip-MMDD`, `utm_medium=short` en `utm_campaign=sample_joint` aan. Dat is per Short te onderscheiden, mits elke Short een eigen utm_source heeft.
3. **Nieuwe fout, los van de patch:** de gekeurde Codex-Shorts (kaart `commercie/plaatsrij/2026-12-17-shorts-codex-vroid.md`) linken direct naar Gumroad met `utm_source=yt-short&utm_campaign=vroid-neck` (en `vroid-explode`), **zonder utm_medium**. Gumroad telt die dus niet. Keuring B4 ("goed te meten") klopt daarom niet. Herstel: voeg `&utm_medium=short` toe voordat Roep ze inplant. Voor TikTok (`utm_source=tiktok-short`) ook medium en campaign toevoegen.

## Stap voor stap

Bronnen Gumroad (DERDEN, broncode main op 17 dec, kan afwijken van productie):
[utm_link_tracking.rb](https://github.com/antiwork/gumroad/blob/main/app/controllers/concerns/utm_link_tracking.rb) (alle drie verplicht, plus cookie `_gumroad_guid`),
[utm_link_visit_recorder.rb](https://github.com/antiwork/gumroad/blob/main/app/services/utm_link_visit_recorder.rb) (de UTM-link wordt vanzelf aangemaakt, je hoeft hem niet eerst in Gumroad te maken),
[utm_link_sale_attribution_job.rb](https://github.com/antiwork/gumroad/blob/main/app/sidekiq/utm_link_sale_attribution_job.rb) (7 dagen, zelfde browser, bij een productpagina-link alleen dat product),
[purchase.rb](https://github.com/antiwork/gumroad/blob/main/app/models/purchase.rb) (utm_source/medium/campaign/content in API v2 en CSV komen uit die UTM-link; "referrer" toont alleen een domein),
[sales_controller.rb](https://github.com/antiwork/gumroad/blob/main/app/controllers/api/v2/sales_controller.rb) (/v2/sales geeft version 2, dus met utm-velden).

| # | Stap | Wat overleeft (GEZIEN) | Meetbaar? |
|---|---|---|---|
| 1 | Short-tekst, geplande clips (plaatsrij 2026-12-14-clips-week r.45): `https://dortus.com/yt/?utm_source=shorts-clip-MMDD` | alleen utm_source | Kijkers en kliks: ja, in YouTube Studio (YouTube-eigen, niet in onze meter). Op YouTube telt alleen het eigen klikcijfer van YouTube. |
| 1b | Codex-Shorts (kaart 17 dec): direct `gumroad.com/l/click-joints-pro?utm_source=yt-short&utm_campaign=vroid-neck` | source en campaign, **geen medium** | **Nee** in Gumroad (medium ontbreekt). Wel referrer, zie stap 6. |
| 2 | YouTube-kanaal @Dortusapps: link "Click Joints Pro" | `https://dortus.com/yt/` via youtube.com/redirect, **geen utm**. In de beschrijving staat ook `https://dortus.com` zonder utm. | Bezoek: alleen als "geen utm" in Amami, niet te scheiden van overtypen. Nu live in Gumroad: nee (zie stap 4). |
| 3 | dortus.com/yt/?utm_source=shorts-clip-1217 (HTTP 200, geen redirect) | utm_source in de adresbalk | **Ja**: Amami telt bezoek per utm_source, `meters/bronnen.py` zet het in `bronnen.md` (alleen met AMAMI_API_KEY in de workflow; Amami bewaart 7 dagen). |
| 4 | Pro-knop op /yt/ (2 knoppen, event `koop-gumroad-pro`, plek boven/onder) | Live HTML: `option=…&utm_source=youtube&utm_medium=short&utm_content=pagina` of `kassa`, **geen campaign**. Live `utm-door.js` met binnenkomst `utm_source=shorts-clip-1217` maakt er van: `source=shorts-clip-1217`, **medium weg, campaign weg**, content=pagina/kassa. Zonder utm bij binnenkomst: youtube/short/(geen campaign). | Klik: ja, per knop en plek in Amami (`bronnen.py`), maar **niet per Short** (de meter splitst kliks niet op utm_source). Doorgifte naar Gumroad: **nee, nu live** (nooit drie velden). |
| 4 na patch | zelfde, met `site-kandidaat/yt/index.html` + `site-kandidaat/utm-door.js` (zelf nagebootst in node op de echte HTML) | binnenkomst shorts-clip-1217: `shorts-clip-1217 / short / sample_joint`, content pagina of kassa. Zonder utm: `youtube / short / sample_joint`. | **Ja**, alle drie. |
| 5 | dortus.com/tt (301 naar /tt/, 200) | Zonder utm: Pro-knoppen `tiktok / landing / top` of `onder`: alle drie, dus telbaar als "tiktok", niet per clip. Met `?utm_source=tt-clip-1217` live: `tt-clip-1217 / geen / geen` (dus **niet** telbaar); na patch `tt-clip-1217 / landing / top`. | Nu: alleen "tiktok" als geheel. Na patch: per clip, als de bezoeker via de vastgepinde reactie met utm komt. In TikTok zelf is de link niet klikbaar, dus wie overtypt komt zonder utm binnen. |
| 6 | Gumroad productpagina (curl met alle drie: HTTP 200, geen redirect, parameters blijven staan, cookie `_gumroad_guid` wordt gezet) | alles wat aankomt | Met alle drie plus cookie: Gumroad maakt vanzelf een UTM-link en koppelt een aankoop binnen 7 dagen. Dan toont /v2/sales en de CSV `utm_source`, `utm_medium`, `utm_campaign`, `utm_content`. `meet.py` en `bronnen.py` lezen alleen `utm_source`. Zonder alle drie blijft de utm leeg ("(geen utm)" in `meet.py`). In /customers en Analytics blijft dan alleen de referrer over: "dortus.com" voor alles via /yt/ of /tt/, "youtube.com" bij de directe Codex-link. Daarmee zie je niet welke Short het was. |
| 7 | Superhive (`superhivemarket.com/products/click-joints-pro`) | curl met utm: 200, utm blijft in het adres. Geen link vanaf /yt/, /tt/ of het kanaal (0 treffers in de HTML). | **Nee.** Wij zien daar geen bron per verkoop (`meters/LEESMIJ.md`: Superhive-links "niet meetbaar"; verkopen alleen met de hand in `verkopen-superhive.csv`). |
| 8 | BOOTH (`dortus.booth.pm/items/9296907`) | curl met utm: 200, utm blijft in het adres. Geen link vanaf /yt/, /tt/ of het kanaal. | **Nee.** Geen verkoop-API, geen bron per verkoop (`meters/LEESMIJ.md`). |

Mijn curl op Gumroad had geen cookie bij zich. Volgens de broncode legt Gumroad dan geen bezoek vast, dus de meting is niet vervuild (DERDEN, zie utm_link_tracking.rb regel `return if cookies[:_gumroad_guid].blank?`).

## Wat een betrouwbare vergelijking tussen Shorts mogelijk maakt

1. **Patch van Codex live zetten** (utm-door.js plus campaign op /yt/). Zonder dit telt geen enkele Short in Gumroad. Daarna met curl de live /yt/ en utm-door.js nakijken.
2. **Eén vast patroon per Short, alle drie de velden:** `utm_source=yt-<clipnaam-of-MMDD>` (uniek per Short), `utm_medium=short`, `utm_campaign=<thema>` (bijvoorbeeld vroid-neck). De bron moet per Short verschillen, want `meet.py` en `bronnen.py` tellen alleen op utm_source. De campagne alleen is niet genoeg: onze meter leest die niet.
3. **Direct naar Gumroad of via /yt/?** Via /yt/ geeft twee tellers (Amami-bezoek per bron plus Gumroad-verkoop per bron). Direct naar Gumroad slaat een stap over, maar dan zien wij bezoek alleen in Gumroad Analytics, niet in onze meter. Kies één route voor alle Shorts die je vergelijkt.
4. **Codex-kaart herstellen voor plaatsing:** `&utm_medium=short` toevoegen aan beide YouTube-links, en bij TikTok `utm_medium` en `utm_campaign` toevoegen.
5. **Kanaallink en kanaalbeschrijving** een eigen bron geven, bijvoorbeeld `dortus.com/yt/?utm_source=yt-kanaal`. Na de patch krijgt die dan ook short/sample_joint. Anders telt profielverkeer na de patch als `youtube`. Dat is niet fout, maar het is niet te scheiden van overtypers. Dit gaat via Roep of de hoofdchat (YouTube Studio), niet via deze agent.
6. **Gumroad-kortingscode per Short** (bijvoorbeeld SHORT1217) is de enige teller die ook werkt als iemand de link overtypt of later op een ander apparaat koopt. De UTM vraagt dezelfde browser binnen 7 dagen. Nadeel: korting kost marge, en een code kan rondgaan. GOK: alleen zinvol als er na een week utm-meting nog steeds verkopen zonder bron binnenkomen.
7. **Kliks per Short** zitten in Amami (sessie met utm_source plus event koop-gumroad-pro), maar `bronnen.py` splitst kliks niet per bron. Zonder die uitbreiding vergelijk je Shorts op bezoek (Amami) en verkoop (Gumroad), niet op klik.

Niet bewezen: dat Gumroad in productie precies doet wat de main-broncode zegt. Dat zien we pas bij de eerste echte verkoop met drie velden.
