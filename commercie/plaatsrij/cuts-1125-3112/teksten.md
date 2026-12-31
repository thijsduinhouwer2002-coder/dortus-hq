# Click Cuts 1.1.25: teksten per winkel (31 dec 2026)

1.1.25 is 1.1.24 (nergens geplaatst) plus een waarschuwing bij verdwenen vorm. Thijs koos op 31 dec "Begin met Click Cuts".
Titel, prijs, tags en eerste beeld blijven gelijk. Geen kopers mailen. 1.1.23 niet wissen: verbergen, uitvinken of als oudere versie laten staan.
Kijk eerst of er geen nieuwere versie dan 1.1.23 staat. Zo ja: stoppen.

| Bestand | Voor | Inhoud-hash (`winkel/cuts-zip-vast.sh inhoud`) |
|---|---|---|
| `click_cuts-1.1.25.zip` | Gumroad, itch, BOOTH | `6595d2e318abc2ad308269c81f8e0fbc64e113b7d309c9a74e03269a27e7bbad` (44 bestanden) |
| `click_cuts_superhive-1.1.25.zip` | alleen Superhive | `38e46021d92699b467f58ad785959284cc61cc2bedf57316b2db00841422b82f` (45 bestanden) |

Bestanden en beelden staan in `/mnt/project-files/click-cuts-1.1.25/`. Gekeurd: eerst nee (7), alle moet-punten zijn verwerkt (`keuring.md`).

## Blok A: wat is nieuw (Engels)

What's new in 1.1.25
- A warning when shape gets lost. A model that is not watertight first gets a closed copy. Very thin things, like a cape, loose hair or the sails of a ship, can disappear in that copy, and the panel could still say that all parts fit. Now Click Cuts compares the copy with your own model. When about half a percent of the surface or more is gone, you see a red warning with the percentage. It does not warn about a flat surface without thickness that stays in the parts. It does not bring the lost parts back: give them some thickness first, or print them separately.
- A speck smaller than 0.3 mm no longer becomes a part with its own number.
- The memory line in the panel was too low. A solid model of 3 million faces needs about 8 GB, and the panel now warns you before you click.
- Clean cuts now tries to keep cuts out of a figure's head. When a cut would go through it, Click Cuts looks for other cuts, at places where your pins, magnets or rods fit. If that would cost too many of them, the old cuts stay. It only works when your model stands upright in Blender.
- A thin wall that leans a little, up to about 14 degrees, now gets pins too. Think of a joint above the ears of a helmet. On our own test helmet all 12 joints got 2 pins, with a 2 mm and with a 3 mm wall. In 1.1.23 it was 8 of the 12.
Good to know: a cut can still go through a head, for example on a big print or when the head is bigger than your bed. You can also get fewer pins, a few more parts, or a part, like an arm, that needs glue; a note says which joint. Looking for better cuts can take a minute or two on a detailed model. A wall that leans more, or a hollow bend like a nose, can still need glue. The bosses stand up to about 9 mm into the helmet, so check that your head still fits. Pins only: magnets and rods get no bosses. All numbers were measured on 3D models in Blender. Look at the cuts before you print. Projects you already split stay as they are until you press Split to fit again. Please keep using Blender 4.5 or newer.

## Zin B: de snede en het gezicht
- Oud: `Click Cuts does not find those places by itself.`
- Nieuw: `Click Cuts does not find a shoulder or a chin by itself. It does try to keep its own cuts out of a figure's head. That does not always work, for example on big prints, so look at the cuts before you print.`

## Zin C: wat er kan verdwijnen (waarschuwing nieuw in 1.1.25)
- Oud: `In any version, open surfaces without thickness, such as a cape or a helmet shell, can disappear.`
- Nieuw: `Open surfaces without thickness, such as a cape or a helmet shell, can disappear, so give them some thickness first. From version 1.1.25 Click Cuts warns you when the closed copy of your model lost about half a percent of its surface or more. It does not catch everything: a flat cape can stay in the parts without any thickness, and smaller bits can go without a warning. Look at every part before you print.`

## Zin D: waarvoor het is (Superhive en Gumroad)
`Animals, statues, everyday objects: we split a 350 mm elephant, bust and jug for a 256 mm bed. The elephant and the jug became 4 parts each, the bust 2, with holes for pins in the cuts. These are 3D renders.`

## Nieuw galerijbeeld (alle winkels, niet als eerste beeld)
`breed-2400x1200.jpg` (Superhive) en `breed-1920x1080.jpg` (Gumroad, itch, BOOTH), op plek 3. Titel en eerste beeld blijven gelijk.
Onderschrift waar dat kan: `Not just figures: an elephant, a bust and a jug, split with Click Cuts. 3D render.`

