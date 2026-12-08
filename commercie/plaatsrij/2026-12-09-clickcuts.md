# Plaatsrij Click Cuts (kapitein Click Cuts, 8 dec 2026 23:50)

## 1. Pin Cut 1.1.0 opnieuw indienen op extensions.blender.org (alleen Thijs: Blender ID)
Status: **GEKEURD** (beeld: blinde test GESLAAGD, Gemini gem. plek 1,5, `organisatie/blindtest/uitslag/pin-cut-eerste-2026-12-08-2321.md`; Daan ja, `organisatie/blindtest/keuring-pin-cut-eerste-2026-12-08-daan.md`. Plakkaart en tekst: Daan ja eerder, #1019).

Waarom: gratis ingang waar Blender-makers zoeken. SnapSplit 2.680, EasySlice Print 8.454, Easy-Print 8.700 downloads (GEZIEN 8 dec, curl extensions.blender.org). Wij staan er niet.

Volg `producten/blender-splitser/lite/plakkaart.md` stap voor stap (zip `producten/blender-splitser/lite/uitgave/click_cuts_lite-1.1.0.zip`, sha256 `0b956439...97fb`, releasenote, beschrijving, reactie aan de reviewer). Enige wijziging tegenover de plakkaart:
- **Eerste beeld:** `ontwerp/cuts-lite-eerste/beelden/pincut-eerste-r1-1920x1080.jpg` (vervangt het oude beeld met "Click Cuts Lite FREE"; dat moet eruit). De 3 galerijbeelden en 3 nieuwe schermafbeeldingen zoals de plakkaart zegt.

Beslissing voor de hoofdchat (Daan B6, laag): het websiteveld in de zip wijst naar dortus.com/click-cuts/. Click Joints 0.1.5 deed hetzelfde en werd goedgekeurd; laten staan tenzij de reviewer erover begint.

Na plaatsen: regel in `commercie/geplaatst.md`; zodra live plek meten met curl op `https://extensions.blender.org/search/?q=split` en `?q=3d+print`.

### Kort voor Thijs (±5 minuten, ingelogd op extensions.blender.org)
1. Open https://extensions.blender.org/add-ons/click-cuts-lite/ en kies **Upload new version**. Zip: `producten/blender-splitser/lite/uitgave/click_cuts_lite-1.1.0.zip` (raw: https://raw.githubusercontent.com/thijsduinhouwer2002-coder/dortus-hq/main/producten/blender-splitser/lite/uitgave/click_cuts_lite-1.1.0.zip). Releasenote: `Renamed to Pin Cut. New: Make fit test and Export STL files. Removed the rating pop-up.`
2. **Edit details**: beschrijving letterlijk uit `producten/blender-splitser/lite/plakkaart.md` stap 2.2 (het Engelse blok dat begint met "Cut a model for 3D printing, with round pin connectors").
3. **Beelden**: oud eerste beeld (met "Click Cuts Lite FREE") weg. Nieuw eerste beeld: https://raw.githubusercontent.com/thijsduinhouwer2002-coder/dortus-hq/main/ontwerp/cuts-lite-eerste/beelden/pincut-eerste-r1-1920x1080.jpg . Schermafbeeldingen vervangen door `producten/blender-splitser/lite/winkel/lite-start.png`, `lite-snede.png`, `lite-na.png`; de 3 galerijbeelden blijven.
4. Op https://extensions.blender.org/approval-queue/click-cuts-lite/ terug naar **Awaiting Review** met de Engelse reactie uit plakkaart stap 2.4 ("Thanks for the review. Version 1.1.0 addresses each point: ...").
5. Vraagt het formulier iets anders (voorwaarden, betalen): stoppen en het de hoofdchat zeggen.

## 2. Click Cuts 1.1.20 uitbrengen: pennen op dunne wanden (helmen, maskers, pantser)
Status: **KEURING LOOPT** (wordt hieronder GEKEURD of AFGEKEURD met naam keurder)

**STOP: niet plaatsen tot de e2e in GitHub Actions (Blender 4.2.23 en 5.3.0) groen is op f370914c of de mergecommit, en `blender --command extension validate` op deze zip slaagt. Uitslag lezen met curl op de Actions-API.** Daarna mag alles hieronder geplakt worden.

Tak `clickcuts-dunne-wanden` in dortus-hq, commit `f370914c` (op main: geen botsing in `producten/blender-splitser/`, GEZIEN `git diff` 9 dec). De hoofdchat merget. Live staat 1.1.19 op Gumroad, itch.io en BOOTH (GEZIEN curl 9 dec ±00:05).

Wat het doet: waar de wand te dun is voor een pen (getoetst 2 en 3 mm), zet Click Cuts aan de binnenkant van de wand een rond blokje, half op elk deel, met het pengat erin. Buitenkant blijft gaaf. Helm 220 mm, wand 3 en 2 mm: van 0 naar 8 pennen (2 per snijvlak). Alleen pennen; met magneten krijgt een dunne wand nog de lijm-melding.

### Uitbrengstappen (skill `uitbrengen`), stand
| Stap | Stand |
|---|---|
| 1 Versie | manifest `version = "1.1.20"`, kop `## 1.1.20` in CHANGELOG.md (GEZIEN) |
| 2 Tests | Blender 4.2.23 lokaal op 92db68a6: test_kern KLAAR 0 FOUT (2519 OK, met `toetsen_naven`), apart gedraaid door de keurder. `test_logica` op f370914c zonder Blender: KLAAR 0 FOUT (GEZIEN). f370914c voegt alleen Japanse teksten en een logica-toets toe. **Nog niet:** e2e in GitHub Actions op f370914c (4.2.23 en 5.3.0) en `extension validate`: Blender is nu niet vrij op de HP. Start de workflow na de merge of zodra Blender vrij is. |
| 3 Keuring | code: aparte keurder, nakeuring ja (`producten/blender-splitser/keuring/2026-12-08-dunne-wanden.md`); zip en teksten: zie onderaan |
| 4 Lanceerlijst | de oude belofte "Some joints have no room for a pin or magnet" wordt hieronder aangepast op alle drie de winkels |

### Zip (uit git met LF-regeleinden, zonder Blender gebouwd)
```
git -c core.autocrlf=false archive f370914c producten/blender-splitser/split_joints | tar -x -C <map>
```
en daarna inpakken zonder `__pycache__` en zonder `winkel.txt` (zoals `e2e/maak_zip.sh`). GEZIEN 9 dec 00:06: `click_cuts-1.1.20.zip`, 36 bestanden (1.1.19 had er 35, nu met `binnenblok.py`), 121.961 bytes, geen CRLF in enig bestand, alle .py zonder syntaxfout, manifest id `click_cuts` versie 1.1.20.
Inhoud-hash (zelfde rekenwijze als `winkel/cuts-zip-vast.sh inhoud`): `15a2aff95dd612dd30310a2a3980ca221b1add625505a52f6a5b3f52fe5447aa` (36). Controle na eigen bouw: `bash producten/blender-splitser/winkel/cuts-zip-vast.sh inhoud click_cuts-1.1.20.zip` moet die hash geven.
Let op: `cuts-zip-vast.sh bouw` gebruikt `zip` en `git archive` zonder `core.autocrlf=false`. Op de HP ontbreekt `zip`; bouw dus zoals hierboven.

### Gumroad (https://duinhouwer8.gumroad.com/l/click-cuts)
1. Content: `click_cuts-1.1.19.zip` eruit, `click_cuts-1.1.20.zip` erop; installatiezin `1.1.19` wordt `1.1.20`. Bovenaan het blok:
> **What's new in 1.1.20**
> - New: thin walls get pins too. A helmet, mask or armor shell with a thin wall (we tested 2 and 3 mm) used to get no pins at all: the cut through the wall is too narrow for a hole. Now Click Cuts adds a small round boss on the inside of the wall at each such cut, half on each part, with the pin hole in the middle. Two per cut where they fit, so the parts line up and cannot turn. The outside of your model stays exactly as it was. The result line says it, like "8 pins (8 in inner bosses)". Thick parts get their pins as before. Bosses are for pins only: with magnets a thin wall still gets the note to glue it. Don't want them? Switch off Thin walls: add inner bosses in step 3 under More settings.
2. Beschrijving, **eerste zin blijft** ("Pick your printer. Click once. Every part fits."). Daarna nieuwe tweede alinea, vóór "Press Split to fit":
> New in 1.1.20, for helmets, masks and armor: thin walls get pins too. Where a shell is too thin for a pin hole, Click Cuts adds a small boss on the inside of the wall, so the parts still line up and the outside stays clean.
3. Vraag "Thin or hollow models?" vervangen door:
> **Thin or hollow models, like a helmet?** Where the wall is too thin for a pin hole (we tested 2 and 3 mm), Click Cuts adds a small boss on the inside of the wall at the cut, with the pin hole in it, so the outside stays as it was. This works for pins; with magnets, or where there is no room for a boss, Click Cuts tells you which joints to glue.
4. Zin "Made for busts, cosplay props, terrain and statues" wordt "Made for busts, cosplay helmets and props, terrain and statues".

### itch.io (https://thijs-dortus.itch.io/click-cuts)
Zip `click_cuts-1.1.20.zip` erbij, `1.1.19` verbergen (niet wissen). `Version 1.1.19.` wordt `Version 1.1.20.` De zin "Thin or hollow models? Some joints have no room for a pin or magnet; Click Cuts tells you which ones to glue." vervangen door de Engelse vraag uit Gumroad punt 3. Net als op Gumroad: de alinea "New in 1.1.20, for helmets, masks and armor: ..." uit Gumroad punt 2 erbij, en "cosplay props" wordt "cosplay helmets and props".

### BOOTH (items/9304014)
Zip erop, 1.1.19 uitvinken (niet verwijderen). Nieuw blok direct boven `■ できること` (de live beschrijving heeft nog geen 更新情報):
```
■ 更新情報
Version 1.1.20：薄い壁にもピンが付くようになりました。
```
Onderaan `Version 1.1.19。` wordt `Version 1.1.20。` De vraag over dunne modellen vervangen door:
```
Q. 薄いモデルや中が空洞のモデル（ヘルメットなど）は？
A. 壁が薄くてピン穴が入らない所（2 mm と 3 mm で試しました）では、切断面の壁の内側に小さなボスを付け、その中にピン穴を開けます。外側はそのままです。これはピンの場合です。マグネットの場合や、ボスを付ける余地がない所では、どこを接着すればよいかを Click Cuts が表示します。
```
Na 「1回でプリントするには大きすぎる胸像、コスプレ小道具、テレイン、スタチューのために作りました。」 een regel:
```
1.1.20 から、ヘルメット・マスク・鎧のような薄いシェルにもピンが付きます（壁の内側に小さなボスを付けます）。
```
Paneel in Blender: de nieuwe teksten zijn ook Japans (f370914c, toets in `test_logica`).

### Hulppagina dortus.com/click-cuts/ (repo dortus)
Zipnaam en `softwareVersion` naar 1.1.20, zoals bij 1.1.19. Nog geen tak: volgt na de merge.

### Controle na plaatsen (curl)
itch.io en BOOTH `items/9304014.json`: `Version 1.1.20` en de nieuwe vraag; Gumroad `.json`: "boss on the inside".

### Bron per belofte
| Belofte | Bron |
|---|---|
| 2 en 3 mm, 2 per snijvlak, 8 pennen op de helm | `e2e/toetsen_naven.py`, test_kern 2519 OK (keuring 8 dec) |
| buitenkant gaaf | toets r max 110,000 op de helm (straal van de bol) |
| alleen pennen, magneten lijm-melding | keuring A8, CHANGELOG |
| "8 pins (8 in inner bosses)" | `splitsen.py` r. 454, `in_een_klik.py` r. 154 |
| Japans in het paneel | `vertaal.py` f370914c, `test_logica` "Japans 1.1.20" OK |
