# Click Cuts 1.1.24: teksten per winkel (29 dec 2026)

Gekeurd: nee, 7, met vier punten; die zijn letterlijk verwerkt, dan is het van de keurder een 8.

Titel, prijs, tags en beelden blijven gelijk. Geen kopers mailen. 1.1.23 niet wissen: verbergen, uitvinken of als oudere versie laten staan.
Kijk eerst of er geen nieuwere versie dan 1.1.23 staat. Zo ja: stoppen.

| Bestand | Voor | Inhoud-hash (`winkel/cuts-zip-vast.sh inhoud`) |
|---|---|---|
| `click_cuts-1.1.24.zip` | Gumroad, itch, BOOTH | `32802db1fb8c572046bbda79a063f7e63a6990c80ac442da4ab2e0f73284da97` (44 bestanden) |
| `click_cuts_superhive-1.1.24.zip` | alleen Superhive | `eb1670d393e5aa8f94a7b0dd392c803446001c1bea2833162143196a800c7819` (45 bestanden) |

Bouwen: `bash producten/blender-splitser/winkel/cuts-zip-vast.sh bouw ab2c3b6c1468c61ff25b8600676f6c57120cf5be gumroad|superhive <uit.zip> <hash>`.

## Blok A: wat is nieuw (Engels)

What's new in 1.1.24
- Clean cuts now tries to keep cuts out of a figure's head. When a cut would go through it, Click Cuts looks for other cuts, at places where your pins, magnets or rods fit. If that would cost too many of them, the old cuts stay. It only works when your model stands upright in Blender.
- A thin wall that leans a little, up to about 14 degrees, now gets pins too. Think of a joint above the ears of a helmet. On our own test helmet all 12 joints got 2 pins, with a 2 mm and with a 3 mm wall. In 1.1.23 it was 8 of the 12.
Good to know: a cut can still go through a head, for example on a big print or when the head is bigger than your bed. You can also get fewer pins, a few more parts, or a part, like an arm, that needs glue; a note says which joint. Looking for better cuts can take a minute or two on a detailed model. A wall that leans more, or a hollow bend like a nose, can still need glue. The bosses stand up to about 9 mm into the helmet, so check that your head still fits. Pins only: magnets and rods get no bosses. All numbers were measured on 3D models in Blender. Look at the cuts before you print. Projects you already split stay as they are until you press Split to fit again. Please keep using Blender 4.5 or newer.

## Zin B: de snede en het gezicht
- Oud: `Click Cuts does not find those places by itself.`
- Nieuw: `Click Cuts does not find a shoulder or a chin by itself. It does try to keep its own cuts out of a figure's head. That does not always work, for example on big prints, so look at the cuts before you print.`

## 1. Gumroad (https://duinhouwer8.gumroad.com/l/click-cuts)
1. Tabblad Content: zip 1.1.23 vervangen door `click_cuts-1.1.24.zip`; de naam in de installatiezin ook.
2. Blok A boven "What's new in 1.1.23" (dat blijft staan).
3. Productpagina, onder "You decide where it cuts.": zin B.
4. Productpagina, "Thin walls, like a helmet":
   - Oud: `On our 330 mm test helmet, 10 of 12 joints got pins with a 3 mm wall, and 6 of 12 with a 2 mm wall.`
   - Nieuw: `How many joints get pins depends on the shape: on one test helmet all 12 joints (version 1.1.24, 2 and 3 mm walls), on another 10 of 12 with a 3 mm wall and 6 of 12 with a 2 mm wall (version 1.1.21).`
5. Onderaan `Version 1.1.23` wordt `Version 1.1.24`.

## 2. itch.io (https://itch.io/game/edit/5515705)
1. `click_cuts-1.1.24.zip` erbij met dezelfde instellingen als 1.1.23. Daarna 1.1.23 verbergen.
2. Boven `New in 1.1.21, for helmets, masks and armor`: `New in 1.1.24: Clean cuts tries to keep cuts out of a figure's head, when the model stands upright. A thin wall that leans a little, like a helmet above the ears, gets pins too. It does not always work, so look at the cuts before you print. The bosses stand up to about 9 mm into a helmet, so check that your head still fits.`
3. Bij `Can I choose where it cuts, so it does not go through a character's face?`: zin B.
4. `Version 1.1.23.` wordt `Version 1.1.24.`

