# VRoid-figuurpagina: afgekeken (di 15 dec 2026, 16:58 tot 17:05 NL)

Doel: Google-verkeer op "vroid figure", "vroid 3d print", "vroid avatar figure", "print my vroid avatar", 「VRoid フィギュア」「VRoid 3Dプリント」「可動フィギュア」. Alles met curl gelezen, behalve waar staat dat het een zoekmachine was (WebSearch, DERDEN).

## Wat er bovenaan staat en wat ze beantwoorden
| Pagina | title / h1 | Beantwoordt | Ontbreekt (en wij hebben het) |
|---|---|---|---|
| pixivFACTORY VRoid (factory.pixiv.net/vroid) | stuurt door naar `/archive/vroid`, title "pixivFACTORY"; in de JS van de archiefpagina staat "終了しました" (GEZIEN 15 dec, curl) | niets meer: de dienst is gestopt | alles; wie nu zoekt vindt een dode dienst |
| cgworld.jp/news/service/2102-pixivfactoryvroid.html | 「pixivFACTORY」が「VRoid Studio」と連携、3Dキャラクターの3Dプリントサービスを提供開始 (2021/02/24) | hoe het werkte (pose in VRoid Studio, FVP-bestand uploaden), maten 10, 12, 15 cm, prijzen ¥9.900, ¥15.940, ¥21.780, ca. 10 werkdagen | geen beweegbare figuur, geen eigen printer, geen nu-oplossing |
| kai-you.net/article/79577 | 「3Dプリントも新時代へ 知識なしでもフィギュアがつくれる爆速サービス」 | droom eerst ("eigen figuur zonder kennis"), dezelfde prijzen; rest achter betaalmuur | zelfde gat: 2021, dienst gestopt |
| moguravr.com/?p=140633 | 「VRoid Studio」アプデでキャラクターを3Dプリントできる機能追加 | VRoid Studio-update met **fullcolor**-printexport voor pixivFACTORY | idem; belangrijk voor ons: pixivFACTORY was in kleur, wij printen in één kleur (eerlijk zeggen) |
| dic.pixiv.net/a/VRoid | 403 met curl, niet gelezen | (WebSearch: woordenboekpagina over VRoid) | |
| SoraNews24 | zoekpagina geeft "Loading..." (JS), artikel niet gevonden met curl | | |
| eldritchfoundry.com (geslaagde "eigen figuur"-landing, miniaturen) | "Eldritch Foundry Custom Miniatures I 3D Character Creator" | droom ("come to life"), één grote knop "Create your character", **"Print at home or have us do it for you"**, prijstabel met vanaf-prijzen ($25 tot $55, STL $5), staff picks als bewijs | geen beweegbare figuur; ons gat is "moves" |
| heroforge.com, twinkind.com, cgtrader | Cloudflare 403 of 301-lus, niet gelezen | | |

Patroon bij wie verkoopt (Eldritch, kai-you): droom in de kop, één knop, twee wegen ("zelf printen of wij doen het"), prijs zichtbaar, bewijs met beelden. Vragen die de oude pixivFACTORY-artikelen beantwoorden en die zoekers dus hebben: hoe groot, wat kost het, hoe lang, heb ik kennis nodig, mag ik dit printen.

## Wat al op dortus.com staat (niets dubbel maken)
- `/avatar/`: productlanding "Your VRoid avatar, as a poseable figure on your desk"; geen woord "VRoid figure" in title, geen pixivFACTORY, geen FAQ.
- `/avatar/gids/vroid-vrm-to-3d-print/` (EN) en `/ja/avatar/gids/vroid-figure-3d-print/` (JA): stappengids Blender, statue of poseable.
- `/click-joints/vroid/` en `/ja/click-joints/vroid/`: "geen 3D-model? begin in VRoid Studio".
- `/ja/avatar/gids/vroid-figure-after-pixivfactory/`: **doet in het Japans al bijna precies dit** (VRoidフィギュア, pixivFACTORY gestopt, droom, kit, Pro), maar mist 3Dプリント en 可動フィギュア in de title, heeft geen Engelse tegenhanger (hreflang alleen ja) en geen FAQ.

## Besluit
- **Japans: bestaande pagina verbeteren, geen nieuwe.** Een tweede JA-pagina op hetzelfde woord zou met de eerste concurreren. Title krijgt 「可動」「3Dプリント」, FAQ-blok met FAQPage-schema, hreflang naar de nieuwe Engelse pagina, link naar de "wij maken de kit"-dienst niet (die is Engelstalig op Gumroad; niet toegevoegd).
- **Engels: nieuwe pagina `/avatar/vroid-figure/`.** Er is geen Engelse pagina die "VRoid figure" en pixivFACTORY behandelt; `/avatar/` blijft de productpagina, deze pagina vangt de zoekvraag en stuurt door. Droom eerst, drie wegen (zelf met Pro, gratis proberen, "we make the kit for you"), vergelijking met pixivFACTORY met bronnen, FAQ.
- utm: nieuwe pagina `utm_source=dortus-vroid-figure`. De JA-pagina houdt `utm_source=ja-vroid-gids` zodat de meting doorloopt.
