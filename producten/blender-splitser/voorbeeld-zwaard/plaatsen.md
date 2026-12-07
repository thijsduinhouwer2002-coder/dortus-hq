# Gratis voorbeeld-zwaard Click Cuts op Printables en Gumroad (Productbouwer, ma 7 dec 2026, issue #1033)

**Wat:** een cosplayzwaard van 1030 mm, gesneden door de echte Split to fit van Click Cuts in 5 delen die op een bed van 256 mm passen, met pengaten en gegraveerde nummers. Gratis te downloaden (STL plus .blend), met een link naar Click Cuts. Cosplay-kopers zien zo precies wat de add-on doet, op een prop op ware grootte.
**Waarom:** Click Cuts 0 verkopen (GEZIEN, bord 7 dec). Printables heeft een eigen categorie Costumes & Accessories > Props (GEZIEN, api.printables.com, id 81). Effect op verkoop: GOK. Stopregel (GOK): na 14 dagen onder 30 downloads en 0 verwijzingen niets meer aan doen.
**Plaatsen doet de hoofdchat**, na Daans ja. Niet op MakerWorld (eist echte printfoto's, `commercie/geplaatst.md` 3 dec) en niet op Thingiverse (AI-regel sinds maart 2026, zelfde bron).

## Bestanden (op main, in `producten/blender-splitser/voorbeeld-zwaard/`)
| Bestand | Wat |
|---|---|
| `click_cuts_sword_example.zip` | alles hieronder plus `README.txt`; sha256 `5553298b34c1066d8a2541399f36bcc9abf98e685687f99c56a9728d12b1fcc6` (GEZIEN) |
| `stl/piece_01.stl` tot `piece_05.stl` | knop en gevest 64 x 64 x 206; pareerstang 237,1 x 41,6 x 206; drie klingdelen 52 / 49,4 / 46,7 x 12 x 206 mm |
| `stl/pins_5mm_x2.stl`, `stl/dpins_5mm_x3.stl` | 2 ronde pennen en 3 D-pennen, 5 mm, 12 mm lang |
| `click_cuts_sword_example.blend` | de 5 stukken, en het hele zwaard in de verborgen collectie "Whole sword" |

Gemaakt met `maak_zwaard.py` (Click Cuts van main via `e2e/maak_zip.sh`, Blender 5.3.0 als pip-module bpy): printer Bambu Lab A1, PLA, pen 5 mm, speling 0,20; Split to fit gaf 5 stukken, alle groen; Export (STL, Lay parts flat) schreef 7 bestanden (GEZIEN, `uitslag.json`). Het zwaard is zelf gemaakt in `ontwerp/cuts-prop/bron/zwaard.py` (geen download), hetzelfde als op het hoofdbeeld van #1013.
**Controle** `python3 controleer_zwaard.py` (trimesh): alle 7 STL waterdicht, laagste punt z = 0, plat contact 345 tot 930 mm² per stuk, alles binnen 256 mm, 5 groene stukken: ALLES GOED (GEZIEN).
**Let op, eerlijk in de tekst:** stuk 1 (knop steekt uit) en stuk 2 (pareerstang steekt opzij uit) hebben overhang; de klingdelen staan 206 mm hoog op 12 mm. Daarom zegt de tekst: supports door je slicer, brim helpt. Nergens dat wij het printten of dat het past.

## Beelden (in deze volgorde, alle renders uit precies deze bestanden, `render_zwaard.py`, Cycles, geen bewerking, geen foto van een print)
1. **Hoofdbeeld:** `ontwerp/cuts-prop/beelden/zwaard-vierkant-1200x1200.jpg` (#1013) als Daan dat gekeurd heeft; anders `beelden/zwaard-delen-1600x1200.jpg`. Het hoofdbeeld van #1013 toont hetzelfde zwaard met dezelfde instelling (A1, 5 stukken, 5 pennen).
2. `producten/blender-splitser/voorbeeld-zwaard/beelden/zwaard-delen-1600x1200.jpg`: de 5 stukken liggend uit elkaar in bouwvolgorde.
3. `producten/blender-splitser/voorbeeld-zwaard/beelden/zwaard-bed-1600x1200.jpg`: de STL's zoals geëxporteerd, op hun snijvlak, met pengaten, gravure 2-3, 3-4, 4-5 en de 5 pennen.

## Printables
- **Categorie:** Costumes & Accessories > Props. **Licentie:** Creative Commons Attribution (zoals het testblok).
- **Tags:** cosplay, sword, prop, split, pins, connectors, large print, blender, bambu a1, fullsize
- **AI-vraag:** eerlijk ja ("AI-assisted"): het zwaard is gebouwd door een script dat een AI-agent schreef (CLAUDE.md regel 5, besluit 3 dec 15:48). Zelfde keuze als het testblok. In de tekst staat niets over AI.
- **Bestanden:** de 7 STL's los, plus `click_cuts_sword_example.blend` (Printables neemt .blend als "Other files"; GOK, anders alleen in de zip op Gumroad).

**Name:**
```
Cosplay Sword 1030 mm, Split to Fit a 256 mm Bed, with Pins and Part Numbers
```

**Summary (onder 120 tekens):**
```
A full-size 1030 mm sword in 5 parts that fit a 256 mm bed, with 5 mm pin holes and numbers on every cut face.
```

**Description:**
```
A full-size cosplay sword, 1030 mm long, cut into 5 parts that each fit a 256 mm printer bed (like the Bambu Lab A1, P1S or X1C). Every cut face has 5 mm pin holes and its part number and its neighbor engraved, for example 2-3 on part 2 where it meets part 3. Five pins are included.

Parts
- Part 1: pommel and grip
- Part 2: guard
- Parts 3, 4 and 5: the blade
- 2 round pins and 3 D-pins (round with one flat side, for the narrow blade faces where only one pin fits, so the part cannot spin)

How to put it together
Glue the parts in number order: each next part fits onto one you already have. Push a pin into each pair of holes.

Printing
The parts lie on a cut face, ready to slice. The pommel and the guard overhang, so let your slicer add supports. The blade parts are tall and thin: a brim helps.
Every printer is different: print the free fit test block first and you know which clearance fits yours: https://www.printables.com/model/1934261

How it was made
Modeled and split in Blender with Click Cuts: Bambu Lab A1, PLA, 5 mm pins, 0.20 mm clearance. The .blend file has the parts and the whole sword.

Want to split your own model for your printer, a helmet, a bust or another prop?
Click Cuts for Blender (paid add-on): LINK
```

## Gumroad (nieuw gratis product, hoofdchat maakt het aan)
- **Naam:** `Free Cosplay Sword, Split to Fit (STL + .blend)`; prijs $0+ (bedrag kiezen), bestand `click_cuts_sword_example.zip`.
- **Cover:** beeld 1 hierboven; daarna beeld 2 en 3. **Beschrijving:** dezelfde Description als hierboven, LINK met `utm_source=gumroad-zwaard`.
- **Bewust:** geen e-mail of korting erbij (een mail aan wie downloadt is een bericht onder de naam van Thijs).

Waar LINK staat (option = Standard, zelfde id als het testblok, curl 200 GEZIEN ma 7 dec 12:35):
| Plek | LINK |
|---|---|
| Printables | `https://duinhouwer8.gumroad.com/l/click-cuts?option=9PE0po3PU8LOic8gCAvr7w%3D%3D&utm_source=printables&utm_medium=voorbeeld-zwaard` |
| Gumroad gratis product | `https://duinhouwer8.gumroad.com/l/click-cuts?option=9PE0po3PU8LOic8gCAvr7w%3D%3D&utm_source=gumroad-zwaard&utm_medium=voorbeeld-zwaard` |
| README in de zip | `https://duinhouwer8.gumroad.com/l/click-cuts?option=9PE0po3PU8LOic8gCAvr7w%3D%3D&utm_source=voorbeeld-zip&utm_medium=voorbeeld-zwaard` (staat er al in) |

## Bron per zin (tekst)
| Zin | Bron |
|---|---|
| 1030 mm, 5 parts, fit 256 mm bed | `uitslag.json` (maat_mm 1030, 5 stukken groen, printer A1), `controleer_zwaard.py` |
| Bambu Lab A1, P1S, X1C hebben 256 mm | `split_joints/printers.py` r. 9 en 10: A1 256 x 256 x 256, X1 / P1 256 x 256 x 250; grootste stuk 237,1 mm, alles 206 mm hoog |
| pin holes, number and neighbor engraved, 2-3 | `winkel/docs.md` r. 85; render 3 toont 2-3, 3-4, 4-5 (GEZIEN) |
| 2 round pins, 3 D-pins, cannot spin | bestanden `pins_5mm_x2.stl`, `dpins_5mm_x3.stl`; `winkel/faq.md` r. 25 |
| glue in number order | `winkel/docs.md`, KAART 1.1.7 |
| lie on a cut face | live Gumroad-tekst "Lay parts flat ... a flat face, usually a cut face, lies on the bed" (curl GEZIEN 7 dec) |
| overhang, brim | render 3 (GEZIEN); advies, geen testclaim |
| fit test block first | live Gumroad-tekst "Print the small fit test block first" (curl GEZIEN 7 dec) |

Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
