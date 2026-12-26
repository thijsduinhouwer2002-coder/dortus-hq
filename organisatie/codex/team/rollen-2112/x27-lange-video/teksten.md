# X27 · Teksten voor YouTube, Engels en Japans · gekeurd en verbeterd door X35 (25 dec), niets geplaatst; het Japans is door geen Japanstalige gelezen

De tijden zijn GOK, met de wijzigingen uit `maak_film-x35.patch` erin. Neem de echte over uit `uit-hoofdstukken.txt` van de montage.

## Engels
**Titel** (65 tekens): `VRM to STL: Make Your VRoid Avatar 3D Printable in Blender (Free)`

```
Your VRoid avatar as a figure for your desk: turn the VRM into an STL in Blender, with a dress that stays in one piece. Free, step by step.
All steps in text: https://dortus.com/avatar/gids/vrm-to-stl/?utm_source=yt-vrm-stl-besch

A quick conversion copies the avatar as it is: clothes with no thickness, very thin hair, loose pieces. In this video you pose the avatar, set the size in millimeters, give the clothes and hair thickness, and turn it all into one closed model.

0:00 Your avatar on your desk
0:13 Why a quick conversion fails
0:36 Open your VRM in Blender
1:01 Pick a pose
1:32 Lock the pose and close the seams
2:04 Set the size in millimeters
2:47 Give the clothes and hair thickness
3:39 Turn it into one solid piece
4:06 The difference, seen from below
4:31 Check it and export the STL
5:03 Good to know before you print
5:25 Want to pose it afterwards?

The numbers in this video
Height: 300 mm. That is too tall for many printers, so pick your own height and divide it by the height Blender shows for your avatar.
Dress and hair: Solidify, Simple, 1.5 mm. For a figure of 150 mm, use about 1 mm.
A separate skirt instead of a dress? Try Complex first, and go back to Simple if you see spikes. In our tests Complex gave spikes on the hair of five of six VRoid models, and at the armpits of this dress.
Voxel Size: 0.5 mm. Set it before you click. A smaller number is sharper, but much heavier.

Stuck?
A key does nothing? Keep the mouse over the 3D view.
Windows hides .vrm at the end of the name? Turn on File name extensions in Explorer, under View.

Want to move the arms and legs afterwards?
That needs joints. We make a paid Blender add-on for it, Click Joints Pro. Results vary a lot: on our VRoid test avatars it placed anywhere from 9 of 9 joints to none. This free check gives you an estimate for your own avatar, and your file stays on your computer: https://dortus.com/click-joints/joint-check/?utm_source=yt-vrm-stl-check
For that route, keep the bones: don't convert the avatar to a mesh yourself.

Good to know
Use Blender 4.2 or newer; this was recorded in 5.3, with the waiting time cut. The images of the figure are 3D renders, not photos of a print. An STL has no color: the colors in the renders come from the avatar's own textures.
Avatar: AvatarSample_G (CC0), from "VRoid Studio CC0 models" on OpenGameArt. Printing an avatar someone else made? Check its license first.
VRoid is a trademark of pixiv. We're not affiliated with pixiv or the Blender Foundation.

#vroid #3dprinting #blender
```
**Tags** (Engels, dan Japans; samen onder 500 tekens): vrm to stl, vroid to stl, vroid 3d print, vroid studio 3d print, vroid export for 3d printing, 3d print vtuber, 3d print avatar, how to 3d print a character, blender solidify 3d print, blender voxel remesh, blender 3d print thin faces, vrm blender, vrm stl 変換, vroid 3dプリント, vroid フィギュア, アバター フィギュア化, blender ソリッド化, 3dプリンター フィギュア 自作

