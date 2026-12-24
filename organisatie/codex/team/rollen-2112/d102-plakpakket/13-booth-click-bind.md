# 13 · Click Bind · BOOTH
**Pagina:** https://dortus.booth.pm/items/9410457
**Bewerken:** https://manage.booth.pm/items/9410457/edit (staat in onze documenten)
**13.1, 13.2, 13.15 en 13.16 zijn voor 0.2.5: pas plakken als die zip aan staat en 0.2.3 uit (niet wissen).** Zelfde wissels in `../v5-bind-025/booth.txt`. Blijft 0.2.3 staan: `13-booth-click-bind-024.md`, met M6 tot M8 uit keuring-d104. Terug: `../v5-bind-025/terug-booth.txt`, samen met de oude zip. Geen moedertaalspreker heeft het Japans gelezen.
**Controle na opslaan** (vanuit deze map): `python -X utf8 controle.py 13`
**Terugdraaien:** zet per veld de tekst onder "Zoek" terug en sla op. Een zin over een koper komt nooit terug.

## 1. Nu, eerst

### 13.1 · ■ 使い方, stap 1
**Bron:** V8, keuring-d107
**Zoek:**
```
1. 念のため、ファイルのコピーを保存してください（変形ボーンの既存ウェイトは上書きされます）
```
**Wordt:**
```
1. ファイルを保存してください。メッシュにすでにウェイトがある場合、Click Bind は元のウェイトを同じファイル内のメッシュのコピー（名前に「before Click Bind」が付きます）に保存してから、新しいウェイトに置き換えます
```

### 13.2 · 【English】, hele alinea
**Bron:** M6 uit keuring-d104 met V8 uit keuring-d107
**Zoek:**
```
Click Bind binds a character to the rig it already has when Blender's Automatic Weights fail with "Bone Heat Weighting: failed to find solution". On a VRoid avatar where Automatic Weights left most of the vertices without weights, Click Bind left none. You need a rig that fits the character; you may still need to paint some weights by hand. Blender 4.2 and newer. The add-on UI is in English.
```
**Wordt:**
```
Click Bind tries another way to bind a character to its rig when Blender's Automatic Weights fail with "Bone Heat Weighting: failed to find solution". Save your file first. Click Bind saves the weights your meshes already have in a copy of the mesh, then replaces them. Try the free options before you buy. On 98 test characters, Click Bind gave a usable start (a bind you can pose and touch up, not a finished job) on 45, a voxel copy on 40, the free add-on Surface Heat Diffuse Skinning on 30 and Automatic Weights on 8. We used eight of these characters while building Click Bind. On the other 90, it was 37 with Click Bind, 35 with the voxel copy, 26 with Surface Heat and 5 with Automatic Weights. VRoid and anime avatars did worse: 4 of 13 with Click Bind. You need a rig that fits the character, and you may still need to paint some weights by hand. Blender 4.2 and newer. The add-on UI is in English.
```

### 13.3 · 注意 (let op), punt over VRoid
**Bron:** plaklijst 8.1 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
・VRoidのサンプルアバター3体では、「自動のウェイトで」が失敗して数千の頂点にウェイトが入りませんでしたが、Click Bind ではすべての頂点にウェイトが入り、上げた腕と曲げたひざがリグについて動きました。スカート、靴、肩は確認して、必要ならウェイトを手で直してください
```
**Wordt:**
```
・VRoidのキャラは結果に差があります。サンプルアバター3体ではすべての頂点にウェイトが入り、上げた腕がリグについて動きましたが、ひざを約80度曲げると、ひざのすぐ上がつぶれ、靴も伸びて形が崩れました。別の7体のうち2体では、9割以上の頂点が空のままでした
```

### 13.4 · こんな人に (Voor wie), punt 3
**Bron:** plaklijst 8.2 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
・VRoidなどのアニメ調キャラで、服が重なっている・穴が開いているモデルを動かしたい
```
**Wordt:**
```
・無料の方法（ページ下の「注意」を参照）を試しても、うまくいかなかった
```