## 1. Gumroad (https://duinhouwer8.gumroad.com/l/click-cuts)
1. Tabblad Content: zip 1.1.23 vervangen door `click_cuts-1.1.25.zip`; de naam in de installatiezin ook.
2. Blok A boven "What's new in 1.1.23" (dat blijft staan).
3. Productpagina, onder "You decide where it cuts.": zin B.
4. Productpagina, "Thin walls, like a helmet":
   - Oud: `On our 330 mm test helmet, 10 of 12 joints got pins with a 3 mm wall, and 6 of 12 with a 2 mm wall.`
   - Nieuw: `How many joints get pins depends on the shape: on one test helmet all 12 joints (version 1.1.24, 2 and 3 mm walls), on another 10 of 12 with a 3 mm wall and 6 of 12 with a 2 mm wall (version 1.1.21).`
5. Kopje "Is it right for your model?": `busts, statues, helmets, props, terrain and scans that are too big for one print.` wordt `animals, busts, statues, helmets, props, terrain, scans and everyday objects that are too big for one print.` Daaronder zin D.
6. Bij `Blender:` zin C.
7. `With 3 million faces it needs about 5 GB of memory there.` wordt `With 3 million faces it needs about 8 GB of memory there.`
8. Nieuw galerijbeeld.
9. Onderaan `Version 1.1.23` wordt `Version 1.1.25`.

## 2. itch.io (https://itch.io/game/edit/5515705)
1. `click_cuts-1.1.25.zip` erbij met dezelfde instellingen als 1.1.23. Daarna 1.1.23 verbergen.
2. Boven `New in 1.1.21, for helmets, masks and armor`: `New in 1.1.25: a red warning when a cape, hair or other thin shape gets lost in the closed copy. Clean cuts tries to keep cuts out of a figure's head, when the model stands upright. A thin wall that leans a little, like a helmet above the ears, gets pins too. It does not always work, so look at the cuts before you print. The bosses stand up to about 9 mm into a helmet, so check that your head still fits.`
3. Bij `Can I choose where it cuts, so it does not go through a character's face?`: zin B.
4. Zin C, als de oude zin er staat. Nieuw galerijbeeld.
5. `Version 1.1.23.` wordt `Version 1.1.25.`

## 3. BOOTH (https://dortus.booth.pm/items/9304014)
1. `click_cuts-1.1.25.zip` uploaden en aanvinken, 1.1.23 uitvinken.
2. Onder `■ 更新情報`, boven de regel van 1.1.23:

Version 1.1.25：モデルが閉じていないとき、Click Cuts はまず閉じたコピーを作ります。そのとき、マントや髪の毛のようなとても薄い部分が消えることがあります。表面の約0.5%以上が失われた場合、その割合を赤い警告で表示するようになりました（失われた部分は元に戻りません）。0.3 mm より小さなかけらは、番号付きのパーツにならなくなりました。また、パネルに表示されるメモリの目安が少なすぎたのを直しました。さらに、Clean cuts（きれいな切断位置）が、フィギュアの頭を切らない切断位置を探すようになりました。ピン・マグネット・ロッドが入る場所を選び、その数が減りすぎる場合は元の切断位置のままにします。この機能は、Blender でモデルがまっすぐ立っている場合にだけ働きます。また、約14度までの少し傾いた薄い壁（ヘルメットの耳の上あたりなど）にもピンが付くようになりました。自社のテスト用ヘルメットでは、壁の厚さ2 mmでも3 mmでも、12か所の接合部すべてにピンが2本ずつ付きました（1.1.23では12か所中8か所）。ご注意：大きくプリントする場合や頭がベッドより大きい場合などは、切断位置が頭を通ることがあります。ピンが減ったり、パーツが少し増えたり、腕などを接着する必要が出ることもあります（どの接合部かは表示されます）。細かいモデルでは、切断位置を探すのに1〜2分ほどかかることがあります。もっと傾いた壁や、鼻のような内側にくぼんだ曲面では、接着が必要になることがあります。ボスは内側に最大で約9 mm出るので、頭が入るかどうかを確認してください。ボスはピンだけに付き、マグネットやロッドには付きません。数値はすべてBlenderの3Dモデルで測ったものです。プリントの前に切断位置を確認してください。すでに分割したプロジェクトは、もう一度 Split to fit を押すまで変わりません。

