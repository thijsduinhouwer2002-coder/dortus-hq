# Plakkaart Click Joints Pro 1.2.14 (Bram, vr 4 dec 2026, #874)

**Vervangt niets; komt na `plak-1.2.12.md` (live sinds 30 nov).** Kopers komen van 1.2.12. Er is geen 1.2.13 uitgebracht, dus de tekst noemt wat sinds 1.2.12 nieuw is. Saleregels en prijzen niet aanraken (introprijs t/m zo 6 dec blijft zoals hij staat).

**Waarom (geld):** stap 1 van de zet. Zonder 1.2.14 in de winkels kan de avatar-pagina niet live: in 1.2.12 vindt Figure from rig op een VRoid-avatar uit de gewone glTF-import alleen de knieën (en die buigen naar voren), en heten de delen "Body_A_A_A". Effect op verkoop: GOK; de meetmaat van de zet is de eerste verkoop via `utm_medium=avatar`.

**Gekeurd:** knie en elleboog Daan ja (#870, op de code van e9a2223). Deelnamen: #879 nee, gerepareerd, nakeuring Daan ja (#886). Plakkaart Daan ja na moet 1 (VRoid-zin: heupen niet met de hand beloven), verwerkt 4 dec ±22:25 NL. e2e 47422513637 op 9c6e695 groen in 4.2.23, 5.2.3 en 5.3.0 (GEZIEN). Klaar om te plakken.

## Belangrijk: 1.2.10 tot 1.2.12 zaten niet op main
1.2.12 is gebouwd van tak `claude/blender-419` (commit 06d47adf). Die 15 commits (Shoulder, Hip en Neck vanaf de huid, Figure from rig met View direction, de Bend-schuif, de warning bij een snede die ver weg iets verandert, de leesbare maat, de tenen) stonden niet op main. Een 1.2.14 van main had die dus weer weggehaald bij kopers. Op 4 dec samengevoegd (zie `architectuur.md`); de toetsen van 1.2.10 tot 1.2.12 zitten weer in de e2e (ook de tenen-stap).

## Volgorde (stopt bij de eerste fout)
1. e2e op de commit van deze kaart groen in 4.2.23, 5.2.3 en 5.3.0, en Daan ja. Zo niet: stop.
2. Zip bouwen (deel 1): het script moet GELIJK zeggen.
3. Gumroad: blok 2a tot 2d.
4. Superhive: blok 3a tot 3c.
5. itch.io: blok 4. BOOTH: blok 5.
6. Controle met curl (deel 6). Daarna een regel in `commercie/geplaatst.md`.

## 1. De zip

| | |
|---|---|
| Bestand | `click_joints_pro-1.2.14.zip` |
| Commit | de commit waarin deze kaart staat (`git log -1 --format=%H -- producten/blender-gewrichten/winkel/plak-1.2.14.md`); ook in de reactie van Bram in #874 |
| Inhoud-hash | **`2ade9c8e855b435b0ff65c25f3678a4a50525e5f72884a1f8aecbb4d715f2148`** (50 bestanden, GEZIEN, eigen bouw 4 dec ±22:00 NL met `PRO_VERSIE=1.2.14 bash e2e/maak_zip.sh betaald`) |
| Zip-sha256 van die bouw | `2fe5a2e08c490ff5e01c5cd0ad3ca6014c976420ddd0aa7596b7b2880901ccfb` (verschilt per bouw door tijdstempels; daarom toetsen we de inhoud) |
| Manifest | `name = "Click Joints Pro"`, `id = "click_joints"`, `version = "1.2.14"` (GEZIEN) |
| Getest | lokaal Blender 5.3.0 (pip `bpy`), zie "Waar elke zin vandaan komt". e2e-run 47422513637 op 9c6e695 (commit van de zip): groen in 4.2.23, 5.2.3 en 5.3.0 (GEZIEN) |

**Zo kom je eraan:** in een kloon van dortus-hq op main:
```
bash producten/blender-gewrichten/winkel/pro-zip-vast.sh bouw <commit> 1.2.14 click_joints_pro-1.2.14.zip 2ade9c8e855b435b0ff65c25f3678a4a50525e5f72884a1f8aecbb4d715f2148
```
Laatste regel moet `GELIJK aan de geteste zip` zijn. Of het artefact `click-joints-pro-zip-e2e-5.3.0` van de e2e-run, met `pro-zip-vast.sh inhoud` nagekeken. De zip komt nooit in de repo of in een openbare release (besluit Thijs 15 nov 19:52). Niet uitpakken, niet hernoemen.

## 2. Gumroad, Click Joints Pro
https://duinhouwer8.gumroad.com/l/click-joints-pro

### 2a. Versieregel
`Version 1.2.12 (30 Nov 2026). Blender 4.2 or newer, tested on 4.2 LTS, 5.2 LTS and 5.3.` wordt
```
Version 1.2.14 (5 Dec 2026). Blender 4.2 or newer, tested on 4.2 LTS, 5.2 LTS and 5.3.
```
Plak je op een andere dag: zet die datum, en dezelfde in 3a.

### 2b. Kopje "What's new in 1.2.12" met zijn regels: vervang door
```
What's new in 1.2.14
- VRoid avatars: Figure from rig now finds the elbows, knees and shoulders of a VRoid avatar brought in with Blender's glTF importer. Knees bend back, elbows bend forward. Tested on one VRoid sample avatar at 300 mm. With Bone Dir set to Temperance it also places the neck; the hips are skipped on this avatar.
- After Figure from rig, every part is named after what it is, like "Dog head", "Dog left upper arm" and "Dog body", in the panel and in the exported file names, instead of "Dog_A_A_A_A".
- Figure from rig reads more rigs: every Mixamo prefix (like mixamorig7:), MMD bone names in Japanese and English, plain names like Knee.L, CloudRig, and MPFB (MakeHuman).
- Clothes, hair and other meshes on the same rig are now cut along with the body (one mesh, one colour). The panel shows how many parts it joins before you click.
- Make watertight on a model with a small hole no longer turns it into a shrunken lump, and life-size characters no longer run Blender out of memory, also in 4.2 LTS.
```

### 2c. "Already bought Pro?"
`1.2.12 is a free update` wordt `1.2.14 is a free update`. Verder niets.

### 2d. Install en de Content-tab
Alleen de bestandsnaam: `click_joints_pro-1.2.12.zip` wordt `click_joints_pro-1.2.14.zip`. In de Content-tab de 1.2.12-zip vervangen door deze.

## 3. Superhive, Click Joints Pro
https://superhivemarket.com/products/click-joints-pro

### 3a. Version History: nieuwe versie 1.2.14 (Blender 4.2 tot 5.3 zoals nu) met deze update log
```
1.2.14 (5 Dec 2026): Figure from rig finds the elbows, knees and shoulders of a VRoid avatar from Blender's glTF importer, with knees bending back and elbows forward (tested on one VRoid sample avatar at 300 mm; neck with Bone Dir Temperance; hips skipped on this avatar). Every part is named after what it is, like "Dog head" or "Dog left upper arm", also in exported file names. More rigs: every Mixamo prefix, MMD names in Japanese and English, Knee.L style names, CloudRig and MPFB. Clothes and hair on the same rig are cut along with the body. Make watertight closes small holes first instead of shrinking the model, and life-size characters no longer run out of memory.
```

### 3b. Overview: blok "New in Pro 1.2.12": vervang door
```
New in Pro 1.2.14
Figure from rig finds the elbows, knees and shoulders of a VRoid avatar from Blender's glTF importer: knees bend back, elbows bend forward. Tested on one VRoid sample avatar at 300 mm. With Bone Dir set to Temperance it also places the neck; the hips are skipped on this avatar.
Every part is named after what it is, like "Dog head" and "Dog left upper arm", in the panel and in the exported file names.
More rigs: every Mixamo prefix, MMD bone names in Japanese and English, Knee.L style names, CloudRig and MPFB (MakeHuman).
Clothes, hair and other meshes on the same rig are cut along with the body (one mesh, one colour).
Make watertight closes small holes first instead of shrinking the model; life-size characters no longer run out of memory.
Tested on Blender 4.2 LTS, 5.2 LTS and 5.3.
```

### 3c. Docs-tab
Alleen de bestandsnaam: `click_joints_pro-1.2.12.zip` wordt `click_joints_pro-1.2.14.zip`.

## 4. itch.io, Click Joints Pro
https://thijs-dortus.itch.io/click-joints-pro

`Version 1.2.12. GPL-3.0-or-later. Made by Dortus.` wordt `Version 1.2.14. GPL-3.0-or-later. Made by Dortus.` Upload: `click_joints_pro-1.2.12.zip` vervangen door `click_joints_pro-1.2.14.zip`. Verder niets.

## 5. BOOTH, Click Joints Pro
https://dortus.booth.pm/items/9296907

`Version 1.2.12。` wordt `Version 1.2.14。` (staat er twee keer, GEZIEN curl 4 dec). Bestand vervangen door `click_joints_pro-1.2.14.zip`. Verder niets; de avatarregel op BOOTH loopt via `plak-booth-avatar.md` (die wacht op deze versie).

Blendkit Pro staat ook op 1.2.12, maar met een eigen id (`winkel/blendkit-zip.sh`); niet in deze plak, Bram maakt die zip na deze plak.

## Wat niet verandert
Elke andere zin op de vier pagina's klopt nog (GEZIEN, curl 4 dec ±21:55 NL): "Recognises common bone names: ... VRoid ..." blijft waar; de zinnen over 200 mm, 4.2 en losse delen blijven waar. Nergens "print tested", "we printed" of AI.

## 6. Controle na het plakken (curl, telt voorkomens)
```
curl -sL -A "Mozilla/5.0" https://duinhouwer8.gumroad.com/l/click-joints-pro | grep -o "1\.2\.14" | wc -l        # minstens 3
curl -sL -A "Mozilla/5.0" https://duinhouwer8.gumroad.com/l/click-joints-pro | grep -o "1\.2\.12" | wc -l        # 0
curl -sL -A "Mozilla/5.0" https://superhivemarket.com/products/click-joints-pro | grep -o "1\.2\.14" | wc -l     # minstens 2
curl -sL -A "Mozilla/5.0" https://superhivemarket.com/products/click-joints-pro/docs | grep -o "click_joints_pro-1\.2\.14\.zip" | wc -l  # minstens 1
curl -sL -A "Mozilla/5.0" https://thijs-dortus.itch.io/click-joints-pro | grep -o "1\.2\.14" | wc -l             # minstens 1
curl -sL -A "Mozilla/5.0" https://dortus.booth.pm/items/9296907 | grep -o "Version 1\.2\.14" | wc -l              # minstens 1
```
Superhive geeft soms een lege pagina of 429: na 5 minuten opnieuw.

## Waar elke zin vandaan komt
| Zin | Bron (GEZIEN) |
|---|---|
| VRoid: ellebogen, knieën, schouders; knie naar achter, elleboog naar voren; nek met Bone Dir Temperance, heupen overgeslagen (Daan moet 1, #886) | Eigen proef 4 dec ±21:50 NL op deze code, Blender 5.3.0, AvatarSample_D (CC0), gewone glTF-import (Bone Dir "Blender"), 300 mm, Make watertight: 6 gewrichten (ellebogen, knieën, schouders), nek en heupen overgeslagen met reden, 7 delen, alle waterdicht. Met Bone Dir "Temperance" 7 gewrichten (ook de nek). Script `proeven/vroid/proef_vroid.py`. Buigkant: `e2e/toetsen_rig_omhoog.py` (knie -Y, elleboog +Y bij tenen naar +Y), Daan ja #870 |
| Deelnamen "Dog head", "Dog left upper arm", "Dog body" | Zelfde proef: Body head, Body torso, Body left/right upper arm, forearm, shin, elk deel gemeten aan zijn plek (links = x negatief, zoals in de tabel van Daan #879). Toetsen: `toetsen_rig.py` ("pop left shin", "pop body"), `toetsen_rig_omhoog.py` `namen_kogels` (hoofd, bovenarmen, onderarmen, romp; op de oude code 4 FOUT, nu 0) |
| Meer rigs | `pro-volgende.md` (#526, #542, #625; Daan-keuringen staan daar) |
| Kleren en haar mee | `pro-volgende.md` (#675, Daan #755) |
| Make watertight, kleine gaten en geheugen | `pro-volgende.md` (#784, #675) |

Bekend, niet in de tekst: op AvatarSample_D geeft de eerste elleboog de bestaande 1.2.12-melding "But the cut also changed the mesh away from the joint" (de snede valt terug op de oude, het deel is hetzelfde als zonder die controle: zelfde maten, waterdicht). De hele knop duurt op deze avatar ±4 minuten en had in deze werkplek met 7 GB geheugen extra wisselgeheugen nodig (piek ±6,6 GB, met 1.2.12 ±5,8 GB, GEZIEN). Voor de avatar-pagina: 16 GB geheugen aanraden is eerlijk (GOK dat 8 GB krap is).
