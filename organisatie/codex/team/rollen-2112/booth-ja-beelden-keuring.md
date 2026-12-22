# Keuring Japanse BOOTH-beelden, di 22 dec 2026 01:20 NL, aparte keurder
Wat ik keurde: `booth-ja-beelden/` (zeven beelden, plus de tekst van twee in `wacht-op-render/`) en de volgorde in `booth-ja-beelden.md`. Van gratis-vs-pro en gratis-plaats de versie van 01:17 (bron blank-vergelijk-r2). Niets geplaatst.

| Beeld | Akkoord | Cijfers (top / kopen / trots) |
|---|---|---|
| pro-scherm-ja | **ja** | 8 / 8 / 8 |
| gratis-vs-pro-ja | **ja** | 8 / 8 / 8 |
| gratis-plaats-ja | **ja** | 8 / 8 / 8 |
| pro-uchinoko-ja | **nee** | 7 / 8 / 7 |
| pro-delen-ja | **nee** | 6 / 6 / 7 |
| kit-ja vierkant | **nee** | 7 / 7 / 7 |
| kit-ja liggend | **nee** | 6 / 7 / 7 |
| wacht: gratis-buigen, alleen tekst | tekst **ja**, beeld niet plaatsen | geen |
| wacht: gratis-rood, alleen tekst | tekst **ja**, beeld niet plaatsen | geen |

Geen van deze beelden komt op plek 1, dus geen blinde test nodig. Het Japans is overal goed genoeg. Wat blokkeert zit in de figuren en in de pagina van de kit.

## Moet (blokkeert akkoord)

**pro-uchinoko**
1. Vervang de linkerfiguur door een schone still van hetzelfde moment. Nu is het een beeld uit een GIF van 1280 px, vergroot. Het vest heeft kleurbanen en het gezicht is waziger dan rechts. Dat zie je ook op 1024 px, de grootste maat van BOOTH.
2. Haal de donkere resten bovenaan de dijen weg (rechts in beeld het duidelijkst). Dit was al moet 3 in `booth-ja-keuring.md` en is niet gedaan.

**pro-delen**
3. Render de figuur opnieuw met Pro 1.2.30, of laat dit beeld weg. De figuur komt van Pro 1.2.12 (3 dec) en toont de nekkogel op een lange dunne hals. Om die reden houdt de maker de twee gratis beelden zelf tegen; hier staat het er niet bij.
4. Bij een nieuwe versie: haal het oranje vlekje onder "プ" bij de hiel weg (rond x 1289, y 572) en schuif "120°でストップ" los van de broek.

**kit-ja, beide maten**
5. Zet eerst de vijf zips van 16 dec op BOOTH. De beelden tonen de kit van 16 dec; te downloaden is nog die van 15 dec, met schouderkogels op lange stelen.
6. Pas in dezelfde beurt de beschrijving aan. Daar staat dat de rokpanelen er niet in zitten en de rok korter is, terwijl het beeld een hele rok toont. Dezelfde zin staat in README.txt in de zips.
7. Verander het rechter onderschrift "10パーツ" in "分解図". Het hoofd staat nog op de romp, dus je telt negen losse delen. De tien staat al in de gele pil.
8. Zelfde schone still en schone dijen als punt 1 en 2.

**kit-ja liggend**
9. Maak de figuren groter of plaats alleen het vierkant. Boven en onder is ongeveer een vijfde leeg en het is hetzelfde plaatje als het vierkant.

**wacht-op-render**
10. Niet plaatsen voordat beeld, ±20° en 15° opnieuw uit gratis 0.1.14 komen.