3. Bij `Q. キャラクターの顔を通らないように、切る場所を選べますか？`:
   - Oud: `Click Cuts がそうした場所を自動で見つけることはありません。`
   - Nieuw: `Click Cuts が肩やあごの位置を自動で見つけることはありません。フィギュアの頭を切らない切断位置は探しますが、大きくプリントする場合など、うまくいかないこともあります。プリントの前に切断位置を確認してください。`
4. Bij `Q. メモリはどのくらい必要ですか？`: `Blender 5.3 では約5 GB です。メモリが8 GBなら、そのくらい大きいモデルには Blender 5.3 を使ってください。` wordt `Blender 5.3 では約8 GB です。メモリが8 GBのパソコンでは足りないことがあるので、先に面の数を減らしてください。`
5. `1回でプリントするには大きすぎる胸像、コスプレ小道具、テレイン、スタチューのために作りました。` wordt `1回でプリントするには大きすぎる動物、胸像、スタチュー、コスプレ小道具、テレイン、日用品のために作りました。`
6. Nieuw galerijbeeld.
7. Onderaan `Version 1.1.23。` wordt `Version 1.1.25。`

## 4. Superhive (https://superhivemarket.com/creator/products/click-cuts/versions/new)
1. Versie 1.1.25 voor Standard en voor Supporter met `click_cuts_superhive-1.1.25.zip`, laagste Blender 4.5, tekst: blok A zonder de kop, met als eerste regel `1.1.25: a warning when thin shapes get lost, fewer cuts through heads, and pins in leaning thin walls.` 1.1.23 blijft staan.
2. Documentatie: `click_cuts_superhive-1.1.23.zip` wordt `click_cuts_superhive-1.1.25.zip`, `In version 1.1.23 the README.txt` wordt `In version 1.1.25 the README.txt`. Na de zin die met `Clean cuts (on by default) moves each cut` begint: `It also tries to keep cuts out of a figure's head, when the model stands upright.`
3. FAQ: de zipnaam in `How do I install it?`; zin B bij de vraag over het gezicht; bij `Thin or hollow models, like a helmet?` dezelfde vervanging als Gumroad punt 4.
4. Beschrijving, kopje "Helmets, masks and armor": dezelfde vervanging als Gumroad punt 4. Kijk eerst of de zin er live zo staat.
5. Beschrijving: `Made for busts, cosplay helmets and props, terrain and statues that are too big for one print.` wordt `Made for animals, busts, statues, cosplay helmets and props, terrain and everyday objects that are too big for one print.` Daaronder zin D.
6. Beschrijving, laatste deel: zin C.
7. FAQ over geheugen, het hele antwoord (kijk eerst wat er staat): `Very large models (3 million faces) need a lot of memory: about 9 GB in Blender 4.2 to 4.4, and about 8 GB in Blender 5.3. A computer with 8 GB can run out, so reduce the number of faces first.`
8. Nieuw galerijbeeld op plek 3, het eerste beeld blijft staan.
9. Staat 1.1.23 daar nog niet (ons logboek zegt 1.1.22), voer dan ook `/mnt/project-files/superhive/click-cuts/STAPPEN.md` punt 3 en 4 uit en zet onder blok A de tekst uit `superhive-versie.txt` van 1.1.23.

## 5. dortus.com/click-cuts (repo `dortus`, als de winkels klaar zijn)
- Engels: op de branch `claude/click-cuts-1124` staat al `1.1.24`; dat wordt `1.1.25`; zin B; helmantwoord begint met `In version 1.1.24, all 12 joints of one test helmet (280 mm long, 2 and 3 mm walls) got pins. How many get them depends on the shape. The bosses stand up to about 9 mm into the helmet, so check that your head still fits. ` en daarna de tekst die er staat, met `Tested with version 1.1.21 on a hollow helmet of our own` als `An older test, with version 1.1.21, on another hollow helmet of our own`.
- Japans: `そういう場所を Click Cuts が自分で見つけることはありません。` wordt de nieuwe zin van BOOTH punt 3.
- `about 5 GB in Blender 5.3.` wordt `about 8 GB in Blender 5.3.` (staat al op de branch, controleren).
- Na `and the panel still said “all fit the bed”.` (de ridder) erbij: `From version 1.1.25 the panel warns when the voxel copy lost about half a percent of the surface or more.`
- Japans, na `パネルには「すべてベッドに収まります」と表示されました。` erbij: `1.1.25 からは、ボクセルのコピーで表面の約0.5%以上が失われた場合、パネルに警告が表示されます。`
- Twee gidsen (`cosplay-prop-3d-print-blender`, `model-too-big-for-3d-printer`): bij 10 van 12 komt `(version 1.1.21)`. Verder blijven de gidsen gelijk.
