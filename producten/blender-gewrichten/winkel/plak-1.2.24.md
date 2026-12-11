# Plakkaart Click Joints Pro 1.2.24 (kapitein Click Joints, vr 11 dec 2026)

**Pas plakken als 1.2.23 live staat én de e2e van deze commit groen is in 4.2.23, 5.2.3 en 5.3.0** (zie onder "Tests"). Prijzen en andere teksten niet aanraken.

**Waarom (geld):** we beloven "No Blender experience needed". Wie de gids volgt met de VRoid-voorbeeldavatar, kreeg een figuur waarvan het hoofd vastzat aan de romp (Neck overgeslagen), en zag tijdens Figure from rig elf meldingen die op fouten leken. Een figuur die het hoofd niet kan draaien verkoopt de droom slecht. Kleine reparatie, geen nieuwe functie.

## 1. De zips
| | Pro | Blendkit |
|---|---|---|
| Bestand | `click_joints_pro-1.2.24.zip` | `click_joints_pro-1.2.24-blendkit.zip` |
| Inhoud-hash | **`4961003ea97a5cd7e24ac7b1d9ed700e30aaffdd48f27fbeb5d4b50cc42744fc`** (63 bestanden) | **`9eb8befed6b6d60898cf55b11026621ab42a005cdcf854c825a2a395032e707b`** (63 bestanden) |
| Manifest | `id = "click_joints"`, `name = "Click Joints Pro"`, `version = "1.2.24"` | zelfde, `id = "click_joints_pro"` |
| zip-sha256 van de klaargezette zip | `6739e418b9dc1dd0ec7d60848a6f184005948ad1084c491320902710224aab85` | `29497d3be5d1d82efef6519068c319e42149ae14cf5f7d3d54f6cbf31ca23ffc` |

