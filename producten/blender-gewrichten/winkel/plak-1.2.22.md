# Plakkaart Click Joints Pro 1.2.22 (kapitein Click Joints, vr 11 dec 2026)

**Pas plakken als de e2e van deze commit groen is in 4.2.23, 5.2.3 en 5.3.0** (zie onder "Tests"). Prijzen en andere teksten niet aanraken.

**Vervangt `plak-1.2.21.md` als die nog niet geplakt is; dan die niet meer apart plakken.** Live is 1.2.21 of 1.2.19: kijk met curl (`grep -o "Version 1\.2\.[0-9]*"`) en vervang vanaf wat er staat. Staat er nog 1.2.19, plak dan eerst de vervangingen van `plak-1.2.21.md` en daarna deze.

**Waarom (geld):** een betalende koper kreeg op 11 dec met een MakeHuman-figuur 7 en 0 gewrichten, steeds "the cut lost part of the model here", terwijl Check mesh zei dat zijn mesh watertight was. Met 1.2.22 gaf hetzelfde bestand 8 en 6 gewrichten zonder dat hij iets anders hoeft te doen. Een koper die het werkend ziet, laat eerder een review achter. Effect op verkoop: GOK.

## 1. De zips
| | Pro | Blendkit |
|---|---|---|
| Bestand | `click_joints_pro-1.2.22.zip` | `click_joints_pro-1.2.22-blendkit.zip` |
| Inhoud-hash | **`7ba82287d979279252e14ef47dce0e4c249bb538f64a6d2e1f294a0531e2d7e9`** (63 bestanden) | **`d335ccf3c014ffde72981c7f0a111c99943ed5470472d529d01a7eddd9c18831`** (63 bestanden) |
| Manifest | `id = "click_joints"`, `name = "Click Joints Pro"`, `version = "1.2.22"` | zelfde, `id = "click_joints_pro"` |
| zip-sha256 van de klaargezette zip | `9f0c6cef9ba42498f440b86f5e2b6e23c324fcdcab5d43e670a363d4a189cfe3` | `1eb9d921aa70fe6e09a86a0b6b89d33a1a6783d8df9ddae92b0b333f01431f31` |

