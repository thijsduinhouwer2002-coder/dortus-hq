STATUS: GEKEURD (keuring-2026-12-11-twijfelblok-booth.md, nakeuring akkoord; kan "ある購入者の方の" verwerkt). Hoofdchat plakt. GEPLAATST door hoofdchat 11 dec op BOOTH 9296907 (5982 tekens, "Successfully saved", curl .json GEZIEN).

# BOOTH Click Joints Pro: twijfelblok in het Japans (11 dec 2026)

Item: https://dortus.booth.pm/items/9296907 . Bron van de huidige tekst: `https://booth.pm/ja/items/9296907.json`, veld `description`, opgehaald met curl op 11 dec (5985 tekens). Na de wijziging: **5982 tekens** (grens 6000; regeleinden één keer geteld, zoals BOOTH de huidige 5985 accepteerde).
Inhoud gelijk aan het gekeurde blok in `2026-12-11-twijfelblok.md` (dortus.com, Gumroad, Superhive, itch), zonder de regel over geld terug: BOOTH biedt dat niet zelf. Het blok vervangt de Pro-demo-alinea, zodat het aanbod er niet twee keer staat (zoals op Superhive). Ruimte komt uit de changelog, de testalinea en de Engelse slotzin.

## Plakregels (hoofdchat, BOOTH-beheer, Pro-item, beschrijving)
Vier wijzigingen, in deze volgorde. Na opslaan met curl nagaan dat `■ 自分のキャラクターで使える？` op de pagina staat en `■ 無料デモ` niet meer.

### 1. Vervang de hele alinea "■ 無料デモ" (twee regels) door:
```
■ 自分のキャラクターで使える？
1. まず無料版で試せます：無料版 Click Joints を入れ、キャラクターを高さ約30 cmにして、肩にボールジョイントを1つ置いてみてください。緑は Good fit、黄色は壁が薄めですが入ります。「Too thin here」と出るときは、たいていはフィギュアが小さすぎるのが原因です。無料版：https://dortus.booth.pm/items/9296940
2. Pro はリグから作ります：アーマチュアを読み取り、関節とヒンジを自動で配置します。
3. それでも迷ったら、キャラクターを送ってください：リグ付きのモデル（FBX、GLB、.blend、VRM）を件名「Pro demo」で thijs@dortus.com へお送りください。Pro を使った画像（レンダー）と、入った関節・スキップした関節の正直なメモを無料でお送りします（返信は英語）。結果はモデルごとに違います。VRoidのサンプルアバターでは9つの関節すべて、標準的な Mixamo のフィギュアでは7つ（高さ30 cmでは股関節がほかの関節に近すぎました）、ある購入者の方の Mixamo モデルでは両ひじの2つだけでした。そのため、まずはお手持ちのモデルでお見せします。モデルはこのデモにだけ使います。
```
Oud (weg):
```
■ 無料デモ：お手持ちのキャラクターで Pro を試します
Pro がお手持ちのキャラクターに使えるか気になる方は、リグ付きのモデル（FBX、GLB、.blend、VRM）を件名「Pro demo」で thijs@dortus.com にお送りください。こちらで Blender で Pro を使い、パーツに分けて関節を入れたフィギュアの画像（レンダー）をお送りします。すべての関節が自動で入るとは限りません。入らなかった関節も、そのままお見せします。モデルはこのデモにだけ使います。返信は英語になります。
```

### 2. In "テストした結果（正直に）": vervang de alinea door:
```
Version 1.2.15 で、VRoidのサンプルアバター1体を高さ300 mmにしてテストし、9つの関節がすべて入りました。Version 1.2.16 からは、VRoidアバターの脚は必ず1本ずつ別のパーツになります。股関節は、脚を前に振るヒンジです（立つ・歩くポーズ向け）。脚を後ろや横には動かせません。裾が開いたワンピースは、Version 1.2.18 からなめらかに閉じた形で残ります。ばらばらの薄いスカートのパーツは、プリントするフィギュアから外されます。アバターごとに結果は違うので、Pro が表示する一覧を確認してください。
```
Weg uit de oude alinea: de testcijfers van 4 avatars (6 naar 8 gewrichten), "0〜60度", "ギザギザや穴のない" en de testomstandigheden 1.2.18. Niets nieuws erbij.

