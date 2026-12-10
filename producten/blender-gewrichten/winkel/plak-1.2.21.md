# Plakkaart Click Joints Pro 1.2.21 (SCHARNIER, do 10 dec 2026)

**1.2.21 gaat samen met de Studio-ronde; pas plakken na ja van Thijs op Studio.** En pas na een ja op deze kaart.
e2e: run **48441400477** op f397134c groen in 4.2.23, 5.2.3 en 5.3.0 (GEZIEN, Actions-API, 10 dec).

**Vervangt `plak-1.2.20.md` en `plak-1.2.19.md`; die niet meer apart plakken.** Live is 1.2.19 (GEZIEN met curl op 9 dec: Gumroad 2 keer en BOOTH 8 keer "Version 1.2.19"). 1.2.21 = alles van 1.2.19 plus twee reparaties aan het scharnier: de gebogen elleboog (1.2.20, nooit uitgebracht) en de knie-as in het midden (1.2.21). Werkwijze: loop de winkels zoals in `plak-1.2.19.md` (op tak `place-hinge-weigert`, commit 4ea8b00c), met de vervangingen hieronder, uitgaande van wat er nu live staat. Prijzen en andere teksten niet aanraken.

**Waarom (geld):** de klacht van 8 dec ging over het scharnier. Met 1.2.21 lukt de elleboog van een gewone mensfiguur, en snijdt de knie minder uit het figuur met een dikkere wand. Effect op verkoop: GOK.

## 1. De zips
| | Pro | Blendkit |
|---|---|---|
| Bestand | `click_joints_pro-1.2.21.zip` | `click_joints_pro-1.2.21-blendkit.zip` |
| Inhoud-hash | **`2240b1b147e0d94251ebe14243ea8502283b74ce056874a04fa26125cf2d46de`** (60 bestanden) | **`385ff0b1cd4ada1efd8b4329843fff2590e08b7015921caa72e62117dd11277d`** (60 bestanden) |
| Manifest | `id = "click_joints"`, `name = "Click Joints Pro"`, `version = "1.2.21"` | zelfde, `id = "click_joints_pro"` |
| zip-sha256 van de klaargezette zip | `e5f5b3bf91b59ab9320530209c9a01a9a72cef820b2983c3a0e9617c9dd95b19` | `9a873125e6775fe6b56fb5556a1256a8f80ec522cafe7129fb380d792f39fcdd` |