- Klaargezet buiten de repo: `C:\Users\thijs\Projects\dortus-uitgaven\click-joints-pro-1.2.22\` (beide zips).
- Zelf bouwen: `bash producten/blender-gewrichten/winkel/pro-zip-vast.sh bouw <commit van deze kaart> 1.2.22 click_joints_pro-1.2.22.zip 7ba82287d979279252e14ef47dce0e4c249bb538f64a6d2e1f294a0531e2d7e9` (laatste regel `GELIJK aan de geteste zip`; op Windows eerst `git config core.autocrlf false`) en `bash producten/blender-gewrichten/winkel/blendkit-zip.sh click_joints_pro-1.2.22-blendkit.zip`. De commit van deze kaart: `git log -1 --format=%H -- producten/blender-gewrichten/winkel/plak-1.2.22.md`.
- Niet de uitgave-workflow gebruiken. De zip komt nooit in de repo en niet in een openbare release (besluit Thijs 15 nov).

## 2. Vervangingen ten opzichte van 1.2.21
- Overal `1.2.21` wordt `1.2.22` in versieregels, bestandsnamen en "is a free update" (de zin van 1.2.21 zelf houdt `Version 1.2.21`). De datum wordt de dag van plakken.
- **Gumroad:** de kop `What's new in 1.2.21` wordt `What's new in 1.2.22`. Zet bovenaan in dat blok:
```
- Figure from rig on a mesh that is closed but very detailed: if a cut there loses part of the model (thin fingers, a thin hand), the add-on now does the figure again on a watertight copy by itself and keeps your original hidden in the file. The parts then come from that copy, like Make watertight, so very fine detail can be softer. Seen on a buyer's MakeHuman figure: 8 joints instead of 7 with the MakeHuman rig, 6 instead of 0 with the Mixamo rig. It takes longer when that happens.
- After Figure from rig, a loose piece left inside a part is named in the message, so you can check it before you print.
- "Load sample character" at the top of the panel: a small figure to try the add-on without a model of your own.
```
- **Superhive update log:** begin met `1.2.22 (<datum>): Figure from rig redoes the figure on a watertight copy when a cut on a detailed closed mesh loses part of the model, and keeps the original hidden (a buyer's MakeHuman figure: 8 joints instead of 7, and 6 instead of 0 with a Mixamo rig). The message names a loose piece left inside a part. Load sample character at the top of the panel.`
- **Superhive "New in Pro":** de kop wordt `New in Pro 1.2.22`, met als eerste regel: `Figure from rig: when a cut on a detailed closed mesh loses part of the model, it now redoes the figure on a watertight copy by itself.`
- **itch.io:** `Version 1.2.22. GPL-3.0-or-later. Made by Dortus.`, zip 1.2.22 erbij, 1.2.21 verbergen.
- **BOOTH:** beide versieregels worden `Version 1.2.22`. Nieuw, onder de regel van 1.2.21:
```
Version 1.2.22：Figure from rig で、閉じているけれど細かいメッシュ（細い指や手）をカットしてモデルの一部が失われた場合、自動でウォータータイトなコピーを作ってもう一度やり直すようになりました。元のメッシュは非表示のままファイルに残ります。パーツはそのコピー（Make watertight と同じ）から作られるため、とても細かいディテールは少しなめらかになることがあります。購入者の MakeHuman フィギュアで、MakeHuman リグは 7 から 8 関節、Mixamo リグは 0 から 6 関節になりました。その場合は処理に時間がかかります。
```
  (Japans van de kapitein: de keurder kijkt het extra na. Twijfel: alleen de versieregels veranderen.)
- **Blendkit:** zip `click_joints_pro-1.2.22-blendkit.zip`. Zelfde tekst als Gumroad.
- **Controle na plakken:** curl op Gumroad en BOOTH, `grep -o "Version 1\.2\.22" | wc -l` (evenveel als er eerst `1.2.21` stond), `grep -o "watertight copy" | wc -l` op Gumroad (minstens 1).

## Tests
- Lokaal met zip e391684d (GEZIEN, 11 dec; de zip hierboven verschilt alleen in de tooltip van Figure from rig, die in 5.3.0 geladen en gelezen): `e2e/toetsen_mens_rust.py` 0 FOUT in 4.2.23 (Windows) en 5.3.0; de twee koperbestanden in 5.2.5 (de versie van de koper): 8 en 6 gewrichten, eindbericht "on a watertight copy (cuts on the original mesh lost part of it)", 592 en 574 s met vier Blenders tegelijk.
- CI: run 48763036468 op e800ecc (zelfde code op de tooltip na): 5.2.3 en 5.3.0 groen, 4.2.23 (Linux) rood op toets (c) van ronde 2 (op de dichte kopie verloren Neck en Right shoulder echt een stuk). Run 48808173190 op b4fe870 (zelfde code op de tooltip na) liep nog bij de keuring; de push van deze kaart naar main start een eigen run. **Keuring 11 dec: Akkoord nee tot 4.2.23 groen is** (`keuring/2026-12-11-pro-1.2.22.md`, moet 1: de sneden op de dichte kopie in 4.2 op Linux repareren, toets niet aanpassen).

## Waar de zinnen vandaan komen
| Zin | Bron (GEZIEN) |
|---|---|
| Opnieuw op een watertight copy, origineel verborgen | `betaald/rig_dicht.py`; toets `e2e/toetsen_mens_rust.py` (f): origineel verborgen, kopie met `cj_voxel` en `cj_bron` |
| 8 in plaats van 7, 6 in plaats van 0 | Koperbestanden (bij Thijs), 1.2.21 gaf 7 en 0 (koperlogs 11 dec), 1.2.22 lokaal 5.2.5: 8 en 6 |
| Duurt langer | 592 en 574 s tegen 97 en 160 s zonder tweede ronde |
| Los stuk in de melding | `betaald/rig.py` `LOS_TEKST` (stap 2, e2e 48534072024) |
| Load sample character | `voorbeeld.py`, gratis 0.1.8 en 0.1.9, zit nu ook in Pro |

**Niet beweren:** dat het altijd lukt (Neck bleef bij de koper overgeslagen), dat het sneller is, "print tested", "we printed", AI. Klanten niet mailen; de koper van 11 dec krijgt antwoord via de hoofdchat.
