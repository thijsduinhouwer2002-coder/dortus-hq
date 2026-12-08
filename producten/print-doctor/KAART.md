# Kaart: Print Doctor (Blender)

**Wat:** add-on "kapot model in één klik printbaar". Gratis basis voor extensions.blender.org (geen reclame of verkooplink in de add-on, regel 6 Extensions), later Pro op Gumroad en Superhive. Besluit Thijs 7 dec 19:20.
**Waarom:** 3D Print Toolbox 714.846 downloads, InstantClean 5.000+ verkopen voor $12,99 (GEZIEN 7 dec, bord).
**Deadline:** gratis versie ingediend uiterlijk ma 21 dec (bord).
**Team:** Productbouwer (bouwt tot er een eigen bouwer is), Daan keurt.

**0.3.0 op main (#1156, di 8 dec, Productbouwer): knop Select thin** in het Thin walls-vak (en vanuit Edit Mode): meet opnieuw, gaat naar Edit Mode in vlakmodus en selecteert precies de rode vlakken (dunner dan Min. wall), melding "N faces thinner than X mm selected. Make them thicker, then Tab back and press Thin walls to measure again". Niets dun: blijft Object Mode, oude keuze weg. Toetsen 28 GOED in pip-bpy 5.3.0 (plaat 0,5 mm boven en onder gekozen, randen niet; vanuit Edit Mode; na schaal 4x niets; blok niets) (GEZIEN).

**0.2.0 op main (#1145, di 8 dec, Productbouwer): knop Thin walls** kleurt het model naar wanddikte: rood dunner dan Min. wall (standaard 0,8 mm, veld naast de knop), oranje tot 2x, grijs de rest; melding en paneel noemen aantal vlakken en de dunste maat, Clear colours zet de weergave terug. Meting per vlak: 5 punten, straal naar binnen tot de binnenkant van de overkant plus een straal terug loodrecht vanaf die wand (een schuine binnenwand leest anders te dik), de op één na kleinste telt. Toetsen 23 GOED in pip-bpy 5.3.0 (plaat 0,5 en 1,2 mm, blok, holle bol 0,6 en 3 mm, schaal, meterscene, n-hoek, Suzanne-schaal 472 van 500 buitenvlakken rood, paneel met nep-layout), beeld `kijken/2026-12-08-thin-walls-beker.png` (GEZIEN).

**0.1.0 (#1125, ma 7 dec, Productbouwer).** Zijbalk "Print Doctor": **Check** (open randen, foute randen, binnenstebuiten vlakken, kleine eilandjes, losse punten, maat in mm, volume in cm3), **Fix in one click** (punten op dezelfde plek samenvoegen, losse rommel en kleine eilandjes weg, gaten dicht, alle vlakken naar buiten; geen voxel, het model houdt zijn detail; Ctrl+Z werkt), **Lay flat** (grootste platte vlak waar niets voorbij steekt naar beneden, op z=0). Gatcode en vlakzoeker overgenomen uit Click Cuts (`split_joints/gesloten.py`, `plat.py`). Toetsen `test/toets_print_doctor.py`: 8 kapotte en hele modellen, lokaal pip-bpy 5.3.0 KLAAR 0 FOUT (GEZIEN). e2e: `.github/workflows/print-doctor-e2e.yml` (4.2.23 en 5.3.0, validate plus toetsen).

**Nog niet (eerlijk):** delen die door elkaar steken of elkaar raken (randen met 3 of meer vlakken) lost Fix niet op, de melding zegt dat; Thin walls meet zonder modifiers (zegt het) en ziet de bovenrand van een dunne wand als dik (straal loopt langs de wand); gaten waar twee gaten in één punt raken.
**Volgende stappen:** (1) wanddikte-kaart: af in 0.2.0, (2) knop "Make solid" met voxel-kopie voor wat Fix niet dicht krijgt (code staat in Click Cuts `voxel_kopie`), (3) echte kapotte modellen uit het wild (CC0) in de toetsen, (4) beelden en tekst, keuring Daan, indienen.

## Geleerd
- pip-bpy: `import bpy` vóór `import bmesh`, anders "No module named bmesh"; in een lege scène kan `view_layer.objects` een None geven, sla die over.
- Wanddikte: één straal langs de normaal leest een schuine overkant te dik (0,93 tegen echt 0,57 mm) en een bolletje dat krimpt maakt elke bolle rand dun; straal heen plus straal terug loodrecht vanaf de geraakte wand werkt, en een scheve quad kan zichzelf eerst raken, dan voorbij dat punt verder zoeken (#1145).
