STATUS: OFFLINE en NIET VERSTUREN (hoofdchat 12 dec: beeld niet goed genoeg; rok weg in de STL's, taak R9). Site-blokken teruggedraaid (dortus-site 4f8323a).

# Sneeuwbal: "jouw personage als figuur" (aanbod, 12 dec 2026)

Waarom: Thijs 12 dec: "we moeten nu dat sneeuwbaleffect creëren". Iemand stuurt zijn personage, krijgt één mooi beeld terug van dat personage als poseerbare figuur, en deelt het. Het beeld draagt klein "Made with Click Joints Pro". Bestaat al: de Pro demo (dortus.com/click-joints/#pro-demo en /ja/avatar/#pro-demo, sjabloon `commercie/antwoorden/sjabloon-pro-demo.md`). Nieuw: één deelbaar beeld van 1080 x 1350 plus een draaiclip van 4 s, ook voor kopers (tweede personage) en gratis gebruikers.

Maken: `producten/blender-gewrichten/sneeuwbal/figuur_beeld.sh <model> <dortus-uitgaven/klanten/<voornaam>/<datum>>` (Blender 5.3, Pro-zip uit dortus-uitgaven). Het beeld heeft de kleuren van het model zelf (textuur overgezet op de delen), de gewrichtsvlakken in groen, een staande pose binnen het gemeten bereik van elk gewricht, "Render" en "Made with Click Joints Pro · dortus.com/click-joints". Getest 12 dec met Pro 1.2.24 (GEZIEN): VRoid AvatarSample_D 9 van 9 gewrichten; onze eigen Mixamo-proeffiguur 7 van 9 (heupen overgeslagen); een Mixamo-figuur van een koper 4 van 9: dan meldt het script GEEN DEELBEELD (minder dan 6) en sturen we alleen het eerlijke lijstje.

Route: onderwerp "Pro demo" (zoals nu) of "Figure picture" naar thijs@dortus.com; de hoofdchat behandelt beide als demostraat (werkwijze in het sjabloon, stap 1 tot 6). Antwoord en beeld worden elke keer gekeurd.

Eerlijk, in elke tekst: het is een render, geen print; we laten zien wat Pro niet plaatste; we delen niets zonder toestemming; het model wissen we na het antwoord.

---

## 1. Mailantwoord (EN), als iemand vraagt "werkt het op mijn personage?"

> Send me your character (VRM, FBX or a VRoid export) and I'll send back a picture of it as a poseable figure, free. I run Click Joints Pro on it in Blender and render it in your character's own colors, with the joints in green, so you see where every joint sits. You also get a short turntable clip, and an honest list of the joints Pro placed and the ones it skipped.
>
> It's a render, not a print. Your model is only used for this; I delete it afterwards and won't show the picture anywhere unless you say yes.
>
> Just reply with the file or a download link.

## 1b. Mailantwoord (JA)

> あなたのキャラクター（VRM、FBX、VRoid の書き出し）を送ってください。可動フィギュアになった姿の画像を無料でお返しします。Blender で Click Joints Pro を使い、キャラクターの色のまま、関節を緑色にしてレンダリングするので、関節の位置がひと目でわかります。短い回転動画と、Pro が置けた関節・置けなかった関節の正直な一覧もお付けします。
>
> これはレンダリング画像で、プリントした写真ではありません。モデルはこのためだけに使い、終わったら削除します。画像は、あなたの許可なしにどこにも載せません。画像に付ける説明は英語になります。
>
> ファイルかダウンロードリンクを返信で送ってください。

---

## 2. Blok voor dortus.com/click-joints/docs/ (EN), onder "Your first figure in 4 steps"

Kop: **See your own character as a figure, free**

> Send us your character (VRM, FBX or VRoid) and we'll send back a picture of it as a poseable figure, free. We run Click Joints Pro on it in Blender and render it in your character's own colors, with the joints in green. You also get a short turntable clip and an honest list of what Pro placed and what it skipped.
>
> It's a render, not a print. We use your model only for this and delete it afterwards. We never show your picture anywhere without your yes.

Knop: "Email my character" → `mailto:thijs@dortus.com?subject=Figure%20picture` (umami-event `docs-sneeuwbal`).

## 2b. Blok voor de JA-pagina dortus.com/ja/avatar/#pro-demo (vervangt het punt 届くもの in het bestaande Pro デモ-blok)

> **届くもの：**可動フィギュアになったあなたのキャラクターの画像（縦長 1080×1350、SNS にそのまま載せられます）と短い回転動画、そしてうまくいったこと・いかなかったことの正直なメモ。すべての関節が自動で入るとは限りません。それも含めてお見せします。レンダリング画像で、プリントした写真ではありません。モデルは終わったら削除し、画像はあなたの許可なしにどこにも載せません。

Klaargezet in de site-repo (dortus-site, nog niet gepusht): docs-blok met id `your-character` na de beginnersgids, en dit punt op /ja/avatar/.

---

## 3. Eén zin voor de winkelpagina's (Gumroad, Superhive, itch, BOOTH, ArtStation)

EN:
> Not sure yet? Email your character (VRM, FBX or VRoid) to thijs@dortus.com and get a free picture of it as a poseable figure.

JA (BOOTH):
> 迷ったら、キャラクター（VRM・FBX・VRoid）を thijs@dortus.com に送ってください。可動フィギュアになった姿の画像を無料でお返しします。

## Meten
- Aantal binnengekomen personages en verstuurde beelden: één regel per gebeurtenis in `commercie/geplaatst.md` ("Sneeuwbal binnen", "Sneeuwbal beantwoord, model gewist").
- Verkoop daarna: link in het antwoord met `utm_source=sneeuwbal` (zie `commercie/antwoorden/2026-12-12-koper-sneeuwbal.md` voor kopers).
- Beelden die we mogen tonen (met ja van de maker): aantal in `meters/stand.md` onder Bewijs.
