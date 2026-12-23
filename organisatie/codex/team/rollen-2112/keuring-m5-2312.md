# Keuring M5: Click Bind Japans (BOOTH 9410457), wo 23 dec 2026, aparte keurder
**Uitslag: tags GOEDGEKEURD; naam, begin van de beschrijving en hulpartikel AANGEPAST. Niets geplaatst.** Alleen de tekst tussen de merktekens gebruiken.
Nagekeken: live pagina met curl, Japanse taalbestanden van Blender 4.2.23, 4.5 en 5.3.0 (5.0 tot 5.2 niet), zoeklijsten van BOOTH. Niet gedaan: de gratis stappen in Blender uitgevoerd, laten lezen door een Japanner.

## 1. Naam: AANGEPAST
Het slot "VRoid・ボーンヒートウェイトのエラーが出たら" was een losse rij zoekwoorden en geen lopende zin. ボーンヒートウェイト hoeft niet in de naam: daar staan we al op 1 en zijn we de enige uitslag; het blijft in tag en tekst. 失敗, エラー, ウェイト付け en VRoid staan er nu wel in, in één zin.
<!-- m5-naam-begin -->
自動ウェイトがエラーで失敗するキャラのウェイト付けに｜Click Bind【VRoidにも使えるBlenderアドオン】
<!-- m5-naam-eind -->
- Lengte: 60 tekens. De officiële grens van BOOTH vond ik niet. Onze Pro-naam van 66 tekens staat live, dus dit past; het concept had er 70.
- VRoid is een merk. Gewoon beschrijvend gebruik is hier gangbaar (【VRoid】, VRoid用) en onze Pro doet het ook. "VRoidにも使える" steunt op de drie geteste voorbeeldavatars op de pagina. Niet "VRoid公式" of "VRoid完全対応" schrijven.

## 2. Tags: GOEDGEKEURD
Alle 27 live tags blijven, deze vier erbij (samen 31; een ander item heeft er 71, dus het aantal past):
<!-- m5-tags-begin -->
自動スキニング, キャラクター, 自動のウェイト, オートウェイト
<!-- m5-tags-eind -->
Ze passen bij wat Bind doet. VRoid, VRM en Mixamo stonden er al. In de richtlijnen van BOOTH vond ik geen regel tegen zulke tags. Geen VRChat toevoegen.

## 3. Begin van de beschrijving: AANGEPAST
De twee zinnen zijn goed Japans, maar los erboven zetten geeft twee keer "Click Bind は…Blenderアドオンです". Vervang daarom alles vanaf de eerste regel tot aan "■ こんな人に" door:
<!-- m5-begin-begin -->
「ボーンヒートウェイト：一つ以上のボーンで解決に失敗しました」というエラーが出て、キャラのウェイト付けができない。
（英語版：Bone Heat Weighting: failed to find solution for one or more bones）

腕のボーンを上げても、腕が動かない。Click Bind は、そんなキャラのメッシュを今あるリグ（アーマチュア）につなぎ、ポーズをつけられるようにするBlenderアドオンです。メッシュとアーマチュアを選んで「Bind to rig」を押すと、ウェイトを計算して割り当てます。
<!-- m5-begin-eind -->
De rest van de beschrijving blijft staan.

## 4. Hulpartikel: AANGEPAST
- Stap 4 (回転・スケールを適用) eruit: volgens de broncode die M3 las, verandert dat de uitkomst niet vanzelf, en M3 zegt dat op onze Engelse gids. Daarvoor in de plaats: losse delen splitsen, de belangrijkste gratis stap die ontbrak.
- Volledige menupaden en toetsen erbij; "法線" is in het menu ノーマル. Alle namen zijn gelijk in 4.2, 4.5 en 5.3.0.
- Waarschuwing bij het samenvoegen van punten, want ogen en lippen kunnen aan elkaar plakken. Titel eindigt nu op 対処法.
<!-- m5-artikel-begin -->
Blenderで「ボーンヒートウェイト：一つ以上のボーンで解決に失敗しました」と出たときの対処法

Ctrl+P の「自動のウェイトで」でこのエラーが出ると、ウェイトが入らず、ボーンを動かしてもメッシュがついてこないことがあります。まずは、Blenderの標準機能だけでできる方法から試しましょう。先にファイルのコピーを保存してください。

1. 重なった頂点をまとめる
編集モードで A キーを押して全選択し、「メッシュ → マージ → 距離で」を選びます。「結合距離」を大きくしすぎると、まぶたや唇までくっつくことがあるので、小さい値で試してください。

2. 孤立した頂点や辺を消す
もう一度全選択し、「メッシュ → クリーンアップ → 孤立を削除」を選びます。

3. 面の向きをそろえる
全選択したまま、「メッシュ → ノーマル → 面の向きを外側に揃える」を選びます（Shift+N）。

4. パーツを分けて試す
目、ボタン、重なった服などが原因のこともあります。編集モードで全選択して P キーを押し、「構造的に分離したパーツで」を選ぶと、パーツごとに別のオブジェクトになります。オブジェクトモードに戻り、体から順に「自動のウェイトで」を試すと、どのパーツで失敗するのかがわかります。

1〜3は、ひとつ終えるごとに「自動のウェイトで」を試してください。きれいにウェイトが入れば、アドオンは必要ありません。

それでも失敗するときは
Click Bind（Blender 4.2以降、BOOTHで¥1,500）という有料アドオンを作っています。一時的なボクセルの面で自動ウェイトを計算し、その結果を元のメッシュに戻します。「自動のウェイトで」が失敗したVRoidのサンプルアバター3体では、すべての頂点にウェイトが入りました。

ただし、リグは作らないので、キャラに合ったアーマチュアが必要です。ひざを深く曲げると靴が裂けた例もあります。肩、靴、スカートはポーズをつけて確認し、必要なら手でウェイトを直してください。

参考：おもちゃラボ「ボーンヒートウエイトのエラーが出たときに試す5つの解決策」
<!-- m5-artikel-eind -->
Links: Click Bind naar `https://booth.pm/ja/items/9410457?utm_source=ja-gids-bone-heat&utm_medium=gids&utm_campaign=click-bind`; 参考 naar `https://nn-hokuson.hatenablog.com/entry/2017/08/30/195716` ("ウエイト" is daar zo gespeld, laten staan). De genummerde regels en "それでも失敗するときは" worden tussenkoppen.

## 5. Waar op dortus.com/ja/
**`https://dortus.com/ja/click-bind/gids/bone-heat-weighting-failed/`**, als Japanse tegenhanger van de Engelse gids van M3, met hreflang over en weer. Beide adressen gaven 404 tijdens deze keuring: de Engelse pagina eerst of tegelijk plaatsen.
- Link erheen vanaf `/ja/click-joints/docs/` (blok "このメッセージが出たら") en `/ja/click-joints/vroid/`; daarna in `sitemap.xml`. `/ja/click-bind/` bestaat niet (404): daar niet naar linken.
- Niet onder `/ja/avatar/gids/`: die gidsen gaan over figuren printen, een andere lezer.

## Beweringen
Alle beweringen over Click Bind in deze teksten staan ook op de live pagina. Geen belofte dat het altijd lukt, geen "enige" of "beste", niets over printen.
