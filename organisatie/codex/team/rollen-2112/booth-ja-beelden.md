# Japanse beelden voor onze drie BOOTH-pagina's (V4 Distributie, di 22 dec 2026, bijgewerkt 01:25 NL)

Niets geplaatst, niets verwijderd. Live beelden GEZIEN met `curl` op `booth.pm/ja/items/<nummer>.json`, 22 dec 00:56 NL.
Map `B` = `C:\Users\thijs\Projects\dortus-hq\organisatie\codex\team\rollen-2112\booth-ja-beelden\`. Maken: `python maak.py <NotoSansJP.ttf>` (Noto Sans JP, OFL). Alleen Pillow, geen Blender, geen AI-beeld.
Keuring: [booth-ja-beelden-keuring.md](booth-ja-beelden-keuring.md). Drie ja, vier nee; de tekst van alle beelden is ja.

## Nu plaatsen, zonder iets te verwijderen

| Pagina | Uploaden, in deze volgorde | Slepen tot deze volgorde |
|---|---|---|
| Pro 9296907 | `B\pro-scherm-ja-1920x1080.jpg`, `B\gratis-vs-pro-ja-1920x1080.jpg` | `840ca7cd`, pro-scherm, gratis-vs-pro, `15e44779`, `495a5bc4`, `6e831ee5`, `592fd1a4` |
| Gratis 9296940 | `B\gratis-plaats-ja-1200x1200.jpg`, `B\gratis-vs-pro-ja-1920x1080.jpg` | `348b20a8`, gratis-plaats, gratis-vs-pro, `9958cb45`, `9de41755`, `0cfdb1cf`, `6c74c524`, `3153a043` |
| Kit 9318023 | niets | blijft zoals het is, zie deel 3 |

Hoofdbeeld, titel en prijs blijven gelijk (rustperiode tot 24 dec, bord 01:03). Controle na plaatsen: `curl -s https://booth.pm/ja/items/<nummer>.json`, veld images: 7 en 8 beelden, eerste ongewijzigd.

**Verwijderen, pas na een ja van de eigenaar:** eerst `3153a043` (gratis; daarop staat live nog de verboden zin Pro：全身をワンクリック). Daarna `0cfdb1cf` en `6c74c524` (gratis), `592fd1a4` en `6e831ee5` (Pro). `495a5bc4` pas als de uchinoko live staat, `9958cb45` en `9de41755` pas als de nieuwe render er is.

De tabellen hieronder zijn het einddoel.

## 1. Click Joints Pro, 9296907

| Plek | Bestand | Tekst op beeld | Terugvertaling | Actie |
|---|---|---|---|---|
| 1 | live `840ca7cd` | あなたのアバターを、その手に。 | Jouw avatar, in je hand. | blijft |
| 2 | `B\wacht-op-render\pro-uchinoko-ja-1200x1200.jpg` | うちの子に、関節を。 / 肩は球体関節、ひじとひざはヒンジ / 組み立てイメージ / 分解図 / VRoidサンプルアバター（CC0）の例。結果はモデルによって違います。 / レンダー画像 | Geef je eigen personage gewrichten. / Schouders kogelgewricht, ellebogen en knieën scharnier / Zo ziet het er gemonteerd uit / Uit elkaar / Voorbeeld met VRoid-voorbeeldavatar (CC0). Resultaat verschilt per model. / Renderbeeld | **wacht op render**, vervangt daarna `495a5bc4` |
| 3 | `B\pro-scherm-ja-1920x1080.jpg` | リグから関節をワンクリックで配置 / 結果はモデルによって違います | Plaats gewrichten vanuit de rig in één klik / Resultaat verschilt per model | **ja, nu plaatsen**; `592fd1a4` naar achteren |
| 4 | `B\gratis-vs-pro-ja-1920x1080.jpg` | 無料版：関節を1か所ずつ、ボールジョイントとピン / Pro版：リグから関節を配置、ストッパー付きヒンジも / ヒンジ 4か所、ボール 5か所 / レンダー画像（パーツを離して表示） / 結果はモデルによって違います | Gratis: gewrichten één voor één, kogels en pinnen / Pro: plaatst gewrichten vanuit de rig, ook scharnieren met stop / 4 scharnieren, 5 kogels / Renderbeeld (delen los getoond) / Resultaat verschilt per model | **ja, nu plaatsen**; `6e831ee5` naar achteren |
| 5 | `B\wacht-op-render\pro-delen-ja-1920x1080.jpg` | フィギュア1体を、10個のパーツに。 / このサンプルでは、3Dプリント用の10パーツ（関節9か所）に分かれました。結果はモデルによって違います。 / ひざは120°でストップ（このリグの設定） / リグに角度制限がなければ 0°〜135° / ひざのヒンジ、アドオンで生成した形状（分解表示） / ポーズ例、ひざ 95° / 分解図 / Blenderのレンダー。関節はアドオンで作成。 | Eén figuur, in 10 delen. / Dit voorbeeld werd verdeeld in 10 delen voor 3D-print (9 gewrichten). Resultaat verschilt per model. / Knie stopt op 120° (instelling van deze rig) / Zonder hoekgrens in de rig 0° tot 135° / Kniescharnier, door de add-on gegenereerde vorm (uit elkaar) / Voorbeeldpose, knie 95° / Uit elkaar / Render uit Blender. Gewrichten gemaakt met de add-on. | **niet plaatsen**: figuur van Pro 1.2.12 met de oude dunne hals; advies keurder: weglaten |
| 6 | live `15e44779` | 自分のキャラクターを動かせるフィギュアに, vier stappen | Van je eigen personage een beweegbaar figuur | blijft, was plek 3 |

