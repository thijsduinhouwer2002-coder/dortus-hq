# Click Bind | BOOTH (betaald, ¥1,500)

**CONCEPT voor de hoofdchat.** Alleen het Japanse deel tussen de lijnen kopiëren. Opbouw afgekeken met curl (16 dec 2026) bij drie Blender-add-ons op BOOTH: SkinKit (booth.pm/ja/items/9078933, ¥1,500), 衣装ウェイト転送アシスタント (booth.pm/ja/items/8484493, ¥980) en Nyanneco Mini Weight Adjust (booth.pm/ja/items/8287686, ¥600). Zij gebruiken: titel met wat het doet plus 【Blenderアドオン】, eerst het probleem in één zin, dan ■-koppen (こんな人に, 特長, 比較, 使い方, 対応環境, 注意, 内容物, ご利用について), en onderaan een korte Engelse samenvatting. De Japanse foutzin komt letterlijk uit Blenders `ja.po` (zie `organisatie/codex/click-bind/vindbaar.md`). Beeld: het vierkant `producten/bind-to-rig/winkel/1-hoofdbeeld-1200x1200.jpg`, pas als "Free" eruit is. Keuring: `keuring.md` in deze map.

## 商品名

Click Bind｜「自動のウェイトで」が失敗するキャラをリグにバインド【Blenderアドオン】

## 価格

¥1,500

## タグ（提案）

Blender, アドオン, ウェイト, 自動ウェイト, スキニング, リギング, VRoid, ボーンヒートウェイト

## 説明文

---

「ボーンヒートウェイト：一つ以上のボーンで解決に失敗しました」
（英語版：Bone Heat Weighting: failed to find solution for one or more bones）

腕のボーンを上げても、腕が動かない。
モデルもリグもできているのに、キャラが動かない。Click Bind は、そのあいだをつなぐBlenderアドオンです。メッシュとアーマチュアを選んで「Bind to rig」を押せば、キャラにポーズをつけられます。

■ こんな人に
・Ctrl+P の「自動のウェイトで」で上のエラーが出る
・ウェイトが入らず、ボーンを動かしてもメッシュがついてこない
・VRoidなどのアニメ調キャラで、服が重なっている・穴が開いているモデルを動かしたい
・すでにキャラに合ったリグ（アーマチュア）がある

■ 比較（同じキャラ、同じリグ）
VRoid AvatarSample_D（T-ポーズ）をBlender標準のglTFインポーター（ボーンの方向：TEMPERANCE）で読み込み、元のウェイトを消してから、同じリグで2回試しました（Blender 5.3.0）。
・Blender標準の「自動のウェイトで」：25,152頂点すべてにウェイトが入りませんでした
・Click Bind：11.9秒で、ウェイトのない頂点は0。腕はリグについて動き、指も1本ずつ曲がりました
ただし、ひざを深く曲げると靴が裂けました。すべての頂点にウェイトが入っても、きれいなポーズになるとは限りません。

■ しくみ
選んだメッシュから一時的なボクセルの面を作り、その上でBlender標準の自動ウェイトを計算します。そのウェイトをなめらかにして、元のメッシュの各頂点に戻します（1頂点あたり最大4ボーン）。
・Smooth：ウェイトをなじませる強さ
・Fine hands：手のまわりだけ細かい面で計算（指を分けて動かすため）
・Keep left and right apart：左右のボーンのウェイトが混ざりにくくなります

■ 使い方
1. 念のため、ファイルのコピーを保存してください（変形ボーンの既存ウェイトは上書きされます）
2. オブジェクトモードで、キャラのメッシュとアーマチュアを選択
3. 3Dビューポートで N キー →「Click Bind」タブ →「Bind to rig」
　（または オブジェクト → ペアレント → Click Bind: bind to rig）
4. レポートで「ウェイトのない頂点」と「使われなかったボーン」を確認し、腕を上げる・ひざを曲げるなどのポーズで確かめてください

■ 対応環境
・Blender 4.2 以降（4.2 LTS / 4.3 / 5.3 で動作確認）
・Blenderエクステンション（zip）。追加インストール不要

■ 注意
・すでに「自動のウェイトで」がきれいに入るモデルなら、そのままお使いください。私たちのテストでは、きれいなモデルでは Click Bind のほうが良くなることはありませんでした
・腕を上げると胴体が少し引っぱられることがあります。服が違うボーンについていくこともあります。手でウェイトを直す必要が残る場合があります
・メッシュデータを他のオブジェクトと共有している、ミラーモディファイアーがある、変形ボーン名の頂点グループがロックされている場合は、何も変更せずに理由を表示して止まります
・リグは作りません。キャラに合ったアーマチュアを用意してください
・VRoidのサンプルアバター3体では、「自動のウェイトで」が失敗して数千の頂点にウェイトが入りませんでしたが、Click Bind ではすべての頂点にウェイトが入り、上げた腕と曲げたひざがリグについて動きました。スカート、靴、肩は確認して、必要ならウェイトを手で直してください
・パーツが分かれたローポリキャラ（KayKitなどのキャラクターキット）や、3Dスキャンした彫像には向いていません。頭の近くの手が伸びたり、コートのすそがひざのところで引っぱられたりします
・Mixamo・Meshy・Tripo のキャラはまだテストしていません
・アドオンの画面は英語です

■ 内容物
click_bind-0.1.0.zip（Blenderエクステンション）

■ インストール
Blenderで「編集 → プリファレンス → エクステンション」を開き、右上の ∨ メニューから「ディスクからインストール」を選んで、zipファイルを指定します（解凍しないでください）。

■ ご利用について
・作ったデータは商用・非商用を問わず自由にお使いいただけます。元のモデルの利用規約に従ってください
・アドオンは GPL-3.0 ライセンスです
・お問い合わせ：BOOTHのメッセージから（英語・日本語）
・画像のモデル：VRoid AvatarSample_D（CC0、VRoid Project）、CesiumMan by Cesium（Khronos glTF Sample Models、CC BY 4.0）

【English】
Click Bind binds a character to the rig it already has when Blender's Automatic Weights fail with "Bone Heat Weighting: failed to find solution". On a VRoid avatar where Automatic Weights left all 25,152 vertices without weights, Click Bind left none. You need a rig that fits the character; you may still need to paint some weights by hand. Blender 4.2 and newer. The add-on UI is in English.

---

Prijskeuze: ¥1,500 in plaats van ¥2,300 (= $14.99 bij ongeveer 153 yen per dollar, GOK), op moet-punt 2 van Daan: de directe concurrent SkinKit staat op BOOTH voor ¥1,500 met meer functies (GEZIEN 16 dec), en de andere weegtools voor ¥600 tot ¥980.
