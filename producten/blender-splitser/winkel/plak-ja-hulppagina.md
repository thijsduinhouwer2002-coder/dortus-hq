# Plakkaart: Japanse hulppagina Click Cuts (Productbouwer, di 8 dec 2026, issue #1132)

Waarom (geld): de gidslink in het Japanse blok op BOOTH, Gumroad en itch.io gaat naar de Engelse gids. Een Japanse koper die twijfelt, ziet dan Engels. Nu staat er een Japanse gids met koopknoppen naar BOOTH (yen) en Gumroad (dollar), elk met eigen meetlabel `utm_source=dortus-ja`.
Pagina: tak `click-cuts-ja` van repo dortus, commit bf00c5b, pad `ja/click-cuts/index.html` (wordt https://dortus.com/ja/click-cuts/, zelfde opbouw als /ja/avatar/). Plus: hreflang en een link "日本語" op de Engelse gids, en een regel in sitemap.xml.
Inhoud: de Engelse gids (dortus.com/click-cuts/, 1.1.17, live) zin voor zin in het Japans, met de knopnamen letterlijk uit `split_joints/vertaal.py` (wat de koper in het Japanse paneel ziet) en de installatie letterlijk uit de gekeurde BOOTH-tekst (Daan #839, #890). Geen nieuwe beweringen. Niet erin: Load web tool settings en README.txt (1.1.18 en 1.1.19 staan nog niet live), geen prijzen (verouderen).
Gekeken: telefoon en desktop, geen horizontale scroll, geen fouten in de console (GEZIEN, Playwright lokaal).
Na ja van Daan: maker merget de tak naar main van dortus en controleert met curl (200 en `ベッドに合わせて分割`).
Daarna voor de hoofdchat (winkeltekst, alleen hoofdchat plakt): in het Japanse blok op Gumroad, itch.io en BOOTH `使い方ガイド（英語）：https://dortus.com/click-cuts/?...` vervangen door `使い方ガイド：https://dortus.com/ja/click-cuts/?...` met dezelfde utm-staart.
