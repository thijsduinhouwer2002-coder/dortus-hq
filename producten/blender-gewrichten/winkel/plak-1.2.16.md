# Plakkaart Click Joints Pro 1.2.16 (Bram, za 5 dec 2026, #960)

**Komt na 1.2.15 (live sinds za 5 dec 08:45, `commercie/geplaatst.md`).** Kopers komen van 1.2.15. Saleregels, prijzen, de video en de avatar-alinea's niet aanraken.

**Waarom (geld):** de zet is de avatar-lijn. Met 1.2.16 krijgt een koper met een VRoid-avatar nooit meer twee dijen in één deel, en meer avatars krijgen beide schouders (avatar F: 6 naar 8 gewrichten, GEZIEN). Minder kans op een refund of slechte review; effect op verkoop: GOK.

**Gekeurd:** code Daan ja (#959, op 8facd57; moet: e2e groen in drie versies). e2e run 47561919455 op 8facd57: groen in 4.2.23, 5.2.3 en 5.3.0 (GEZIEN), met de VRoid-heuptoets die faalt als een deel beide dijen heeft. Tekst: keuring Daan (issue "Keur: Pro 1.2.16 plakkaart"). **Pas plakken na Daan ja op deze tekst.**

## Volgorde (stopt bij de eerste fout)
1. Daan ja op deze plakkaart. Zo niet: stop.
2. Zip bouwen (deel 1): het script moet GELIJK zeggen.
3. Gumroad: blok 2a tot 2d.
4. Superhive: blok 3a tot 3c (stond ook op 1.2.15, dus mee voor gelijke versies overal).
5. itch.io: blok 4. BOOTH: blok 5.
6. Controle met curl (deel 6). Daarna een regel in `commercie/geplaatst.md`.

## 1. De zip

| | |
|---|---|
| Bestand | `click_joints_pro-1.2.16.zip` |
| Commit | `8facd57bed775545fcc33d0f462e9b89a1777775` (de code; na 8facd57 veranderde niets in de add-on) |
| Inhoud-hash | **`e7340872d57c9d5aef5972dd214d54f8258ab17334359dd7858280c099bf0565`** (52 bestanden, GEZIEN, twee eigen bouwen za 5 dec ±22:10 NL gaven dezelfde hash) |
| Grootte van die bouw | 209.768 bytes (zip-sha256 verschilt per bouw door tijdstempels; daarom toetsen we de inhoud) |
| Manifest | `name = "Click Joints Pro"`, `version = "1.2.16"` (GEZIEN) |
| Getest | e2e 47561919455 op 8facd57 groen in 4.2.23, 5.2.3 en 5.3.0 (GEZIEN). maak_kit.sh op vier VRoid-avatars, Blender 5.2.3 lokaal (#953, `proeven/953-kit/`) |

**Zo kom je eraan:** in een kloon van dortus-hq op main:
```
bash producten/blender-gewrichten/winkel/pro-zip-vast.sh bouw 8facd57bed775545fcc33d0f462e9b89a1777775 1.2.16 click_joints_pro-1.2.16.zip e7340872d57c9d5aef5972dd214d54f8258ab17334359dd7858280c099bf0565
```
Laatste regel moet `GELIJK aan de geteste zip` zijn. Of het artefact `click-joints-pro-zip-e2e-5.3.0` van de e2e-run na de commit van deze kaart (die bouwt nu met `PRO_VERSIE: "1.2.16"`), nagekeken met `pro-zip-vast.sh inhoud`. De zip komt nooit in de repo of in een openbare release (besluit Thijs 15 nov 19:52). Niet uitpakken, niet hernoemen.

## 2. Gumroad, Click Joints Pro
https://duinhouwer8.gumroad.com/l/click-joints-pro

### 2a. Versieregel
`Version 1.2.15 (5 Dec 2026). Blender 4.2 or newer, tested on 4.2 LTS, 5.2 LTS and 5.3.` wordt
```
Version 1.2.16 (6 Dec 2026). Blender 4.2 or newer, tested on 4.2 LTS, 5.2 LTS and 5.3.
```
Plak je op een andere dag: zet die datum, en dezelfde in 3a.

### 2b. Nieuw blok boven "What's new in 1.2.15"
Het blok van 1.2.15 blijft staan (de heupen zijn het verkoopargument van de avatar-lijn); zet dit erboven:
```
What's new in 1.2.16
- VRoid avatars: each leg is now always its own part. Where the thighs touch high up, the gap between them is cut further up, and a hip cut that would still leave both thighs in one part is undone. If no hip joint fits, that leg gets a flat seam instead, marked "glue this joint" in the Skipped message.
- Shoulders: when a shoulder ball would sit too close to the elbow, Figure from rig now tries a smaller ball (up to 3 mm smaller), so more avatars get both shoulders.
- Tested on four VRoid avatars at 300 mm in Blender 5.2: every leg is its own part, and one avatar went from 6 to 8 joints.
```
Haal het blok "What's new in 1.2.14" weg: de pagina is lang (keuring #962, kan).

### 2c. "Already bought Pro?"
`1.2.15 is a free update` wordt `1.2.16 is a free update`. Verder niets.

### 2d. Install en de Content-tab
`click_joints_pro-1.2.15.zip` wordt `click_joints_pro-1.2.16.zip` (de installzin). Content-tab: de 1.2.16-zip erbij, de 1.2.15-zip eraf.

## 3. Superhive, Click Joints Pro
https://superhivemarket.com/products/click-joints-pro

### 3a. Version History: nieuwe versie 1.2.16 (Blender 4.2 tot 5.3 zoals nu), Personal en Studio, met deze update log
```
1.2.16 (6 Dec 2026): On VRoid avatars each leg is now always its own part: the gap between touching thighs is cut further up, and if no hip joint fits, that leg gets a flat seam marked "glue this joint". When a shoulder ball would sit too close to the elbow, Figure from rig tries a smaller ball (up to 3 mm smaller), so more avatars get both shoulders. Tested on four VRoid avatars at 300 mm in Blender 5.2.
```

### 3b. Overview: nieuw blok boven "New in Pro 1.2.15"
```
New in Pro 1.2.16
On VRoid avatars each leg is now always its own part. If no hip joint fits, that leg gets a flat seam marked "glue this joint".
When a shoulder ball would sit too close to the elbow, Figure from rig tries a smaller ball (up to 3 mm smaller), so more avatars get both shoulders.
Tested on four VRoid avatars at 300 mm in Blender 5.2: every leg is its own part, and one avatar went from 6 to 8 joints.
```

### 3c. Docs-tab
Alleen de bestandsnaam: `click_joints_pro-1.2.15.zip` wordt `click_joints_pro-1.2.16.zip`.

## 4. itch.io, Click Joints Pro
https://thijs-dortus.itch.io/click-joints-pro

`Version 1.2.15. GPL-3.0-or-later. Made by Dortus.` wordt `Version 1.2.16. GPL-3.0-or-later. Made by Dortus.` Upload: `click_joints_pro-1.2.16.zip` erbij, `click_joints_pro-1.2.15.zip` verbergen (niet wissen). Verder niets.

## 5. BOOTH, Click Joints Pro
https://dortus.booth.pm/items/9296907

Twee plekken (GEZIEN curl za 5 dec ±22:10 NL):
- onderaan de beschrijving `Version 1.2.15。GPL-3.0-or-later。Made by Dortus.` wordt `Version 1.2.16。GPL-3.0-or-later。Made by Dortus.`
- 更新情報 `Version 1.2.15` wordt `Version 1.2.16`.

**Niet veranderen:** `※ VRoidアバターには Version 1.2.15 以降をお使いください。` (1.2.16 valt onder "以降") en `テストした結果（正直に） Version 1.2.15 で、...` (dat is de test van 1.2.15 en blijft waar). Bestand: zip 1.2.16 aan, 1.2.15 uit. Gepubliceerd laten.

## Wat niet verandert
Elke andere zin op de vier pagina's klopt nog met 1.2.16: de heupzin van 1.2.15 (D 9 van 9, beide heupen 0 tot 60) is in de e2e op 8facd57 opnieuw groen (`toetsen_vroid_heup.py`). Nergens "print tested", "we printed" of AI. Klanten niet mailen.

## 6. Controle na het plakken (curl, telt voorkomens)
```
curl -sL -A "Mozilla/5.0" https://duinhouwer8.gumroad.com/l/click-joints-pro | grep -o "1\.2\.16" | wc -l        # minstens 4
curl -sL -A "Mozilla/5.0" https://duinhouwer8.gumroad.com/l/click-joints-pro | grep -o "1\.2\.15 is a free" | wc -l  # 0
curl -sL -A "Mozilla/5.0" https://superhivemarket.com/products/click-joints-pro | grep -o "1\.2\.16" | wc -l     # minstens 2
curl -sL -A "Mozilla/5.0" https://superhivemarket.com/products/click-joints-pro/docs | grep -o "click_joints_pro-1\.2\.16\.zip" | wc -l  # minstens 1
curl -sL -A "Mozilla/5.0" https://thijs-dortus.itch.io/click-joints-pro | grep -o "1\.2\.16" | wc -l             # minstens 2 (tekst en bestand)
curl -sL -A "Mozilla/5.0" https://dortus.booth.pm/items/9296907 | grep -o "Version 1\.2\.16" | wc -l              # minstens 2
```
Superhive geeft soms een lege pagina of 429: na 5 minuten opnieuw.

## Waar elke zin vandaan komt
| Zin | Bron (GEZIEN) |
|---|---|
| Elk been een eigen deel; spleet hoger; heupsnede met beide dijen teruggedraaid | #953 stap 1 (31f5cd4): `benen_los` zoekt het kruis tot 30% van de dij boven de heupkop, `heup_lijm.beide_dijen` draait terug. Shino in 1.2.15: beide dijen één deel (#932); nu elk een eigen deel (Daan zag exploded.jpg, #959). Toets in e2e: `toetsen_vroid_heup.py` |
| Platte naad, "glue this joint" in de melding "Skipped: ..." | `click_joints/betaald/heup_lijm.py` (`LIJM_TEKST = "glued seam: no room for a moving joint here, glue this joint"`), in `rig.py` 1347 en 1383 in de melding "Skipped: ..." gezet; de add-on schrijft geen README (keuring #962 moet 1); los getest op Shino (#953 stap 1). In de vier kits was de naad niet nodig, daarom "if no hip joint fits" |
| Kleinere schouderkogel, tot 3 mm kleiner | #953 stap 2 (8facd57), `rig.py`: 0,5 tot 3 mm kleiner, nooit onder 3 mm, alleen na "too close"; code Daan ja #959 |
| Vier VRoid-avatars, 300 mm, Blender 5.2; één van 6 naar 8 | maak_kit.sh op D, E, F en Shino, Blender 5.2.3 lokaal (#953): D 9, E 8, F 8 (was 6), Shino 7 (was 6 met de dijen aan elkaar); alle benen een eigen deel. Daarom "Blender 5.2", niet 4.2 of 5.3 |
