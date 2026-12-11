# Plakkaart Click Joints Pro 1.2.22 (kapitein Click Joints, vr 11 dec 2026)

**Pas plakken als de e2e van deze commit groen is in 4.2.23, 5.2.3 en 5.3.0** (zie onder "Tests"). Prijzen en andere teksten niet aanraken.

**Vervangt `plak-1.2.21.md` als die nog niet geplakt is; dan die niet meer apart plakken.** Live is 1.2.21 of 1.2.19: kijk met curl (`grep -o "Version 1\.2\.[0-9]*"`) en vervang vanaf wat er staat. Staat er nog 1.2.19, plak dan eerst de vervangingen van `plak-1.2.21.md` en daarna deze.

**Waarom (geld):** een betalende koper kreeg op 11 dec met een MakeHuman-figuur 7 en 0 gewrichten, steeds "the cut lost part of the model here", terwijl Check mesh zei dat zijn mesh watertight was. Met 1.2.22 gaf hetzelfde bestand 8 en 6 gewrichten zonder dat hij iets anders hoeft te doen. Een koper die het werkend ziet, laat eerder een review achter. Effect op verkoop: GOK.

## 1. De zips
| | Pro | Blendkit |
|---|---|---|
| Bestand | `click_joints_pro-1.2.22.zip` | `click_joints_pro-1.2.22-blendkit.zip` |
| Inhoud-hash | **`de821d83e720bdbf0be610dc86f5cd117ac53fb00aef212eb23fac70d19c4c6b`** (63 bestanden) | **`d1059a69b529116484f0c8d259dcb1d7d49c6fb824f727ddda384913fb71c4ce`** (63 bestanden) |
| Manifest | `id = "click_joints"`, `name = "Click Joints Pro"`, `version = "1.2.22"` | zelfde, `id = "click_joints_pro"` |
| zip-sha256 van de klaargezette zip | `e02ef338b53c99f6d4a1f0bbc4667e8d366e71ec4af80ef2d461eb0dc2ecac1b` | `4fc122a98c9c9ac7e6f078ca10a39a8b0604e691b43746f657ad0d18b5a63939` |

- Klaargezet buiten de repo: `C:\Users\thijs\Projects\dortus-uitgaven\click-joints-pro-1.2.22\` (beide zips).
- Zelf bouwen: `bash producten/blender-gewrichten/winkel/pro-zip-vast.sh bouw <commit van deze kaart> 1.2.22 click_joints_pro-1.2.22.zip de821d83e720bdbf0be610dc86f5cd117ac53fb00aef212eb23fac70d19c4c6b` (laatste regel `GELIJK aan de geteste zip`; op Windows eerst `git config core.autocrlf false`) en `bash producten/blender-gewrichten/winkel/blendkit-zip.sh click_joints_pro-1.2.22-blendkit.zip`. De commit van deze kaart: `git log -1 --format=%H -- producten/blender-gewrichten/winkel/plak-1.2.22.md`.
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
- 4.2.23 op Linux (CI) faalde eerst op ronde 2 van `e2e/toetsen_mens_rust.py`: de dichte kopie had bij voxel 0,5 mm 293.294 vlakken, en de Exact-snede op Linux gaf vanaf de vijfde snede een deel met 2.029 in plaats van ±180.000 vertices (GEZIEN, wegwerptak `claude/blender-1222-ci2`, run 48811963800). Reparatie in `betaald/rig_dicht.py`: met de Exact-solver hooguit 120.000 vlakken, net als de samengevoegde kopie (voxel 0,82 mm, 108.224 vlakken). Daarna op Linux 4.2.23: 9 van 9 op de kopie, niets kwijt, 94 s (zelfde wegwerptak). In Blender 4.5 en nieuwer verandert er niets (Manifold).
- Lokaal met de zip hierboven (de821d83, GEZIEN): `toetsen_mens_rust.py` in 4.2.23 Windows 0 FOUT, eindbericht "9 joints · 2 rig · 2 mirror · 5 preset on a watertight copy (...). 2 loose bits thinner than the voxel left out (...)". Met de zip van vlak ervoor (zelfde reparatie, eindbericht nog met de tekst achteraan): 0 FOUT in 4.2.23, ronde 2 9 gewrichten. Koperbestand MakeHuman-rig in 5.2.5: 8 gewrichten, 381 s (5.2.5 gebruikt Manifold, dus de reparatie raakt de koper niet).
- Eindbericht: "on a watertight copy ..." staat nu direct achter het aantal gewrichten, ook als er nog een tweede zin volgt.
- CI op main: de push van deze kaart start de e2e. **Pas plakken als die run groen is in alle drie.**

## Waar de zinnen vandaan komen
| Zin | Bron (GEZIEN) |
|---|---|
| Opnieuw op een watertight copy, origineel verborgen | `betaald/rig_dicht.py`; toets `e2e/toetsen_mens_rust.py` (f): origineel verborgen, kopie met `cj_voxel` en `cj_bron` |
| 8 in plaats van 7, 6 in plaats van 0 | Koperbestanden (bij Thijs), 1.2.21 gaf 7 en 0 (koperlogs 11 dec), 1.2.22 lokaal 5.2.5: 8 en 6 |
| Duurt langer | 592 en 574 s tegen 97 en 160 s zonder tweede ronde |
| Los stuk in de melding | `betaald/rig.py` `LOS_TEKST` (stap 2, e2e 48534072024) |
| Load sample character | `voorbeeld.py`, gratis 0.1.8 en 0.1.9, zit nu ook in Pro |

**Niet beweren:** dat het altijd lukt (Neck bleef bij de koper overgeslagen), dat het sneller is, "print tested", "we printed", AI. Klanten niet mailen; de koper van 11 dec krijgt antwoord via de hoofdchat.
