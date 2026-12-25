# D83: BOOTH Click Joints Pro (9296907), eindpakket voor di 29 dec · do 24 dec 2026
**Stand:** tekst klaar als concept. Nog nodig: een keurder voor mijn nieuwe Japanse zinnen (gemerkt met ◆) en een uitslag van de blinde test. Geen Japanse lezer heeft dit gezien. Dit bestand vervangt d43-booth-pro-2312.txt; daar niet meer uit plakken.

## 1. Blinde test: er is geen uitslag, want hij heeft nooit gedraaid (GEZIEN)
- De run van 24 dec 02:10 NL (Actions 51479923731) staat op groen, maar de stap "Test draaien" duurde 0 seconden.
- Oorzaak: de laatste commit van die push was een samenvoeging (4c1df1ce). De workflow vergelijkt alleen met `HEAD~1` en zag de nieuwe set daardoor niet. `wachtrij.txt` is leeg, dus de uurronde pakt hem ook niet op. Wachten helpt niet.
- **Herstel:** zet de regel `click-joints-pro-booth-tegel-2412` in `organisatie/blindtest/wachtrij.txt` en push. De eerstvolgende uurronde draait hem dan; die rondes komen in de praktijk soms pas na 4 tot 7 uur. De drie beelden staan goed online (curl 200).
- Dit kan elke set treffen die met een samenvoeging wordt gepusht. Nieuwe set gepusht: kijk of er echt een uitslagbestand komt.

## 2. De tegel naast de buren (zelf bekeken op 1200, 300 en 150 pixels)
Naast まるふし (683 hartjes), VRMかんたんにいじるやつ (2.352) en きせった (20.185), beelden uit onze kladmap D43. **Mijn cijfer: 7,5. Goed genoeg om te testen en duidelijk beter dan ons live beeld.**
- **Valt op:** ja. Het witte figuur op bijna zwart steekt af tussen de lichte buren. Op 150 pixels zie je nog drie keer hetzelfde figuur in een andere houding.
- **Leesbaar:** うちの子を、可動フィギュアに。 lees je ook op 150 pixels, 無料版あり op 300 goed en op 150 net. De Japanse zin is juist en gewoon. "3D render, STL files, no color" is op 300 pixels te klein; de tekst zegt hetzelfde in het Japans.
- **Zwakker dan de buren:** het gezicht is klein (きせった en VRMかんたん tonen het groot), links en midden verschillen alleen in één arm, en de gewrichten zie je klein niet. まるふし omcirkelt ze. Idee voor later: twee houdingen, groter, met een cirkel om knie en elleboog.
- **Eerlijk:** 無料版あり klopt, er is een aparte versie van ¥0 en die link staat bovenaan.

## 3. Wat ik koos bij het samenvoegen
| Punt | Keuze |
|---|---|
| Aantallen | 9, dan 8, 6, 3, 3, 2, 0 en 7: gelijk aan D70 en aan dortus.com/click-joints/docs/ (curl vandaag). De 9 en de 7 komen uit eigen logboeken; van de zes andere ontbreekt de ruwe meting, dus DERDEN |
| Kleding | nieuw uit D70: rok of jurk boven de knie gaat goed, lange jas of broek met rakende pijpen niet |
| **"Look between the legs" (D70)** | **niet vertaald.** Bij een animemeisje leest dat dubbelzinnig. Hier: "de kleding maakt veel uit". Advies voor Gumroad, itch en Superhive: `Check the outfit first.` in plaats van `Look between the legs.` |
| Uitslag van een klant | weg: `ある購入者の方の…両ひじの2か所`, staat nu live |
| Gratis proefdemo | weg op alle plekken, ook het hele blok 無料デモ. Ervoor in de plaats: gratis versie en 14 dagen geld terug (ja Thijs 13 dec, ook voor BOOTH) |
| "Met de hand plaatsen kan ook" | weg, zelfde reden als D70 |
| "Wij helpen tot het werkt" | weg uit de vragen, dat is werk per klant |
| Kerstkorting | staat nergens op de pagina en komt er niet in |
| Verkoop buiten BOOTH | Gumroad-link, $49 en $30 weg (BOOTH artikel 7) |

