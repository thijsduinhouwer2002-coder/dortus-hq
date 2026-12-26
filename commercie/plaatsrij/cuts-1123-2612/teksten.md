# Click Cuts 1.1.23: teksten per winkel (26 dec 2026)

Gekeurd in project 20k (teksten ja na verwerken van vijf punten, nagekeken door Dortus). Superhive staat stil: daar niets doen.
Inhoud-hash van `click_cuts-1.1.23.zip` (41 bestanden): `785b0426ef9df595fd22d48eb420d528cf2a754776b38ea3490201425e3a8542`.

## 1. Gumroad (https://duinhouwer8.gumroad.com/l/click-cuts)
1. Tabblad Content: zip 1.1.22 vervangen door `click_cuts-1.1.23.zip`. In de installatiezin wordt `click_cuts-1.1.22.zip` nu `click_cuts-1.1.23.zip`.
2. Boven "What's new in 1.1.22" (dat blijft staan):

What's new in 1.1.23
- Clean cuts: Split to fit can move a cut to a narrower place with a shorter seam, where your bed leaves room. Before, it always cut at equal distances. Switch it off in step 2 under More settings.
- One solid part per number: a loose chunk, like the tip of an ear, stays on its neighbor when that fits the bed and can still be put together, or it becomes a part with its own number. So you often get fewer parts.
- Cuts you moved or added stay where you put them, also when the model needed a watertight copy first. If a part gets too big that way, Check turns it red. When you change the size of the model, or pick a printer the parts no longer fit, Click Cuts plans again and tells you.
- Fixed: two legs or arms less than a millimeter apart on a cut could miss a pin without a note.
- Fixed: on a solid model, a number is no longer engraved where the part is too thin for it. You get a note instead.
Good to know: joints without room for a pin, magnet or rod still need glue, and a note says which ones. Splitting a solid model often takes longer than in 1.1.22, in our tests mostly 1.4 to 2 times as long. Models with a closed hollow inside are cut as before. A helmet or another open shell can get other cuts and more part numbers than in 1.1.22. Projects you already split stay as they are until you press Split to fit again. Please keep using Blender 4.5 or newer.

3. Productpagina, drie zinnen:
- Oud: `Check every part: on 15 of our 23 test models at least one part came out as two or more loose bits. They stay in one STL, and Click Cuts does not warn about this.`
  Nieuw: `Check every part: after Draw cut, or in a model with a closed hollow inside, one part can still be two or more loose bits. They stay in one STL, and Click Cuts may not warn about this.`
- Oud: `A scan with 1 million faces took about 40 seconds in Blender 5.3.`
  Nieuw: `A scan with 1 million faces took about 1 minute in Blender 5.3.`
- Onderaan: `Version 1.1.21` wordt `Version 1.1.23` (die stond nog op 1.1.21).

4. Tabblad Content, onder "Big models" en "The panel, step by step" (zelfde correcties als op de andere pagina's):
- Oud: `about 40 seconds (2-core test machine)` Nieuw: `about 1 minute (2 cores)`
- Oud: `so every part fits with as few parts as possible` Nieuw: `so every part fits`

## 2. itch.io (https://itch.io/game/edit/5515705)
1. `click_cuts-1.1.23.zip` erbij met dezelfde instellingen als 1.1.22. Daarna 1.1.22 verbergen.
2. `about 40 seconds (2-core test machine)` wordt `about 1 minute (2 cores)`. De zin over 4.2 tot 4.4 (about 3 minutes) blijft.
3. `Version 1.1.22.` wordt `Version 1.1.23.`

## 3. BOOTH (https://dortus.booth.pm/items/9304014)
1. `click_cuts-1.1.23.zip` uploaden en aanvinken, 1.1.22 uitvinken.
2. Onder `■ 更新情報`, boven de regel van 1.1.22:

Version 1.1.23：Split to fit が、ベッドに余裕がある範囲で、切断位置を細くて継ぎ目の短い所へ動かすようになりました（Clean cuts／きれいな切断位置）。耳の先のように切り離された小さなかたまりは、ベッドに収まり組み立てられる場合は隣のパーツに残り、そうでなければ別の番号のパーツになります（One solid part per number／番号ごとに一つのパーツ）。どちらも More settings のステップ2でオフにできます。内側に閉じた空洞があるモデルは、これまでどおりに切ります。ヘルメットのような開いた形では、切断位置やパーツの数が 1.1.22 と変わることがあります。中身の詰まったモデルでは、分割にかかる時間が長くなることがあります（テストではおもに1.4〜2倍）。

3. Bij `Q. 速さは？`: `約40秒でした（2コアのテスト用マシン）` wordt `約1分でした（2コア）`. De rest van dat antwoord blijft.
4. Onderaan `Version 1.1.22。` wordt `Version 1.1.23。`

## 5. dortus.com/click-cuts (pas als de winkels klaar zijn)
De site staat in de repo `dortus`, niet in `dortus-hq`.

Engels (dortus.com/click-cuts):
- Overal `1.1.22` wordt `1.1.23` (softwareVersion en 2 keer de naam van de zip).
- 2 keer `about 40 seconds (2-core test machine)` wordt `about 1 minute (2 cores)`.
- `Can one part be several loose bits?` krijgt dit antwoord: `Sometimes. With One solid part per number on, Split to fit keeps a loose chunk on its neighbor or gives it its own number. But a part you cut with Draw cut or Add free cut, or a model with a closed hollow inside, can still come out as two or more loose bits, in one STL, and Click Cuts may not warn about it. A small bit may have no pin or number. Look at every part in Blender or your slicer before you print.`
- `so every part fits with as few parts as possible` wordt `so every part fits`.

Japans (dortus.com/ja/click-cuts):
- `約40秒でした（2コアのテスト機）` wordt `約1分でした（2コア）`.
- `すべてのパーツがベッドに収まり、パーツ数ができるだけ少なくなるように切断面を置きます` wordt `すべてのパーツがベッドに収まるように切断面を置きます`.
- Het antwoord onder `1つのパーツが、ばらばらのかたまりになることはありますか？` wordt: `なることがあります。「番号ごとに一つのパーツ」がオンの場合、「ベッドに合わせて分割」は、切り離されたかたまりを隣のパーツに残すか、別の番号のパーツにします。ただし、「線で切断」で切ったパーツや、内側に閉じた空洞があるモデルでは、1つのパーツが2つ以上のばらばらのかたまりになることがあります。その場合も1つのSTLにまとめて書き出され、Click Cuts が警告しないことがあります。小さなかたまりにはピンや番号が付かないことがあります。プリントの前に、Blender かスライサーで各パーツを確認してください。`