### 13.5 · Alinea direct onder de foutmelding
**Bron:** plaklijst 8.3 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
腕のボーンを上げても、腕が動かない。
モデルもリグもできているのに、キャラが動かない。Click Bind は、そのあいだをつなぐBlenderアドオンです。メッシュとアーマチュアを選んで「Bind to rig」を押せば、キャラにポーズをつけられます。
```
**Wordt:**
```
腕のボーンを上げても、腕が動かない。
Click Bind は、そんなときに別の方法でバインドを試すBlenderアドオンです。メッシュとアーマチュアを選んで「Bind to rig」を押すと、ウェイトを計算して割り当て、直しが必要なところをレポートで表示します。結果はモデルによって変わります。
```

### 13.6 · Nieuw blok, direct na 比較 (vergelijking)
**Bron:** plaklijst 8.4 met M7 uit keuring-d104 (gekeurd) · **Ja van Thijs:** vraag 1
**Let op:** Derde punt erbij uit d65: gratis voxelkopie 40, acht eigen figuren, en 37, 35, 26, 5 op de andere 90. Anders botst BOOTH met Gumroad.
**Zoek:** niets, dit veld komt erbij of wordt helemaal overschreven.
**Wordt:**
```
■ 98体でのテスト
リグ付きのキャラ98体から元のウェイトを消し、Blender 5.3で付け直して（読み込み時の「ボーンの方向」は Temperance）、ひとつのポーズで元のウェイトと比べました。
・1%を超える頂点にウェイトが入らなかったキャラ：「自動のウェイトで」82体、Click Bind 8体
・そのまま直し始められる結果になったキャラ：「自動のウェイトで」8体、Click Bind 45体
・無料の方法では、ボクセルコピー（ボクセル化したコピーからウェイトを転送）が40体、無料アドオンの Surface Heat Diffuse Skinning が30体でした
・98体のうち8体は、Click Bind の開発中に使ったキャラです。残り90体では、Click Bind 37体、ボクセルコピー35体、Surface Heat 26体、「自動のウェイトで」5体でした
・Click Bind でも、5体（うちVRoid 2体）では9割以上の頂点が空のままでした。空の頂点があるときは、レポートで警告します
・体がひと続きのメッシュのキャラでは13体中9体、ロボットや硬いパーツに分かれたキャラでは46体中22体、重ね着のキャラでは17体中6体、VRoidなどのアニメ調キャラでは13体中4体が、直し始められる結果でした
※「直し始められる結果」とは、ウェイトのない頂点が1%以下、位置がずれた頂点の数が本来動く頂点数の4分の1以下、辺の余分な伸びが身長の10%以下のものです。
```

### 13.7 · 比較 (vergelijking), laatste alinea
**Bron:** plaklijst 8.5 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
ただし、ひざを深く曲げると靴が裂けました。すべての頂点にウェイトが入っても、きれいなポーズになるとは限りません。
```
**Wordt:**
```
ただし、ひざを深く曲げると、ひざのすぐ上がつぶれ、靴も伸びて形が崩れました。これはうまくいった例です。すべてのキャラがこうなるわけではありません。
```

### 13.8 · 注意, eerste punt
**Bron:** plaklijst 8.6 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
・すでに「自動のウェイトで」がきれいに入るモデルなら、そのままお使いください。私たちのテストでは、きれいなモデルでは Click Bind のほうが良くなることはありませんでした
```
**Wordt:**
```
・すでに「自動のウェイトで」がきれいに入るモデルなら、そのままお使いください。「自動のウェイトで」でほぼすべての頂点にウェイトが入った16体では、Click Bind のほうが悪い結果が8体、良い結果が6体でした
```

### 13.9 · 注意, twee punten over KayKit en andere kits
**Bron:** plaklijst 8.7 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
・バージョン0.2から、パーツが分かれたKayKitのキャラにも使えるようになりました。KayKitのキャラ9体で試しました。0.1では頭の近くの手が伸びたり、服やベルトがひざといっしょに曲がったりしましたが、0.2では各パーツが自分のボーンだけに追従し、上げた腕と曲げたひざがリグについて動きました
・ほかのローポリキットはまだテストしていません
```
**Wordt:**
```
・KayKitのキャラ9体では、上げた腕と曲げたひざがリグについて動きました。ただし、KayKitは開発中に使ったキャラです。ほかの作者の、硬いパーツに分かれたキャラ21体では、直し始められる結果になったのは8体でした
・そでや腕がついてこないときは、「Separate parts」を Off にして、もう一度バインドしてください
```

