# REIS-D-2112-C: A11 tegen de VRoid-reis (alleen lezen, 21 dec 03:11 NL)

Niets gestart, niets gewijzigd. Bronnen: keuring `producten/blender-gewrichten/keuring/2026-12-16-watertight-schil.md` (A11),
proefmap `producten/blender-gewrichten/proef/2026-12-16-watertight/` (verslag.md, kit-uitslag-na.json, toetsen_vroid_haar.log),
reislog via `python3 organisatie/controle/actions.py 50698169906 --log`.

## Welk script maakte A11 (GEZIEN)
Het A11-script staat in de repo. `verslag.md:36`: "Hele kit (`levering/maak_kit.py`, Pro van deze code, `kit-uitslag-na.json`)".
Dat json zegt `"Neck · Ball · ±15°"`, Blender 5.3.0. De tweede A11-bron, `toetsen_vroid_haar.log:12` (`Neck · Ball · ±15° · preset`),
komt van `e2e/toetsen_vroid_haar.py`, dat dezelfde opbouw heeft (eenheid mm r62, rig schalen r69, toepassen r74, join r78,
Make watertight r80). `levering/maak_kit.py` is laatst gewijzigd op 14 dec (316fdc8ec7), de reis op 15 dec (b20179ad0e): beide
vóór d6b13b70a (16 dec), dus de scripts zelf zijn sinds A11 niet veranderd.

## Vergelijking per stap
| Stap | A11 (maak_kit.py / toetsen_vroid_haar.py) | Reis (toetsen_reis_vroid.py, log 50698169906) |
|---|---|---|
| Model | AvatarSample_D .vrm, glTF-import Temperance (r42) | zelfde, als .glb gekopieerd (r128 tot 129, r73) |
| 1. Eenheid scène | vóór import mm: scale_length 0.001 (r41) | blijft meter: log `eenheid 1.0` in alle 3 maten (GEZIEN, logregels 266, 306, 333) |
| 2. Schaal | rig.scale op Body 300 mm (r55), daarna transform_apply op rig en meshes (r58) | transform.resize op de armature (r83), niets toegepast; Body 300, 296,6 (hele figuur) en 280 mm |
| 3. Convert to mm | niet | alleen als poll waar (r90 tot 91); in het log geen "Unit scale"-regel (0 treffers), dus niet gedraaid |
| 4. Check mesh | niet | wel (r92), log: `Body is not watertight: 3593 edges ...` |
| 5. Delen | alle meshes samen tot één object (join, r60) | alleen Body actief, Make watertight pakt zelf `from Body + 2 parts` (log 269) |
| 6. Make watertight | op het ene samengevoegde object: tak `len(delen) == 1` in `dichte_kopie` (gesloten.py:216) | tak met meer delen, `samen_mesh` plus schil per open deel (gesloten.py:221 tot 232) |
| 7. Instellingen | speling 0.2, as_bron CURSOR, kogel_auto aan, Armature-modifier erbij (r64 tot 67) | standaard: speling 0.2, kogel_auto aan, as_bron KIJK (eigenschappen.py) |
| Uitslag nek | ±15, 9 gewrichten (GEZIEN) | overgeslagen, kogel 2,5 tot 4,5 mm (GEZIEN) |

## Het EERSTE aantoonbare verschil: de eenheid van de scène vóór de import
A11 zet de scène op millimeters vóór de import en past daarna de schaal toe; de reis laat de scène in meters en de schaal op de
armature staan. Bij Body 300 mm meet het object in A11 dus 300 eenheden met schaal 1, in de reis 0,3 eenheden onder een
armature met schaal kleiner dan 1 (GOK: factor 0,3 gedeeld door de importhoogte in meter, niet gelogd). Convert to mm draait in de reis niet (Body 300 mm valt al binnen 5 tot 500 mm), dus de
eenheid blijft 1.0 tot en met Figure from rig.

- A11-kant: `producten/blender-gewrichten/levering/maak_kit.py:41`
  `us.system, us.scale_length, us.length_unit = "METRIC", 0.001, "MILLIMETERS"`
- Reis-kant: `producten/blender-gewrichten/e2e/toetsen_reis_vroid.py:83`
  `bpy.ops.transform.resize(value=(f, f, f))  # S, typ het getal, Enter`
  (log bevestigt: `[cj-reis] == maat Body 300 mm: Body 300.0 mm, eenheid 1.0`)

## Wat dit wel en niet bewijst
- GEZIEN: de twee proeven verschillen al vóór Make watertight op eenheid, toepassen van de schaal en samenvoegen (stap 1, 2, 5).
  A11 is dus geen herhaling van de reis: dat de nek in A11 slaagde zegt niets over het reispad.
- GOK: van deze drie is stap 5/6 (join tegen `Body + 2 parts`) de waarschijnlijkste oorzaak van de kleine nekkogel. Steun:
  `[cj-vroid-heup]` in dezelfde jobs (script niet nagelezen) geeft `Watertight copy Body_gesloten made (344584 faces)` zonder
  "+ 2 parts" en een nekkogel van 9 mm (uitslag.md). Maar dat is ook weer een ander pad, geen gelijke proef.
- Niet bewezen: of het eenheidsverschil zelf de nek raakt. De schil hangt af van de voxel en van `schaal_obj` uit de matrix
  (gesloten.py:235 tot 236); met schaal niet toegepast is die matrix anders. De kogelmaat volgt niet uit dit lezen.
- Beslissende proef (niet gedaan, buiten opdracht): de reis met één verschil tegelijk terug naar A11 (eerst join, dan
  eenheid mm met toegepaste schaal) en kijken bij welke stap de nek terugkomt.
