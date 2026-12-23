# D49: Japanse pagina voor de gratis Click Joints, 23 dec 2026
Status: CONCEPT, nog niet apart gekeurd. Patch: `d49-japans-2312.patch` (basis site-commit 39bd2ea).

## Keuze: /ja/click-joints/free/ (Japanse versie van /click-joints/free/)
Van VRoid naar beweegbaar figuur bestaat al drie keer in het Japans: `ja/click-joints/vroid`, `ja/avatar/gids/vroid-figure-3d-print` en `ja/avatar/gids/vroid-figure-after-pixivfactory`. Een vierde gids zou met onze eigen pagina's strijden. Een Japanse uitleg van de gratis versie ontbrak: `ja/click-joints/docs` gaat over Pro, terwijl zeven Japanse pagina's naar de gratis download verwijzen.
De drie gidsen zijn goed. Ze schrijven menu's alleen in het Engels, terwijl een Japanse Blender ze vertaalt. Niet aangepast, wel een volgende klus.

## Zoekwoorden (Google-aanvullingen, hl=ja, met curl, GEZIEN 23 dec; ze tonen dat een woord voorkomt, niet hoe vaak)
| Woord | Aanvullingen |
|---|---|
| 可動フィギュア 自作 | 2, ook 自作 可動フィギュア 関節 |
| 可動フィギュア 作り方, 可動フィギュア 3dプリント, blender 可動フィギュア | elk 1, alleen zichzelf |
| blender 球体関節 | 2, ook blender 球体関節人形 |
| vroid フィギュア | 3, ook vroid フィギュア化 (hebben we al) |
| vroid 可動フィギュア, 球体関節 3dプリント, vrchat フィギュア 自作 | 0 |
| click joints | 10, ook click joints pro en click joints blender |
De titel mikt daarom op 可動フィギュア, 関節, 自作 en Blender, niet op VRoid.

## Wie staat er nu (8 van 10 zoekvragen gebruikt)
De zoekdienst werkt vanuit de VS: dit is GEEN Japanse Google-stand. In geen van de 8 lijsten stond dortus.com.
- https://www.moguravr.com/click-joints-pro-vroid-3dprint/ (artikel over ons Pro): in 6 van 8 lijsten, steeds op plek 1 of 2.
- https://digitalproduction.com/2026/12/10/click-joints-blender-3d-printed-figures/ (Engels, over ons).
- https://kai-you.net/article/79577 (oude VRoid-printdienst) en https://ascii.jp/elem/000/004/427/4427351/ (avatar als figuur).
- Geen enkele Japanse stap-voor-staphandleiding gevonden. "Weinig te vinden" klopt dus binnen deze zoekdienst; voor Google zelf blijft het GOK. Zoekvolume is onbekend.

## Wat de patch raakt
Nieuw: `ja/click-joints/free/index.html`. Eén link erbij in `ja/click-joints/docs`, `ja/click-joints/vroid`, `ja/avatar` en `ja/avatar/gids/vroid-figure-3d-print`. `click-joints/free`: hreflang en link 日本語. `sitemap.xml`: 1 regel en 4 datums. `llms.txt`: 1 regel.

## Getest op een verse kopie
Patch past, html sluit op 6 pagina's, geen dubbele id's, interne links en ankers 200, BOOTH 200, sitemap geldig (76 adressen, geen dubbele), hreflang wijst heen en terug.
NIET gedaan: pagina in een browser bekeken, stappen in een Japanse Blender nagedaan, link naar Blender Extensions opgevraagd (robots).
Menunamen komen uit de taalbestanden en menucode van Blender 4.2.23 en 5.3.0. Export STL staat daarin als STLをエクスポート, de andere knopnamen op de pagina niet.

## Nederlandse vertaling
- **Kop:** Je eerste beweegbare figuur, met knieën die bewegen. **Intro:** Maak met de gratis add-on zelf de gewrichten. Negen stappen, van nieuw bestand tot drie STL-bestanden. Er zit een voorbeeldfiguur bij, een eigen model is nog niet nodig. Al een rig? Zie het verschil met Pro.
- **Installeren:** Blender 4.2 of nieuwer. Zip van BOOTH (¥0) via Install from Disk, niet uitpakken; of zoek in Blender op joints. Menu's staan als Japans (Engels). Het paneel is Engels; sommige knoppen, zoals Export STL, verschijnen in een Japanse Blender in het Japans.
- **Tekening:** waar je klikt: eerste knie (1), borst (2), andere knie (3). Een tekening, geen echt scherm.
- **Stappen:** 1 nieuw bestand, grijze kubus verbergen met H. 2 opslaan in een nieuwe map; STL's komen in click_joints ernaast. 3 N, tabblad Click Joints, Load sample character. 4 Frame Selected, dan vooraanzicht. 5 Shift + rechtsklik op een knie, op ongeveer een kwart van de hoogte, dan Place joint. 6 Exploded view uit, delen terug op hun plek. 7 het onderbeen is nog gekozen: klik de borst aan. 8 andere knie, weer Place joint. 9 Export STL: twee onderbenen en de rest.
- **Lukt het niet:** Too close of Too thin bij de tweede knie: stap 6 tot 8 opnieuw, 6 overslaan als Exploded view al uit is. Verkeerde snede: meteen Ctrl + Z en de cursor opnieuw zetten; is er niets gesneden, dan niets terugdraaien. Iets anders: één vraag, één klik (Engelse pagina). Gelukt? Geef een eerlijke beoordeling op Blender Extensions, dat helpt wie het nog wil proberen.
- **Eigen personage:** kopie opslaan, ongeveer 30 cm, Check mesh, zo nodig Make watertight, dan per gewricht dezelfde ronde. Print eerst één gewricht. Links voor VRoid, voor wie nog geen model heeft, en naar de Engelse docs. Niet geschikt voor miniaturen van 32 mm; vanaf ongeveer 25 cm aangeraden.
- **Pro:** met een rig hoef je minder te herhalen. Bij één VRoid-voorbeeld op 30 cm alle 9 gewrichten met één klik, bij een ander 8 zonder nek; het kunnen er minder zijn. Beelden zijn renders, STL heeft geen kleur. Kan tien minuten of langer duren, Blender 4.5 of nieuwer aangeraden, controleer elk gewricht voor het printen. Overstappen: Pro aanzetten, gratis gaat uit, niets wordt verwijderd.
- **Verkopen:** Studio, dezelfde download met verkooprecht, ook in opdracht. Niet jouw personage? Kijk ook naar die voorwaarden. **Knoppen:** Bekijk Pro, dat uit je rig een figuur maakt. Onzeker? Stuur eerst je personage.

## Zinnen waar ik onzeker over ben (graag een Japanse taalkeuring)
1. 「リグのあるキャラクターなら、くり返しを減らせます」: Engels zegt "Skip the rounds"; dit is bewust zachter, misschien vlak.
2. 「すねのパーツ」 en 「左右のすね」 voor onderbeen: gelijk aan de kitpagina, maar de voet zit eraan vast; 「ひざから下」 kan duidelijker zijn.
3. 「不安な方は、先にキャラクターを送ってください」: kan te direct klinken op een knop.
4. 「質問は1つ、クリック1回」: letterlijk uit het Engels, mogelijk stijf.
5. 「依頼制作も可」 voor commissies: BOOTH-gebruikers zeggen ook コミッション.
6. 「フロント（前）」: zo staat het in het taalbestand, niet op een scherm gezien.
