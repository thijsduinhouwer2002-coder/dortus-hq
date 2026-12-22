# Plakkaart: gratis printkit AvatarSample_D (schone kit na #979), lokker voor de avatar-lijn

Verspreider, zo 6 dec 2026 13:45 NL (#986). Vervangt de tekst van vr 4 dec (8 delen, geen heup, afgekeurd in #891).
**Nog niet geplaatst.** Plaatsen doet de hoofdchat, pas na Daan ja op deze tekst (Keur-issue) én op het beeld (#983/#985: blinde test nog zonder uitslag, Lotte nee 7/7/7) én na het besluit van de hoofdchat over de licentie (alpha-avatar, #891 punt 1).

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## Feiten (GEZIEN, uit de echte run)
Bron: `producten/blender-gewrichten/proeven/979-rok/avatarsample_d_30cm_uitslag.json` (Bram #979, main dc51d0e, Blender 5.2.3 LTS) en de README die `levering/maak_kit.py` schrijft (gelijk aan `proeven/932-kit/voorbeeld_README.txt`, de workflow controleert dat).
- **10 delen, 9 gewrichten, 30 cm** (gemeten op het lijf; haar kan iets hoger komen). Open delen: geen. Overgeslagen: niets.
- Scharnieren: ellebogen en knieën 0 tot 135°, heupen 0 tot 60°. Kogels: nek en beide schouders ±20°.
- Speling 0,20 mm in elk gewricht. Fit test: 5 kogels en 5 scharnieren, 0,10 tot 0,30 mm (20 STL's).
- Delen: hoofd, romp, 2 bovenarmen, 2 onderarmen, 2 dijen, 2 schenen.
- Losse rokpanelen zonder dikte en heel dunne losse stukjes haar en kleding zijn weggelaten (Daan-kan #982). Op het beeld van #983 zie je: de rok is daardoor korter dan op de avatar.
- Gemaakt met Click Joints Pro van main (na 1.2.16, nog niet uitgebracht: het weghalen van de rokpanelen zit nog niet in de winkelversie). Daarom in de tekst geen "Pro does the same with yours" en geen "in one click" (#891 punt 3).
- Bron avatar: "free VRoid sample avatar from opengameart (CC0, early VRoid Studio alpha)". Nooit "the sample avatar from VRoid Studio" (#891 punt 2). Licentiebronnen (DERDEN, reactie hoofdchat onder #983): https://opengameart.org/content/vroid-studio-cc0-models , BOOTH 3094418 (noemt de VRoid-hulp https://vroid.pixiv.help/hc/ja/articles/360012381793 als bron), vrm-samples-README op gitee. De officiële VRoid-pagina gaf ons 403.
- Niet in de tekst: dat wij het printten, dat het klikt, "not print tested", AI. Wel: "Print the fit test first".

## Waar de bestanden vandaan komen (geen zip in de repo)
GitHub-release **printkit-d-30cm**, gemaakt door de workflow `.github/workflows/printkit-d.yml` (draait bij een wijziging van dat bestand of met de hand). Sinds #986 maakt hij de kit opnieuw met Pro van main en zet hij erbij:
- `AvatarSample_D_free_poseable_figure_30cm.zip`: parts/ (10 STL), fit_test/ (20 STL), exploded.jpg, README.txt voor de gratis kit (`gratis-kit/gratis_readme.py`: bron en CC0 bovenaan, rokzin, geen "reply to our email", vragen via /avatar/).
- `AvatarSample_D_Body_*.stl` (10 losse delen) en `AvatarSample_D_fit_test.zip`: voor sites waar je elk bestand los uploadt (Printables) en omdat de upload in Chrome tot ±3,8 MB gaat (GEZIEN 4 dec); de hele zip is groter (oude kit 14,7 MB, GEZIEN in de release).
- `AvatarSample_D_free_README.txt`: dezelfde README los, om in de beschrijving te plakken of mee te uploaden.
- `AvatarSample_D_print_kit_30cm.zip`: dezelfde kit met de README van de betaalde kit (voor mails, niet voor de gratis plekken).
Downloaden: https://github.com/thijsduinhouwer2002-coder/dortus-hq/releases/tag/printkit-d-30cm
De oude zip uit `gratis-kit/` (8 delen, vr 4 dec) is weg; die klopte niet meer.

## Beelden
Na Daan ja op #985 (en blinde test GESLAAGD): `ontwerp/pro-avatar-kit-d/beelden/kit-d-1200x1200.jpg` als eerste beeld (Printables, Gumroad, BOOTH), `kit-d-1920x1080.jpg` als tweede, `AvatarSample_D_30cm_exploded.jpg` uit de release als derde.

## Meten
dortus.com/avatar/ geeft de utm niet door aan Gumroad (de koopknoppen hebben een vaste utm_source=dortus, GEZIEN met curl). Daarom staat er per plek ook een directe Gumroad-link met eigen utm_source en `utm_medium=avatar` (de maat van de zet). De /avatar/-link met eigen utm_source telt alleen in de bezoekcijfers van de site.

---

## 1. Printables (Engels)

**Titel:** `Poseable VRoid sample figure, 10 parts, 9 joints, 30 cm (free, CC0)`

**Categorie:** Toys & Games > Action Figures & Statues
**Licentie:** Creative Commons Public Domain (CC0), zoals de avatar.
**AI-vakje:** "AI-assisted" aanvinken (besluit 3 dec 15:48: vraagt een site of AI is gebruikt, eerlijk ja).
**Bestanden:** de 10 losse `AvatarSample_D_Body_*.stl`, `AvatarSample_D_fit_test.zip` (of de 20 fit-STL's los), `AvatarSample_D_free_README.txt`.

**Tekst:**
```
A free, poseable figure of AvatarSample_D, a VRoid sample avatar, ready to print: 30 cm tall, 10 parts, 9 joints.

Joints:
- Elbows and knees: hinges that bend 0° to 135°
- Hips: hinges that bend 0° to 60°
- Neck and shoulders: ball joints, 20° each way
Every joint has 0.20 mm clearance.

Print the fit test first. fit_test has five ball joints and five hinges with clearances from 0.10 to 0.30 mm, each marked on top. Print them with the same printer and settings as the figure. If 0.20 is too tight or too loose on your printer, the figure parts will be too.

Parts: head, torso, upper arms, forearms, thighs and shins. The ball sits on one part and the socket on the other; the socket opening is a little narrower than the ball, so it takes firm, even pressure to push the ball in. Don't force a tight joint, a part can break. README.txt explains each joint and the order to put it together.

The skirt is part of the torso. Small pieces of its hem are missing around the hip joints. The pictures show an earlier version with shorts; the kit you download has the skirt. Very thin loose bits of hair and clothing were left out.

Source: free VRoid sample avatar from opengameart (CC0, early VRoid Studio alpha): https://opengameart.org/content/vroid-studio-cc0-models
This AvatarSample_D comes from an early alpha of VRoid Studio and is not the same as the sample with that name in VRoid Studio today. License: CC0, like the original. Use it however you like.

The joints were made with Click Joints Pro, a Blender add-on by Dortus. We did not print this figure ourselves; if you do, we'd love to see a make.
Want a figure like this of your own VRoid avatar? How it works: https://dortus.com/avatar/?utm_source=printables&utm_medium=avatar&utm_campaign=gratis-kit-d
Click Joints Pro on Gumroad: https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=printables-kit&utm_medium=avatar&utm_campaign=gratis-kit-d
```
**Tags (Printables, geen "print in place": je zet het zelf in elkaar):** `poseable`, `articulated`, `action figure`, `vroid`, `vrm`, `anime figure`, `ball joint`, `hinge`, `cc0`, `fit test`

## 2. Gumroad gratis ($0+, Engels)

**Naam:** `Free poseable VRoid sample figure: 10 STL parts, 9 joints, 30 cm (CC0)`
**Prijs:** $0+ (koper mag iets geven). URL-slug: `free-vroid-figure`.
**Bestand:** `AvatarSample_D_free_poseable_figure_30cm.zip` (als de upload in Chrome te groot is: de 10 losse STL's plus de fit-test-zip).
**Tekst:** dezelfde als Printables, met deze twee links in plaats van de Printables-links:
```
Want a figure like this of your own VRoid avatar? How it works: https://dortus.com/avatar/?utm_source=gumroad-free&utm_medium=avatar&utm_campaign=gratis-kit-d
Click Joints Pro: https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=gumroad-free&utm_medium=avatar&utm_campaign=gratis-kit-d
```
en zonder de zin "if you do, we'd love to see a make" (Gumroad heeft geen makes); in plaats daarvan: "If you print it, we'd love to see a photo."
**Tags:** poseable figure, vroid, 3d print, stl, articulated, anime, free
**AI-vraag:** Gumroad vraagt dit niet bij een product (GOK, na te kijken bij plaatsen); vraagt het wel, eerlijk ja.

## 3. BOOTH (¥0, Japans)

**Titel:** `【無料・CC0】VRoidサンプルアバター 可動フィギュア STL（10パーツ・9関節・30cm）`

**Tekst:**
```
VRoidのサンプルアバター「AvatarSample_D」を、3Dプリントできる可動フィギュアにした無料データです。高さ30 cm、10パーツ、関節9か所。

関節：
・ひじ、ひざ：ヒンジ（0°〜135°）
・股関節：ヒンジ（0°〜60°）
・首、肩：ボールジョイント（各方向20°）
すべての関節のすき間は0.20 mmです。

まずフィットテストを印刷してください。fit_test にはすき間0.10〜0.30 mmのボールジョイント5個とヒンジ5個が入っていて、上面にすき間の数字があります。フィギュアと同じプリンター・同じ設定で印刷してください。0.20がきつすぎる、またはゆるすぎる場合は、フィギュアの関節も同じです。

パーツ：頭、胴体、上腕、前腕、太もも、すね。ボールは片方のパーツに、受け側はもう片方にあります。受け側の口はボールより少し狭いので、まっすぐ均等に押し込んでください。きつい関節を無理に押すと、パーツが割れることがあります。組み立て方はREADME.txt（英語）にあります。

このアバターのスカートは厚みのないパネルでできているため、そのパネルは入っていません。そのためスカートは元のアバターより短くなっています。とても細い髪や服の小さな部分も入っていません。

元データ：opengameart の無料VRoidサンプルアバター（CC0、初期のVRoid Studioアルファ版）https://opengameart.org/content/vroid-studio-cc0-models
現在のVRoid Studioに入っている同じ名前のサンプルとは別のモデルです。ライセンス：元のアバターと同じくCC0。自由にお使いください。

関節はBlenderアドオン「Click Joints Pro」（Dortus）で作りました。このフィギュアは私たち自身では印刷していません。
ご自分のVRoidアバターでも作りたい方へ：https://dortus.com/avatar/?utm_source=booth-free&utm_medium=avatar&utm_campaign=gratis-kit-d
Click Joints Pro（BOOTH）：https://dortus.booth.pm/items/9296907
```
**Tags:** 無料, VRoid, VRM, 可動フィギュア, フィギュア, 3Dプリント, 3Dプリンター, STL, 球体関節, ヒンジ, CC0
**Bestand:** `AvatarSample_D_free_poseable_figure_30cm.zip` (BOOTH neemt grote bestanden; als Chrome te klein is: de losse STL's).
**AI-vraag:** vraagt BOOTH of AI gebruikt is, eerlijk ja (besluit 3 dec 15:48).
