# X33 · Eerste regels en vaste reacties voor acht lange video's · vr 25 dec 2026
STATUS: gekeurd en verbeterd door X34 (zie `keuring-x34.md`), niets geplaatst. Het Japans is niet door een Japanstalige gelezen. Dezelfde tekst staat in `teksten.json`.

**Plaatsen**
1. Beschrijving: vervang de oude eerste regels door de nieuwe. De oude openingszin eronder mag blijven, de kale link bovenaan gaat weg.
2. Reactie: staat er al een van ons, bewerk die dan en zet hem vast. Geen tweede ernaast.
3. "Alleen als dit er nog staat": zinnen die niet meer kloppen met onze pagina's. De live tekst heb ik niet gezien (YouTube niet geopend), dus eerst zoeken.
4. Nieuwe bronnen toevoegen aan `meters/bronnen.py`, lijst onderaan.

## _jYrQXgm4qU · Model knippen, Click Cuts
**Oud** (link uit geplaatst.md regel 319; zin uit het concept regisseur-32, live tekst niet gezien):
```
https://dortus.com/click-cuts/?utm_source=youtube-cuts-lang
How to split a model for 3D printing in Blender, the short answer: cut it into parts that fit your printer bed, and put pins in every cut so the parts line up again.
```
**Nieuwe eerste regels** (143 tekens zonder link):
```
Model too big for your printer? Cut it in Blender into parts that fit your bed, with pins where they fit.
Click Cuts, the add-on in this video: https://dortus.com/click-cuts/?utm_source=yt-knip-besch
```
**Alleen als dit er nog staat:**
- "Works in Blender 4.2 and newer." wordt "Use Blender 4.5 or newer."
- "put pins in every cut so the parts line up again." wordt "put pins in the cuts where they fit, so the parts line up again."
- "with pins, pin holes and a part number on the cut faces." wordt "with pins, pin holes and part numbers where they fit."
**Vaste reactie** (oud: Bestaat, vastgezet op 5 dec: link met youtube-cuts-lang-comment plus zin over de fit test.)
```
Two things to do differently from the video: use Blender 4.5 or newer, because in older versions Click Cuts can lose pieces of a model made of overlapping parts, and keep the export on STL. Only need one or two cuts? Blender can do that by itself, for free. The steps, and where to hide the seams: https://dortus.com/click-cuts/gids/split-model-3d-print-blender/?utm_source=yt-knip-reactie
```

## Yte--ysR1ZI · Demo Pro, VRoid in 30 seconden
**Oud** (demo-pro/README.md, 14 dec):
```
Real screen recording in Blender. Processing time cut.
Your VRoid avatar in, one click on Figure from rig, a hinge with an end stop at every knee and elbow, and one STL per part.
```
**Nieuwe eerste regels** (139 tekens zonder link):
```
Your own VRoid avatar as a figure you can pose: one click in Blender cuts it into 3D printable parts with joints.
How it went on 7 avatars: https://dortus.com/avatar/?utm_source=yt-demo-pro-besch#tested
```
**Alleen als dit er nog staat:**
- "Your VRoid avatar in, one click on Figure from rig, a hinge with an end stop at every knee and elbow, and one STL per part." wordt "This sample avatar got all 9 joints, with a hinge and an end stop at every knee and elbow. Six other VRoid characters, all with clothes, got 8, 6, 3, 3, 2 and 0, so check every joint before you print. You export one STL per part."
**Vaste reactie** (oud: Niets gevonden in geplaatst.md.)
```
Will it work on your avatar? The outfit matters most. A short skirt or a dress above the knee works best. With a long coat, or trousers whose legs touch, you usually lose the knees and hips. Drop your .vrm in here to see which joints it will likely get. It's free, it's an estimate, and the file stays on your computer: https://dortus.com/click-joints/joint-check/?utm_source=yt-demo-pro-reactie
日本語：ひざと股関節も動かしたいなら、短いスカートか、ひざ上丈のワンピースがいちばん向いています。どこに関節が入りそうかは、.vrmをドロップするだけで無料チェックできます（結果は目安です。ファイルはアップロードされません）： https://dortus.com/ja/click-joints/joint-check/?utm_source=yt-demo-pro-reactie-ja
```

