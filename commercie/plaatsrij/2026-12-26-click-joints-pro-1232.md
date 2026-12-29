STATUS: VERVANGEN door 1.2.33 op 29 dec. Was LIVE 26 dec op Gumroad, Superhive, itch en BOOTH (ja Thijs op de kaart 22:53 NL en getypt 23:24 NL). BlendKit: geüpload, wacht op hun veiligheidscontrole; daarna daar de versieregel van 1.2.31 naar 1.2.32. e2e groen op 4199b25 (run 51982614124), slotkeuring ja (9).

# Plakkaart Click Joints Pro 1.2.32 (tweede gewricht op de goede plek, za 26 dec 2026)
Prijzen en andere teksten niet aanraken. Alleen Pro. De gratis versie gaat hier niet mee.

| | Pro | Blendkit |
|---|---|---|
| Bestand | `click_joints_pro-1.2.32.zip` | `click_joints_pro-1.2.32-blendkit.zip` |
| Inhoud-hash (70 bestanden) | `95ceaaed795cc15eccf7c828818419346c138c132ae75025f7e1c928ccd9c35f` | `22a8f82e33f34e92e2df758a8d8c2181aadf5a3d1ac861eef69d10b5a42ae7df` |

Bouwen: `bash producten/blender-gewrichten/winkel/pro-zip-vast.sh bouw 4199b25740b6d4d922e0bbdbeccaec5e30043b51 1.2.32 click_joints_pro-1.2.32.zip 95ceaaed795cc15eccf7c828818419346c138c132ae75025f7e1c928ccd9c35f`. Blendkit: zelfde zip met `id = "click_joints_pro"`.

## Tekst
Overal `1.2.31` wordt `1.2.32` in versieregels en bestandsnamen. Eerst GEZIEN hoe de regel er nu staat.
- **Gumroad en itch**, boven de regel van 1.2.31:
```
- Your second joint now lands where you put the 3D cursor. With Exploded view or Bend on, it could end up about 20 mm away.
- Fixed ball joints on smooth limbs that said "Good fit" while the ball was stuck. If a cut fails, Click Joints Pro now leaves your model as it was and tells you why.
```
- **Superhive update log**, bovenaan: `1.2.32 (26 Dec 2026): A second joint now lands where you put the 3D cursor, also with Exploded view or Bend on (it could end up about 20 mm away). Fixed ball joints on smooth limbs that said "Good fit" while the ball was stuck. If a cut fails, your model stays as it was and you see why.` Datum aanpassen aan de dag van plaatsen.
- **BOOTH, Blendkit:** versieregel en zip.
- Geen mail aan kopers.

## Waar het op rust
- 20 mm: `e2e/toetsen_pro_in_beeld.py`, staaf van 200 mm, 1.2.31 20,4 mm ernaast, 1.2.32 0,0 mm (5.3.0 en 4.2.23).
- Vaste kogel: slotkeuring, 185 proeven op gladde figuren in 5.3.0: 1.2.31 plaatste er 161 en 43 waren goed, 1.2.32 plaatste er 161 en alle 161 waren goed.

## Niet beweren
Dat elk figuur nu lukt, dat er meer gewrichten komen, of iets over printen.

## Later
De gratis `een_lid.bereid` mist de grens op de huidpunten uit `een_lid_diep.py` (hap uit de flank bij een schuine as, vermoeden). Nakijken voor de gratis 0.1.16.