## 4. Titel (70 tekens, uit D43)
```
VRoid・VRMアバターを可動フィギュアに｜うちの子を3Dプリントでフィギュア化【Blenderアドオン】Click Joints Pro
```
**NL:** VRoid- en VRM-avatars worden beweegbare figuren | maak van je eigen personage een figuur met 3D-printen [Blender-add-on].

## 5. Tekst
### 5.1 商品説明 (alles vervangen)
```
VRoidで作った「うちの子」を、机の上でポーズを変えられるフィギュアに。

手を振ったり、ひざを曲げたり。その日の気分でポーズを変えて飾れます。

Click Joints Pro は、リグ（ボーン）の入ったキャラクターに関節を入れて、3Dプリント用のパーツに分けるBlenderアドオンです。「Figure from rig」を押すと、リグを読み取って、首・肩・ひじ・股関節・ひざの最大9か所に関節を配置します。首と肩はボールジョイント（球体関節）、ひじとひざは一定の角度で止まるヒンジ（ちょうつがい型の関節）です。

Blenderを使ったことがなくても大丈夫です。

▶ 無料版（¥0）で先に試す：https://dortus.booth.pm/items/9296940?utm_source=booth-ja-pro
　無料版は関節を1か所ずつ手で入れます。Pro はリグを読み取り、主な関節をまとめて配置します。
▶ 購入から14日以内なら、ご希望に応じて全額返金します。
▶ MoguLive（Mogura VR）で紹介されました（2026年12月14日）：https://www.moguravr.com/click-joints-pro-vroid-3dprint/
　（記事の内容は掲載時点のものです）

■ うちの子に向いている？ 服装で結果が大きく変わります
○ 入りやすい：ひざ上丈のスカートやワンピースで、左右の脚のあいだにすき間があるモデル
△ 入りにくい：ロングコートや、左右の脚がくっついているズボンのモデル。両脚がひとつのかたまりになり、ひざと股関節には関節が入らないことがほとんどです。

テスト結果（高さ30 cm、Blender 5.3、「Figure from rig」を1回）
・スカートのVRoidサンプルアバター1体：9か所すべて
・ワンピースのVRoidキャラクター：8か所
・短いスカートのVRoidキャラクター：6か所
・ズボンまたはロングコートのVRoidキャラクター4体：3、3、2、0か所
首と肩にも、関節が入らないことがよくあります。

✅ 必要なもの
　① 腕2本・脚2本のリグ付きキャラクター（VRoidの .vrm、VRChatアバターの FBX など）
　② Blender 4.5以降（無料）
　③ 3Dプリンター（お持ちでない場合は、STLデータを受け付ける出力サービスも使えます）

⚠ 購入前にご確認ください
・高さは約25 cm以上がおすすめです。小さいと、関節が入らないことが増えます。
・顔や髪の毛先は、元のモデルより粗くなります。VRoidの目はテクスチャなので、プリントには出ません。STLに色は付きません。
・BOOTHで購入したアバターでは、まだテストしていません。
・アドオンの画面表示は主に英語です。日本語ガイドがあります。
・作ったフィギュアの販売はできません（個人利用のみ）。

画像はBlenderのレンダーと操作画面です。プリントした写真ではありません。画像の白い服のVRoidサンプルアバターは関節8か所（首は固定）、ロボットは9か所・10パーツです。犬の前脚には、腕と同じ名前のボーンを使っています。

買い切り ¥3,000（個人利用）。Pro 1.x のアップデートはすべて無料です。

English: turn your VRoid or VRChat avatar into a poseable 3D print figure. Blender addon, no Blender experience needed.
한국어: VRoid·VRChat 아바타를 포즈를 바꿀 수 있는 3D 프린팅 피규어로 만드는 블렌더 애드온입니다.
```
**NL:** Je eigen VRoid-personage als figuur op je bureau, waarvan je de houding verandert. Zwaaien, een knie buigen, naar je humeur van die dag. / Click Joints Pro is een Blender-add-on die gewrichten zet in een personage met rig en het in printdelen verdeelt. Figure from rig leest de rig en zet op hooguit 9 plekken een gewricht: nek, schouders, ellebogen, heupen, knieën. Nek en schouders zijn kogels, ellebogen en knieën scharnieren die op een vaste hoek stoppen. Blender-ervaring niet nodig. / Probeer eerst de gratis versie: daar zet je elk gewricht zelf, Pro doet de belangrijkste in één keer. ◆Binnen 14 dagen op verzoek alles terug. MoguLive schreef erover (inhoud van toen). / ◆Past het bij jouw personage? De kleding maakt veel uit. Gaat makkelijk: rok of jurk boven de knie met ruimte tussen de benen. Gaat moeilijk: lange jas of broek met benen aan elkaar; die worden één stuk en knieën en heupen vallen dan meestal weg. ◆Proeven, 30 cm, Blender 5.3, één klik: voorbeeldavatar in rok alle 9; jurk 8; korte rok 6; vier in broek of lange jas 3, 3, 2, 0. Nek en schouders vallen ook vaak weg. / Nodig: personage met rig, Blender 4.5 of nieuwer, printer of printservice. / Let op: liefst 25 cm of hoger; gezicht en haarpunten grover; ogen en kleur komen niet mee; niet getest met avatars van BOOTH; paneel vooral Engels, Japanse gids; ◆figuren verkopen mag niet, alleen eigen gebruik. / Beelden zijn renders en schermbeelden, geen foto's van prints; het VRoid-figuur ◆in witte kleding heeft 8 gewrichten (nek vast), de robot 9 en 10 delen; de voorpoten van de hond gebruiken botnamen van armen. / Eenmalig ¥3.000, updates van 1.x gratis.