**Beeld 2, de uchinoko:** links en rechts dezelfde figuur met rok in dezelfde stand (renders pose-2112-kleur r2). De kop is de sterkste van de reeks. Nee van de keurder om twee punten in de render, niet in de tekst: het hele figuur komt uit een GIF van 1280 px en is waziger dan rechts, en bovenaan de dijen zitten donkere resten.
**Nodig van Codex, één render:** het hele figuur als still op 1920x1080, zelfde camera en licht als `Gumroad-r2.jpg` en dezelfde stand als het laatste beeld van `Beweging-r2.gif`; plus `Gumroad-r2.jpg` opnieuw met schone dijen, liefst beide zonder tekst. Daarna in `paar()` de twee bronnen wisselen en `python maak.py <font> vroid` draaien. Dat lost ook de kitbeelden op.

`pro-scherm` is een echte opname met Pro 1.2.25.

## 2. Click Joints gratis, 9296940

| Plek | Bestand | Tekst op beeld | Terugvertaling | Actie |
|---|---|---|---|---|
| 1 | live `348b20a8` | あなたのアバターを、その手に。 | Jouw avatar, in je hand. | blijft |
| 2 | `B\gratis-plaats-ja-1200x1200.jpg` | 曲げたい場所にボールジョイント / ワンクリックで1か所ずつ / ボール 13 mm / クリアランス 0.20 mm / レンダー | Een kogelgewricht waar je wilt buigen / Eén plek per klik / Kogel 13 mm / Speling 0,20 mm / Render | **ja, nu plaatsen**; `0cfdb1cf` en `6c74c524` (één beeld in twee maten) naar achteren |
| 3 | `B\gratis-vs-pro-ja-1920x1080.jpg` | zie Pro, plek 4 | zie Pro, plek 4 | **ja, nu plaatsen** |
| 4 | `B\wacht-op-render\gratis-buigen-ja-1920x1080.jpg` | どこまで曲がるか、角度でわかる / プリント前に、自分のモデルで計測 / 可動域 ±20° | Zie in graden hoe ver het buigt / Gemeten op je eigen model, voor het printen / Bereik ±20° | **niet plaatsen**, wacht op render |
| 5 | `B\wacht-op-render\gratis-rood-ja-1920x1080.jpg` | 曲げすぎると赤くなる / 何度オーバーしたかも表示 / 限界を15°オーバー / 分解表示（Exploded view）、ぶつかる面が赤で表示されます | Buig je te ver, dan wordt het rood / Toont ook hoeveel graden te ver / 15° over de grens / Uit elkaar, botsende vlakken worden rood getoond | **niet plaatsen**, wacht op render |

**Waarom 4 en 5 wachten:** de render komt van gratis 0.1.3 (`ontwerp/gratis-extensions/beelden/previews-r2.json`), met de lange dunne hals die op 14 dec is vervangen nadat hij bij een klant brak. Live is 0.1.14. De ±20° en +15° zijn met 0.1.14 niet nagemeten. Tekst en opmaak staan klaar; na een nieuwe render van `pv-boog`, `pv-rood` en `pv-zoom` hoeven alleen beeld en getallen erin. Beeld 2 en 3 gebruiken wel de render van 0.1.14 die Codex vannacht leverde. "Good fit" is op beeld 2 weggelaten omdat die uitslag voor 0.1.14 niet in de herkomst staat.