**Vaste reactie** (Engels en Japans in één reactie, zoals bij X33):
```
Printing smaller than 30 cm? Put your own height in the sum, and use about 1 mm of thickness at 15 cm. If a hair tip disappears, open the file you saved and make only that part thicker. Every step in text: https://dortus.com/avatar/gids/vrm-to-stl/?utm_source=yt-vrm-stl-reactie
Which avatar would you put on your desk? Stuck on a step? Tell us the time in the video and what you see.
日本語：30 cmより小さく作るときは、計算にその高さを入れます。高さ15 cmなら、厚みは約1 mmが目安です。髪の先が消えたら、保存したファイルに戻り、そこだけ厚くしてください。文章で読める手順はこちら： https://dortus.com/ja/avatar/gids/vrm-to-stl/?utm_source=yt-vrm-stl-reactie-ja
```

**Voor `meters/bronnen.py`, vóór het plaatsen** (elke link een eigen bron, geen utm_medium of utm_campaign meer): `yt-vrm-stl-besch`, `yt-vrm-stl-check`, `yt-vrm-stl-reactie`, `yt-vrm-stl-besch-ja`, `yt-vrm-stl-check-ja`, `yt-vrm-stl-reactie-ja`. Deze vervangen `yt-lang-vrm` en `yt-lang-vrm-ja`.

## Japans (als vertaling op dezelfde video, niet als tweede video)
**Titel** (50 tekens): `VRMをSTLに変換する方法：VRoidアバターを3Dプリント用フィギュアに【Blender・無料】`

```
VRoidのアバターを、机に飾れるフィギュアに。VRMをSTLに変換し、服がバラバラにならないように厚みをつける手順です。無料のBlenderでできます。
文章で読む（日本語）：https://dortus.com/ja/avatar/gids/vrm-to-stl/?utm_source=yt-vrm-stl-besch-ja

VRMをそのまま変換すると、服には厚みがなく、髪は細すぎ、パーツもばらばらのままです。この動画では、ポーズを決め、大きさをmmで合わせ、服と髪に厚みをつけて、1つの閉じた形にします。音声は英語、字幕は日本語です。

0:00 アバターを机の上に
0:13 変換するだけではうまくいかない理由
0:36 VRMをBlenderで開く
1:01 ポーズを決める
1:32 ポーズを固定して、切れ目をつなぐ
2:04 大きさをmmで決める
2:47 服と髪に厚みをつける
3:39 1つの閉じた形にする
4:06 下から見た違い
4:31 確認してSTLで書き出す
5:03 プリントの前に知っておくこと
5:25 あとからポーズを変えたいとき

動画で使った数字
高さ：300 mm。プリンターに入らないことも多いので、作りたい高さを自分で決め、「作りたい高さ ÷ Blenderに表示された高さ」で計算してください。
ワンピースと髪：ソリッド化、「シンプル」、1.5 mm。高さ150 mmなら、約1 mmが目安です。
日本語版のBlenderでは、厚み（Thickness）の欄は「幅」と表示されます。
ワンピースではなく、スカートが別のパーツになっている場合は、まず「複雑」で試し、トゲが出たら「シンプル」に戻します。私たちのテストでは、「複雑」にすると、VRoidモデル6体のうち5体の髪と、このワンピースの脇の下にトゲが出ました。
ボクセルサイズ：0.5 mm。ボタンを押す前に入力してください。小さくすると細かくなりますが、とても重くなります。

うまくいかないとき
キーを押しても動かない：マウスを3Dビューの上に置いてください。
Windowsで「.vrm」が見えない：エクスプローラーの「表示」から「ファイル名拡張子」をオンにします。

プリントしたあとも、腕や脚を動かしたい方へ
それには関節が必要です。私たちは、そのための有料Blenderアドオン「Click Joints Pro」を作っています。結果はアバターによって大きく違い、テストしたVRoidアバターでは、9か所すべてに入ったものから、1か所も入らなかったものまでありました。ご自分のアバターでどうなりそうか、先に無料で確認できます（結果は目安です。ファイルはアップロードされません）：https://dortus.com/ja/click-joints/joint-check/?utm_source=yt-vrm-stl-check-ja
この場合は、ボーンを残しておきます。自分でメッシュに変換しないでください。

ご確認ください
Blender 4.2以降をお使いください。動画は5.3で収録し、待ち時間はカットしています。フィギュアの画像は3Dレンダーで、プリントした写真ではありません。STLに色はありません。画像の色は、アバターのテクスチャをレンダーに使ったものです。
アバター：AvatarSample_G（CC0、OpenGameArtの「VRoid Studio CC0 models」）。ほかの人が作ったアバターは、プリントの前に利用規約を確認してください。
VRoidはピクシブ株式会社の商標です。Dortusは、ピクシブおよびBlender Foundationとは関係ありません。

#VRoid #3Dプリント #Blender
```

