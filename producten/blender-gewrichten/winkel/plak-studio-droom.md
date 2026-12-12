# Plakkaart Click Joints: Studio $49 en winkelteksten "droom eerst" (werker Winkel, wo 9 dec 2026)

**Status: KLAAR VOOR KEURING (Daan of Lotte: prijs en tekst).**

**STOP: pas plakken na ja van Daan of Lotte.** Tot die ja verandert er niets in een winkel.

**Waarom (geld):** besluit Thijs 9 dec (`organisatie/hoofdchat/koers-2026-12-09.md`, punten 1 en 2). Doel 30 tot 50 betaalde verkopen. Wie figuren wil verkopen (Etsy, commissies, avatarwinkels) heeft nu geen duidelijke koop; Studio $49 geeft die. De pagina begint met wat je krijgt, niet met release-notes. Effect op verkoop: GOK.

**Bron van elke bewering:** live teksten gelezen met curl op wo 9 dec ±21:15 NL (Gumroad, Superhive, BOOTH, itch: allemaal "1.2.19", GEZIEN), de docs https://dortus.com/click-joints/docs/ (GEZIEN) en de code in `producten/blender-gewrichten/click_joints/` en `levering/maak_kit.py` (GEZIEN). Alles wat in de tabel staat, staat in de docs. Geen nieuwe functie, geen print-bewering.

## Wat nu live staat (GEZIEN, curl 9 dec)
| Winkel | Prijzen nu | Na deze kaart |
|---|---|---|
| Gumroad | Personal $19, Supporter $24, Studio (up to 5 people) $59 | Personal $19, Studio $49 (Supporter: open vraag 1) |
| Superhive | Personal $19, Studio (up to 5 people) $59, Lite $3 | Personal $19, Studio $49, Lite blijft |
| itch.io | $19 or more, één prijs | blijft $19; Studio via link naar Gumroad |
| BOOTH | ¥3,000, één variant | Pro ¥3,000 plus Studio ¥7,800 als tweede variant (GOK of BOOTH dat bij een downloadproduct toestaat; anders link naar Gumroad) |

¥7,800: $49 is ¥7,907 met de koers van 2 dec uit `plak-booth.md` ($1 = ¥161,36, GEZIEN toen); afgerond omlaag, net als ¥3,000 voor $19.

