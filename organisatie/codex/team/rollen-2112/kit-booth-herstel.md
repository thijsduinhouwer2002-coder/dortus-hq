# Herstelkaart BOOTH-kit 9318023 (V4, di 22 dec 2026)

Alles in één keer in Chrome: https://manage.booth.pm/items/9318023/edit . Niets hiervan is al gedaan.
Waarom: de tekst hoort bij de kit van 16 dec, de zips zijn volgens hun grootte nog die van 15 dec, en de rokzin klopt bij geen van beide.
GEZIEN: de romp van 16 dec heeft een hele plooirok aan het bovenlijf vast. Vooraan boven de benen ontbreken stukjes zoom (mesh getekend uit `Body_torso.3mf`, 22 dec).

## Stap 1. README in de zips goedzetten (voor het uploaden)
In elke zip zit dezelfde README.txt met de oude rokzin. Vervang in `README_booth.txt` en in de vijf zips:

Oud:
```
The skirt of this avatar is made of loose panels with no thickness; those panels were left out too,
so the skirt is shorter than on the avatar. exploded.jpg shows exactly what is in the kit.
```
Nieuw:
```
The skirt is part of the torso. Small pieces of its hem are missing around the hip joints.
exploded.jpg shows exactly what is in the kit.
```
Zet in dezelfde README ook de ellebogen gelijk aan de pagina (ひじ 0°〜約130°, sinds 17 dec). `Left elbow` en `Right elbow`: `0–135°` wordt `0 to about 130°`. De knieën blijven `0–135°`. Onderdelen in de zips blijven gelijk.

## Stap 2. Vijf zips uploaden
Uit `C:\Users\thijs\dortus-lokaal\upload-kit-d-2026-12-16\`, na stap 1:
`AvatarSample_D_booth_1_head.zip`, `_2_torso.zip`, `_3_arms.zip`, `_4_legs.zip`, `_5_fit_test.zip`.
Namen zijn gelijk aan de oude. Vink de vijf oude uit (niet wissen) en de vijf nieuwe aan. Grootte zoals BOOTH hem toont (1 MB = 1.048.576 bytes), op de laatste cijfers na door de nieuwe README: nieuw 2,01 / 2,88 / 1,77 / 3,01 / 2,14 MB; oud 2,03 / 3,52 / 2,16 / 3,1 / 1,92 MB.

## Stap 3. Tekst, in dezelfde beurt
**Rokzin.** Oud:
```
このアバターのスカートは厚みのないパネルでできているため、そのパネルは入っていません。そのためスカートは元のアバターより短くなっています。とても細い髪や服の小さな部分も入っていません。
```
Nieuw:
```
スカートは胴体パーツと一体になっています。股関節のまわりでは、すその一部が欠けています。とても細い髪や服の小さな部分は入っていません。
```
Terugvertaling: De rok zit vast aan het rompdeel. Rond de heupgewrichten ontbreekt een deel van de zoom. Heel dunne haren en kleine stukjes kleding zitten er niet in.

**Updateregel**, helemaal bovenaan, boven die van 15 dec. Vul de dag van uploaden in:
```
2026年12月__日更新：髪・襟・リボンのメッシュの穴をふさぎ、スカートの説明を修正しました。首は各方向15°、股関節は左右とも0°〜60°です。
```
Terugvertaling: Update __ december 2026: gaten in de mesh van haar, kraag en strik gedicht en de uitleg over de rok verbeterd. Nek 15° elke kant op, heupen links en rechts 0° tot 60°.

**Regel over de beelden**, na de hele alinea die begint met `画像は色付きのレンダーです。` (dus na `（単色で印刷されます）。`), zolang de drie oude beelden blijven staan:
```
画像ではショートパンツですが、現在のSTLはスカート付きです。形はzip 5のexploded.jpgで確認できます。
```
Terugvertaling: Op de beelden is het een korte broek, maar de huidige STL heeft een rok. De vorm zie je in exploded.jpg in zip 5. Weghalen zodra alle beelden een rok tonen.

De hoeken verderop in de tekst staan al goed. Klik daarna op "Save to publish".

## Stap 4. Beelden
Nu niets wisselen. Als Codex de schone still en de schone dijen levert:
1. `kit-ja-1200x1200.jpg` opnieuw maken (`booth-ja-beelden/maak.py`, functie `vroid`), nakeuren, uploaden en naar plek 2 slepen. Volgorde: `4bd3250d`, kit vierkant, `38298976`, `4984ddda`.
2. Beeld 1 (`4bd3250d`) toont een korte broek. Daarna een hoofdbeeld met rok, met blinde test.
3. `38298976` en `4984ddda` verwijderen alleen na een ja van Thijs.

## Stap 5. Controle
`curl -s https://booth.pm/ja/items/9318023.json`: de vijf file_size-waarden zijn die van de nieuwe zips (stap 2); `現在のSTLはスカート付き` 1 keer; `スカートは胴体パーツと一体` 1 keer; `そのパネルは入っていません` 0 keer; prijs 0. Download daarna zip 2 en kijk of de README de nieuwe rokzin heeft. Zet een regel in `commercie/geplaatst.md`.

## Zelfde oude rokzin elders
GEZIEN (keurder, 22 dec): dortus.com/ja/avatar/free-kit/, dortus.com/avatar/free-kit/, Gumroad free-vroid-figure en de GitHub-release (volgens de lokale `release.json`). Printables niet nagekeken.