### 3. Changelog: vervang de regel "Version 1.2.21：..." door:
```
Version 1.2.21：Figure from rig と Knee ボタンで作る膝のヒンジは、軸が膝の中央に来るようになりました。削る量が減り（テストした3体で37〜53%減）、曲がる範囲は同じです（VRoid の AvatarSample_D、MakeHuman、Rigify でテスト）。基本ポーズで曲がった肘にも、View direction の Place hinge でヒンジを配置できます（MakeHuman でテスト）。
```

### 4. Haal de laatste regel weg:
```
If you like it, a ♡ on BOOTH helps us a lot. We would love to hear how your figure turned out.
```
(De Japanse regel erboven blijft.)

## Getallen (GEZIEN)
- 9 van 9 (VRoid AvatarSample_D), 7 (standaard Mixamo-figuur, heupen te dicht bij andere gewrichten op 30 cm): demostraat 11 dec, Pro 1.2.21, Blender 5.2.5 (`commercie/antwoorden/sjabloon-pro-demo.md`).
- 2, beide ellebogen (Mixamo-model van een koper, 10 dec): `organisatie/voorraad/bevindingen-mixamo-2026-12-10.md`.
- 37 tot 53% minder weggesneden: uit de bestaande changelogregel 1.2.21.

## Meten
- Pro-demo-mails met "BOOTH" als antwoord op "waar zag je het aanbod?" (demo-antwoord) en het hartjestal in `meters/stand.md`.

