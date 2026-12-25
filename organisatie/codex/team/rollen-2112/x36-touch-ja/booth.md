# X36 · BOOTH: Click Together gratis · CONCEPT, niets geplaatst
**Past het? Ja.** In `commercie/geplaatst.md` staat geen BOOTH-vermelding van Click Together. De [richtlijnen](https://booth.pm/guidelines) (versie 8 juli 2026, GEZIEN) verbieden artikelen die vooral naar een ander artikel of een andere site leiden. Daarom zit de zip er echt in en staat Click Joints Pro alleen onderaan.

## Eerst nodig
1. Keuring van tekst en hoofdbeeld (nieuw product, dus Daan of Lotte, plus de blinde test).
2. Nieuwe beelden maken (zie Beelden). De drie bestaande zijn afgewezen (X37): van AnimeFreak vonden wij geen licentie.
3. /ja/touch/ moet live zijn, want de tekst verwijst ernaar.

## Vraag over hoe het gemaakt is: OPEN
- In de openbare richtlijnen staat geen plicht om te melden hoe iets gemaakt is (GEZIEN). Niet gekeken: hulppagina's (403), voorwaarden (robots.txt) en het formulier na inloggen.
- Letterlijk uit de [mededeling van 16 mei 2023](https://booth.pm/announcements/646): 「主にAI生成作品に顕著に見られる、同一の制作技術を用いたことによる他と差別化されていない作品を出品するショップに対しては、順次該当ショップの全出品物を検索結果に掲載しないようにいたします。」 Dit gaat over winkels met veel dezelfde werken, het is geen invulveld.
- Vraagt het formulier er wel naar: niets invullen, letterlijk overnemen en aan Thijs voorleggen.

## Velden
- **Naam:** 【無料】Click Together｜2人のキャラの手がちゃんと触れるポーズに【Blenderアドオン】
- **Prijs:** ¥0 · **Categorie:** 3Dモデル > 3Dツール・システム (zelfde vak als onze gratis Click Joints) · **Leeftijd:** 全年齢
- **Bestand:** `touch/click-together-0.1.4.zip` uit de site (sinds 24 dec live)
- **Tags:** 無料, ツール, Blender, ブレンダー, アドオン, Blenderアドオン, addon, blender addon, VRoid, VRM, Mixamo, うちの子, ポーズ, ペアポーズ, 2人ポーズ, カップル, 手つなぎ, 手繋ぎ, 握手, ハイタッチ, ハグ

## Beelden: alle drie de voorgestelde afgewezen (X37), er moet een nieuw beeld komen
- `og.jpg` en `panel-before-after.jpg`: man (siroihakumai) en paars haar (AnimeFreak). Van AnimeFreak geen bron of licentie gevonden.
- `two-characters-touching.jpg`: ook een tweede paar (zwart pak, kattenoren) waarvan de maker onbekend is.
- **Wel toegestaan:** dezelfde houdingen opnieuw met AvatarSample_D en AvatarSample_G (oude alfa, [OpenGameArt](https://opengameart.org/content/vroid-studio-cc0-models), DERDEN: CC0, zie `m31-licentie-2312.md`). Niet de D tot G uit VRoid Studio van nu.
- Maken: 1. vierkant hoofdbeeld, hand in hand, handen dichtbij, Japanse kop; 2. voor en na met paneel; 3. handdruk en high five; 4. een mislukte arm op de schouder. De tekst onder 画像について gaat al over deze nieuwe beelden. Gebruik je andere figuren, pas die regel dan aan.

## 説明文 (alles tussen de lijnen)
---
うちの子2人の手が、ちゃんと触れる。
2人のキャラクターを触れ合うポーズにする、無料のBlenderアドオンです。

Blenderで2人にポーズをつけると、手が浮いたり、突き抜けたりします。Click Together は、2人がちゃんと触れるところまで両方を動かします。2人を選んで、ポーズを選んで、ボタンを1回押すだけです。

■ 入っているポーズ
・手をつなぐ、握手、ハイタッチ、パンチを受け止める
　→ うまくいきます。テストでは1ポーズ約10〜30秒でした（遅いパソコンでは、もっとかかります）
・ハグ、肩に腕を回す
　→ うまくいくときと、いかないときがあります。直近のテストでは、ハグは4組中2組で成功、肩に腕を回すポーズはVRoidの2組とも失敗しました。1分以上かかることもあります

■ 使い方
1. zipをダウンロードします（解凍しないでください）
2. Blenderで「編集 > プリファレンス > エクステンションを入手」（Edit > Preferences > Get Extensions）を開き、右上の小さな矢印から「ディスクからインストール」（Install from Disk）を選んで、zipを指定します
3. キャラクターを2人読み込みます（VRoidの .vrm は、下の「VRoidのキャラクターを使う場合」をご覧ください）。2人が同じ場所に重なるので、1人を横に動かし、だいたい同じ大きさにそろえます
4. 3Dビューで N キーを押し、「Click Together」タブを開きます。2人とも選択して（2人目は Shift を押しながらクリック）「Use Selected」を押します
5. ポーズを選んで「Make Them Touch」を押します。気に入らないときは「Variation」の数字を変えて、もう一度押してください。Ctrl+Z で元に戻せます

■ VRoidのキャラクターを使う場合
Blenderだけでは .vrm ファイルを開けません。ファイルをコピーして拡張子を .vrm から .glb に変え、「ファイル > インポート > glTF 2.0」（File > Import）で読み込んでください。VRMアドオンで読み込んだキャラクターのボーンも読み取れるように作っていますが、うまくいかないときは .glb の方法でお試しください。

■ ご注意
・無料のテスト版です。今のポーズは上書きされるので、先にファイルを保存してください
・下ろした長い髪、広い袖、厚い服、とても大きい頭は、よく崩れます
・コントロールリグ（Rigifyで生成したリグ、IK付きのリグなど）にはまだ使えません。身長が2倍以上違う2人にも使えません
・できるのは静止ポーズです。VRChat用のポーズデータやアニメーションは作れません
・キャラクターのモデルは付属しません。アドオンの画面は英語です

■ 動作環境
Blender 4.2 以降。VRoid、Mixamo、Unreal系などのキャラクターでテストしました。

■ 画像について
アドオンを使った結果そのままで、手作業での修正はしていません。
キャラクター：VRoid Project の AvatarSample（初期のVRoid Studioアルファ版、OpenGameArtでCC0として公開）

■ くわしい説明
https://dortus.com/ja/touch/?utm_source=booth-touch&utm_medium=booth
動画（音声は英語、字幕は日本語）：https://youtu.be/UtrFjU8r1aY

■ ライセンス・サポート
GPL-3.0-or-later。どのポーズが崩れたか、BOOTHのメッセージで教えてください。日本語で大丈夫です。
気に入っていただけたら、♡（スキ）を押していただけると励みになります。

VRoidのキャラクターを、3Dプリントできる可動フィギュアにしたい方はこちら（有料アドオン Click Joints Pro。結果はモデルによって違います）：
https://dortus.com/ja/avatar/?utm_source=booth-touch-avatar&utm_medium=booth

[English] Free Blender add-on that poses two rigged characters until they really touch. Early version. Handshake, high five, holding hands and caught punch work well; hug and arm on shoulder are hit and miss. Plain skeletons only, no control rigs. Blender 4.2 and newer.
---
Nieuw ten opzichte van de Engelse pagina: "geen VRChat-poses of animatie", de uitslag van de laatste test (2 van 4 en 0 van 2) en het opzij schuiven van een figuur. De laatste drie komen uit de live video.
