# Plakkaart Click Joints Pro 1.2.18 (Bram, di 8 dec 2026, #1180)

**Vervangt `plak-1.2.17.md`: 1.2.17 niet meer plakken.** 1.2.17 is gekeurd (Daan #1105) maar nooit geplaatst; live is nog 1.2.16 (curl di 8 dec ±06:20 NL: Gumroad "Version 1.2.16", BOOTH en Superhive 1.2.16, GEZIEN). 1.2.18 = alles van 1.2.17 plus vier nieuwe dingen. Kopers komen van 1.2.16, dus het blok "What's new" hieronder bevat beide. Prijzen, de kitregel, de video en de avatar-alinea's niet aanraken.

**Waarom (geld):** de zet is de avatar-lijn. Met 1.2.18 krijgt een avatarkoper (1) een nieuwe knop **Make figurine**: zijn avatar in pose als één dicht beeldje met voet en magneetgat, ook voor wie geen gewrichten wil; (2) VRChat-avatars als FBX uit Unity of CATS met alle 9 gewrichten in plaats van 6; (3) een jurk zonder gaatjes en spleet bij de heup; (4) schouders ook op 50 cm. De hoofdchat plakt één keer in plaats van twee. Effect op verkoop: GOK.

**Gekeurd:** 1.2.17-deel: Daan #982, Lotte #1085, Daan #1096, tekst Daan #1105. Nieuw: Make figurine Daan ja na nakeuring (#1119), schouder Daan ja (#1139), jurk Daan ja (#1169), rok Daan ja (#1175). **VRChat-FBX (#1152, #1153) is nog niet gekeurd: zit in de keuring van deze plakkaart.** Pas plakken na een ja op deze tekst en een groene e2e in 4.2, 5.2 en 5.3 (run-id in die keuring).

**Niet in beelden of posts:** geen beeldje-close-ups van ver (Lotte #1112: van dichtbij moet het gezicht heel zijn; alleen `proeven/1111-beeldje-v2-*.png` mag). Geen foto's van een print: er is niets geprint.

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
| Bestand | `click_joints_pro-1.2.18.zip` |
| Commit | `960392af1217b87ccb5ea54cf06fcacdafb60e09` (laatste add-on-code op main; daarna veranderde niets in `click_joints/`, `kern/` of `e2e/betaald/`, GEZIEN git diff) |
| Inhoud-hash | **`ee1b0e7a75e686be71ab8a598f19e23b892b7d7a58c529328c2e7461f5b67cb2`** (58 bestanden, GEZIEN, twee eigen bouwen di 8 dec ±06:15 NL gaven dezelfde hash) |
| Grootte van die bouw | 234.533 bytes (zip-sha256 verschilt per bouw door tijdstempels; daarom toetsen we de inhoud) |
| Manifest | `id = "click_joints"`, `name = "Click Joints Pro"`, `version = "1.2.18"` (GEZIEN) |
| Geïnstalleerd | in Blender 5.3.0 (pip bpy) via Install from Disk: knoppen Figure from rig, Make figurine en Make watertight aanwezig (GEZIEN, di 8 dec) |
| Getest | e2e op de push van deze plakkaart (bouwt met `PRO_VERSIE: "1.2.18"`) in 4.2.23, 5.2.3 en 5.3.0, met onder meer toetsen_beeldje, toetsen_rig_omhoog, toetsen_vroid_heup en toetsen_zoom: run-id in de keuring. Kits met maak_kit.sh: zie "Waar elke zin vandaan komt" |

**Zo kom je eraan:** in een kloon van dortus-hq op main:
```
bash producten/blender-gewrichten/winkel/pro-zip-vast.sh bouw 960392af1217b87ccb5ea54cf06fcacdafb60e09 1.2.18 click_joints_pro-1.2.18.zip ee1b0e7a75e686be71ab8a598f19e23b892b7d7a58c529328c2e7461f5b67cb2
```
Laatste regel moet `GELIJK aan de geteste zip` zijn. Of het artefact `click-joints-pro-zip-e2e-5.3.0` van de e2e-run na de commit van deze kaart, nagekeken met `pro-zip-vast.sh inhoud`. De zip komt nooit in de repo of in een openbare release (besluit Thijs 15 nov 19:52). Niet uitpakken, niet hernoemen.

## 2. Gumroad, Click Joints Pro
https://duinhouwer8.gumroad.com/l/click-joints-pro

### 2a. Versieregel
`Version 1.2.16 (5 Dec 2026). Blender 4.2 or newer, tested on 4.2 LTS, 5.2 LTS and 5.3.` wordt
```
Version 1.2.18 (8 Dec 2026). Blender 4.2 or newer, tested on 4.2 LTS, 5.2 LTS and 5.3.
```
Plak je op een andere dag: zet die datum, en dezelfde in 3a.

### 2b. Nieuw blok boven "What's new in 1.2.16"
De blokken van 1.2.16 en 1.2.15 blijven staan; zet dit erboven:
```
What's new in 1.2.18
- New button: Make figurine. Turns your posed character, hair and clothes included, into one solid statue with a round base and a hole for a 6 x 3 mm disc magnet, saved as an STL in millimetres. No joints: for when you want your character in one pose. Tested on a VRoid sample avatar at 200 mm in Blender 5.3, and on a sculpt without a rig.
- VRChat avatars exported from Unity or CATS as FBX, where every bone points straight up: Figure from rig now finds the hips and the neck too, so all 9 joints instead of 6. Tested on a test figure with VRChat bone names in Blender 5.3, not yet on a real VRChat avatar.
- Dresses: the hip hinge no longer cuts two small holes in the dress, and the thin slit at the front of the skirt is gone. Tested on a VRoid sample avatar in a dress at 300 mm in Blender 5.2: 8 of 9 joints, the hips bend 0 to 57 degrees.
- Bigger figures: when a shoulder ball sits too close to the elbow, the smaller ball it tries now scales with the size of the figure. On a VRoid avatar with puffy sleeves, 500 mm went from 6 to 8 joints, the same as 400 mm. Sizes above 500 mm are not tested yet.
- VRoid skirts made of loose, paper-thin panels no longer turn into flaps and strings under the body: panels that hang free are left out of the printed figure. Shoes and hair stay.
- A dress with an open hem now gets some thickness before it is made solid, so the hem comes out smooth and closed instead of jagged. Tested on two VRoid sample avatars in dresses at 300 mm in Blender 5.2. A closed dress can take a little room from the hip: on one avatar the left hip bends 0 to 47 degrees instead of 0 to 54.
- Digitigrade legs (furry avatars): a knee that is bent in the rig (lower leg pointing back) now gets a hinge, 0 to 60 degrees, instead of being skipped. Tested on a digitigrade test figure we built ourselves, not yet on a real furry avatar.
```

### 2c. "Already bought Pro?"
`1.2.16 is a free update` wordt `1.2.18 is a free update`. Verder niets.

### 2d. Install en de Content-tab
`click_joints_pro-1.2.16.zip` wordt `click_joints_pro-1.2.18.zip` (de installzin). Content-tab: de 1.2.18-zip erbij, de 1.2.16-zip eraf.

## 3. Superhive, Click Joints Pro
https://superhivemarket.com/products/click-joints-pro

### 3a. Version History: nieuwe versie 1.2.18 (Blender 4.2 tot 5.3 zoals nu), Personal en Studio, met deze update log
```
1.2.18 (8 Dec 2026): New button Make figurine: your posed character, hair and clothes included, becomes one solid statue with a round base and a hole for a 6 x 3 mm disc magnet (STL in mm; tested on a VRoid sample avatar at 200 mm, Blender 5.3). VRChat avatars from Unity or CATS as FBX with every bone pointing up now get the hips and neck too: 9 of 9 joints instead of 6 (test figure with VRChat bone names, not yet a real VRChat avatar). Dresses: no more small holes from the hip hinge and no slit at the front of the skirt (VRoid sample avatar at 300 mm, Blender 5.2, hips 0 to 57 degrees). Bigger figures: the smaller shoulder ball scales with the size, so a VRoid avatar with puffy sleeves at 500 mm gets 8 of 9 joints instead of 6. Also included from 1.2.17: loose paper-thin skirt panels are left out instead of turning into flaps; open dress hems come out smooth and closed (on one avatar the left hip now bends 0 to 47 degrees instead of 0 to 54); digitigrade knees get a hinge, 0 to 60 degrees (our own test figure, not yet a real furry avatar).
```

### 3b. Overview: nieuw blok boven "New in Pro 1.2.16"
```
New in Pro 1.2.18
New button Make figurine: your posed character, hair and clothes included, becomes one solid statue with a round base and a hole for a 6 x 3 mm disc magnet. No joints, one STL.
VRChat avatars from Unity or CATS (FBX, bones pointing up) now get all 9 joints instead of 6. Tested on a test figure with VRChat bone names, not yet on a real VRChat avatar.
Dresses come out whole: no holes from the hip hinge, no slit in the skirt, and a smooth closed hem (VRoid sample avatars at 300 mm, Blender 5.2).
VRoid skirts made of loose, paper-thin panels no longer turn into flaps and strings. Digitigrade knees (furry avatars) now get a hinge, tested on our own test figure.
```
Mag "New in Pro 1.2.14" eraf als de pagina te lang wordt (1.2.14 is de deelnaam-reparatie, geen verkoopargument).

### 3c. Docs-tab
Alleen de bestandsnaam: `click_joints_pro-1.2.16.zip` wordt `click_joints_pro-1.2.18.zip`.

## 4. itch.io, Click Joints Pro
https://thijs-dortus.itch.io/click-joints-pro

`Version 1.2.16. GPL-3.0-or-later. Made by Dortus.` wordt `Version 1.2.18. GPL-3.0-or-later. Made by Dortus.` Upload: `click_joints_pro-1.2.18.zip` erbij, `click_joints_pro-1.2.16.zip` verbergen (niet wissen). Verder niets. (curl gaf di 8 dec geen versietekst terug; controleer met het oog in het dashboard.)

## 5. BOOTH, Click Joints Pro
https://dortus.booth.pm/items/9296907

Drie plekken (GEZIEN curl di 8 dec ±06:20 NL: "1.2.16" 8 keer, de rokzin staat er nog):
- onderaan de beschrijving `Version 1.2.16。GPL-3.0-or-later。Made by Dortus.` wordt `Version 1.2.18。GPL-3.0-or-later。Made by Dortus.`
- 更新情報 `Version 1.2.16` wordt `Version 1.2.18`.
- In テストした結果（正直に） de zin `スカートのような薄い服は、メッシュを閉じるときに失われます。` vervangen door:
```
裾が開いたワンピースは、Version 1.2.18 からギザギザや穴のない、なめらかに閉じた形で残ります（VRoidのサンプルアバター、高さ300 mm・Blender 5.2でテスト）。ばらばらの薄いスカートのパーツは、プリントするフィギュアから外されます。
```
- Nieuw, direct onder die zin:
```
Version 1.2.18 の新機能「Make figurine」：ポーズを付けたアバター（髪と服も）を、丸い台座と 6 x 3 mm の磁石用の穴が付いた一体のフィギュア（STL、mm 単位）にします。関節なし。VRoidのサンプルアバター、高さ200 mm・Blender 5.3でテスト。
```
  (Japans van Bram: de keurder kijkt het extra na. Twijfel: alleen de twee versieregels veranderen.)

**Niet veranderen:** `※ VRoidアバターには Version 1.2.15 以降をお使いください。` (1.2.18 valt onder "以降") en de testzinnen van 1.2.15 en 1.2.16. Bestand: zip 1.2.18 aan, 1.2.16 uit. Gepubliceerd laten.

## 6. Blendkit, Click Joints Pro (staat op 1.2.12)
Eigen zip met id `click_joints_pro` (Blendkit weigert het id `click_joints`, #767):
```
bash producten/blender-gewrichten/winkel/blendkit-zip.sh click_joints_pro-1.2.18-blendkit.zip
```
Laatste regel moet `GELIJK aan de geteste Blendkit-zip` zijn (inhoud-hash `d964578ca3e97ab8b75ca93a39229f7ab4c76348aed1240f23b36806201065f1`, 58 bestanden, GEZIEN twee bouwen; zelfde bestanden als de gewone zip, alleen het id anders). Als nieuwe versie uploaden; tekst en prijs niet veranderen.

## Wat niet verandert
De heupzin van 1.2.15 (D 9 van 9, beide heupen 0 tot 60) gaat over AvatarSample_D (geen jurk). De 1.2.16-zin over schouders ("up to 3 mm smaller") is nu ruimer dan dat; laat hem staan, hij is niet onwaar voor 300 mm. Nergens "print tested", "we printed" of AI. Klanten niet mailen.

## 7. Controle na het plakken (curl, telt voorkomens)
```
curl -sL -A "Mozilla/5.0" https://duinhouwer8.gumroad.com/l/click-joints-pro | grep -o "1\.2\.18" | wc -l        # minstens 4
curl -sL -A "Mozilla/5.0" https://duinhouwer8.gumroad.com/l/click-joints-pro | grep -o "1\.2\.16 is a free" | wc -l  # 0
curl -sL -A "Mozilla/5.0" https://duinhouwer8.gumroad.com/l/click-joints-pro | grep -o "Make figurine" | wc -l   # minstens 1
curl -sL -A "Mozilla/5.0" https://superhivemarket.com/products/click-joints-pro | grep -o "1\.2\.18" | wc -l     # minstens 2
curl -sL -A "Mozilla/5.0" https://superhivemarket.com/products/click-joints-pro/docs | grep -o "click_joints_pro-1\.2\.18\.zip" | wc -l  # minstens 1
curl -sL -A "Mozilla/5.0" https://dortus.booth.pm/items/9296907 | grep -o "Version 1\.2\.18" | wc -l              # minstens 2
```
Superhive geeft soms een lege pagina of 429: na 5 minuten opnieuw.

## Waar elke zin vandaan komt
| Zin | Bron (GEZIEN) |
|---|---|
| Make figurine: één dicht beeldje, ronde voet, gat 6 x 3 mm magneet, STL in mm, VRoid 200 mm Blender 5.3, sculpt zonder rig | #1111 (b251f9a, 825dd4b), toets `e2e/toetsen_beeldje.py`; Daan draaide na op 5.3.0: KLAAR 0 FOUT, STL watertight 1 deel (trimesh), gezicht en haar heel (#1119); beeld `proeven/1111-beeldje-v2-gezicht.png` (Bram bekeek het opnieuw 8 dec) |
| VRChat FBX botten omhoog: heupen en nek, 9 in plaats van 6; testfiguur, geen echte VRChat-avatar | #1152 (e9d4bbd: 6 van 9 met heupen en nek weg, daarna heupen), #1153 (91b91dd: nek), Blender 5.3.0 pip bpy met CJ_RIG_NAMEN=cats en unity en CJ_RIG_FBX=1: 9 van 9, KLAAR 0 FOUT; e2e-toets toetsen_mens.py eist de nek. **Nog niet gekeurd** |
| Jurk: geen gaatjes van het heupscharnier, geen spleet voor in de rok, 300 mm, Blender 5.2, 8 van 9, heupen 0 tot 57 | #1163 (53ac42d, 960392a), `proeven/1163-jurk/avatarsample_f_30cm_uitslag.json` ("blender": "5.2.5 LTS"), exploded.jpg (Bram bekeek het opnieuw 8 dec: jurk heel, elk been eigen kleur); Daan ja #1169, #1175 |
| Schouder schaalt mee, 500 mm van 6 naar 8, gelijk aan 400 mm, boven 500 mm niet getest | #1137 (cb4ab3b), `proeven/1137-schouder/`; Daan draaide na: 8 van 9, 9 delen (#1139), met zijn moet-punt "groter dan 50 cm niet getest" |
| Rok, jurkzoom, digitigrade (1.2.17) | zie `plak-1.2.17.md`, onderdeel "Waar elke zin vandaan komt"; jurkzoom-heup op AvatarSample_E: zie hieronder |
| AvatarSample_E met 1.2.18 (linkerheup 0 tot 47) | maak_kit.sh met precies deze 1.2.18-zip (inhoud ee1b0e7a), Blender 5.2.5 lokaal, di 8 dec: 8 van 9 (rechterschouder, zoals altijd op E), 9 gesloten delen, linkerheup 0 tot 47, rechterheup 0 tot 58, geen fouten, 640 s; jurk heel en elk been een eigen deel (exploded zelf bekeken). `proeven/1180-e/`. De 1.2.17-heupzin klopt dus ook met 1.2.18 |