### 5.2 Blok できること: twee regels vervangen (eerste en vijfde), rest blijft
```
・Figure from rig：リグを読み取って、ボタンひとつで最大9か所に関節を配置します。入る数は、モデルの服装や大きさで大きく変わります（上のテスト結果をご覧ください）。
```
```
・一部の関節がスキップされることがあるので、警告が出ていなくても、プリントする前にすべての関節を確認してください。
```
**NL:** ◆Leest de rig en zet met één knop op hooguit 9 plekken een gewricht; hoeveel lukt hangt sterk af van kleding en maat (zie de proeven boven). / Soms wordt een gewricht overgeslagen, dus kijk alles na voor je print, ook zonder waarschuwing.

### 5.3 Blok 使い方｜How to Use｜사용방법 (hele blok, uit D43)
```
はじめに：Blenderで 編集 > プリファレンス > エクステンションを入手（Edit > Preferences > Get Extensions）を開き、右上の矢印 > ディスクからインストール（Install from Disk）でzipを選びます（zipは解凍しないでください）。

1. 読み込む：ファイル名の .vrm を .glb に変えて、ファイル > インポート（File > Import）> glTF 2.0 で開きます（Bone Dir は「Temperance」、日本語表示では「テンペランス（平均的）」）。FBXは、ファイル > インポート（File > Import）> FBX で開きます。
2. 大きさを決める：アーマチュアを選んで S キーで縮小し、高さを約30 cmにします。メッシュを選んで N キーを押すと、「アイテム」（Item）タブの「寸法」（Dimensions）の Z で確認できます。
3. 下準備：N キー > Click Joints タブを開き、キャラクターの体を選んで「Check mesh」。not watertight と出たら「Make watertight」を押します。
4. 関節を入れる：ファイルのコピーを保存してから、「Figure from rig」をクリック。全身で数分、細かいモデルでは10分以上かかります。計算中はBlenderが止まったように見えます。
5. 確認して書き出す：関節ごとの曲がる角度を確認し、.blend を保存してから「Export STL」（日本語表示では「STLをエクスポート」）を押します。パーツごとにSTLができます。

全身をプリントする前に、まず関節を1か所だけプリントして、きつすぎないか、ゆるすぎないかを確かめてください。警告が出ていなくても、すべての関節を確認してください。
（VRM 1.0 で書き出したファイルは、まだ個別に確認していません。）
日本語ガイド：https://dortus.com/ja/click-joints/vroid/?utm_source=booth-ja-pro
```
**NL:** Vooraf: zip installeren, niet uitpakken. 1 inladen (.vrm wordt .glb, of FBX). 2 op ongeveer 30 cm zetten. 3 Check mesh, zo nodig Make watertight. 4 kopie bewaren, Figure from rig; enkele minuten tot meer dan 10, Blender lijkt dan vast te zitten. 5 hoeken nakijken, opslaan, Export STL. Print eerst één gewricht. VRM 1.0 nog niet apart nagekeken. Japanse gids.