## Los van de beelden: dit klopt nu al niet op 9318023
De pagina zegt heupen links en rechts 0 tot 60° en nek 15°. Volgens `2026-12-16-kit-d-uploads.md` noemt de README van 15 dec links 0 tot 56° en nek ±20°. De zips die live staan, zijn die van 15 dec: alle vijf de groottes in de json (2,03 / 3,52 / 2,16 / 3,1 / 1,92 MB) passen bij de map van 15 dec en niet bij die van 16 dec. In `geplaatst.md` r877 staat ook "zips volgen". Zekerheid hoog; ik heb de live zips niet gedownload.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | De maker heeft gelijk over de rok. Ik heb de romp uit de zips van 15 en 16 dec getekend: allebei een hele plooirok, 73,7 mm breed. De drie live beelden tonen een korte broek. | feit | hoog | mesh in `Body_torso.3mf` |
| A2 | De kit in beeld is die van 16 dec: de kogels liggen dicht tegen de mouw. Bij 15 dec zitten ze op een zichtbare steel. | feit | hoog | mesh naast het beeld |
| A3 | gratis-vs-pro: het kruis op de borst uit de vorige versie is weg. Robot en gewrichten zijn gelijk aan `vergelijk-r2-1920.jpg`. | feit | hoog | naast elkaar bekeken, vergroot |
| A4 | Geen resten van Engelse tekst gevonden, ook niet met sterk opgelichte beelden. Wel vage vlakken rechtsboven in de kaarten van uchinoko en kit; op gewone helderheid vallen ze niet op. | feit | hoog | opgelichte versies bekeken |
| A5 | pro-scherm: de bijgetekende rode aslijn verspringt ongeveer 2 px bij x 800, naast "を". | feit | hoog | naast het bronbeeld |
| A6 | Geen tekst over een figuur. Bij pro-delen raakt de rand van "120°でストップ" de broek. | feit | hoog | uitsnede |
| A7 | Letters hebben de Japanse vorm (関節, 角, 置, 曲). Geen rare afbrekingen. | feit | hoog | op groot formaat bekeken |
| A8 | Op 320 px zijn alle koppen leesbaar. Op 180 px ook, maar pillen, renderlabels en bronregels dan niet meer. | feit | hoog | 1280, 320 en 180 px |
| A9 | Moet 2 van Daan (heupen gemonteerd) is niet gedaan. Met het hele figuur ernaast leest het voor mij niet meer als een pop in stukken, dus ik laat dit punt vallen. | oordeel | midden | Daan |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | `claimzinnen.json` op alle tekst uit `maak.py`: 0 treffers. "リグから関節をワンクリックで配置" is de toegestane vorm, met de beperking eronder. | feit | hoog | A1, A2 |
| B2 | Geen 140°, geen korting, geen gedachtestreepjes, geen suggestie dat er geprint is. | feit | hoog | harde regel 5 en 8 |
| B3 | Renders zijn herkenbaar: "レンダー", "レンダー画像" of "Blenderのレンダー" staat erop. pro-scherm is een schermopname. | feit | hoog | harde regel 5 |
| B4 | Getallen kloppen met de bronnen: 4 scharnieren en 5 kogels, kogel 13 mm, speling 0,20 mm, 10 delen, 9 gewrichten, 30 cm, kogels bij nek en schouders, scharnieren bij ellebogen, knieën en heupen. | feit | hoog | LEESMIJ's |
| B5 | Herkomst (opengameart, CC0, vroege alfa) klopt met de LEESMIJ en de live tekst. | feit | hoog | |
| B6 | pro-scherm komt uit Pro 1.2.25, niet 1.2.30. Dat staat niet in het stuk van de maker. | feit | hoog | README demo-pro |

## Terugvertaling en Japans
Aantallen zijn zoekresultaten op BOOTH, 22 dec. Eigen terugvertaling, gemaakt voor ik die van de maker las; ze komen overeen.