## 4-3l3MZZWPc · Kogels en scharnieren uit je rig
**Oud** (wachtrij 23 nov):
```
https://dortus.com/yt/
Got a rigged figure in Blender? Click Joints Pro 1.1 turns it into printable parts with one button.
```
**Nieuwe eerste regels** (136 tekens zonder link):
```
Your rigged character as an action figure you can pose: one button in Blender adds joints where they fit.
Every step, and what to check: https://dortus.com/click-joints/gids/articulated-figure-3d-print-blender/?utm_source=yt-rig-figuur-besch
```
**Alleen als dit er nog staat:**
- "and a ball joint at shoulders, hips and neck." wordt "and a ball joint at the shoulders and neck. The hips get a ball joint, or a hinge that swings the leg forward when no ball fits. Results vary by model: some joints may be skipped, so check every joint before you print."
- "Measured in Blender, not print tested by us yet. Print a test joint first, every printer is different." wordt "Measured in Blender. Print one joint from your model first, every printer is different."
- "about 200 mm tall or more" wordt "about 25 to 30 cm tall"
- "Already bought Pro? 1.1 is a free update." wordt "Recorded with version 1.1. The current version looks a little different."
**Vaste reactie** (oud: stond in het wachtrijbestand om mee te plaatsen, niet nagekeken of hij er nog staat: "Click Joints Pro with Figure from rig, one button from rig to printable figure: https://dortus.com/yt/")
```
Scale your character to about 25 to 30 cm before you press Figure from rig, not the 200 mm this older video shows. On our VRoid sample avatar all nine joints went in at 25 and 30 cm, but only four at 17 cm. How other VRoid and Mixamo characters did, including the ones that got only a few joints: https://dortus.com/click-joints/?utm_source=yt-rig-figuur-reactie#yours
日本語：動画では約200 mmと表示されますが、今のおすすめは高さ約25〜30 cmです。VRoidのサンプルアバターでは、25 cmと30 cmで9か所すべてに関節が入り、17 cmでは4か所だけでした。手順とテスト結果はこちら： https://dortus.com/ja/avatar/?utm_source=yt-rig-figuur-reactie-ja
```

## m3sNvDOJYQ0 · Scharnier met stop, 90, 115 of 135 graden
**Oud** (GEZIEN in Studio, 25 dec (opdracht)):
```
https://dortus.com/yt/
We make Click Joints, a Blender add-on that cuts a part into joints for 3D printed figures...
```
**Nieuwe eerste regels** (138 tekens zonder link):
```
A figure with knees that bend and stop where they should: cut the hinge into your own model in Blender.
All the steps, and the gap to use: https://dortus.com/click-joints/gids/hinge-joint-3d-print-blender/?utm_source=yt-hinge-besch
```
**Alleen als dit er nog staat:**
- "Measured in Blender, not printed yet." wordt "Measured in Blender. Print one joint from your model first, every printer is different."
**Vaste reactie** (oud: stond in het wachtrijbestand om mee te plaatsen, niet nagekeken of hij er nog staat: "Get Click Joints Pro, with the hinge that stops at 90°, 115° or 135°: https://dortus.com/yt/")
```
Which stop for a knee? 135° lets the leg fold far, and it's what Click Joints Pro picks when your rig sets no limit. 90° stops it at a right angle. If it bends the wrong way, click Flip bend. You can bend a knee on our sample robot in your browser, no Blender needed: https://dortus.com/click-joints/try/?utm_source=yt-hinge-reactie
日本語：ひざのストッパーは、90°なら直角で止まり、135°ならもっと深く曲がります。曲がる向きが逆のときは「Flip bend」をクリックします。VRoidでのキャラ作りから書き出しまでの手順はこちら： https://dortus.com/ja/click-joints/vroid/?utm_source=yt-hinge-reactie-ja
```

## mpR4AGRZDs8 · Articulated 3D prints
**Oud** (wachtrij 1 dec):
```
https://dortus.com/yt/
How to make articulated 3D prints in Blender, the short answer: cut the model where it bends, put a joint in every cut with a bit of clearance, then check the fit and export every part.
```
**Nieuwe eerste regels** (142 tekens zonder link):
```
Make a 3D print with arms and legs that move: cut the model where it bends, put a joint in every cut.
By hand or with an add-on, step by step: https://dortus.com/click-joints/gids/make-model-poseable-3d-print/?utm_source=yt-articulated-besch
```
**Alleen als dit er nog staat:**
- "a ball joint at shoulders, hips and neck." wordt "a ball joint at the shoulders and neck, and at the hips a ball joint or a hinge that swings the leg forward. Results vary by model: some joints may be skipped, so check every joint before you print."
- "about 200 mm tall or more" wordt "about 25 to 30 cm tall"
**Vaste reactie** (oud: stond in het wachtrijbestand om mee te plaatsen, niet nagekeken of hij er nog staat: "Click Joints Pro, one button from a rigged figure to printable parts with joints: https://dortus.com/yt/". Het antwoord op de kijker over de bromtoon laten staan.)
```
If this is your first one, start with two knees instead of a whole figure. The free version of our add-on Click Joints comes with a sample character to practise on. When you move on to your own model, make it about 30 cm tall, so the arms and legs have room for a joint. The 9 steps for the two knees: https://dortus.com/click-joints/free/?utm_source=yt-articulated-reactie
```