## 3. BOOTH (https://dortus.booth.pm/items/9304014)
1. `click_cuts-1.1.24.zip` uploaden en aanvinken, 1.1.23 uitvinken.
2. Onder `■ 更新情報`, boven de regel van 1.1.23:

Version 1.1.24：Clean cuts（きれいな切断位置）が、フィギュアの頭を切らない切断位置を探すようになりました。ピン・マグネット・ロッドが入る場所を選び、その数が減りすぎる場合は元の切断位置のままにします。この機能は、Blender でモデルがまっすぐ立っている場合にだけ働きます。また、約14度までの少し傾いた薄い壁（ヘルメットの耳の上あたりなど）にもピンが付くようになりました。自社のテスト用ヘルメットでは、壁の厚さ2 mmでも3 mmでも、12か所の接合部すべてにピンが2本ずつ付きました（1.1.23では12か所中8か所）。ご注意：大きくプリントする場合や頭がベッドより大きい場合などは、切断位置が頭を通ることがあります。ピンが減ったり、パーツが少し増えたり、腕などを接着する必要が出ることもあります（どの接合部かは表示されます）。細かいモデルでは、切断位置を探すのに1〜2分ほどかかることがあります。もっと傾いた壁や、鼻のような内側にくぼんだ曲面では、接着が必要になることがあります。ボスは内側に最大で約9 mm出るので、頭が入るかどうかを確認してください。ボスはピンだけに付き、マグネットやロッドには付きません。数値はすべてBlenderの3Dモデルで測ったものです。プリントの前に切断位置を確認してください。すでに分割したプロジェクトは、もう一度 Split to fit を押すまで変わりません。

3. Bij `Q. キャラクターの顔を通らないように、切る場所を選べますか？`:
   - Oud: `Click Cuts がそうした場所を自動で見つけることはありません。`
   - Nieuw: `Click Cuts が肩やあごの位置を自動で見つけることはありません。フィギュアの頭を切らない切断位置は探しますが、大きくプリントする場合など、うまくいかないこともあります。プリントの前に切断位置を確認してください。`
4. Onderaan `Version 1.1.23。` wordt `Version 1.1.24。`

## 4. Superhive (https://superhivemarket.com/creator/products/click-cuts/versions/new)
1. Versie 1.1.24 voor Standard en voor Supporter met `click_cuts_superhive-1.1.24.zip`, laagste Blender 4.5, tekst: blok A zonder de kop, met als eerste regel `1.1.24: fewer cuts through heads, and pins in leaning thin walls.` 1.1.23 blijft staan.
2. Documentatie: `click_cuts_superhive-1.1.23.zip` wordt `click_cuts_superhive-1.1.24.zip`, `In version 1.1.23 the README.txt` wordt `In version 1.1.24 the README.txt`. Na de zin die met `Clean cuts (on by default) moves each cut` begint: `It also tries to keep cuts out of a figure's head, when the model stands upright.`
3. FAQ: de zipnaam in `How do I install it?`; zin B bij de vraag over het gezicht; bij `Thin or hollow models, like a helmet?` dezelfde vervanging als Gumroad punt 4.
4. Beschrijving, kopje "Helmets, masks and armor": dezelfde vervanging als Gumroad punt 4. Kijk eerst of de zin er live zo staat.

## 5. dortus.com/click-cuts (repo `dortus`, als de winkels klaar zijn)
- Engels: `1.1.23` wordt `1.1.24` (3 keer); zin B; helmantwoord begint met `In version 1.1.24, all 12 joints of one test helmet (280 mm long, 2 and 3 mm walls) got pins. How many get them depends on the shape. The bosses stand up to about 9 mm into the helmet, so check that your head still fits. ` en daarna de tekst die er staat, met `Tested with version 1.1.21 on a hollow helmet of our own` als `An older test, with version 1.1.21, on another hollow helmet of our own`.
- Japans: `そういう場所を Click Cuts が自分で見つけることはありません。` wordt de nieuwe zin van BOOTH punt 3.
- Twee gidsen (`cosplay-prop-3d-print-blender`, `model-too-big-for-3d-printer`): bij 10 van 12 komt `(version 1.1.21)`. Verder blijven de gidsen gelijk.