## De drie standen (tabel, alleen functies uit de docs)
| | Free | Pro $19 (Personal) | Studio $49 |
|---|---|---|---|
| Waar | Blender Extensions, gratis | Gumroad, Superhive, itch, BOOTH | Gumroad, Superhive (BOOTH als variant mag) |
| Kogel- en pengewricht, één voor één, bereik in graden, pasring, Auto size, speling in mm | ja | ja | ja |
| Make watertight, uit elkaar getrokken weergave, export STL of 3MF in mm | ja | ja | ja |
| Figure from rig: heel figuur in één klik, eindstop uit je rig | nee | ja | ja |
| Scharnier met eindstop 90, 115 of 135 graden, Flip bend | nee | ja | ja |
| Zes knoppen per lichaamsdeel zonder rig, enkels via More bones | nee | ja | ja |
| Fit test strip (vijf gewrichten 0,10 tot 0,30 mm) | nee (de gratis strip op dortus.com wel) | ja | ja |
| Make figurine: beeldje in één stuk met voet en magneetgat | nee | ja | ja |
| VRoid-avatars: heupen, jurken, rokken (1.2.14 tot 1.2.18) | nee | ja | ja |
| Licentie | GPL-3.0-or-later; eigen projecten | één persoon, eigen projecten, niet verkopen | verkopen mag (figuren, prints, gearticuleerde STL's, ook in opdracht), tot 5 personen |

Studio is dezelfde download als Pro; het verschil is alleen de licentie en het aantal personen.

## Licentietekst (Engels, staat in elke Engelse winkel onder "Licence")
```
Licence

Click Joints is free software under GPL-3.0-or-later. The GPL lets anyone run, study, change and share the code, and nothing on this page takes that away. When you buy Pro or Studio, you pay for the ready-to-install download, 12 months of updates, help when something does not work, and the promise below about what you may do with what you make.

- Free: GPL code, for anything the GPL allows. If you sell what you make with it, we would be glad if you chose Studio; it keeps the updates coming.
- Pro Personal ($19): for one person and your own figures and prints. Please do not sell the STLs, prints or figures you make with it. Want to sell? Choose Studio.
- Studio ($49): for a team or business of up to 5 people. You may sell what you make with Click Joints: figures, prints and articulated STL files, also when you make them on commission for a client. Selling on Etsy or taking commissions? This is the one. Avatar makers can also offer the buyers of their avatar a printable, poseable figure as a bonus.
- The name Click Joints and the Dortus name are ours: please do not sell copies of the add-on under our name. The code itself stays GPL: anyone may share or sell copies under the GPL, with the source.
- Your character is your part. Studio is our permission only. You still need the right to print and sell the character itself: your own model, or one whose licence allows it.
- Already bought Pro and want to sell? Email thijs@dortus.com with your order number and we send you a code to upgrade to Studio for the difference ($30).
```

**Waarom zo (GPL eerlijk):** GPL-3.0 zegt zelf dat je het programma onbeperkt mag draaien en dat de uitvoer (de STL) niet onder de GPL valt, tenzij die code van het programma bevat (GPL-3.0 §2, DERDEN https://www.gnu.org/licenses/gpl-3.0.html). Wij kunnen een Personal-koper dus juridisch niet verbieden zijn eigen prints te verkopen, en ook niet verbieden de code door te geven. Daarom staat er "Please do not sell" (een verzoek met een eerlijke Studio-route) en geen verbod met dreiging. Superhive zegt hetzelfde over GPL-add-ons: "You're not selling software. You never were." en "What you're actually selling is a promise" (DERDEN, https://support.superhivemarket.com/article/289-how-to-sell-gpl-software-the-license-basics). Zie open vraag 2.

## Affiliate 40%

### Gumroad: kan (DERDEN, https://gumroad.com/help/article/333-affiliates-on-gumroad, gelezen 9 dec)
- Het zit niet onder Settings maar in het **Affiliates-dashboard** ("You can find the link in the main sidebar, under Analytics").
- Iedereen laten aanmelden: **Affiliate Signup Form** openen, bij "Affiliate products" Click Joints Pro aanvinken met **40%**, opslaan. De link uit "Affiliate link" delen (dortus.com, outreach-mail na een ja). Aanmeldingen keur je goed in het dashboard.
- Eén persoon direct toevoegen: **Add affiliate**, mailadres van zijn Gumroad-account, product Click Joints Pro, commissie 40%. Gumroad staat 1% tot 75% toe.
- De 40% gaat over wat de klant betaalt (na korting, zonder btw), "less their share of the fees". Cookie 30 dagen. Een Studio-koop ($49) via een affiliate levert hem dus ongeveer $19,60 min zijn deel van de kosten op; Personal ongeveer $7,60 (GOK op de kosten).
- Los daarvan staat "Gumroad Affiliates" (vast 10%, cookie 7 dagen) standaard aan; laten staan.
- Wie: hoofdchat (account Thijs). Geld: nee, alleen minder per verkoop via een affiliate.

### Superhive: kan, maar niet als open 40% voor iedereen (DERDEN, gelezen 9 dec)
- Elke actieve Superhive-affiliate verdient al automatisch **5%** op onze producten, zonder dat wij iets doen; uitzetten kan niet (https://support.superhivemarket.com/article/397-superhive-affiliates-for-creators).
- 40% geef je **per persoon** als "Creator Ambassador": Creator Dashboard > Affiliates > **New Affiliate**, mailadres van zijn Superhive-account, percentage **40** (toegestaan 10% tot 99%), "Include all products" of alleen Click Joints Pro (https://support.superhivemarket.com/article/157-how-to-add-new-affiliates-to-products).
- Laten weten dat we openstaan: het formulier uit dat artikel ("To let our affiliates know that you're open to partnering with them, fill out this form"). Affiliates zoeken ook zelf in de Affiliate Directory.
- Let op: de 40% is van **onze** commissie na de Superhive-fee, niet van de prijs ("if you initially earn $20 ... with a 10% rate, the affiliate would receive $2", https://support.superhivemarket.com/article/238-how-to-select-an-affiliate-percentage). Cookie 14 dagen. Ambassadors kunnen ook eigen kortingscodes krijgen.
- Een openbare "40% voor iedereen"-knop heb ik in de hulp niet gevonden (GEZIEN: lijst affiliate-artikelen doorgelopen). Dus op de winkelpagina zelf geen "40% affiliate"-regel; de 40% bieden we in de outreach na een ja.

### itch.io en BOOTH
Niet gevraagd en niet nagekeken. Geen affiliate-regel op die pagina's.

---

## 1. Gumroad, Click Joints Pro
https://duinhouwer8.gumroad.com/l/click-joints-pro

### 1a. Varianten (Product > Versions)
- **Personal**: $19 (verschil $0). Beschrijving: `Personal licence: one person, your own projects. Selling what you make? Please choose Studio.`
- **Studio (up to 5 people)** wordt **`Studio (commercial licence, up to 5 people)`**, verschil van +$40 naar **+$30** (dus $49). Beschrijving: `Commercial licence: sell the figures, prints and articulated STLs you make, also on commission. Up to 5 people. Same download as Personal.`
- **Supporter** ($24): zie open vraag 1. Advies: verbergen, zodat de keus twee standen is.

### 1b. Beschrijving: plak dit in plaats van alles van "Rig in. Joints out." tot en met de versieregel en de blokken "What's new"
De YouTube-film bovenaan blijft staan (https://www.youtube.com/watch?v=GBSOitt9sl4). De koppen in de editor op "Heading" zetten.
```
Turn any rigged character or VRoid avatar into a poseable, printable action figure.

One button reads your rig: hinges with an end stop at the elbows and knees, ball joints at the shoulders and neck, and the bend range of each joint in degrees before you print. A joint that does not fit is skipped, with the reason.

Free, Pro or Studio?
Free ($0, on Blender Extensions): ball and pin joints, one at a time, with the bend range in degrees, a fit colour, Auto size, clearance in mm, Make watertight and export to STL or 3MF. https://extensions.blender.org/add-ons/click-joints/
Pro Personal ($19): everything in Free, plus Figure from rig (the whole figure in one click, end stops from your rig), hinges with end stops at 90, 115 or 135 degrees, six body-part buttons for models without a rig, ankles, the Fit test strip, Make figurine (your character as one statue with a magnet base) and VRoid avatar support. For one person and your own projects.
Studio ($49): the same download as Pro, with a commercial licence: sell the figures, prints and articulated STLs you make, also on commission. Up to 5 people.

From VRM to STL: a little Blender, not much
1. Rename your .vrm to .glb and open it with File > Import > glTF 2.0. Set Bone Dir to Temperance.
2. Make it about 30 cm tall: select the armature, press S and scale it until the Item tab shows a height of about 0.3 m. Thin anime arms need some size for a hinge.
3. In the Click Joints tab (press N), click Check mesh. If it says the mesh is not watertight, click Make watertight.
4. Click Figure from rig and check the list: each joint with its range, and a reason for any joint it skipped.
5. Click Export for one STL or 3MF per part, in millimetres.
Never opened Blender? We make the kit for you ($29), from an avatar you made yourself in VRoid Studio.
Want to see the result first? Free print kit of a VRoid sample figure (CC0, 10 parts, 9 joints): https://duinhouwer8.gumroad.com/l/free-vroid-figure?utm_source=gumroad-pro&utm_medium=free-kit&utm_campaign=free-kit-link

From rig to a figure that moves.
Rigged your character already? Then the hard part is done. Figure from rig reads the bones you made, puts a hinge at every elbow and knee and a ball joint at shoulders, hips and neck, and gives each hinge the limit your rig sets, where it sets one. One button, then you check the list.

Split with anything. Make it move.
Already split your model into printable parts with another tool? Keep those parts. Open one, put the 3D cursor on the knee or elbow, and Click Joints Pro cuts a hinge or a ball joint right there, with the clearance you set and the range in degrees. Splitting makes it fit on the bed. Click Joints makes it move.

Built for real 3D printers
- Clearance in millimetres, 0.20 mm by default, used for every ball, pin and hinge.
- Fit test strip: five small joints from 0.10 to 0.30 mm clearance, each with its number. Print them, then set the clearance of the one that turns without wobble.
- End stops: a hinge stops at 90, 115 or 135 degrees, or at the limit in your rig, and has a back stop, so a knee does not bend backwards.
- Wall check: Good fit means the thinnest wall next to the joint is 1.5 mm or more; under 0.8 mm the joint is not cut, and the panel tells you why.
- Watertight parts, named after what they are, exported as STL or 3MF in millimetres. 3MF opens in Bambu Studio, PrusaSlicer and Cura.
- Make figurine: a solid statue with a round base and a hole for a 6 x 3 mm disc magnet, with extra room so the magnet presses in.

Why not a ball joint by hand?
You can. A sphere, a boolean and some offset get you a joint. What you only find out after the print is that the knee bends backwards, the wall next to the socket is 0.4 mm thin, or the ball is stuck. Click Joints shows all three before you print: an end stop on every hinge, the wall and clearance as a number, and the range in degrees.

What you get
- Figure from rig. One button reads your armature. Elbows and knees become hinges with an end stop, shoulders, hips and neck become ball joints.
- The end stop comes from your rig. If a bone has a Limit Rotation constraint, the hinge stops at that angle (30° to 150°). No limit on one side? It takes the other side (mirrored). No limit at all: a preset per body part.
- Every range in one view. A small degree arc at each joint with its number, and a list in the panel: name, type, range and where the range came from (from rig, mirror or preset).
- Honest when it can not. A joint that does not fit is skipped, and the list tells you why and what to try.
- Recognises common bone names: Rigify, Mixamo, Auto-Rig Pro, Unreal, Character Creator, VRoid, 3ds Max Biped and Daz.
- No rig? Six presets: Shoulder, Hip, Neck, Elbow, Knee and Ankle, each with its own icon. Place the 3D cursor and click the body part.
- Make figurine: your posed character, hair and clothes included, as one solid statue. No joints, one STL.

Good to know
- Works best on figures with separate arms and legs. Slim anime figures work best at about 250 mm (10 in) tall or more. On a realistic figure at 150 mm the arms are too thin for a hinge; the list says so.
- On figures where the legs touch (trousers, tunic), hips are skipped with a reason; knees still work.
- Blender 4.2 or newer, tested on 4.2 LTS, 5.2 LTS and 5.3. Best in Blender 4.5 and newer; in 4.2 some joints may need to be placed by hand (the list tells you which).
- Print the Fit test strip first: every printer is different.

[LICENTIETEKST HIERBOVEN, LETTERLIJK]

After you buy
Install: in Blender 4.2 or newer, go to Edit > Preferences > Get Extensions, open the drop-down menu at the top right and choose Install from Disk. Pick click_joints_pro-1.2.19.zip from your Gumroad library (do not unzip it).
Coming from the free version: just enable Pro. It turns the free Click Joints off for you and removes nothing. Your joints and settings stay in the .blend file.
Open the panel: in the 3D viewport press N and open the Click Joints tab.
Blender says "acquire(): cookie doesn't exist! (when it should)" when I install the zip? Your zip is fine. Blender's temporary folder for this session was removed while Blender was still open, so it cannot install anything until it starts again. Close every Blender window, open Blender again and choose Install from Disk once more. Still there after a restart? Send us your Blender version and system and we will help.
Already bought Pro? 1.2.19 is a free update: download it again from your Gumroad library.
Support: https://github.com/thijsduinhouwer2002-coder/click-joints/issues or thijs@dortus.com

Changelog
1.2.19 (9 Dec 2026): Place hinge with View direction no longer refuses a knee on an ordinary human figure with "too little limb past this joint": the same hinge is placed mirrored and the message says so. Tested on a MakeHuman figure at 300 mm in Blender 4.2. An elbow can still be refused.
1.2.18 (8 Dec 2026): New button Make figurine (one solid statue with a round base and a hole for a 6 x 3 mm disc magnet; tested on a VRoid sample avatar at 200 mm in Blender 5.3, and on a sculpt without a rig). Dresses: no more small holes from the hip hinge and no slit at the front of the skirt (VRoid sample avatar at 300 mm, Blender 5.2, hips 0 to 57 degrees). Bigger figures: the smaller shoulder ball scales with the size; a VRoid avatar with puffy sleeves at 500 mm went from 6 to 8 joints. Sizes above 500 mm are not tested yet. Loose, paper-thin VRoid skirt panels are left out instead of turning into flaps. Open dress hems come out smooth and closed (on one avatar the left hip bends 0 to 47 degrees instead of 0 to 54). Digitigrade knees get a hinge, 0 to 60 degrees (our own test figure, not yet a real furry avatar).
1.2.16: VRoid avatars: each leg is always its own part; if no hip joint fits, that leg gets a flat seam marked "glue this joint". Shoulders try a smaller ball (up to 3 mm smaller) when it sits too close to the elbow. Tested on four VRoid avatars at 300 mm in Blender 5.2.
1.2.15: Figure from rig gives VRoid avatars working hips: a hinge that swings the leg forward, 0 to 60 degrees. A leg cannot move back or to the side. Tested on one VRoid sample avatar at 300 mm: all 9 joints.
```

### 1c. Wat er weg moet op Gumroad
- De kop "Rig in. Joints out." en de alinea eronder (vervangen door de droomzin en de tweede zin).
- "Try it free first: ..." (staat nu in de Free-regel van de tabel, met dezelfde link).
- De drie blokken "What's new in 1.2.19 / 1.2.16 / 1.2.15" bovenaan (staan nu kort onder Changelog, helemaal onderaan).
- De regel "Everything from Pro 1.0: ..." (staat nu onder "Built for real 3D printers").
- Onderaan "Versions / Personal is for one person. Supporter is ... Studio is for a team of up to 5 people." (vervangen door de licentietekst).
- De versieregel "Version 1.2.19 (9 Dec 2026). Blender 4.2 or newer ..." mag weg: Blender-versies staan onder Good to know, het versienummer onder Changelog.

## 2. Superhive, Click Joints Pro
https://superhivemarket.com/products/click-joints-pro

### 2a. Prijzen en varianten
- **Personal**: $19, beschrijving `Personal licence: for one person and your own projects. Selling what you make? Please choose Studio.`
- **Studio (up to 5 people)**: van $59 naar **$49**, naam `Studio (commercial licence, up to 5 people)`, beschrijving `Commercial licence: sell the figures, prints and articulated STLs you make with it, also on commission. Up to 5 people. Same download.`
- **Lite** ($3): niet aanraken (buiten deze opdracht).
- Licentieveld van het product blijft **GPL**.

### 2b. Overview: plak dit in plaats van alles van "Rig in. Joints out." tot en met "Versions / Personal is for one person ..."
De film blijft staan zoals nu. Zelfde tekst als Gumroad 1b, met vier verschillen:
1. In "After you buy" de Gumroad-zinnen vervangen door de huidige Superhive-zinnen:
```
Coming from the free version: just enable Pro. It turns the free Click Joints off for you and removes nothing; your settings stay in the .blend file.
Already bought Pro? 1.2.19 is a free update: download it from your Orders page on Superhive, or update it inside Blender if you added Superhive as a repository.
Includes 12 months of updates. Every version you download is yours to keep. After a year you can extend updates for 25% of the price; it is never required.
Support: the "Contact the creator" link on this page (your Superhive inbox), https://github.com/thijsduinhouwer2002-coder/click-joints/issues or thijs@dortus.com
```
2. De gratis-kitlink: `utm_source=superhive` in plaats van `utm_source=gumroad-pro`.
3. "Never opened Blender? We make the kit for you ($29) ..." alleen laten staan als de kitdienst ook vanaf Superhive te bestellen is; anders die ene regel weglaten (open vraag 5).
4. Onder "Changelog" alleen 1.2.19 en 1.2.18; de rest staat al in de tab Version History.

### 2c. Wat er weg moet op Superhive
- "Rig in. Joints out." en de alinea; "Try it free first ..." (zit in de tabel).
- De blokken "New in Pro 1.2.19", "1.2.16", "1.2.15", "1.2.14" en "Also new in 1.2" bovenaan (Version History-tab blijft).
- Het oude "Update log" onderaan (1.2.9 tot 1.0.1): staat in Version History.
- "Versions / Personal is for one person. Studio is for a team of up to 5 people. Same download." (vervangen door de licentietekst).
- Laten staan: "Made a figure with it? A rating or a short review on this page helps ..." (helemaal onderaan, onder Changelog).

## 3. itch.io, Click Joints Pro
https://thijs-dortus.itch.io/click-joints-pro

Prijs blijft **$19.00 or more**. Geen Studio-variant op itch: de Studio-regel linkt naar Gumroad.

### 3a. Description: plak dit in plaats van alles van "Rigged? One button. ..." tot en met "Version 1.2.19. GPL-3.0-or-later. Made by Dortus."
Zelfde tekst als Gumroad 1b, met deze verschillen:
1. De Studio-regel in de tabel wordt:
```
Studio ($49): the same download as Pro, with a commercial licence: sell the figures, prints and articulated STLs you make, also on commission. Up to 5 people. Get Studio on Gumroad: https://duinhouwer8.gumroad.com/l/click-joints-pro?option=Lzd8uGgbNKd3Wcu8rV1RBQ%3D%3D&utm_source=itchio&utm_medium=referral&utm_content=studio
```
2. De Free-regel linkt naar de gratis itch-pagina: `https://thijs-dortus.itch.io/click-joints` in plaats van Blender Extensions.
3. De gratis-kitlink: `utm_source=itchio`.
4. "After you buy" wordt de huidige itch-tekst: het blok "Install" en de cookie-vraag zoals nu, plus `Model too big for your printer? Click Cuts splits it into parts that fit your bed, with pins and a number on every part: https://thijs-dortus.itch.io/click-cuts` alleen als Click Cuts niet in de vriezer staat (koers 9 dec: Click Cuts bevroren; advies: regel weg).
5. In de licentietekst: "Pro Personal ($19 here on itch.io)".
6. Onderaan blijven: `Version 1.2.19. GPL-3.0-or-later. Made by Dortus.` en "Made a figure with it? A rating or a comment on this page helps others find it, and tells us what to fix first."

Tags blijven (10, GEZIEN: 3d-printing, action-figure, articulated, ball-joint, Blender, blender-addon, rigging, stl, VRChat, vroid). AI Disclosure blijft "AI Assisted, Code, Text" (koers 9 dec).

### 3b. Wat er weg moet op itch
- "Rigged? One button. Just an STL? Click the knee." en de alinea eronder.
- "Not sure yet? Try the free Click Joints first: ..." (zit in de Free-regel).
- De Click Cuts-regel (zie punt 4).

## 4. BOOTH, Click Joints Pro (Japans)
https://dortus.booth.pm/items/9296907

### 4a. Velden
- **商品名**: blijft `Click Joints Pro｜VRoid・VRMやリグ付きキャラを3Dプリント用の可動フィギュアに【Blenderアドオン】`
- **バリエーション**: `Pro（個人利用）` ¥3,000 en `Studio（商用利用・最大5人）` ¥7,800, beide met dezelfde zip `click_joints_pro-1.2.19.zip`. Kan BOOTH bij dit downloadproduct geen tweede variant aan (GOK, niet nagekeken): alleen Pro ¥3,000 en in de tekst de Gumroad-link van Studio (zie 4b, regel met ※).
- **タグ**: de 32 van nu laten staan (GEZIEN via items/9296907.json) en deze 2 erbij: `商用利用` (commercieel gebruik) en `販売OK` (verkopen mag). Totaal 34, onder het maximum van 100 (GEZIEN, `plak-booth.md`).

### 4b. 商品紹介文: plak dit in plaats van de hele beschrijving
```
リグ付きのキャラクターや VRoid アバターを、ポーズを付けられる3Dプリント用の可動フィギュアにします。

ボタンひとつでリグを読み取り、ひじとひざはストッパー付きのヒンジ、肩と首はボールジョイントにします。入らない関節は理由と一緒にスキップします。プリントする前に、各関節がどこまで曲がるかを角度で確認できます。

■ 無料版・Pro・Studio のちがい
・無料版（¥0）：ボールジョイントとピンジョイントを1か所ずつ配置。曲がる角度の表示、フィット判定の色、Auto size、mm単位のクリアランス、Make watertight、STL・3MF書き出し。https://dortus.booth.pm/items/9296940
・Pro（¥3,000・個人利用）：無料版のすべてに加えて、Figure from rig（ボタンひとつでフィギュア全体、ストッパーの角度はリグから）、90°・115°・135°で止まるヒンジ、リグなしでも使える部位別ボタン6つ、足首、Fit test strip、Make figurine（台座と磁石穴付きの一体フィギュア）、VRoidアバター対応。1人で、自分の制作に。
・Studio（¥7,800・商用利用）：Pro と同じzipに、商用ライセンスが付きます。作ったフィギュア・プリント・可動STLを販売できます（依頼制作・コミッションも可）。最大5人まで。
※ BOOTHで Studio を選べない場合は、こちらから：https://duinhouwer8.gumroad.com/l/click-joints-pro?option=Lzd8uGgbNKd3Wcu8rV1RBQ%3D%3D&utm_source=booth&utm_medium=referral&utm_content=studio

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
Version 1.2.15 で、VRoidのサンプルアバター1体を高さ300 mmにしてテストしました。9つの関節がすべて入り、両方の股関節は0〜60度曲がりました。Version 1.2.16 からは、VRoidアバターの脚は必ず1本ずつ別のパーツになります（VRoidアバター4体を高さ300 mm・Blender 5.2でテストし、1体は関節が6つから8つに増えました）。股関節は、脚を前に振るヒンジです（立つ・歩くポーズ向け）。脚を後ろや横には動かせません。裾が開いたワンピースは、Version 1.2.18 からギザギザや穴のない、なめらかに閉じた形で残ります（VRoidのサンプルアバター、高さ300 mm・Blender 5.2でテスト）。ばらばらの薄いスカートのパーツは、プリントするフィギュアから外されます。アバターごとに結果は違うので、Pro が表示する一覧を確認してください。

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
・腕と脚が分かれたフィギュアで最もよく機能します。細身のアニメ体型なら、高さ約250 mm以上がおすすめです。リアルな体型で150 mmだと腕が細すぎてヒンジが入りません。その場合は一覧にそう表示されます。
・脚がくっついているフィギュア（ズボン、チュニックなど）では、股関節は理由付きでスキップされます。ひざは使えます。
・Pro には無料版 Click Joints の機能がすべて含まれています。アカウント、ライセンスキー、追加ダウンロードは不要です。
・アドオンの画面表示は英語です。

■ インストール
zipをダウンロードしたら、解凍せずに使います。Blenderで Edit > Preferences > Get Extensions > 右上の矢印 > Install from Disk を選び、zipを指定してください。3DビューポートでNキーを押し、「Click Joints」タブを開きます。

■ サポート
不具合の報告：https://github.com/thijsduinhouwer2002-coder/click-joints/issues （Blenderのバージョン、クリックした操作、パネルに表示されたメッセージを書いてください）
メール：thijs@dortus.com（英語で対応します）

■ 更新履歴
Version 1.2.19：View direction で Place hinge を使うと、普通の人型フィギュアの膝で「too little limb past this joint」と断られることがなくなりました。反対側が短すぎるときは、同じヒンジを逆向きに（パーツAとBを入れ替えて）配置し、そのことをメッセージで知らせます。MakeHuman のフィギュア、高さ300 mm・Blender 4.2でテスト。肘ではまだ断られることがあります。
Version 1.2.18：新機能「Make figurine」。ポーズを付けたアバター（髪と服も）を、丸い台座と 6 x 3 mm の磁石用の穴が付いた一体のフィギュア（STL、mm 単位）にします。関節なし。VRoidのサンプルアバター、高さ200 mm・Blender 5.3でテスト。

Version 1.2.19。GPL-3.0-or-later。Made by Dortus.
気に入っていただけたら、BOOTHで♡（スキ）を押していただけると励みになります。作ったフィギュアの感想もお待ちしています。
If you like it, a ♡ on BOOTH helps us a lot. We would love to hear how your figure turned out.
```
Variant er wel? Dan de regel met ※ en de Gumroad-link weglaten. "https://dortus.booth.pm/items/9296940" is de gratis BOOTH-pagina (GEZIEN in de live tekst).

### 4c. Wat er in het Japans nieuw is (Nederlands, voor de keurder)
- Zin 1: "Maakt van een gerigd personage of een VRoid-avatar een poseerbare actiefiguur om te 3D-printen." Zin 2: één knop leest de rig; ellebogen en knieën scharnieren met eindstop, schouders, heupen en nek kogels; bereik in graden vóór het printen.
- Tabel: de drie standen zoals in de tabel bovenaan, met yen.
- VRM 0.x en 1.0: "Click Joints heeft geen eigen VRM-import. Een VRM-bestand is van binnen glTF (.glb), dus extensie naar .glb en openen met de glTF-importer van Blender. Getest met VRoid-voorbeeldavatars. Een bestand dat als VRM 1.0 is geëxporteerd, is nog niet apart nagekeken."
- Stappen: de 5 stappen van de huidige BOOTH-tekst, met stap 3 nieuw (Check mesh, en Make watertight als het paneel "not watertight" zegt).
- "Gebouwd voor echte 3D-printers": de zes punten uit Gumroad 1b.
- Licentie: de Engelse licentietekst, vertaald; plus de bestaande zin over gekochte avatars en de alinea voor avatarmakers.
- 動作環境 (systeemeisen): Blender 4.2 of nieuwer, Windows, macOS, Linux waar Blender draait, plus de bestaande "goed om te weten"-punten.
- 更新履歴: alleen 1.2.19 en 1.2.18 (de 1.2.15 en 1.2.16-zinnen staan al onder テストした結果).

### 4d. Wat er weg moet op BOOTH
- De twee openingsregels (VRoid・VRMなど ... / リグがあればボタンひとつ。STLだけなら、ひざをクリック。) en de alinea "Click Joints Pro は、あなたのキャラクターを ..." (vervangen door zin 1 en 2).
- De losse alinea's "Version 1.2.18 の新機能 ..." en "Version 1.2.19：..." onder テストした結果 (staan nu onder 更新履歴).
- De oude kop "ライセンスについて" met twee zinnen (zit in het nieuwe licentieblok).
- "■ 知っておいてほしいこと" (punten staan nu onder 動作環境).
- "まず試してみたい方は、無料版 ..." (zit in de tabel).
- "■ Fit test strip" als eigen kop (zit nu onder "実際の3Dプリンター向けの設計").
- 利用規約 en 更新情報 in de zijvelden: `ライセンス：GPL-3.0-or-later。Made by Dortus.` wordt `ライセンス：GPL-3.0-or-later。Pro は個人利用、Studio は商用利用（作ったフィギュア・プリント・STLの販売可）。Made by Dortus.`; 更新情報 blijft `Version 1.2.19`.

---

## Volgorde bij plakken (hoofdchat, stopt bij de eerste fout)
1. Ja van Daan of Lotte op deze kaart (prijs en tekst). Zo niet: stop.
2. Gumroad: 1a, dan 1b. Affiliate: Affiliate Signup Form op 40%.
3. Superhive: 2a, 2b. Affiliate: formulier "open to partnering" invullen; 40% per ambassadeur bij de eerste ja.
4. itch: 3a. BOOTH: 4a, 4b.
5. Controle met curl (hieronder) en een regel onderaan `commercie/geplaatst.md`.

## Controle na plakken
```
curl -sL -A "Mozilla/5.0" https://duinhouwer8.gumroad.com/l/click-joints-pro | grep -o "Turn any rigged character" | wc -l   # minstens 1
curl -sL -A "Mozilla/5.0" https://duinhouwer8.gumroad.com/l/click-joints-pro | grep -o '&quot;price_difference_cents&quot;:3000' | wc -l   # minstens 1 (Studio $49)
curl -sL -A "Mozilla/5.0" https://duinhouwer8.gumroad.com/l/click-joints-pro | grep -o "Rig in. Joints out" | wc -l          # 0
curl -sL -A "Mozilla/5.0" https://superhivemarket.com/products/click-joints-pro | grep -o '\$49' | wc -l                      # minstens 1
curl -sL -A "Mozilla/5.0" https://superhivemarket.com/products/click-joints-pro | grep -o '\$59' | wc -l                      # 0
curl -sL -A "Mozilla/5.0" https://thijs-dortus.itch.io/click-joints-pro | grep -o "utm_source=itchio" | wc -l               # minstens 2
curl -sL -A "Mozilla/5.0" https://dortus.booth.pm/items/9296907 | grep -o "商用利用" | wc -l                                  # minstens 2
```
Nergens "print tested", "we printed", "プリント済み" of AI in titel of tekst.

## Open vragen voor Daan of Lotte
1. **Supporter ($24) op Gumroad:** verbergen (advies: twee standen zijn duidelijker) of laten staan?
2. **GPL en "niet verkopen":** de Personal-regel is een verzoek ("Please do not sell"), geen verbod, omdat de GPL de uitvoer vrijlaat en onbeperkt draaien toestaat. Is dat duidelijk genoeg om Studio te verkopen, of te zacht? Een hard verbod beloven klopt juridisch niet (GOK zonder jurist; Thijs kan een jurist laten kijken, dat kost geld).
3. **Studio = commercieel én tot 5 personen.** Nu is Studio al "team tot 5". Wil Thijs één verkopende maker ook naar $49 sturen? Dat doet deze tekst. Prijs $49 en ¥7,800 graag bevestigen.
4. **Upgrade voor bestaande kopers:** per mail een code voor het verschil ($30). Gumroad heeft geen upgrade tussen varianten van een eenmalige koop (GOK); een kortingscode van $19, eenmalig te gebruiken, werkt (GOK of je die tot de Studio-variant kunt beperken). Akkoord met deze handmatige route?
5. **Kitregel ($29) op Superhive en itch:** de kitdienst loopt via Gumroad. Regel daar laten staan of alleen op Gumroad?
6. **Stappenblok "From VRM to STL: a little Blender, not much"** vervangt de gevraagde zin "No Blender experience needed: import VRM, 3 buttons, export STL". Die zin klopt niet: je moet de extensie veranderen, Bone Dir kiezen en de hoogte zetten (zie `levering/maak_kit.py`: import met Temperance, schaal, join, Make watertight, Figure from rig, export). Akkoord met de eerlijke versie?
8. **"12 months of updates"** staat nu alleen op Superhive (GEZIEN); deze tekst zet het ook op Gumroad, itch en BOOTH. Akkoord, of daar weghalen?
9. **Systeemeisen BOOTH "Windows・macOS・Linux":** de e2e draait alleen op Linux (GOK voor Windows en macOS: wel de gewone zip die Blender overal installeert). Laten staan of weghalen?
10. **VRM-versie van de testavatars** (AvatarSample, CC0, opengameart) is niet vastgelegd; daarom zegt BOOTH eerlijk dat VRM 1.0 nog niet apart is nagekeken.
7. **BOOTH-variant Studio:** niet nagekeken of BOOTH twee prijsvarianten bij één downloadproduct toestaat (GOK ja). Anders de Gumroad-link.