## Volledige nieuwe beschrijving (ter controle, 5982 tekens)
```
自分のキャラクターが、好きなポーズで机の上に。VRoid・VRChatアバターやMixamoなど、リグ付きのキャラクターを3Dプリント用の可動フィギュアにするBlenderアドオン（Blender addon）です。

肩と首にはボールジョイント（球体関節）、ひじ・ひざ・股関節にはストッパー付きヒンジ。Rig in. Joints out.（リグを読み込めば、関節はおまかせ。）VRoid（.vrm）、Blenderでリグを入れたモデル、MeshyやTripoなどのツールで作ったモデルに対応しています。

Blenderの経験は不要。キャラクターを読み込んで、Figure from rig をクリックして、STLで書き出すだけ（3クリック）。

MixamoやVRChatのFBXは、読み込んだら高さ約30cmにスケールしてから Figure from rig をクリックしてください。Mixamo、CATS、Unity Humanoid のボーン名を読み取ります。

English: your VRoid or VRChat avatar, standing on your desk in any pose. A Blender addon that turns it into a poseable 3D print figure with ball joints and hinges; no Blender experience needed.

■ 無料版・Pro・Studio のちがい
・無料版（¥0）：ボールジョイントとピンジョイントを1か所ずつ配置。曲がる角度の表示、フィット判定の色、Auto size、mm単位のクリアランス、Make watertight、STL・3MF書き出し。https://dortus.booth.pm/items/9296940
・Pro（¥3,000・個人利用）：無料版のすべてに加えて、Figure from rig（ボタンひとつでフィギュア全体、ストッパーの角度はリグから）、90°・115°・135°で止まるヒンジ、リグなしでも使える部位別ボタン6つ、足首、Fit test strip、Make figurine（台座と磁石穴付きの一体フィギュア）、VRoidアバター対応。1人で、自分の制作に。
・Studio（¥7,800・商用利用）：Pro と同じzipに、商用ライセンスが付きます。作ったフィギュア・プリント・可動STLを販売できます（依頼制作・コミッションも可）。最大5人まで。
※ BOOTHで Studio を選べない場合は、こちらから：https://duinhouwer8.gumroad.com/l/click-joints-pro?option=Lzd8uGgbNKd3Wcu8rV1RBQ%3D%3D&utm_source=booth&utm_content=studio

■ VRoid・VRChatアバターを可動フィギュアに
VRoid Studioで作ったアバター（VRChatで使っているものも）は、すでにリグを持っています。Click Joints Pro はそのリグを読み取り、ひじとひざはストッパー付きのヒンジ、肩と首はボールジョイントにして、3Dプリントできる可動フィギュアにします。
※ VRoidアバターには Version 1.2.15 以降をお使いください。

VRM 0.x と 1.0 について：Click Joints に VRM 専用の読み込み機能はありません。VRM ファイルの中身は glTF（.glb）なので、拡張子を .glb に変えて Blender 標準の glTF インポーターで開きます。テストに使ったのは VRoid のサンプルアバターです。VRM 1.0 で書き出したファイルは、まだ個別に確認していません。

手順（Blender を少しだけ使います）
1. VRM の拡張子を .vrm から .glb に変え、File > Import > glTF 2.0 で開きます。Bone Dir は「Temperance」にしてください。ボーンが正しい向きになります。
2. アーマチュアを選んで S キーで拡大・縮小し、高さを約30 cm（Item タブで約0.3 m）にします。アニメ調の細い腕にヒンジを入れるには、ある程度の大きさが必要です。
3. Nキーで「Click Joints」タブを開き、「Check mesh」を押します。メッシュが閉じていない（not watertight）と表示されたら、「Make watertight」を押します。
4. 「Figure from rig」を押し、一覧を確認します。各関節の可動域と、スキップした関節の理由が表示されます。
5. 「Export」で、パーツごとに STL または 3MF（mm単位）を書き出します。

テストした結果（正直に）
Version 1.2.15 で、VRoidのサンプルアバター1体を高さ300 mmにしてテストし、9つの関節がすべて入りました。Version 1.2.16 からは、VRoidアバターの脚は必ず1本ずつ別のパーツになります。股関節は、脚を前に振るヒンジです（立つ・歩くポーズ向け）。脚を後ろや横には動かせません。裾が開いたワンピースは、Version 1.2.18 からなめらかに閉じた形で残ります。ばらばらの薄いスカートのパーツは、プリントするフィギュアから外されます。アバターごとに結果は違うので、Pro が表示する一覧を確認してください。

■ 自分のキャラクターで使える？
1. まず無料版で試せます：無料版 Click Joints を入れ、キャラクターを高さ約30 cmにして、肩にボールジョイントを1つ置いてみてください。緑は Good fit、黄色は壁が薄めですが入ります。「Too thin here」と出るときは、たいていはフィギュアが小さすぎるのが原因です。無料版：https://dortus.booth.pm/items/9296940
2. Pro はリグから作ります：アーマチュアを読み取り、関節とヒンジを自動で配置します。
3. それでも迷ったら、キャラクターを送ってください：リグ付きのモデル（FBX、GLB、.blend、VRM）を件名「Pro demo」で thijs@dortus.com へお送りください。Pro を使った画像（レンダー）と、入った関節・スキップした関節の正直なメモを無料でお送りします（返信は英語）。結果はモデルごとに違います。VRoidのサンプルアバターでは9つの関節すべて、標準的な Mixamo のフィギュアでは7つ（高さ30 cmでは股関節がほかの関節に近すぎました）、ある購入者の方の Mixamo モデルでは両ひじの2つだけでした。そのため、まずはお手持ちのモデルでお見せします。モデルはこのデモにだけ使います。

■ 実際の3Dプリンター向けの設計
・クリアランスはmm単位。初期値は0.20 mmで、ボール・ピン・ヒンジすべてに使われます。
・Fit test strip：クリアランス0.10〜0.30 mmの小さな関節が5つ、それぞれ番号付き。プリントして、ガタつかずに回る番号をクリアランスに設定します。
・ストッパー：ヒンジは90°・115°・135°、またはリグの制限角度で止まります。逆方向へのストッパーもあるので、ひざが逆に曲がりません。
・壁の厚さチェック：関節まわりの一番薄い壁が1.5 mm以上なら Good fit。0.8 mm未満なら関節は切り出さず、理由をパネルに表示します。
・閉じた（ウォータータイトな）パーツを、部位の名前付きで STL または 3MF（mm単位）に書き出し。3MF は Bambu Studio、PrusaSlicer、Cura で開けます。
・Make figurine：丸い台座と 6 x 3 mm の磁石用の穴が付いた一体のフィギュア。磁石が押し込めるよう、穴にはすき間があります。

■ できること
・Figure from rig：ボタンひとつでアーマチュアを読み取り、ひじとひざはストッパー付きヒンジ、肩と首はボールジョイント、股関節はボールジョイント（入らないときは、脚を前に振るヒンジを試します）にします。
・ストッパーの角度はリグから：ボーンに Limit Rotation（回転制限）コンストレイントがあれば、その角度（30°〜150°）でヒンジが止まります。片側に制限がなければ反対側の値を使います（左右反転）。制限がまったくなければ、部位ごとのプリセットを使います。
・すべての可動域をひと目で：各関節に数値付きの小さな角度ゲージ。パネルの一覧には、名前・種類・可動域・その可動域をどこから取ったかが並びます。
・できないときは正直に：入らない関節はスキップされ、その理由と試すべきことが一覧に表示されます。
・よく使われるボーン名に対応：Rigify、Mixamo、Auto-Rig Pro、Unreal、Character Creator、VRoid、3ds Max Biped、Daz。
・リグがなくても：肩・股関節・首・ひじ・ひざ・足首の6つのプリセット。3Dカーソルを置いて、部位をクリックするだけです。
・Make figurine：ポーズを付けたアバター（髪と服も）を、関節なしの一体のフィギュア（STL）にします。

■ ライセンス（プリントと販売について）
Click Joints のコードは GPL-3.0-or-later です。GPL で認められた権利（実行・調べる・改変・再配布）は、このページの内容で制限されません。ご購入いただくのは、すぐ使えるzip、12か月のアップデート、困ったときのサポート、そして下記の「作ったものをどう使ってよいか」の約束です。
・無料版：GPL のコードで、GPL で認められた範囲なら何にでも使えます。作ったものを販売する場合は、Studio を選んでいただけるとアップデートを続ける力になります。
・Pro（¥3,000・個人利用）：1人で、ご自分で楽しむフィギュアやプリントに。作ったSTL・プリント・フィギュアは販売しないでください。販売したい場合は Studio をお選びください。
・Studio（¥7,800・商用利用）：最大5人のチームや事業者向け。Click Joints で作ったフィギュア、プリント、可動STLを販売できます（依頼制作・コミッションも可）。アバター制作者の方は、ご自分のアバターの購入者向けに、プリントできる可動フィギュアを特典として用意することもできます。
・「Click Joints」と「Dortus」の名前は当社のものです。当社の名前でアドオンのコピーを販売しないでください。コード自体は GPL のままで、だれでも GPL（ソースコード付き）で共有・販売できます。
・キャラクターの権利：Studio は Click Joints 側の許可だけです。キャラクター自体をプリント・販売する権利（ご自分で作ったもの、または利用規約で許可されたもの）は別に必要です。購入したアバターは、プリントや販売をしてよいか利用規約を確認してください。
・Pro から Studio へ：注文番号を添えて thijs@dortus.com（英語で対応します）にご連絡ください。差額（30ドル）で Gumroad の Studio にアップグレードできるコードをお送りします。

■ 動作環境
・Blender 4.2以降。4.2 LTS、5.2 LTS、5.3でテスト済み。おすすめは Blender 4.5以降です。4.2では一部の関節を手動で配置する必要がある場合があります（どの関節かは一覧に表示されます）。
・Blender が動く Windows・macOS・Linux。
・腕と脚が分かれた、高さ約200 mm以上のフィギュアで最もよく機能します。リアルな体型で150 mmだと腕が細すぎてヒンジが入りません。その場合は一覧にそう表示されます。
・脚がくっついているフィギュア（ズボン、チュニックなど）では、股関節は理由付きでスキップされます。ひざは使えます。
・Pro には無料版 Click Joints の機能がすべて含まれています。アカウント、ライセンスキー、追加ダウンロードは不要です。
・アドオンの画面表示は英語です。

■ インストール
zipをダウンロードしたら、解凍せずに使います。Blenderで Edit > Preferences > Get Extensions > 右上の矢印 > Install from Disk を選び、zipを指定してください。3DビューポートでNキーを押し、「Click Joints」タブを開きます。

VRoidアバターを可動フィギュアにする手順（日本語ページ）
https://dortus.com/ja/avatar/?utm_source=booth-pro&utm_medium=winkel

■ サポート
不具合の報告：https://github.com/thijsduinhouwer2002-coder/click-joints/issues （Blenderのバージョン、クリックした操作、パネルに表示されたメッセージを書いてください）
メール：thijs@dortus.com（英語で対応します）

■ 更新履歴
Version 1.2.21：Figure from rig と Knee ボタンで作る膝のヒンジは、軸が膝の中央に来るようになりました。削る量が減り（テストした3体で37〜53%減）、曲がる範囲は同じです（VRoid の AvatarSample_D、MakeHuman、Rigify でテスト）。基本ポーズで曲がった肘にも、View direction の Place hinge でヒンジを配置できます（MakeHuman でテスト）。

Version 1.2.21。GPL-3.0-or-later。Made by Dortus.
気に入っていただけたら、BOOTHで♡（スキ）を押していただけると励みになります。作ったフィギュアの感想もお待ちしています。
```