## Miniatuur (1280x720), eerst de blinde test
**A, eerste keus: voor en na.** Zelfde figuur twee keer, van schuin onder en groot tot aan de rand. Links de jurk in flarden, rood woord **SHREDDED**. Rechts de hele jurk, groen woord **SOLID**. Klein `3D render`. Twee woorden, geen logo, geen paars sjabloon. Bouwen zoals `touch-lang/miniatuur.py` (FLOATING / TOUCHING), die slaagde voor de blinde test.
**B: de droom.** Het figuur in kleur op het bureau, rechts groot **VRM → STL**, klein `3D render`.
**Japans** (alleen als YouTube een eigen miniatuur per taal toelaat, niet nagekeken): A met **バラバラ** en **つながった**.

## Japanse ondertitels per zin
Elke regel hoort bij dezelfde Engelse zin in `script.md`; tijden uit `uit.srt`. **Regels met ★ horen bij de nieuwe zinnen uit `maak_film-x35.patch`.** Komt de film zonder die patch online, neem dan voor deze regels de tekst uit commit `9e9fbaf22a3`. Boven de 34 tekens op twee regels zetten.

**1. `haak`**
- VRoidのアバターが、フィギュアになって机の上に。  
  *Your VRoid avatar, as a real figure on your desk.*
- でも、手順を1つ飛ばすと、服がバラバラになります。  
  *But skip one step, and the dress falls to pieces.*
- バラバラにしない方法を、無料のBlenderで紹介します。  
  *Here's how to keep it whole, for free, in Blender.*

**2. `waarom`**
- なぜでしょうか。  
  *So why does that happen?*
- アバターは、画面に映すために作られています。  
  *An avatar is made for a screen.*
- この服は1枚の面だけで、厚みがまったくありません。  
  *The dress is a single sheet, with no thickness at all.*
- 高さ30 cmにすると、髪のほとんどは1 mmより薄くなります。  
  *At thirty centimeters tall, most of the hair is thinner than a millimeter.*
- そして、顔、体、髪は別々のパーツです。  
  *And the face, the body and the hair are separate pieces.*
- 画面では問題ありませんが、プリンターではそうはいきません。  
  *A screen doesn't mind. A printer does.*

**3. `import`**
- まず、VRoid StudioからキャラクターをVRMで書き出します。  
  *First, export your character from VRoid Studio as a VRM file.*
- VRMの中身は、実はglTFという形式です。  
  *A VRM is really a glTF file with another name.*
- コピーを作って、拡張子を .vrm から .glb に変えます。  
  *So make a copy, and change dot VRM to dot GLB.*
- Blenderで、最初の立方体を消します。  
  *In Blender, delete the cube.*
- ファイル > インポート > glTF 2.0 を選び、ファイルを開きます。  
  *Then go to File, Import, glTF, and pick your file.*

**4. `pose`**
- 読み込んだアバターは、腕を横に伸ばした姿勢です。  
  *Your avatar comes in with its arms straight out.*
- 見た目が硬く、プリントもしにくい形です。  
  *That looks stiff, and it's hard to print.*
- アーマチュア（Armature）をクリックして、ポーズモードに切り替えます。  
  *So click the armature, and switch to Pose Mode.*
- ★ 視点を回して、まっすぐ正面から見ます。  
  *Turn the view, so you look at it straight from the front.*
- ★ 上腕のボーンをクリックし、Rキーを押して腕を下ろし、クリックで決定します。  
  *Click an upper arm bone, press R, bring the arm down, and click.*
- 反対側も同じです。お好みで、ひじも曲げてください。  
  *Do the other side too. Then bend an elbow, if you like.*