### 5.4 Blok 正直に｜Honest notes｜솔직한 안내 (hele blok)
```
・大きさ：高さ約25 cm以上がおすすめです。スカートのVRoidサンプルアバターでは、25 cmと30 cmで9か所すべて、17 cmでは4か所だけに関節が入りました。
・顔の仕上がり：VRoidのモデルはすき間のある（閉じていない）形なので、「Make watertight」で約0.5 mmの細かいブロック（ボクセル）から形を作り直します（高さ30 cmの場合）。そのため、顔・目・髪の毛先は元のモデルより粗くなり、細かい部分はつぶれることがあります。
・色：STLに色は付きません。画像の色や目は、レンダーで元のモデルの色を重ねたものです。
・結果はキャラクターごとに違います。VRoidの結果は、ページ上部の「テスト結果」をご覧ください。Mixamo形式のリグを入れた自作のテスト用フィギュアでは、以前のバージョンのProで7か所でした（股関節は入りませんでした）。ほかのMixamoモデルでは、もっと少なくなることがあります。
・BOOTHで購入したアバターでは、まだテストしていません。
・アドオンの画面表示は主に英語です。
```
**NL:** ◆Maat: zelfde voorbeeldavatar, 25 en 30 cm alle 9, 17 cm maar 4. Gezicht wordt grover (blokjes van ongeveer 0,5 mm). STL heeft geen kleur. ◆Eigen proeffiguur met Mixamo-rig: 7 met een eerdere Pro, zonder heupen; andere Mixamo-modellen kunnen lager uitkomen. Niet getest met BOOTH-avatars. Paneel vooral Engels.

### 5.5 Blok 無料版・Pro・Studio: de Studio-regel én de Gumroad-link eronder worden
```
・Studio（商用利用）：作ったSTL・プリント・フィギュアの販売には、商用ライセンス（Studio）が必要です。Pro には含まれません。
```
**NL:** Voor verkoop van STL's, prints en figuren is Studio nodig; dat zit niet in Pro.

### 5.6 Blok 無料デモ｜Free Pro demo: heel weghalen, titel en tekst

### 5.7 Blok よくある質問｜Q&A｜자주 묻는 질문 (hele blok)
```
Q. うちの子でも、うまくいきますか？
A. 腕と脚が体から離れているモデルほど、関節が入りやすくなります。ひざ上丈のスカートやワンピースは入りやすく、ロングコートや、左右の脚がくっついているズボンでは、ひざと股関節に入らないことがほとんどです。VRoid Studioで作ったキャラクターなら、書き出す前に服を替える方法もあります。無料版で1か所ずつ試せますが、Pro で何か所入るかまでは分かりません。

Q. Blenderも3Dプリンターも初めてですが、大丈夫ですか？
A. Blenderは、上の手順に出てくる操作だけで進められます。日本語ガイドもあります。3Dプリンターがない方は、STLデータを受け付ける出力サービスに頼めます。まず無料版で、関節を1か所入れてみるのもおすすめです。

Q. プリントした関節がきついとき、ゆるいときは、どうすればいいですか？
A. 関節を入れる前に保存したファイルに戻り、すき間（Clearance）を変えて入れ直せます。初期値は0.20 mmで、きついときは大きく、ゆるいときは小さくします。Pro には、すき間の違う小さな関節を試せる「Fit test」も入っています。仕上がりは、プリンターや素材によって変わります。

Q. うまくいかなかったら、返金できますか？
A. はい。購入から14日以内なら、ご希望に応じて全額返金します。thijs@dortus.com（英語）にご連絡ください。

Q. サブスクリプションですか？
A. いいえ、買い切りです。Pro 1.x のアップデートはすべて含まれます。

Q. VRoid以外のキャラクターでも使えますか？
A. リグ（アーマチュア）があれば使えます。Mixamo、Rigify、Auto-Rig Pro、Unreal、Character Creator、Biped、Daz と、VRChat の CATS・Unity Humanoid のボーン名を読み取ります。Blender 5.3・高さ30 cmのテストでは、Meshyで作ったキャラクター1体に9か所中4か所、Tripoの1体に5か所の関節が入りました。両ひざは2体とも入り、首は2体とも入りませんでした。リュックや上着、肩当てのない、すっきりした服装のキャラクターがおすすめです。リグがないときは、部位別ボタンで1か所ずつ置けます。

Q. 無料版から Pro にすると、何か失いますか？
A. いいえ。Pro には無料版の機能がすべて入っています。Pro を有効にすると無料版は自動でオフになり、関節と設定は .blend ファイルに残ります。

Q. 作ったフィギュアを販売できますか？
A. Pro は個人利用向けです。作ったフィギュアを販売する場合は、商用ライセンス（Studio）が必要です。
```
**NL:** 1 ◆Lukt het bij mij? Best als armen en benen los staan; rok of jurk boven de knie goed, lange jas of rakende broek meestal geen knieën en heupen; in VRoid Studio kun je voor het uitvoeren andere kleding kiezen; de gratis versie zegt niet hoeveel Pro zal zetten. 2 Alles is nieuw? Alleen de handelingen uit de stappen; geen printer: printservice. 3 Klemt of los: terug naar de bewaarde kopie, Clearance aanpassen, Fit test. 4 ◆Geld terug? Ja, binnen 14 dagen op verzoek, mail in het Engels. 5 Abonnement? Nee. 6 Andere personages: met rig ja (ongewijzigd). 7 Van gratis naar Pro raak je niets kwijt (ongewijzigd). 8 Verkopen? Pro is voor eigen gebruik, voor verkoop is Studio nodig.