- Commit `f397134c35921772bae870cd5593a612ef9a928e` (tak `claude/blender-knie-achter0`, NIET op main). De code is gelijk aan 685b7854; f397134c repareerde alleen drie workflowregels. Alles GEZIEN (eigen bouw met LF uit git, `betaald/` zit erin).
- Klaargezet buiten de repo: `C:\Users\thijs\Projects\dortus-uitgaven\click-joints-pro-1.2.21\` (beide zips).
- Zelf bouwen: `bash producten/blender-gewrichten/winkel/pro-zip-vast.sh bouw f397134c35921772bae870cd5593a612ef9a928e 1.2.21 click_joints_pro-1.2.21.zip 2240b1b147e0d94251ebe14243ea8502283b74ce056874a04fa26125cf2d46de` (laatste regel `GELIJK aan de geteste zip`; op Windows eerst `git config core.autocrlf false`, anders FOUT door CRLF) en `bash producten/blender-gewrichten/winkel/blendkit-zip.sh click_joints_pro-1.2.21-blendkit.zip`. Of het artefact `click-joints-pro-zip-e2e-5.3.0` van run 48441400477.
- Niet de uitgave-workflow gebruiken (`click-joints-pro-uitgave.yml` eist een run van main). De zip komt nooit in de repo en niet in een openbare release (besluit Thijs 15 nov).

## 2. Vervangingen ten opzichte van wat live staat (1.2.19)
- Overal `1.2.19` wordt `1.2.21` in versieregels, bestandsnamen en "is a free update" (de zin van 1.2.19 zelf, "Version 1.2.19：..." op BOOTH, houdt `Version 1.2.19`). De datum wordt de dag van plakken.
- **Gumroad:** de kop `What's new in 1.2.19` wordt `What's new in 1.2.21`. Haal in de regel van 1.2.19 de zin `An elbow can still be refused.` weg. Zet bovenaan in dat blok:
```
- Place hinge with View direction on a limb that is already bent, like an elbow bent in the rest pose: the hinge is now placed along the limb axis taken from the mesh, and the message says so. If it still does not fit, the message tells you what to try. Tested on a MakeHuman figure at 300 mm (elbow bent 47 degrees) in Blender 4.2, 5.2 and 5.3.
- Knees from Figure from rig and the Knee button: the hinge axis now sits in the middle of the knee. The cut removes less of the figure (37 to 53 percent less on our three test figures), with the same bend range and a thicker wall next to the hinge. Tested on a VRoid avatar (AvatarSample_D), a MakeHuman figure and the Rigify metarig. Elbows, ankles and the plain Place hinge button keep the hinge axis they had.
```
- **Superhive update log:** begin met `1.2.21 (<datum>): Place hinge with View direction now places a hinge on a limb that is already bent, like an elbow in the rest pose, using the limb axis from the mesh (MakeHuman figure, 300 mm, Blender 4.2, 5.2 and 5.3). Knees from Figure from rig and the Knee button get the hinge axis in the middle of the knee: less of the figure is cut away, same bend range, thicker wall (VRoid, MakeHuman and Rigify test figures).` Haal bij de regel van 1.2.19 het stuk `; an elbow can still be refused` weg.
- **Superhive "New in Pro":** de kop wordt `New in Pro 1.2.21`, met als eerste twee regels: `Place hinge: you can now place a hinge on a limb that is already bent, like an elbow in the rest pose (tested on a MakeHuman figure at 300 mm).` en `Knee hinges from Figure from rig cut away less of the figure, with the same bend range and a thicker wall.` Bij de regel van 1.2.19 het stuk `; an elbow can still be refused` weghalen.
- **itch.io:** `Version 1.2.21. GPL-3.0-or-later. Made by Dortus.`, zip 1.2.21 erbij, 1.2.19 verbergen.
- **BOOTH:** beide versieregels worden `Version 1.2.21`. In de zin van 1.2.19 het laatste deel 「肘ではまだ断られることがあります。」 weghalen. Nieuw, daaronder:
```
Version 1.2.21：View direction で Place hinge を使うとき、すでに曲がっている部位（たとえば基本ポーズで曲がった肘）にも、メッシュの形から求めた部位の軸でヒンジを配置するようになりました（MakeHuman のフィギュア、高さ300 mm、Blender 4.2・5.2・5.3でテスト）。また、Figure from rig と Knee ボタンで作る膝のヒンジは、軸が膝の中央に来るようになりました。削る量が減り（テストした3体で37〜53%減）、曲がる範囲は同じで、ヒンジ横の壁が厚くなります（VRoid の AvatarSample_D、MakeHuman、Rigify でテスト）。
```
  (Japans van SCHARNIER: de keurder kijkt het extra na. Twijfel: alleen de versieregels veranderen.)
- **Blendkit:** zip `click_joints_pro-1.2.21-blendkit.zip` (inhoud-hash 385ff0b1, zie boven). Zelfde tekst als Gumroad.
- **Controle na plakken:** curl op Gumroad en BOOTH, `grep -o "Version 1\.2\.21" | wc -l` (Gumroad 2, BOOTH 8 zoals bij 1.2.19), `grep -o "already bent" | wc -l` op Gumroad (minstens 1), `grep -c "elbow can still be refused"` op Gumroad (0).

## Waar de zinnen vandaan komen
| Zin | Bron (GEZIEN) |
|---|---|
| Gebogen lid geplaatst, as uit de mesh, melding | `betaald/scharnier_buig.py` (1.2.20). Toets `e2e/toetsen_mens_buig.py`: MakeHuman 300 mm, linkerelleboog 47 graden gebogen, geplaatst 0-135 (bereik 135,23). Faalde op 1.2.19. Keuring 9 dec ja (aparte keurder, run 48214966511 groen) |
| "message tells you what to try" | `scharnier_buig.MELDING_BUIG` en de TIP bij "overlap before they move"; toets `e2e/toetsen_place_buig.py` |
| Knie-as in het midden, alleen Figure from rig en Knee | `scharnier_vorm.ACHTER_KNIE` en `figuur.plaats_gewricht` (sleutel KNEE). De gewone Place hinge-knop, elleboog en enkel houden de oude as. Toets `e2e/toetsen_knie_achter.py` (regels in de e2e-stappen Figuurpresets en Rigify-metarig) |
| 37 tot 53 procent minder weg, zelfde bereik, dikkere wand | Lokaal Blender 4.2.23, Figure from rig, alleen knieën, oude as tegen nieuwe as: VRoid AvatarSample_D (297 mm) 11.020 tegen 6.962 mm3 (37%), bereik 135 bij beide, wand 0,86 tegen 3,2 mm; MakeHuman 300 mm 12.823 tegen 5.969 mm3 (53%), bereik 120 en 120 tegen 119,5 en 120, wand 1,12 tegen minstens 3,97 mm; Rigify-metarig 4.333 tegen 2.235 mm3 (48%), bereik 135 bij beide, wand 0,75 tegen 2,86 mm. Logs d121_knie_*.log op 685b7854 (zelfde code als f397134c). Zie ook `architectuur.md` |
| Getest in 4.2, 5.2 en 5.3 | run 48441400477 (f397134c) groen in alle drie, met toetsen_knie_achter op VRoid, MakeHuman en Rigify en toetsen_mens_buig |
| Keuring code 1.2.21 | aparte keurder op bec274f5: nee (moet: terugval na "overlap"); gerepareerd in 685b7854; de toetsen daarna groen (lokaal en run 48441400477) |

**Niet beweren:** "same bend range" geldt voor deze drie figuren (MakeHuman: 119,5 tegen 120 graden). In Blender 4.2 kan een knie op een lastige plek terugvallen op de oude as (dan zoals 1.2.19). Rigify voor de elleboog niet getest, VRoid voor de elleboog niet getest. Nergens "print tested", "we printed" of AI. Klanten niet mailen.
