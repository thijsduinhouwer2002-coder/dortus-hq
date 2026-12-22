# Herstelkaart BOOTH-kit 9318023 (V4, di 22 dec 2026)

BOOTH in één keer in Chrome: https://manage.booth.pm/items/9318023/edit . Op BOOTH is nog niets gedaan; stap 1 is klaar.
Waarom: de tekst hoort bij de kit van 16 dec, de zips zijn volgens hun grootte nog die van 15 dec, en de rokzin klopt bij geen van beide.
GEZIEN: de romp van 16 dec heeft een hele plooirok aan het bovenlijf vast. Vooraan boven de benen ontbreken stukjes zoom (mesh getekend uit `Body_torso.3mf`, 22 dec).

## Stap 1. README in de zips: GEDAAN (22 dec, 01:57 NL)
Kopieën met de goede README staan in `C:\Users\thijs\dortus-lokaal\upload-kit-d-2026-12-22\`. De map van 16 dec is niet veranderd. sha256 per bestand vergeleken: alleen README.txt is anders, de andere 37 bestanden zijn gelijk.
Gewijzigd in README.txt: beide ellebogen `0–135°` naar `0 to about 130°`, en de rokzin:
```
The skirt is part of the torso. Small pieces of its hem are missing around the hip joints.
exploded.jpg shows exactly what is in the kit.
```

## Stap 2. Vijf zips uploaden
Uit `C:\Users\thijs\dortus-lokaal\upload-kit-d-2026-12-22\`. Namen zijn gelijk aan de oude. Vink de vijf oude uit (niet wissen) en de vijf nieuwe aan.

| Zip | Bytes | Zoals BOOTH het toont | Oud op BOOTH | sha256, begin |
|---|---|---|---|---|
| `AvatarSample_D_booth_1_head.zip` | 2.103.648 | 2,01 MB | 2,03 MB | 99bcf7ca349d |
| `AvatarSample_D_booth_2_torso.zip` | 3.023.223 | 2,88 MB | 3,52 MB | 241c7b46df4a |
| `AvatarSample_D_booth_3_arms.zip` | 1.858.111 | 1,77 MB | 2,16 MB | e4006bc510f7 |
| `AvatarSample_D_booth_4_legs.zip` | 3.155.131 | 3,01 MB | 3,1 MB | 8a01eff7060c |
| `AvatarSample_D_booth_5_fit_test.zip` | 2.247.083 | 2,14 MB | 1,92 MB | e4184053c8b7 |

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

## Zelfde fout elders

### dortus.com: LIVE (commit 8cb2007, curl 22 dec 02:05 NL: nieuwe zinnen 1, oude 0, drie pagina's gelijk aan de commit)
`/avatar/free-kit/`, `/ja/avatar/free-kit/` en `/ja/avatar/gids/vroid-figure-after-pixivfactory/` (die zei dat de kit van voor 1.2.25 was en de rok korter). Ellebogen stonden daar al goed (0 tot ongeveer 130°).
- `/avatar/free-kit/` geeft de GitHub-release: kit van 16 dec, met rok.
- `/ja/avatar/free-kit/` geeft eerst BOOTH (nu nog 15 dec) en als tweede de GitHub-release (16 dec). Beide rompen hebben de rok aan het lijf vast en missen vooraan stukjes zoom (mesh getekend). De nieuwe zin klopt dus bij allebei, ook na het vervangen van de zips.

### Gumroad free-vroid-figure (uelwya)
Download: een link naar de GitHub-release, dus de kit van 16 dec (DERDEN: `commercie/plaatsrij/2026-12-15-kits-kogelsteel.md` regel 94; de inhoud achter de knop niet zelf gezien). Geen upload nodig. Ellebogen en heupen staan goed. Alle covers tonen de korte broek.
Oud:
```
The skirt of this avatar is made of loose panels with no thickness. Those panels were left out, so the skirt is shorter than on the avatar. Very thin loose bits of hair and clothing were left out too.
```
Nieuw:
```
The skirt is part of the torso. Small pieces of its hem are missing around the hip joints. The pictures show an earlier version with shorts; the kit you download has the skirt. Very thin loose bits of hair and clothing were left out.
```

### GitHub-release printkit-d-30cm
Download: kit van 16 dec (GEZIEN 22 dec: alle 15 sha256-waarden via de API gelijk aan onze map). https://github.com/thijsduinhouwer2002-coder/dortus-hq/releases/tag/printkit-d-30cm
1. In de tekst, oud:
```
hinges at the elbows and knees (0 to 135 degrees) and at the hips (0 to 60 degrees each)
```
Nieuw:
```
hinges at the knees (0 to 135 degrees), elbows (0 to about 130 degrees) and hips (0 to 60 degrees each)
```
2. In de tekst, oud:
```
Very thin loose bits of hair and clothing were left out because they are too thin to print, and so were the loose skirt panels with no thickness.
```
Nieuw:
```
Very thin loose bits of hair and clothing were left out because they are too thin to print. The skirt is part of the torso; small pieces of its hem are missing around the hip joints.
```
3. **Vaste stap, hoofdchat: vier bestanden vervangen**, want de oude README zit ook in de downloads. Dit is de download van dortus.com en Gumroad. Nieuwe bestanden, zelfde namen, in `C:\Users\thijs\dortus-lokaal\upload-kit-d-2026-12-22\release\`. sha256 per bestand in de zip vergeleken: alleen README.txt is anders.

| Bestand | Bytes | sha256 | README |
|---|---|---|---|
| `AvatarSample_D_free_poseable_figure_30cm.zip` | 17.956.961 | 054439d9bbe63df0afeb6c44f4d2e57057fec98ca5e1d1cb05224c46b44e9089 | rok en ellebogen |
| `AvatarSample_D_fit_test.zip` | 2.166.994 | 7d4f7892fe9cc7a5d285f7a91bde8d5fc7dec27c51551e7086f0f9068618366e | rok en ellebogen |
| `AvatarSample_D_print_kit_30cm.zip` | 17.956.675 | f27d5729807da81740f928e16389d8ccfbfa023eda07a1f5855da3de4adaa0a4 | alleen ellebogen; de rokzin stond er niet in |
| `AvatarSample_D_free_README.txt` | 3.728 | c0df61ade565bc3c65417e76066d480ba1b6888cda47d88ed5350794ed711e55 | rok en ellebogen |

De andere 11 bestanden van de release blijven staan. Controle: de digest in de GitHub-API is gelijk aan de sha256 hierboven.
De workflow die de release bouwt, schrijft de oude README weer terug als hij opnieuw draait. Dat is niet aangepast.

### Printables 1944474
Download: nog de kit van 15 dec (GEZIEN via de API: bestanden van 15 dec, romp 3.795.301 bytes). Tekst: heupen links 0 tot 56° en nek 20°, dat hoort bij die bestanden. De rok zit ook hier aan de romp vast.
**Eerst de bestanden vervangen** door die uit `C:\Users\thijs\dortus-lokaal\upload-kit-d-2026-12-16\los\` (stappen: `commercie/plaatsrij/2026-12-16-kit-d-uploads.md`, deel 3), met `AvatarSample_D_free_README.txt` uit de map van 22 dec, `release\`. Vervang in dezelfde beurt ook het beeld `exploded.jpg` door `AvatarSample_D_30cm_exploded.jpg` uit de map van 16 dec, `release\`: het oude toont de korte broek. Dan in dezelfde beurt:

| Oud | Nieuw |
|---|---|
| `Elbows and knees: hinges that bend 0° to 135°` | `Knees: hinges that bend 0° to 135°` en `Elbows: hinges that bend 0° to about 130°` |
| `Hips: hinges that bend 0° to 56° (left) and 0° to 60° (right)` | `Hips: hinges that bend 0° to 60° each` |
| `Neck and shoulders: ball joints, 20° each way` | `Neck: ball joint, 15° each way` en `Shoulders: ball joints, 20° each way` |
| `Figure from rig (the whole figure in one click)` | `Figure from rig (joints from your rig in one click)` (verboden belofte A1) |

Rokzin, oud: gelijk aan Gumroad. Nieuw:
```
The skirt is part of the torso. Small pieces of its hem are missing around the hip joints. The first two pictures show an earlier version with shorts; exploded.jpg and the files here have the skirt. Very thin loose bits of hair and clothing were left out.
```
### Niet nagekeken
Thangs en Cults3D gaven met curl 403. Daar staat waarschijnlijk dezelfde fout. Gebruik voor Cults3D de fit-zip en README uit de map van 22 dec, niet die uit `los\`.

Keuring: [kit-booth-herstel-keuring.md](kit-booth-herstel-keuring.md). De moet-punten daaruit zijn verwerkt; er is geen tweede keuring geweest.