## 22MkDDqF-9M · Blender hinge, zoekvraag
**Oud** (wachtrij 3 dec):
```
https://dortus.com/yt/
Blender hinge for 3D printing, the short answer: cut the part where it should bend, put a hinge in the cut with clearance, and give it an end stop so it stops where it should.
```
**Nieuwe eerste regels** (136 tekens zonder link):
```
A hinge for your 3D print that stops where you want: cut the part, leave a small gap, add an end stop.
The full guide, with the numbers: https://dortus.com/click-joints/gids/hinge-joint-3d-print-blender/?utm_source=yt-zoek-hinge-besch
```
**Vaste reactie** (oud: stond in het wachtrijbestand om mee te plaatsen, niet nagekeken of hij er nog staat: "Click Joints Pro, a hinge with an end stop for 3D printing in Blender: https://dortus.com/yt/")
```
Start with a gap of 0.20 mm on every side. For a hinge with a pin, that means a 4.6 mm pin in a 5 mm hole. Too tight? Make the gap a little wider. Print one joint before the whole figure, because every printer is different. How to model the hinge yourself, without our add-on: https://dortus.com/click-joints/gids/make-model-poseable-3d-print/?utm_source=yt-zoek-hinge-reactie#hinge
```

## UtrFjU8r1aY · Handen vasthouden, Click Together
**Oud** (touch-lang/video.md, live sinds 25 dec):
```
Free add-on (Blender 4.2 and newer): https://dortus.com/touch/?utm_source=youtube&utm_medium=video
Two characters that hold hands in Blender: the hands float, or the fingers go through each other.
```
**Nieuwe eerste regels** (144 tekens zonder link):
```
Two characters in Blender that hold hands, without floating hands or fingers poking through.
Free add-on, no account, for Blender 4.2 and newer: https://dortus.com/touch/?utm_source=yt-touch-besch
```
**Vaste reactie** (oud: Niets gevonden in geplaatst.md.)
```
If the hands still overlap, change the Variation number and press Make Them Touch again. With thick clothes, two or three tries is normal. If the bones show up as grey balls, turn off Bones in the viewport overlays menu. More fixes, and which characters work: https://dortus.com/touch/help/?utm_source=yt-touch-reactie
日本語：手が重なったり、指が突き抜けたりするときは、Variationの数字を変えて、もう一度「Make Them Touch」を押してみてください。服が厚いと、2〜3回かかるのは普通です。無料アドオンはこちら（登録不要、ページは英語）： https://dortus.com/touch/?utm_source=yt-touch-reactie-ja
```

## J8pO7x3YKdE · Helm knippen, Click Cuts
**Oud** (cuts-helm/video.md, live sinds 25 dec):
```
https://dortus.com/click-cuts/?utm_source=youtube-cuts-helm
How to split a helmet for 3D printing when it is too big for your printer.
```
**Nieuwe eerste regels** (147 tekens zonder link):
```
A full-size helmet on a small printer: split it in Blender into parts for your bed, with pins where they fit.
Click Cuts, the add-on in this video: https://dortus.com/click-cuts/?utm_source=yt-cuts-helm-besch
```
**Vaste reactie** (oud: Niets gevonden in geplaatst.md.)
```
Is your helmet model only a surface, without thickness? Add a Solidify modifier and apply it before you split, otherwise the helmet can come out solid instead of hollow. A 3 mm wall leaves more room for pins than 2 mm: in Blender, our own test helmet got pins in 10 of 12 joints instead of 6. Where to hide the seams, and when to use magnets: https://dortus.com/click-cuts/gids/cosplay-prop-3d-print-blender/?utm_source=yt-cuts-helm-reactie
```

