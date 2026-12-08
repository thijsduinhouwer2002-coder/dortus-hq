# Plakkaart Click Joints Pro 1.2.17 (Bram, ma 7 dec 2026, #1089)

**VERVANGEN door `plak-1.2.18.md` (di 8 dec, #1180): 1.2.17 niet meer plakken.**

**Komt na 1.2.16 (live sinds za 5 dec 23:30, `commercie/geplaatst.md`).** Kopers komen van 1.2.16. Prijzen, de kitregel, de video en de avatar-alinea's niet aanraken.

**Waarom (geld):** de zet is de avatar-lijn. Een koper met een VRoid-avatar in rok of jurk kreeg tot nu flarden onder het lijf of een zaagrand aan de zoom. Dat is het eerste wat hij in het exploded-beeld ziet. Met 1.2.17 is de rok zonder flarden en de jurkzoom glad (GEZIEN, `proeven/979-rok/`, `proeven/1071-zoom/`). Ook furry-avatars met digitigrade benen krijgen nu knieën. Effect op verkoop: GOK.

**Gekeurd:** code rok Daan ja (#982), jurkzoom Lotte ja (#1085), digitigrade knie Daan ja (#1096, 413aedc). Tekst: keuring Daan (issue "Keur: Pro 1.2.17"). **Pas plakken na een ja op deze tekst en een groene e2e in 4.2, 5.2 en 5.3 (run-id in die keuring).**

**Niet in beelden of posts:** exploded-beelden van AvatarSample_F (twee venstertjes van de heupsnede in de jurk, Lotte #1085 punt 2). E en D mogen.

## Volgorde (stopt bij de eerste fout)
1. Ja op deze plakkaart en e2e groen. Zo niet: stop.
2. Zip bouwen (deel 1): het script moet GELIJK zeggen.
3. Gumroad: blok 2a tot 2d.
4. Superhive: blok 3a tot 3c.
5. itch.io: blok 4. BOOTH: blok 5. Blendkit: blok 6 (staat nog op 1.2.12; Blender ID-login van Thijs nodig).
6. Controle met curl (deel 7). Daarna een regel in `commercie/geplaatst.md`.

## 1. De zip

| | |
|---|---|
| Bestand | `click_joints_pro-1.2.17.zip` |
| Commit | `413aedc75286c06d5492ff65f95df457e2e52fbe` (de code; daarna veranderde niets in de add-on, alleen `PRO_VERSIE` in de e2e-workflow) |
| Inhoud-hash | **`1d6c2a857b52d846a6f93b8ffef98cb47086ff4e90f327f714b5af58ded1afd2`** (57 bestanden, GEZIEN, twee eigen bouwen ma 7 dec ±19:15 NL gaven dezelfde hash) |
| Grootte van die bouw | 224.897 bytes (zip-sha256 verschilt per bouw door tijdstempels; daarom toetsen we de inhoud) |
| Manifest | `id = "click_joints"`, `name = "Click Joints Pro"`, `version = "1.2.17"` (GEZIEN) |
| Getest | e2e op 413aedc in 4.2.23, 5.2.3 en 5.3.0: run-id en uitslag in de keuring. maak_kit.sh op AvatarSample_D, E en F en op een eigen digitigrade testfiguur, Blender 5.2.3 lokaal (#979, #1071, #1073) |

**Zo kom je eraan:** in een kloon van dortus-hq op main:
```
bash producten/blender-gewrichten/winkel/pro-zip-vast.sh bouw 413aedc75286c06d5492ff65f95df457e2e52fbe 1.2.17 click_joints_pro-1.2.17.zip 1d6c2a857b52d846a6f93b8ffef98cb47086ff4e90f327f714b5af58ded1afd2
```
Laatste regel moet `GELIJK aan de geteste zip` zijn. Of het artefact `click-joints-pro-zip-e2e-5.3.0` van de e2e-run na de commit van deze kaart (die bouwt nu met `PRO_VERSIE: "1.2.17"`), nagekeken met `pro-zip-vast.sh inhoud`. De zip komt nooit in de repo of in een openbare release (besluit Thijs 15 nov 19:52). Niet uitpakken, niet hernoemen.

## 2. Gumroad, Click Joints Pro
https://duinhouwer8.gumroad.com/l/click-joints-pro

### 2a. Versieregel
`Version 1.2.16 (5 Dec 2026). Blender 4.2 or newer, tested on 4.2 LTS, 5.2 LTS and 5.3.` wordt
```
Version 1.2.17 (8 Dec 2026). Blender 4.2 or newer, tested on 4.2 LTS, 5.2 LTS and 5.3.
```
Plak je op een andere dag: zet die datum, en dezelfde in 3a.

### 2b. Nieuw blok boven "What's new in 1.2.16"
De blokken van 1.2.16 en 1.2.15 blijven staan (vier avatars en de heupen zijn het verkoopargument van de avatar-lijn); zet dit erboven:
```
What's new in 1.2.17
- VRoid skirts made of loose, paper-thin panels no longer turn into flaps and strings under the body: panels that hang free are left out of the printed figure. Shoes and hair stay.
- A dress with an open hem now gets some thickness before it is made solid, so the hem comes out smooth and closed instead of jagged. Tested on two VRoid sample avatars in dresses at 300 mm in Blender 5.2. A closed dress can take a little room from the hip: on one avatar the left hip now bends 0 to 47 degrees instead of 0 to 54.
- Digitigrade legs (furry avatars): a knee that is bent in the rig (lower leg pointing back) now gets a hinge, 0 to 60 degrees, instead of being skipped. Tested on a digitigrade test figure we built ourselves, not yet on a real furry avatar.
```

### 2c. "Already bought Pro?"
`1.2.16 is a free update` wordt `1.2.17 is a free update`. Verder niets.

### 2d. Install en de Content-tab
`click_joints_pro-1.2.16.zip` wordt `click_joints_pro-1.2.17.zip` (de installzin). Content-tab: de 1.2.17-zip erbij, de 1.2.16-zip eraf.

## 3. Superhive, Click Joints Pro
https://superhivemarket.com/products/click-joints-pro

### 3a. Version History: nieuwe versie 1.2.17 (Blender 4.2 tot 5.3 zoals nu), Personal en Studio, met deze update log
```
1.2.17 (8 Dec 2026): VRoid skirts made of loose, paper-thin panels no longer turn into flaps and strings: panels that hang free are left out of the printed figure (shoes and hair stay). A dress with an open hem gets some thickness before it is made solid, so the hem comes out smooth and closed instead of jagged (two VRoid sample avatars at 300 mm, Blender 5.2; on one the left hip now bends 0 to 47 degrees instead of 0 to 54). Digitigrade legs (furry avatars): a knee that is bent in the rig now gets a hinge, 0 to 60 degrees, instead of being skipped (tested on our own test figure, not yet on a real furry avatar).
```

### 3b. Overview: nieuw blok boven "New in Pro 1.2.16"
```
New in Pro 1.2.17
VRoid skirts made of loose, paper-thin panels no longer turn into flaps and strings: panels that hang free are left out of the printed figure. Shoes and hair stay.
A dress with an open hem now comes out smooth and closed instead of jagged (two VRoid sample avatars at 300 mm, Blender 5.2).
Digitigrade legs (furry avatars): a knee that is bent in the rig now gets a hinge, 0 to 60 degrees, instead of being skipped. Tested on our own test figure, not yet on a real furry avatar.
```
Mag "New in Pro 1.2.14" eraf als de pagina te lang wordt (1.2.14 is de deelnaam-reparatie, geen verkoopargument).

### 3c. Docs-tab
Alleen de bestandsnaam: `click_joints_pro-1.2.16.zip` wordt `click_joints_pro-1.2.17.zip`.

## 4. itch.io, Click Joints Pro
https://thijs-dortus.itch.io/click-joints-pro

`Version 1.2.16. GPL-3.0-or-later. Made by Dortus.` wordt `Version 1.2.17. GPL-3.0-or-later. Made by Dortus.` Upload: `click_joints_pro-1.2.17.zip` erbij, `click_joints_pro-1.2.16.zip` verbergen (niet wissen). Verder niets.

## 5. BOOTH, Click Joints Pro
https://dortus.booth.pm/items/9296907

Drie plekken (GEZIEN curl ma 7 dec ±19:20 NL):
- onderaan de beschrijving `Version 1.2.16。GPL-3.0-or-later。Made by Dortus.` wordt `Version 1.2.17。GPL-3.0-or-later。Made by Dortus.`
- 更新情報 `Version 1.2.16` wordt `Version 1.2.17`.
- In テストした結果（正直に） staat nu `スカートのような薄い服は、メッシュを閉じるときに失われます。` Dat is sinds 1.2.17 maar half waar (een jurk met open zoom blijft nu). Vervang die ene zin door:
```
裾が開いたワンピースは、Version 1.2.17 からギザギザにならず、なめらかに閉じた形で残ります（VRoidのサンプルアバター2体、高さ300 mm・Blender 5.2でテスト）。ばらばらの薄いスカートのパーツは、プリントするフィギュアから外されます。
```
  (Japans van Bram: de keurder kijkt het extra na. Twijfel: laat de oude zin staan en verander alleen de twee versieregels; de oude zin is niet onwaar voor losse rokpanelen.)

**Niet veranderen:** `※ VRoidアバターには Version 1.2.15 以降をお使いください。` (1.2.17 valt onder "以降") en de testzinnen van 1.2.15 en 1.2.16. Bestand: zip 1.2.17 aan, 1.2.16 uit. Gepubliceerd laten.

## 6. Blendkit, Click Joints Pro (staat op 1.2.12)
Eigen zip met id `click_joints_pro` (Blendkit weigert het id `click_joints`, #767):
```
bash producten/blender-gewrichten/winkel/blendkit-zip.sh click_joints_pro-1.2.17-blendkit.zip
```
Laatste regel moet `GELIJK aan de geteste Blendkit-zip` zijn (inhoud-hash `65bc8bdcd89e84e7cc6386dca82078c681e5cb870088968572ec5553b053fd74`, 57 bestanden, GEZIEN twee bouwen; zelfde bestanden als de gewone zip, alleen het id anders). Als nieuwe versie uploaden; tekst en prijs niet veranderen.

## Wat niet verandert
Elke andere zin op de pagina's klopt nog met 1.2.17: de heupzin van 1.2.15 (D 9 van 9, beide heupen 0 tot 60) gaat over AvatarSample_D, en D heeft geen jurk; de 1.2.16-zin (elk been een eigen deel, één avatar van 6 naar 8) is met 1.2.17 opnieuw zo gezien op E en F (8 van 9, elk been een eigen deel, `proeven/1071-zoom/*_uitslag.json`). Nergens "print tested", "we printed" of AI. Klanten niet mailen.

## 7. Controle na het plakken (curl, telt voorkomens)
```
curl -sL -A "Mozilla/5.0" https://duinhouwer8.gumroad.com/l/click-joints-pro | grep -o "1\.2\.17" | wc -l        # minstens 4
curl -sL -A "Mozilla/5.0" https://duinhouwer8.gumroad.com/l/click-joints-pro | grep -o "1\.2\.16 is a free" | wc -l  # 0
curl -sL -A "Mozilla/5.0" https://superhivemarket.com/products/click-joints-pro | grep -o "1\.2\.17" | wc -l     # minstens 2
curl -sL -A "Mozilla/5.0" https://superhivemarket.com/products/click-joints-pro/docs | grep -o "click_joints_pro-1\.2\.17\.zip" | wc -l  # minstens 1
curl -sL -A "Mozilla/5.0" https://thijs-dortus.itch.io/click-joints-pro | grep -o "1\.2\.17" | wc -l             # minstens 2 (tekst en bestand)
curl -sL -A "Mozilla/5.0" https://dortus.booth.pm/items/9296907 | grep -o "Version 1\.2\.17" | wc -l              # minstens 2
```
Superhive geeft soms een lege pagina of 429: na 5 minuten opnieuw.

## Waar elke zin vandaan komt
| Zin | Bron (GEZIEN) |
|---|---|
| Rok van losse dunne panelen: geen flarden, vrije panelen eruit, schoenen en haar blijven | #979, `click_joints/betaald/naden.py` (`vrije_vellen_weg`, VEL_RAND en VEL_RAND_KLEIN: zolen en lokken blijven), `proeven/979-rok/avatarsample_d_voor_na.jpg` (Bram bekeek het opnieuw 7 dec), Daan ja #982 |
| Jurk met open zoom: dikte vóór het dichtmaken, glad en dicht | #1071, `naden.zomen_dik`, toets `e2e/toetsen_zoom.py` (Lotte 5.3.0: 6 OK), `proeven/1071-zoom/avatarsample_e_voor_na.jpg` |
| Twee VRoid-avatars in jurk, 300 mm, Blender 5.2 | AvatarSample_E en F via maak_kit.sh, Blender 5.2.3 lokaal (#1071). Daarom "Blender 5.2" |
| Linkerheup 0 tot 47 in plaats van 0 tot 54 | `proeven/979-rok/avatarsample_e_30cm_uitslag.json` (54) tegen `proeven/1071-zoom/avatarsample_e_30cm_uitslag.json` (47), Lotte #1085 punt 1 |
| Digitigrade knie: scharnier 0 tot 60 in plaats van overslaan; eigen testfiguur, geen echte furry-avatar | #1073, `rig.py` (`knie_schuin`), `proeven/digitigrade/`: 7 naar 9 van 9; Daan draaide het na op 5.3.0 (#1096) |