| Beeld | Regel | Terugvertaling | Natuurlijk? | Beter |
|---|---|---|---|---|
| uchinoko | うちの子に、関節を。 | Geef je eigen personage gewrichten. | ja, sterkste kop (うちの子 7.428) | |
| | 肩は球体関節、ひじとひざはヒンジ | Schouders kogelgewricht, ellebogen en knieën scharnier | ja | |
| | 組み立てイメージ / 分解図 | Zo ziet het er gemonteerd uit / uit elkaar | ja (1.122 / 159) | |
| | VRoidサンプルアバター（CC0）の例。結果はモデルによって違います。 | Voorbeeld met VRoid-voorbeeldavatar. Resultaat verschilt per model. | ja | |
| | レンダー画像 | Renderbeeld | ja | |
| scherm | リグから関節をワンクリックで配置 | Plaats gewrichten vanuit de rig met één klik | ja | |
| | 結果はモデルによって違います | Resultaat verschilt per model | ja | |
| vs-pro | 無料版 / Pro版 | Gratis versie / Pro-versie | ja | |
| | 関節を1か所ずつ | Gewrichten één plek tegelijk | ja | |
| | ボールジョイントとピン | Kogelgewrichten en pinnen | ja (451) | |
| | リグから関節を配置 | Plaatst gewrichten vanuit de rig | ja | |
| | ストッパー付きヒンジ（も） | (Ook) scharnieren met stop | ja (ストッパー付き 124) | |
| | ヒンジ 4か所 / ボール 5か所 | 4 scharnieren / 5 kogels | ja | |
| | レンダー画像（パーツを離して表示） | Renderbeeld (delen los getoond) | kan, wat omschrijvend | レンダー画像（分解表示） |
| plaats | 曲げたい場所にボールジョイント | Kogelgewricht waar je wilt buigen | ja | |
| | ワンクリックで1か所ずつ | Met één klik, één plek tegelijk | ja | |
| | ボール 13 mm | Kogel 13 mm | kaal | ボール径 13 mm |
| | クリアランス 0.20 mm / レンダー | Speling 0,20 mm / Render | ja (314) | |
| delen | フィギュア1体を、10個のパーツに。 | Eén figuur, in 10 delen. | ja | |
| | このサンプルは、3Dプリント用の10パーツ・関節9か所になりました。 | Dit voorbeeld werd 10 delen voor 3D-print met 9 gewrichten. | stroef | このサンプルでは、3Dプリント用の10パーツ（関節9か所）に分かれました。 |
| | ひざは120°でストップ（このリグの設定） | Knie stopt op 120° (instelling van deze rig) | ja | |
| | リグに角度制限がなければ 0°〜135° | Zonder hoekgrens in de rig 0 tot 135° | ja | |
| | ひざのヒンジ / アドオンが作った形（分解表示） | Kniescharnier / vorm die de add-on maakte | kinderlijk | アドオンで生成した形状（分解表示） |
| | ポーズ例 / ひざ 95° / 分解図 | Voorbeeldpose / knie 95° / uit elkaar | ja | |
| | Blenderのレンダー。関節はアドオンで作成。 | Render uit Blender. Gewrichten met de add-on gemaakt. | ja | |
| kit | 無料のSTLで作る可動フィギュア | Beweegbaar figuur, gemaakt met gratis STL's | ja (可動フィギュア 1.169) | |
| | 10パーツ・関節9か所・30cm | 10 delen, 9 gewrichten, 30 cm | ja | |
| | 色はイメージで、STLに色は付きません。 | Kleur ter illustratie, STL heeft geen kleur. | ja | |
| | 元データ：opengameartの無料VRoidサンプルアバター（CC0、初期のVRoid Studioアルファ版） | Bron: gratis VRoid-voorbeeldavatar van opengameart | ja, gelijk aan live | |
| | Click Joints Proで関節入りのSTLパーツに分けました。 | Met Click Joints Pro verdeeld in STL-delen met gewrichten | begrijpelijk (120) | 関節付きのSTLパーツ (445) |
| | ボールジョイント：首・肩 / ヒンジ：ひじ・ひざ・股関節 | Kogels: nek, schouders / Scharnieren: ellebogen, knieën, heupen | ja | |
| buigen | どこまで曲がるか、角度でわかる | Zie in graden hoe ver het buigt | ja | |
| | プリント前に、自分のメッシュで計測 | Voor het printen gemeten op je eigen mesh | technisch | プリント前に、自分のモデルで計測 |
| | 可動域 ±20° | Bereik ±20° | ja | |
| rood | 曲げすぎると赤くなる | Buig je te ver, dan wordt het rood | ja | |
| | 何度オーバーしたかも表示 / 限界を15°オーバー | Toont ook hoeveel graden te ver / 15° over de grens | ja | |
| | 分解表示（Exploded view） / ぶつかる面が赤で表示されます | Uit elkaar / botsende vlakken worden rood | ja | |

