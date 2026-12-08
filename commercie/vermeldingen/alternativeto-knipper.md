# AlternativeTo: gratis knipper (dortus.com/tools/split/)

Issue #1127 (voorrang hoofdchat 7 dec 23:16). Plaatsen doet de hoofdchat, na keuring door Daan.

**Let op:** AlternativeTo geeft vanuit de cloud 403 (GEZIEN met curl, 7 dec 23:47). De velden hieronder zijn wat zo'n "Add app"-formulier meestal vraagt: GOK uit geheugen, niet gezien. Vraagt het formulier iets anders, pak dan de tekst die het dichtst bij komt. Vraagt het of de app AI gebruikt of "AI-powered" is: **nee**, de knipper gebruikt geen AI (zie knip.js, Manifold). Inloggen of een account is nodig om toe te voegen: dat doet de hoofdchat, niet ik.

Alle zinnen over wat de tool kan komen uit de live pagina `tools/split/index.html` in de repo dortus (main, 7 dec 23:45). Niets over printen of klikken.

---

## Velden

**Name:** Dortus STL Splitter

**Website / URL:** https://dortus.com/tools/split/?utm_source=alternativeto

**Short description (one line):**
Free browser tool that splits an STL, 3MF or OBJ that is too big for your 3D printer into numbered parts, with pin holes where the cut face is big enough.

**Description:**
Dortus STL Splitter is a free web tool for models that are too big for your 3D printer bed. Drop in an STL, 3MF or OBJ, pick your printer (or type the bed size) and click Split. It cuts straight across the longest side until every part fits your bed, with a 2 mm margin, and turns parts 90 degrees where that helps them fit.

Where a cut face is big enough, it adds pin holes on both sides of the cut, and the pins come as their own STL. A part with no room for a pin gets none: you glue it to the part it touches, and the README says which ones. You set the clearance between pin and hole yourself (0.20 mm to start). A face with room for only one pin gets a D-pin with one flat side, so the part cannot spin. Parts are numbered in build order, and a README lists which pieces each part joins.

You download a zip with every part plus one 3MF for Bambu Studio, PrusaSlicer or OrcaSlicer. A 3MF from those slicers can also go in: the tool reads every object in it and splits them together.

All cutting happens in your browser, so your file is not uploaded anywhere. No account, no sign up, no watermark.

The free tool cuts straight lines only. A paid Split Pro option ($19 once) adds holes for disc magnets and lays every part on its biggest flat face.

**Platforms:** Web / Online (works in the browser on Windows, Mac and Linux)

**License / pricing:** Free (optional paid upgrade: Split Pro, $19 once). Proprietary, not open source.

**Categories / tags:** 3D Printing, STL, Model Splitter, Mesh Editing, Browser Based, Privacy (no upload)

**Alternative to:** Meshmixer, 3D Splitter
(Kies alleen apps die er echt bestaan in de lijst. Eventueel ook: LuBan 3D, als die op AlternativeTo staat: GOK, niet gezien.)

**Screenshot:** `commercie/vermeldingen/alternativeto-knipper.png` (1280 x 800, retina 2560 x 1600). Echte schermafbeelding van de tool (lokale kopie van main, zelfde als live, 8 dec 00:45): een eigen gemaakte geribbelde vaas van 308 x 308 x 420 mm (zelf met een paar regels Python gemaakt, geen download, geen licentievraag) gesplitst in 12 genummerde delen met 44 pinnen voor een Bambu Lab A1 mini (180 x 180 x 180 mm). Geen bewerking. Vervangt het zwaard-beeld na keuring Daan (#1128: zwaard was een dun streepje in veel grijs).

**Logo:** het Dortus-icoon van dortus.com (zelfde als in de kop van de site).

---

## Eerlijkheid nagekeken
- Geen zin over dat wij printten of dat het past/klikt: alleen wat de tool maakt.
- Concurrenten alleen genoemd als "alternative to", niets over hun zwakke punten.
- Cijfers: 2 mm marge, 0.20 mm speling, $19: GEZIEN op de pagina. Schermbeeld: vaas 308 x 308 x 420 mm, 12 delen, 44 pinnen, A1 mini 180 mm: GEZIEN in de schermafbeelding.
- Geen AI in de tekst; de tool gebruikt geen AI.
- Meetlabel: `utm_source=alternativeto`.

## Na keuring Daan (#1128), 8 dec 00:45
- Pin-zinnen rechtgezet naar de live pagina (nu live: "pin holes where the cut face is big enough", "on both sides of each cut that has room for one"); lijmen bij geen ruimte komt uit de README-regel in app.js ("no pins, glue it to the part it touches"). GEZIEN met curl en in de code.
- Nieuw beeld (vaas in 12 delen), blinde test: set `organisatie/blindtest/sets/alternativeto-knipper.json`, uitslag volgt in `organisatie/blindtest/uitslag/`.
- Live /tools/split/ zegt niet meer "every cut" (curl 8 dec 00:45), dus plaatsen hoeft niet meer op die tak te wachten.
