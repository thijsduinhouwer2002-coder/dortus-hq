# X96 · Kerstkorting eraf, zo 27 dec 2026 · generale repetitie za 26 dec, 06:42 tot 07:00 NL · niets geplaatst, niets gepusht
**Anders dan d68, in vijf regels:**
1. **`d68-m61.sh` zou morgen stoppen.** Sinds 26 dec 03:56 staat op /ja/click-joints/creators/ "2026年12月26日に確認" (datum van nakijken, geen korting). Zijn toets ziet dat als kerstzin. Gebruik `x96-kerst-eraf/site.sh`.
2. Het zijn nu **39 pagina's en 2 scripts** (was 34): drie Japanse gidsen, de vergelijkgids en /try/ kwamen erbij. Niet `git revert`; `site.patch` past op 192ba75, en past hij morgen niet meer, dan doet m61 het werk (beide wegen getest).
3. **Erbij: itch-kerstbericht** (24 dec). **Eraf: TikTok en Short Arm**: hun tekst is al schoon. Arm staat op concept en gaat vandaag dus niet vanzelf live.
4. Site kost 1 minuut (d68: 4), de livecontrole ook 1 minuut (d68: 4). GitHub had de laatste push in 78 seconden online, daarna 10 minuten bewaartijd.
5. **Om 07:24 de Gumroad-pagina eerst herladen.** Plakken in een tabblad van voor 07:01 kan de kerstzin en de automatische code terugzetten.

## 1. Volgorde per minuut (Chrome-tijden zijn GOK, de rest gemeten)
| NL | Wat | Duur | Botst met |
|---|---|---|---|
| za 21:00 | Chrome werkt? Ingelogd bij Gumroad, Superhive, YouTube Studio, itch | 5 min | |
| 06:48 | Gumroad-cijfers 22 t/m 26 dec noteren (x69 stap 1) | 4 min | wekker :56 (Codex) wil ook Chrome: overslaan |
| 06:55 | x69-controle met `terug`. Vandaag GEZIEN: alleen de kerstzin verschilt, dus het terugbestand klopt | 1 min | |
| 07:00 | `site.sh` starten op de achtergrond (deel 2). Weigert voor 06:59 | 1 min | niemand anders pusht naar de site tot 07:16 |
| 07:01 | **Gumroad Pro** (deel 3.1) | 3 min | wekker 07:03 valt hierin: eerst 3.1 afmaken |
| 07:03 | Push die `site.sh` toont, dan **Gumroad gratis** (3.2) | 2 min | |
| 07:05 | **Superhive Pro** (3.3) | 4 min | halfuurronde 07:05: die blijft van Chrome af |
| 07:09 | **itch** (3.4), dan **YouTube** (3.5) | 7 min | |
| 07:16 | `controle.py alles`: 0 resten. Later dan 07:04 gepusht? Dan pushtijd plus 12 minuten | 2 min | vroeger meten geeft oude pagina's |
| 07:24 | Nieuwe tekst en beelden Gumroad Pro (x69 stap 4 tot 7), daarna `controle.py gumroad` | 15 min | alleen als 3.1 klaar is |

Wat er precies in de wekkers van 07:01, 07:09 en 07:16 staat, vond ik in geen bestand; bovenstaande indeling past op die tijden. De korting stopt zelf: Gumroad 06:59, Superhive 26 dec 23:59 Central Time (05:59 of 06:59 NL). Bij uitloop gaat alleen 07:24 naar achteren.
## 2. Site (Git Bash)
```
X=C:/Users/thijs/Projects/dortus-hq/organisatie/codex/team/rollen-2112/x96-kerst-eraf
bash $X/site.sh                  # verse kloon, kerst weg, links en check.py, commit. Daarna de getoonde push-opdracht
python $X/controle.py alles      # 07:16, moet "0 resten (SCHOON)" zeggen. Los: live | gumroad | map MAP
```
GESTOPT of push geweigerd: opnieuw draaien, hij begint altijd bij de nieuwste site. Tot half januari `controle.py map MAP` voor elke push: oude patches kunnen de kerstregel terugbrengen.

