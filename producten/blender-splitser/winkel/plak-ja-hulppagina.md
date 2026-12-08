# Plakkaart: Japanse hulppagina Click Cuts (Productbouwer, di 8 dec 2026, issue #1132)

**LIVE di 8 dec 01:35:** https://dortus.com/ja/click-cuts/ geeft 200 (curl GEZIEN), Daan #1134 ja 8/8/8, gemerged in dortus main f27f55b. Taallink 日本語 en hreflang op de Engelse gids en sitemap staan live (curl GEZIEN). Alle links op de pagina 200 (curl GEZIEN, behalve mailto). Nog te doen door de hoofdchat: de drie regels hieronder plakken.

**Plakken (hoofdchat), per winkel één regel vervangen in het Japanse blok:**
- Gumroad: `使い方ガイド：https://dortus.com/ja/click-cuts/?utm_source=gumroad&utm_medium=referral&utm_content=cuts-ja`
- itch.io: `使い方ガイド：https://dortus.com/ja/click-cuts/?utm_source=itchio&utm_medium=referral&utm_content=cuts-ja`
- BOOTH: `使い方ガイド：https://dortus.com/ja/click-cuts/?utm_source=booth&utm_medium=referral&utm_content=cuts-page`
Oude regel (bron: plak-japans-gumroad-itchio.md r20 en r40, plak-booth-cuts.md r43) begint met `使い方ガイド（英語）：`. Of die oude regel nu letterlijk zo in de winkels staat, kon ik met curl niet zien (Gumroad laadt de omschrijving niet in de HTML): NIET GEZIEN.

Waarom (geld): de gidslink in het Japanse blok op BOOTH, Gumroad en itch.io gaat naar de Engelse gids. Een Japanse koper die twijfelt, ziet dan Engels. Nu staat er een Japanse gids met koopknoppen naar BOOTH (yen) en Gumroad (dollar), elk met eigen meetlabel `utm_source=dortus-ja`.
Pagina: tak `click-cuts-ja` van repo dortus, commit bf00c5b, pad `ja/click-cuts/index.html` (wordt https://dortus.com/ja/click-cuts/, zelfde opbouw als /ja/avatar/). Plus: hreflang en een link "日本語" op de Engelse gids, en een regel in sitemap.xml.
Inhoud: de Engelse gids (dortus.com/click-cuts/, 1.1.17, live) zin voor zin in het Japans, met de knopnamen letterlijk uit `split_joints/vertaal.py` (wat de koper in het Japanse paneel ziet) en de installatie letterlijk uit de gekeurde BOOTH-tekst (Daan #839, #890). Geen nieuwe beweringen. Niet erin: Load web tool settings en README.txt (1.1.18 en 1.1.19 staan nog niet live), geen prijzen (verouderen).
Gekeken: telefoon en desktop, geen horizontale scroll, geen fouten in de console (GEZIEN, Playwright lokaal).
Na ja van Daan: maker merget de tak naar main van dortus en controleert met curl (200 en `ベッドに合わせて分割`).
Daarna voor de hoofdchat (winkeltekst, alleen hoofdchat plakt): in het Japanse blok op Gumroad, itch.io en BOOTH `使い方ガイド（英語）：https://dortus.com/click-cuts/?...` vervangen door `使い方ガイド：https://dortus.com/ja/click-cuts/?...` met dezelfde utm-staart.