### 5.8 Losse regels in blokken die blijven
- 動作環境, laatste regel: `・ロングコートや、左右の脚がくっついているズボンでは、ひざと股関節がスキップされることがほとんどです。` (NL ◆: bij lange jas of rakende broek vallen knieën en heupen meestal weg.)
- 利用規約, Studio-regel: `・Studio（商用利用）：作ったフィギュア・プリント・可動STLを販売できます。Pro には含まれません。` (NL: met Studio mag je verkopen; zit niet in Pro.)
- 更新情報: niets wijzigen. De film blijft.

## 6. Tags: 55 (nu 54; erbij 3Dフィギュア en 便利ツール, weg フィギュアデータ)
```
ツール, フィギュア, Blender, オリキャラ, 3Dデータ, 可動, ドール, うちの子, アバター, フィギュア化, アドオン, 球体関節, リグ, STL, 3Dプリンタ, 3Dプリント, 3Dプリンター, VTuber, VRM, VRChat, リギング, VRoid, 可動フィギュア, VRMモデル, 3Dプリント用データ, VRoid Studio, 関節, アクションフィギュア, addon, VRoidモデル, ブレンダー, STLデータ, add-on, Blender3D, 3Dプリンター用, 自作フィギュア, Mixamo, blender addon, Blenderアドオン, 3Dプリントデータ, ボールジョイント, 3D print, Rigify, 3MF, ヒンジ, フィギュア制作, ball joint, Blender拡張機能, VRoidフィギュア, アバターフィギュア, VRMフィギュア, VTuberフィギュア, フィギュア作り, 3Dフィギュア, 便利ツール
```
**NL van de nieuwe:** 3D-figuur, handig hulpmiddel. Weg: figuurdata (we verkopen geen kant-en-klaar figuur). ドール (pop) blijft alleen als de proef iets opleverde, zie stap 2.

## 7. Varianten
Eén variant, digitaal, ¥3.000, zonder naam (GEZIEN). **Niets wijzigen**, ook de zip niet. Geen Studio-variant zonder ja van Thijs.

## 8. Beelden op volgorde (map `C:/Users/thijs/Projects/dortus-uitgaven/winkelset-2212/winkel/`, alle zeven bekeken)
| Plek | Bestand | Tekst in beeld, NL |
|---|---|---|
| 1 | `booth-2412/tegel-ja-badge-1200x1200.jpg` | "Je eigen personage wordt een beweegbaar figuur." + "gratis versie beschikbaar" |
| 2 | `1e-ja-1200x1200.jpg` | zelfde kop; hond, VRoid en robot in delen |
| 3 | `2-960x540.gif` (2,6 MB) | beweging, zonder kop |
| 4 | `6-ja-1200x1200.jpg` | "Met één knop delen met gewrichten." |
| 5 | `8-ja-1200x1200.jpg` | "Gratis met de hand. Pro vanaf de rig." |
| 6 | `7-ja-1200x1200.jpg` | "Eén robot, 10 STL-delen" |
| 7 | `5-ja-1200x1200.jpg` | "Kogelgewricht en scharnier" |