**Waar het staat** (GEZIEN live, alle 97 adressen uit de sitemap plus 9 erbuiten; de overige pagina's in de kloon: schoon. Alle regels gaan helemaal weg, tenzij anders)
| Adres | Exacte zin | Wordt |
|---|---|---|
| /avatar/: free-kit, vroid-figure, gids/ mmd-model, vrchat-avatar-3d-print, vrchat-avatar-figure, vrm-to-stl, vroid-vrm-to-3d-print, vtuber-model · /click-joints/: vroid, gids/ action-figure-joints, ai-3d-model-poseable, articulated-figure, ball-joint, hinge-joint, make-model-poseable, mixamo-character, print-in-place-joints · /tt/ | Christmas sale: Click Joints Pro is 30% off on Gumroad through December 26. | weg |
| /, /avatar/, /click-joints/, /click-joints/docs/ | Pro Personal and Studio · 30% off on Gumroad · Dec 22–26 | weg |
| /click-joints/try/ | 30% off on Gumroad · Dec 22–26 | weg |
| /click-joints/merch/ | Christmas sale: Click Joints Studio is 30% off on Gumroad through December 26. | weg |
| /click-joints/press/ | Christmas sale: Click Joints Pro is 30% off on Gumroad, Dec 22 to Dec 26. | weg |
| /yt/ | Christmas sale: Click Joints Pro is 30% off on Gumroad and Superhive, Dec 22 to Dec 26. See it on Gumroad | weg |
| /click-joints/ de, es, fr, id, pt | Weihnachtsaktion ... · Oferta de Navidad ... · Offre de Noël ... · Promo Natal ... · Promoção de Natal ... | kerstzin weg, "gewone prijs 19" blijft |
| /ja/avatar/, /ja/avatar/gids/ avatar-figure-cost en vrm-to-stl, /ja/click-joints/gids/ball-joint | 、12月26日までは30%オフの$13.30 | `$19` |
| /ko/avatar/ · /zh-hans/avatar/ · /zh-hant/avatar/ | 크리스마스 할인: ... 30% 할인합니다. · 圣诞特惠：... 7 折优惠 ... · 聖誕特惠：... 7 折優惠 ... | weg |
| /ko/click-joints/ | $13.30 en $34.30 op vier knoppen, een link en twee prijzen; 12월 26일까지. 정가 $19. (en $49.) | `$19`, `$49`, zinnen weg |
| /sale-2212.js, /ko/click-joints/sale-ko.js | zetten 13.30 en 34.30 in beeld tot 06:59 | bestanden weg |

JSON-LD noemt nergens een kerstprijs (19, 49 en 27 blijven). Geen doorgestreepte prijzen in de code. `vroid-neck-pro-xmas.mp4` staat op de site, geen pagina gebruikt hem.

## 3. Alleen in Chrome
1. **Gumroad Pro** (/l/click-joints-pro): Pricing > "Automatically apply discount code" **uit**, code laten bestaan. Description: `30% off Personal and Studio through December 26. Already applied at checkout.` weg, Save. Controle: `controle.py gumroad` toont Personal 1900, Studio 4900, code `False`. De $13.30 op het profiel en onder de andere zeven producten verdwijnt dan ook (die komt van de code).
2. **Gumroad gratis** (/l/click-joints-free): onder "See Click Joints Pro" `Pro is 30% off through December 26. Already applied at checkout.` weg, belastingzin blijft. Zelfde controle. De andere Gumroad-teksten zijn schoon (GEZIEN).
3. **Superhive Pro**: eerst uitgelogd: Personal $19, Studio $49. Nog korting? Campagne 2151 op inactief. Eerste regel `30% off Personal and Studio through December 26.` weg. Ctrl+F op `30%`, `December` en `13.30` in tekst, FAQ en docs: 0. Niet met curl.
4. **itch**, devlog 1904450 (Edit post): laatste alinea met link weg: `Click Joints Pro is 30% off on Gumroad, Personal and Studio. No code needed. The sale ends December 26.` "Over Christmas" mag blijven. Controle: `curl -sL https://thijs-dortus.itch.io/click-joints/devlog/1904450/bend-our-robot-then-check-your-own-vroid-character | grep -c "30% off"` geeft 0. Andere itch-pagina's: schoon (GEZIEN).
5. **YouTube Studio**, teksten in d68 deel 3 punt 4: Short **auF7GxdMjmw** (kortingszin), Short **k4GDnbR9Yxs** (zin 1, plus beeld vanaf 12,1 s), **communitybericht** ` (30% off through Dec 26)`. Controle in een venster zonder inlog. De vervangzin voor k4GDnbR9Yxs over de afgelopen actie is **nog niet gekeurd: vandaag doen**.
6. **Metricool** (koppeling, kan vandaag al): twee concepten hebben de zin nog: Schaal (-695013350354825846) en de lange VRoid-film (-4557936330444747331). Vervangtekst in d68 deel 2. De rest van de planning tot 15 feb is schoon (GEZIEN).
7. **BOOTH Pro 9296907: niet aanraken voor 29 dec.** Volgens ons logboek ¥3,000, nooit een kerstkorting of kerstzin geplaatst. Niet opgevraagd. Niets te doen.

## 4. Getest en niet getest
GEZIEN: `site.sh` op verse kloon van GitHub (192ba75): 41 bestanden, 0 resten, 191 pagina's zonder nieuwe linkfout, check.py goed, 62 seconden. Ook met een nagemaakte latere wijziging en een extra kerstpagina: 0 resten. Tegenproef: `controle.py` vindt nu 216 resten live, 25 op Gumroad.
Niet getest: de push, alles in Chrome, Superhive en YouTube zelf. Mails in de map Gepland niet bekeken: zoek daar vandaag op `30%`.
