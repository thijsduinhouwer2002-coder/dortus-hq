# X17: drie Japanse zoekgidsen, 25 dec 2026
Status: CONCEPT. Nog niet apart gekeurd, niet in een browser bekeken, niets live. Basis: bind-kijk, op 9 nagekeken pagina's gelijk aan live (12:10).

| Map | Komt op | Zoekvraag | utm_source |
|---|---|---|---|
| vrm-to-stl | /ja/avatar/gids/vrm-to-stl/ | vrm stl 変換 | dortus-gids-ja-vrm-stl |
| avatar-figure-cost | /ja/avatar/gids/avatar-figure-cost/ | vrchat アバター フィギュア化, 3dプリンター フィギュア 自作 費用 | dortus-gids-ja-figure-cost |
| ball-joint-3d-print-blender | /ja/click-joints/gids/ball-joint-3d-print-blender/ | 自作 可動フィギュア 関節, blender ボールジョイント | dortus-gids-ja-ball-joint |

## Bewijs van vraag (Google-aanvullingen, hl=ja, GEZIEN 25 dec; ze tonen dat een vraag bestaat, niet hoe vaak)
- VRM: "vrm stl 変換", "mmd stl 変換", "fbx stl 変換 blender", "blender 厚み 付け 髪", "blender ソリッド化 おかしい", "blender stl エクスポート サイズ".
- Kosten: "vrchat アバター フィギュア化", "うちの子 フィギュア 値段", "3dプリンター フィギュア 自作 費用", "3dプリント 代行 値段". "アバター フィギュア 値段" geeft alleen Disney World.
- Gewricht: "3dプリンター 関節 作り方", "3dプリンター 可動部 クリアランス", "ボールジョイント フィギュア 自作". Tag 可動フィギュア op note: 515 artikelen.

## Waar de antwoorden zwak zijn (9 van 10 zoekvragen gebruikt; de zoekdienst is Amerikaans, dus geen Japanse Google-stand)
- VRM: vooral omzetsites en een AI-dienst. Een schrijver zag zijn VRChat-model in STL verdwijnen: https://ascii.jp/elem/000/004/427/4427351/
- Kosten: geen overzicht gevonden, wel losse prijzen. Echt voorbeeld, 15 cm wit voor 4.993 yen, eerst afgekeurd op een rok van 0,56 mm: https://note.com/3syaku/n/ne96c3b69693f
- Gewricht: geen Japanse stappen met maten gevonden. Makers lopen vast op slijtage en te ver doorbuigen: https://note.com/tibimeka_ws777/n/n2aae34f33f83 en https://note.com/rbsakana_202601/n/n75bc3246cca0
- Niet gekeken: Yahoo!知恵袋 (gesloten voor Europa), zoeken binnen note, Zenn en Qiita (robots.txt).

## Nagekeken
- Prijzen op de pagina's zelf gelezen, 25 dec: DMM.make (83 en 342 yen per cm3), ちょこんとフィギュア, een aanbod op Coconala, KAI-YOU (oude prijzen pixivFACTORY).
- Kostentabel: volume van onze gratis kit uit de STL's berekend, 269,6 cm3 bij 30 cm, daarna verkleind. Aannames staan op de pagina (PLA 1,24 g/cm3 en 3.000 yen per kg zijn GOK).
- Maattabel gewricht: met de rekenbibliotheek manifold3d nagebouwd, vier diktes: elk deel 1 gesloten stuk, eerste botsing bij 24,5 tot 26,5 graden. Vlak gesneden met 0,2 mm spleet: 1,5 graad. Zelfde vorm als in onze openbare broncode.
- Menunamen uit ja.po op github.com/blender/blender (4.2 en main). Vondst: Thickness heet in Japanse Blender 「幅」 (breedte), dat staat nu in de VRM-gids.
- Rok, 1,5 mm, voxel 0,5 mm en houding vastzetten: uit onze Engelse gidsen, getest in 5.3.1.
- Html sluit, JSON geldig, geen dubbele id's, interne links en ankers goed, externe links 200 (Gumroad en Extensions niet opgevraagd).

## NIET gedaan
De stappen in deze volgorde in Blender naspelen (vooral de 8 booleans van het gewricht en de haren van een VRoid), laten lezen door een Japanner, op telefoon bekijken (zeven tabellen).

## Plaatsen
1. Drie mappen naar de adressen hierboven. 2. `links-hreflang-sitemap.patch` (patch -p1, past op bind-kijk): links op vroid-figure-3d-print, vroid-figure-after-pixivfactory en ja/click-joints/free, hreflang op twee Engelse gidsen, drie sitemapregels.
3. Daarna opname aanvragen in Search Console. De kostengids heeft geen Engelse versie. Prijzen eind januari opnieuw nakijken.