**Blinde test niet geslaagd of geen uitslag op 29 dec:** laat het live beeld op plek 1 en zet 1e-ja, GIF, 6, 8, 7, 5 erachter; de tegel blijft weg. Slaagt 3-ja wel, dan `3-ja-1200x1200.jpg` op 1. De tekst klopt in elk geval.

## 9. Plaatsen op di 29 dec (hoofdchat, Chrome)
1. **Vandaag al:** wachtrijregel uit deel 1 pushen, en deel 5 laten keuren (vooral ◆). Slaagt de tegel, dan kijkt Daan er nog naar.
2. **29 dec na 05:08:** de poppenproef afsluiten volgens M65 deel 1 (plekken, bezoek `doll-2212`, orders, vragen). Geen order, vraag of 3 bezoeken: ook tag ドール weg. Wel: de oude alinea `自作ドールの…` met link terug boven ✅.
3. **Kopie maken** in `dortus-uitgaven/booth-pro-voor-2912/`: json, html en de zeven live beelden op volle maat. Uit het bewerkscherm ook elk blok apart kopiëren.
4. Titel (deel 4), dan 商品説明 (5.1).
5. Blokken 5.2 tot en met 5.8. Zoek elke oude regel op, vervang hem, voeg niets dubbel toe.
6. Tags (deel 6). Prijs, categorie, variant, zip en film niet aanraken.
7. Nieuwe beelden uploaden en ordenen (deel 8). Oude pas weghalen als de nieuwe goed staan; ja van Thijs 22 dec 14:59.
8. Voorbeeld bekijken op telefoonbreedte, dan één keer opslaan.
9. **Controleren** met `curl -s https://booth.pm/ja/items/9296907.json` en de gewone pagina. Moet er zijn: titel van 70 tekens, ¥3.000, 7 beelden, 55 tags (54 zonder ドール), `3、3、2、0か所` één keer. Moet nul keer voorkomen: `無料デモ`, `Pro demo`, `購入者の方`, `gumroad`, `$49`, `首をかしげたり`. Klik daarna de drie links en kijk of de GIF beweegt.
10. Tijd in geplaatst.md, 7 dagen met rust laten, op 5 jan M65 deel 2 opnieuw meten (nu 19 hartjes, GEZIEN vandaag).

**Terugdraaien:** fout in één veld: dat veld terug uit de kopie van stap 3 en opnieuw opslaan. GIF weigert: weglaten, de rest schuift op. Zakt Pro op 5 jan bij twee of meer zoekwoorden meer dan 3 plekken: alleen de oude titel terug, `VRoid・VRMアバターをフィギュア化｜3Dプリントで作る可動フィギュア【Blenderアドオン】Click Joints Pro`. De uitslag van de klant en de gratis demo komen bij terugdraaien niet terug.

## 10. Vraag aan Thijs: Studio als eigen artikel op BOOTH?
**Voor:** wie op BOOTH figuren wil verkopen, kan de licentie daar dan ook kopen, terwijl de pagina nu zegt dat Studio nodig is maar niet waar. **Tegen:** het is een tweede pagina om bij te houden, met kans dat iemand per ongeluk de duurdere koopt, en er is op BOOTH pas één verkoop van Pro. **Mijn advies:** ja, met dezelfde zip en een korte Japanse pagina, maar pas na de meting van 5 jan, en Thijs kiest de prijs (elders $49; MoguLive noemde ¥7.800).

## 11. Buiten deze pagina
- `/ja/click-joints/vroid/`, waar 5.3 naartoe linkt, raadt nog de gratis Pro-demo aan, en `/ja/avatar/` biedt hem aan (curl vandaag). Zolang dat zo is, krijgt een BOOTH-koper hem via de gids alsnog aangeboden. Weghalen op dortus.com is de open vraag aan Thijs uit D67.
- Gratis BOOTH-pagina 9296940: de vervangzin in D43 deel 9 noemt de gratis demo. Neem daar: `Pro で入る関節の数は、モデルの服装や大きさで大きく変わります。テスト結果は、上のPro版のページをご覧ください。` (NL ◆: hoeveel gewrichten Pro zet hangt sterk af van kleding en maat; zie de proeven op de Pro-pagina.)