- Klaargezet buiten de repo: `C:\Users\thijs\Projects\dortus-uitgaven\click-joints-pro-1.2.24\` (beide zips).
- Zelf bouwen: `bash producten/blender-gewrichten/winkel/pro-zip-vast.sh bouw <commit van deze kaart> 1.2.24 click_joints_pro-1.2.24.zip 4961003ea97a5cd7e24ac7b1d9ed700e30aaffdd48f27fbeb5d4b50cc42744fc` (laatste regel `GELIJK aan de geteste zip`; op Windows eerst `git config core.autocrlf false`). De commit van deze kaart: de commit die hem toevoegde, `git log --diff-filter=A --format=%H -- producten/blender-gewrichten/winkel/plak-1.2.24.md`. De zips zijn gebouwd uit precies die code (met `git stash create` vóór de commit, dus met gewone regeleinden). `winkel/blendkit-zip.sh` staat nog op 1.2.23 (die wordt eerst geplaatst); de Blendkit-zip hierboven is dezelfde inhoud met `id = "click_joints_pro"`.
- Niet de uitgave-workflow gebruiken. De zip komt nooit in de repo en niet in een openbare release (besluit Thijs 15 nov).
- De gratis versie verandert hier niet mee (Figure from rig en de knop Neck zitten alleen in Pro). Wel staan in de gedeelde code al twee helderdere meldingen (export naar een tijdelijke map, losse snippers); die gaan mee met de volgende gratis versie (taken.md R5).

## 2. Vervangingen ten opzichte van 1.2.23
- Overal `1.2.23` wordt `1.2.24` in versieregels, bestandsnamen en "is a free update" (de regel van 1.2.23 zelf houdt `Version 1.2.23`). De datum wordt de dag van plakken.
- **Gumroad:** de kop `What's new in 1.2.23` wordt `What's new in 1.2.24`. Zet bovenaan in dat blok:
```
- Figure from rig no longer skips the neck when the hair touches the back (tested on the VRoid sample avatar), so the head can turn. The cut now also goes through that hair at neck height: the top of the hair stays on the head.
- Figure from rig no longer fills the status bar with in-between attempts ("Too close to another joint"). You get one message at the end, with the reason for any joint it skipped.
- Clearer messages: an export before you saved your .blend file says it went to a temporary folder, and the note about tiny loose bits names hair strands and where to change the Voxel size.
```
- **Superhive update log:** begin met `1.2.24 (<datum>): Figure from rig no longer skips the neck when the hair touches the back (tested on the VRoid sample avatar; the cut also goes through the hair at neck height). No more in-between messages in the status bar, one message at the end. Clearer export and loose-bits messages.`
- **Superhive "New in Pro":** de kop wordt `New in Pro 1.2.24`, met als eerste regel: `Figure from rig: no longer skips the neck when the hair touches the back, so the head can turn (tested on the VRoid sample avatar).`
- **itch.io:** `Version 1.2.24. GPL-3.0-or-later. Made by Dortus.`, zip 1.2.24 erbij, 1.2.23 verbergen.
- **BOOTH:** beide versieregels worden `Version 1.2.24` en de zip. Geen nieuwe Japanse tekst (kleine reparatie).
- **Blendkit:** zip `click_joints_pro-1.2.24-blendkit.zip`. Zelfde tekst als Gumroad.
- **Controle na plakken:** curl op Gumroad en BOOTH, `grep -o "Version 1\.2\.24" | wc -l` (evenveel als er eerst `1.2.23` stond), `grep -o "skips the neck" | wc -l` op Gumroad (minstens 1).

## Tests
- Keuring: `keuring/2026-12-11-pro-1224.md` (eerst nee: M1 gratis code noemde Pro, M2 hashlijst toets_zips.py, M3 tijd 4.2-job, M4 winkelzin te breed, M5 nieuwe zip; verwerkt, nakeuring daar onderaan).
- Nieuwe toets `e2e/toetsen_reis_vroid.py`: de gids letterlijk op VRoid AvatarSample_D (CC0), scène in meters, armature met S, Body, Make watertight, Figure from rig. Met de zip van 1.2.23 in 5.3.0: 2 FOUT (8 gewrichten, Neck overgeslagen "no clean spot for a neck ball"), 10 tussenmeldingen. GEZIEN.
- Met de zip hierboven (4961003e), lokaal Windows 5.3.0: 0 FOUT (9 gewrichten, niets overgeslagen, 0 tussenmeldingen, 210 s met vier Blenders tegelijk); `toetsen_vroid_haar.py`, `toetsen_mens_rust.py` en `toetsen_nek_klein.py` 0 FOUT. Met een zip van vlak ervoor (zelfde gedrag; daarna alleen commentaar in de gratis bestanden en de bron in `verloren_stuk` ook op de echte plek, keuring K1): 5.3.0 0 FOUT (9, Neck kogel ±20°, 175 s) en 5.2.5 0 FOUT (9, 175 s). 4.2.23: 2 gewrichten, net als 1.2.23 ("no watertight parts ... use a newer Blender"); daar is de toets alleen log (taken.md R7). GEZIEN.
- GEZIEN. In CI draait de nieuwe toets niet in 4.2 (daar alleen log en de job zit al op 76 van 80 minuten).
- Beeld van het resultaat: hoofd met het bovenste haar als eigen deel op een nekkogel (render in de scratchpad van de kapitein, fig1224_voor.png).
- CI op main: de push van deze kaart start de e2e met de nieuwe toets in de stap Figuurpresets. **Pas plakken als die run groen is in alle drie.**

## Waar de zinnen vandaan komen
| Zin | Bron (GEZIEN) |
|---|---|
| No longer skips the neck, the head can turn (VRoid sample avatar) | toets (a); Neck kogel ±20° (beweegproef) |
| Neck skipped when the hair touched the back | 1.2.23: "joined to another part of the mesh on both sides" op elke nekplek, `een_lid.MELD_VAST` |
| The top of the hair stays on the head | render fig1224_voor.png; `een_lid.HEEL_VLAK` |
| No in-between messages, one at the end | toets (b), 10 tegen 0 regels; `gewricht.meld` |
| Clearer export and loose-bits messages | `exporteer.py`, `kern/botten.snipper_tekst`, keuring/2026-12-11-kopersreis.md |

**Niet beweren:** dat elke VRoid nu 9 gewrichten krijgt (getest op één avatar), dat het sneller is, "print tested", "we printed", AI. Klanten niet mailen.