### 13.10 · 注意, punt over Mixamo
**Bron:** plaklijst 8.8 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
・Mixamoの骨格を持つキャラ5体（Meshyで作ったもの1体、Tripoで作ったもの1体を含む）でも試しました。2体では、上げた腕と曲げたひざがリグについて動きました。別の2体では、ベルトの小物やとがった耳など一部に手直しが必要でした。手を腰に当てた1体では、0.2.1 では腕を上げると腰が引っぱられました。0.2.3 からは腰は動かず、わきの下のジャケットの布が少し伸びるだけです
```
**Wordt:**
```
・Meshyで作ったキャラ1体とTripoで作ったキャラ2体でも試しました。2体はリグについて動きましたが、一部に手直しが必要でした。Tripoのもう1体では、どの頂点にもウェイトが入りませんでした
```

### 13.11 · 注意 (let op), nieuw punt onderaan
**Bron:** plaklijst 8.9 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:** niets, dit veld komt erbij of wordt helemaal overschreven.
**Wordt:**
```
・まずは無料の方法をお試しください。Blenderだけでできる手順：https://dortus.com/ja/click-bind/gids/bone-heat-weighting-failed/?utm_source=booth-bind-gratis&utm_medium=winkel&utm_campaign=bind 。無料アドオンの Surface Heat Diffuse Skinning もあります。同じ98体のテストでは、元のウェイトに近かったのは Surface Heat が49体、Click Bind が44体、ほぼ同じが5体で、処理は Surface Heat のほうが速く終わりました。直し始められる結果は Surface Heat 30体、Click Bind 45体でした
```

### 13.12 · 注意 (let op), nieuw punt over snelheid, onder 13.11
**Bron:** plaklijst 8.10 met M8 uit keuring-d104 (gekeurd) · **Ja van Thijs:** vraag 1
**Zoek:** niets, dit veld komt erbij of wordt helemaal overschreven.
**Wordt:**
```
・処理時間：テストに使ったクラウドPCでは98体中91体で10秒未満、最長54秒でした。ノートPCではもっとかかり、以前の20体のテストでは約17秒が目安でした。約3万9千頂点のゲーム用の兵士1体は、15分でテストを打ち切った時点で、まだ終わっていませんでした
```

### 13.15 · ■ 対応環境, eerste regel (4.3 weg, want 0.2.5 draaide daar niet)
**Bron:** volgt uit V3, keuring-d107
**Let op:** Volgt uit V3, dat BOOTH niet noemt. Er gaat alleen iets weg.
**Zoek:**
```
・Blender 4.2 以降（4.2 LTS / 4.3 / 5.3 で動作確認）
```
**Wordt:**
```
・Blender 4.2 以降（4.2 LTS / 5.3 で動作確認）
```

### 13.16 · ■ 内容物
**Bron:** V8, keuring-d107
**Zoek:**
```
click_bind-0.2.3.zip
```
**Wordt:**
```
click_bind-0.2.5.zip
```

## 2. Nu, daarna

### 13.13 · 商品名 (naam)
**Bron:** plaklijst 8.11 (gekeurd: GOED) · **Ja van Thijs:** vraag 4
**Let op:** Bij nee: naam laten staan, de rest kan gewoon.
**Zoek:**
```
【Blenderアドオン】自動ウェイトで失敗するキャラも、リグにバインド｜Click Bind
```
**Wordt:**
```
【Blenderアドオン】自動ウェイトが失敗したときの、もうひとつの方法｜Click Bind
```

### 13.14 · Beeld met "25,152 of 25,152" (was plek 6)
**Bron:** plaklijst deel 18, plakblad-bind-2312 · **Ja van Thijs:** vraag 5
**Let op:** Eerst zelf bekijken en een kopie bewaren.
**Wordt:** weghalen, niets ervoor terug.