## Nieuwe bronnen voor meters/bronnen.py
```python
    "yt-knip-besch": ("YouTube _jYrQXgm4qU, beschrijving, naar /click-cuts/ (25 dec)", "dortus"),
    "yt-knip-reactie": ("YouTube _jYrQXgm4qU, vaste reactie, naar /click-cuts/gids/split-model-3d-print-blender/ (25 dec)", "dortus"),
    "yt-demo-pro-besch": ("YouTube Yte--ysR1ZI, beschrijving, naar /avatar/ (25 dec)", "dortus"),
    "yt-demo-pro-reactie": ("YouTube Yte--ysR1ZI, vaste reactie, naar /click-joints/joint-check/ (25 dec)", "dortus"),
    "yt-demo-pro-reactie-ja": ("YouTube Yte--ysR1ZI, vaste reactie, Japanse regel, naar /ja/click-joints/joint-check/ (25 dec)", "dortus"),
    "yt-rig-figuur-besch": ("YouTube 4-3l3MZZWPc, beschrijving, naar /click-joints/gids/articulated-figure-3d-print-blender/ (25 dec)", "dortus"),
    "yt-rig-figuur-reactie": ("YouTube 4-3l3MZZWPc, vaste reactie, naar /click-joints/ (25 dec)", "dortus"),
    "yt-rig-figuur-reactie-ja": ("YouTube 4-3l3MZZWPc, vaste reactie, Japanse regel, naar /ja/avatar/ (25 dec)", "dortus"),
    "yt-hinge-besch": ("YouTube m3sNvDOJYQ0, beschrijving, naar /click-joints/gids/hinge-joint-3d-print-blender/ (25 dec)", "dortus"),
    "yt-hinge-reactie": ("YouTube m3sNvDOJYQ0, vaste reactie, naar /click-joints/try/ (25 dec)", "dortus"),
    "yt-hinge-reactie-ja": ("YouTube m3sNvDOJYQ0, vaste reactie, Japanse regel, naar /ja/click-joints/vroid/ (25 dec)", "dortus"),
    "yt-articulated-besch": ("YouTube mpR4AGRZDs8, beschrijving, naar /click-joints/gids/make-model-poseable-3d-print/ (25 dec)", "dortus"),
    "yt-articulated-reactie": ("YouTube mpR4AGRZDs8, vaste reactie, naar /click-joints/free/ (25 dec)", "dortus"),
    "yt-zoek-hinge-besch": ("YouTube 22MkDDqF-9M, beschrijving, naar /click-joints/gids/hinge-joint-3d-print-blender/ (25 dec)", "dortus"),
    "yt-zoek-hinge-reactie": ("YouTube 22MkDDqF-9M, vaste reactie, naar /click-joints/gids/make-model-poseable-3d-print/ (25 dec)", "dortus"),
    "yt-touch-besch": ("YouTube UtrFjU8r1aY, beschrijving, naar /touch/ (25 dec)", "dortus"),
    "yt-touch-reactie": ("YouTube UtrFjU8r1aY, vaste reactie, naar /touch/help/ (25 dec)", "dortus"),
    "yt-touch-reactie-ja": ("YouTube UtrFjU8r1aY, vaste reactie, Japanse regel, naar /touch/ (25 dec)", "dortus"),
    "yt-cuts-helm-besch": ("YouTube J8pO7x3YKdE, beschrijving, naar /click-cuts/ (25 dec)", "dortus"),
    "yt-cuts-helm-reactie": ("YouTube J8pO7x3YKdE, vaste reactie, naar /click-cuts/gids/cosplay-prop-3d-print-blender/ (25 dec)", "dortus"),
```
Links zonder utm geopend met curl: 16 van 16 pagina's geven 200 (GEZIEN 25 dec). `utm-door.js` staat op al deze pagina's en geeft de bron door aan Gumroad, dus verkopen tellen ook mee. BOOTH geeft geen bron door.

## Weten
- `_jYrQXgm4qU` stapt over van `youtube-cuts-lang` en `youtube-cuts-lang-comment` naar nieuwe namen. Zijn oude 11 bezoeken blijven onder de oude namen staan: zo zie je voor en na.
- De stem in `_jYrQXgm4qU` zegt "4.2 and newer" en biedt 3MF aan; onze pagina raadt beide af. De vaste reactie zet dat recht.
- `UtrFjU8r1aY`: de zin over de stem en hulp van AI in de beschrijving heb ik niet aangeraakt. Click Together heeft geen Japanse pagina, daarom gaat de Japanse regel naar de Engelse.
