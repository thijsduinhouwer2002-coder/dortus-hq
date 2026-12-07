# Kaart: Print Doctor (Blender)

**Wat:** add-on "kapot model in één klik printbaar". Gratis basis voor extensions.blender.org (geen reclame of verkooplink in de add-on, regel 6 Extensions), later Pro op Gumroad en Superhive. Besluit Thijs 7 dec 19:20.
**Waarom:** 3D Print Toolbox 714.846 downloads, InstantClean 5.000+ verkopen voor $12,99 (GEZIEN 7 dec, bord).
**Deadline:** gratis versie ingediend uiterlijk ma 21 dec (bord).
**Team:** Productbouwer (bouwt tot er een eigen bouwer is), Daan keurt.

**Nu: 0.1.0 (#1125, ma 7 dec, Productbouwer).** Zijbalk "Print Doctor": **Check** (open randen, foute randen, binnenstebuiten vlakken, kleine eilandjes, losse punten, maat in mm, volume in cm3), **Fix in one click** (punten op dezelfde plek samenvoegen, losse rommel en kleine eilandjes weg, gaten dicht, alle vlakken naar buiten; geen voxel, het model houdt zijn detail; Ctrl+Z werkt), **Lay flat** (grootste platte vlak waar niets voorbij steekt naar beneden, op z=0). Gatcode en vlakzoeker overgenomen uit Click Cuts (`split_joints/gesloten.py`, `plat.py`). Toetsen `test/toets_print_doctor.py`: 8 kapotte en hele modellen, lokaal pip-bpy 5.3.0 KLAAR 0 FOUT (GEZIEN). e2e: `.github/workflows/print-doctor-e2e.yml` (4.2.23 en 5.3.0, validate plus toetsen).

**Nog niet (eerlijk):** delen die door elkaar steken of elkaar raken (randen met 3 of meer vlakken) lost Fix niet op, de melding zegt dat; wanddikte per plek met kleur; gaten waar twee gaten in één punt raken.
**Volgende stappen:** (1) wanddikte-kaart (dunne plekken rood), (2) knop "Make solid" met voxel-kopie voor wat Fix niet dicht krijgt (code staat in Click Cuts `voxel_kopie`), (3) echte kapotte modellen uit het wild (CC0) in de toetsen, (4) beelden en tekst, keuring Daan, indienen.

## Geleerd
- pip-bpy: `import bpy` vóór `import bmesh`, anders "No module named bmesh"; in een lege scène kan `view_layer.objects` een None geven, sla die over.