- ここで決めたポーズが、そのままフィギュアの形になります。  
  *Whatever you pick here is how your figure will stand.*

**5. `vast`**
- 次に、このポーズを固定します。  
  *Now lock that pose in.*
- ★ オブジェクトモードに戻ります。右上の一覧で、Ctrlキーを押しながら、体、顔、髪をクリックします。  
  *Go back to Object Mode. In the list at the top right, hold Control, and click the body, the face and the hair.*
- オブジェクト > 変換 > メッシュ を選びます。  
  *Choose Object, Convert, Mesh.*
- ★ アーマチュアをクリックし、Hキーで隠します。  
  *Then click the armature, and press H to hide it.*
- ★ もう一度3つのメッシュを選び、マウスは3Dビューの上に置いておきます。  
  *Select the three meshes again, and keep the mouse over the 3D view.*
- Tab、A、Mの順に押して「距離で」を選びます。  
  *Press Tab, then A, then M, and pick By Distance.*
- テクスチャの境目にある、細かい切れ目がつながります。Tabで戻ります。  
  *That closes the tiny seams between the textures. Press Tab to go back.*

**6. `maat`**
- 次は大きさです。プリンターの単位はミリです。  
  *Next, the size. Printers think in millimeters.*
- シーンタブで、単位の倍率を0.001、長さをミリメートルにします。  
  *In the Scene tab, set Unit Scale to 0.001, and Length to Millimeters.*
- ★ 全体の高さを測るには、3つとも選んで、Shift+D、Esc、Ctrl+Jの順に押します。  
  *To measure the whole avatar, select all three, then press Shift D, Escape, and Control J.*
- 1つにまとまったコピーができます。  
  *That gives you a joined copy.*
- Nキーを押して、寸法のZを読みます。読んだら、コピーは消します。  
  *Press N, and read the Z dimension. Then delete the copy.*
- このアバターは1.737です。300 mmにしたいので、  
  *This one is 1.737. I want three hundred millimeters.*
- 300 ÷ 1.737 で、約173です。  
  *Three hundred divided by 1.737 is about one hundred seventy-three.*
- メッシュを選び、S、173、Enterの順に押します。  
  *So select the meshes, press S, type 173, and press Enter.*
- ★ 画面からはみ出したら、ビュー > 選択をフレームイン を選びます。  
  *Is the figure out of view? Choose View, Frame Selected.*
- 最後にCtrl+Aで「スケール」を選びます。これを忘れると、次の手順がうまくいきません。  
  *Then press Control A, and pick Scale. Without that, the next step goes wrong.*

**7. `dikte`**
- ここが、服を守るいちばん大事な手順です。  
  *Now the step that saves the dress.*
- このモデルでは、服が体のメッシュに入っています。  
  *In this model, the clothes are part of the body.*
- 体を選び、Tab、A、Pの順に押して「マテリアルで」を選びます。もう一度Tabを押します。  
  *Select the body, press Tab, A, and P, and choose By Material. Press Tab again.*
- これで、服が別のオブジェクトになりました。  
  *Now the dress is its own object.*
- ★ 服をクリックし、スパナのアイコンのタブを開いて、「ソリッド化」モディファイアーを追加します。  
  *Click it, open the tab with the wrench, and add a Solidify modifier.*
- ★ この服はそでまで一体なので、モードは「シンプル」のまま、厚み（日本語版では「幅」）を1.5 mmにします。  
  *This dress is one piece with its sleeves, so keep the mode on Simple, and set the thickness to one and a half millimeters.*
- ★ 髪も同じです。ソリッド化、シンプル、1.5 mm。  
  *Do the same for the hair: Solidify, Simple, one and a half millimeters.*
- もう1つのモード「複雑」では、試したVRoidモデル6体のうち5体で、髪から長いトゲが出ました。  
  *The other mode, Complex, gave the hair long spikes on five of the six VRoid models we tried.*
- ★ 後ろ髪も確認してください。このモデルでは体のメッシュに入っていたので、同じ厚みをつけます。  
  *And check for back hair. Here it was hiding in the body, and it needs the same thickness.*