De vijf vergelijkingspagina's gebruiken gewone maakwoorden als 球体関節, パーツ, 組み立て, 隙間, 出力 en メッシュ. Onze woorden passen daarbij.

## Deel C: is het goed genoeg?
Vergeleken met onze live beelden, きせった (https://booth.pm/ja/items/7721082), VRMかんたんにいじるやつ (8821789), うささき (7403397), Jennifer (4446211) en Pose to Print (9089234), naast elkaar bekeken.

- **pro-scherm:** beter dan live, waar de Engelse kop over de voeten loopt. VRMかんたん heeft een Japanse interface, wij niet, maar de Japanse kop maakt het duidelijk.
- **gratis-vs-pro:** verschil in één blik. Duidelijker dan de Engelse uitlegbeelden van Pose to Print. Vervangt bij Pro een dubbel bureaubeeld.
- **gratis-plaats:** beter dan live: Japans, huidige kogelvorm, kop loopt niet meer over de arm.
- **uchinoko:** beste kop van de reeks, en duidelijk beter dan live beeld 2 met de verdwenen rok. Naast うささき en onze eigen cover valt de zachte linkerfiguur af.
- **pro-delen:** een sombere man in T-shirt spreekt een VRoid-maker niet aan. uchinoko laat al losse delen zien. Mijn advies: weglaten.
- **kit:** Jennifer laat elk STL-bestand en echte prints zien. Wij tonen twee kleine figuren.

## Volgorde
| Pagina | Zonder verwijderen | Met verwijderen |
|---|---|---|
| Pro 9296907 | Nu: `840ca7cd`, pro-scherm, gratis-vs-pro, `15e44779`, `495a5bc4`, `6e831ee5`, `592fd1a4`. Zodra uchinoko ja is, komt die op plek 2. pro-delen niet. | Akkoord voor `592fd1a4` en `6e831ee5`. `495a5bc4` pas weg als uchinoko live staat. |
| Gratis 9296940 | Akkoord zoals voorgesteld: `348b20a8`, gratis-plaats, gratis-vs-pro, `9958cb45`, `9de41755`, `0cfdb1cf`, `6c74c524`, `3153a043`. | Akkoord. `3153a043` eerst: daar staat nu nog live de verboden zin "Pro：全身をワンクリック". |
| Kit 9318023 | Nee. Rok en korte broek door elkaar maakt onduidelijk wat je downloadt. | Pas na punt 5 tot en met 8. Beeld 1 toont dan nog de korte broek en moet ook vervangen worden, met blinde test. |

Verwijderen alleen na een ja van Thijs.

## Kan (mag later)
- gratis-vs-pro: de pil "ストッパー付きヒンジ" staat 4 px van de gouden rand. Iets smaller of naar links, zoals in het Engelse beeld.
- gratis-vs-pro en gratis-plaats: de twee betere zinnen uit de tabel (分解表示, ボール径).
- pro-scherm: de rode aslijn recht doortrekken, en in het stuk zetten dat het Pro 1.2.25 is.
- Eén vorm kiezen voor het label: overal "レンダー画像".
- uchinoko en kit: mouwen witter, zoals op de cover.