## 3. Gratis VRoid-figuur (STL), 9318023

| Plek | Bestand | Tekst op beeld | Terugvertaling | Actie |
|---|---|---|---|---|
| 1 | live `4bd3250d` | 机に飾って、好きなポーズに。 | Op je bureau, in de pose die je wilt. | blijft voorlopig, zie hieronder |
| 2 | `B\wacht-op-render\kit-ja-1200x1200.jpg` | 無料のSTLで作る可動フィギュア / 10パーツ・関節9か所・30cm / 組み立てイメージ / 分解図 / Blenderのレンダー画像。色はイメージで、STLに色は付きません。 / 元データ：opengameartの無料VRoidサンプルアバター（CC0、初期のVRoid Studioアルファ版） | Beweegbaar figuur, te maken met gratis STL's / 10 delen, 9 gewrichten, 30 cm / Zo ziet het er gemonteerd uit / Uit elkaar / Renderbeeld uit Blender. Kleur is ter illustratie, de STL heeft geen kleur. / Bron: gratis VRoid-voorbeeldavatar van opengameart (CC0, vroege alfa van VRoid Studio) | **wacht**, vervangt daarna `38298976` |
| 3 | `B\wacht-op-render\kit-ja-1920x1080.jpg` | als plek 2, plus VRoidのサンプルアバターを、Click Joints Proで関節付きのSTLパーツに分けました。 / ボールジョイント：首・肩 / ヒンジ：ひじ・ひざ・股関節 | als plek 2, plus: Een VRoid-voorbeeldavatar, met Click Joints Pro opgedeeld in STL-delen met gewrichten. / Kogels: nek, schouders / Scharnieren: ellebogen, knieën, heupen | **niet nodig**: zelfde plaatje als het vierkant, figuren te klein |

**Waarom hier nog niets kan:** beeld, tekst en download horen bij drie verschillende versies van de kit.
- De drie live beelden, ook beeld 1, tonen een figuur met korte broek (kit van 6 dec). De romp in de zips van 15 en 16 dec heeft een plooirok (GEZIEN, mesh nagekeken).
- De beschrijving noemt heupen 0 tot 60° en nek 15° (kit van 16 dec). De live zips zijn volgens hun grootte die van 15 dec: 2,03 / 3,52 / 2,16 / 3,1 / 1,92 MB in de json, gelijk aan `dortus-uitgaven\kits-kogelsteel-2026-12-15\`. In `geplaatst.md` staat bij 16 dec "zips volgen". Zelf niet gedownload.
- De beschrijving en README.txt zeggen dat de rokpanelen er niet in zitten.

**Eerst doen:** de vijf zips van 16 dec uploaden, klaar in `C:\Users\thijs\dortus-lokaal\upload-kit-d-2026-12-16\`, en in dezelfde beurt de rokzin aanpassen (nieuwe Japanse zin nog keuren). Dan het vierkant met de schone render op plek 2. Beeld 1 is een hoofdbeeld en vraagt een nieuwe render met rok en een blinde test.

## 4. Bronnen

| Nieuw beeld | Bron | Wat is veranderd |
|---|---|---|
| pro-uchinoko, kit | `winkelbeelden/pose-2112-kleur/Gumroad-r2.jpg` en laatste beeld van `Beweging-r2.gif` | uitgesneden in twee kaarten, "Render" rechtsboven weg en in het Japans terug |
| pro-scherm | `commercie/plaatsrij/2026-12-14-demo-pro/demo-pro-16x9.mp4` op 8,6 s | alleen onze kop vervangen; het scherm is echt en blijft Engels. Ander moment dan het live beeld: daar liep de Engelse kop over de voeten |
| gratis-vs-pro, gratis-plaats | `winkelbeelden/galerij-2212/blank-vergelijk-r2-1920.jpg` en `blank-vergelijk-r2-2400.jpg` (gratis 0.1.14, Pro 1.2.30; commit d06c3b91e7, zonder het kruis op de borst) | tekstloze bron, Japanse tekst erop; gratis-plaats gebruikt de linkerhelft, leeg vlak links doorgetrokken |
| pro-delen | `rollen-2112/galerij-2212/pro-bewijs-r8-1920x1080.jpg` | teksten vervangen |

Van de andere beelden is geen tekstloze bron gevonden in de repo of dortus-uitgaven. De Engelse tekst is weggehaald door de lege achtergrond ernaast door te trekken.