**8. `dicht`**
- では、全体を1つの形にします。  
  *Now make it one solid piece.*
- ★ 先にファイルを保存します。あとで、ここからやり直せます。  
  *Save your file first, so you can come back to this point.*
- メッシュをすべて選び、もう一度、オブジェクト > 変換 > メッシュ を選びます。  
  *Then select all the meshes, and choose Object, Convert, Mesh once more.*
- ★ Ctrl+Jで統合します。  
  *Press Control J to join them.*
- データタブで「リメッシュ」を開きます。  
  *In the Data tab, open Remesh.*
- ボクセルを選び、ボクセルサイズを0.5 mmにして、「ボクセルリメッシュ」を押します。  
  *Choose Voxel, set the voxel size to half a millimeter, and click Voxel Remesh.*

**9. `verschil`**
- 下から見ると、違いがよくわかります。  
  *Here is the difference, seen from below.*
- 厚みなしでは、モデルが2,000個以上の破片になりました。  
  *Without thickness, the model broke into more than two thousand pieces.*
- 厚みをつけると、服はつながったままで、下もちゃんと開いています。  
  *With thickness, the dress is whole, and still open underneath.*
- とても小さな破片がいくつか残るだけです。  
  *Only some tiny crumbs are left.*
- 消すには、Tab、Alt+Aの順に押し、フィギュアにマウスを重ねてLを押します。  
  *To remove them, press Tab, then Alt A. Point at the figure, and press L.*
- 続けてCtrl+I、X、「頂点」です。  
  *Then Control I, X, and Vertices.*

**10. `export`**
- 最後の確認です。編集モードのまま、2キー、Alt+Aの順に押します。  
  *One last check, still in Edit Mode. Press 2, then Alt A.*
- 選択 > 特徴で全選択 > 非多様体 を選びます。  
  *Choose Select, Select All by Trait, Non Manifold.*
- 何も選ばれなければ、閉じています。  
  *If nothing lights up, your model is closed.*
- Tabを押し、ファイル > エクスポート > STL を選びます。  
  *Press Tab, and go to File, Export, STL.*
- 「選択物のみ」をオン、「シーンの単位」はオフのままにします。  
  *Turn on Selection Only, and leave Scene Unit off.*
- スライサーで開いて、レイヤーを順番に見てください。  
  *Then open it in your slicer, and look through the layers.*
- ★ 髪の先や服のふちが消えていたら、保存したファイルを開き、そこを少し厚くします。  
  *Is a hair tip or the edge of the dress missing? Open the file you saved, and make that part a bit thicker.*

**11. `eerlijk`**
- 知っておきたいのは、STLには色がないことです。  
  *Good to know: an STL has no color.*
- 顔はのっぺりして、まつげも粗くなるので、目は塗るか、シールを貼ります。  
  *The face comes out plain, with rough eyelashes, so you paint the eyes, or use a decal.*
- ★ この動画のフィギュアはBlenderの3Dレンダーで、プリントした写真ではありません。  
  *The figures in this video are 3D renders from Blender, not photos of a print.*
- 自分で作ったアバターでなければ、先に利用規約を確認してください。  
  *And if you didn't make the avatar yourself, check its license first.*

**12. `product`**
- ここまでの手順でできるのは、動かない置物です。腕や脚を動かすには、関節が必要です。  
  *This gives you a statue. If you want to move the arms and legs, you need joints.*
- そのための有料アドオン、Click Joints Proを私たちが作っています。  
  *We make a paid add-on for that, Click Joints Pro.*
- テストしたアバターでは、入った関節は9か所から0か所までありました。  
  *On our test avatars it placed anywhere from nine joints to none.*
- まず、ご自分のアバターで確認してください。確認は無料です。  
  *So check yours first. That's free.*

**13. `slot`**
- 手順は、説明欄のリンク先に文章でもまとめています。  
  *The link below the video has all the steps in text.*
- あなたなら、どのアバターを机に飾りますか。  
  *So, which avatar would you put on your desk?*
