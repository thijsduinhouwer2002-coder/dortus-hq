# M54 · Gratis hond als printbestand, trechter naar Click Joints · wo 23 dec 2026 · CONCEPT, niet gekeurd, niets geplaatst

**EERST THIJS VRAGEN:** Printables en Thangs hebben een AI-vraag of AI-vinkje in het formulier (GEZIEN in `geplaatst.md`, 27 nov en 11 dec). Regel in CLAUDE.md: eerlijk ja, en dan staat er een AI-icoon op het beeld. Thijs wil AI nergens vermeld. Wil Thijs geen ja op dat vinkje, dan plaatsen we de hond daar niet; nee invullen kan niet.

## Uitslag: NEE, nu niet plaatsen. Het levert bijna geen bezoek op.
Wel doen als de Short het vraagt: **minstens 3 kijkers vragen om het bestand** (grens is een GOK). Het pakket hieronder ligt daarvoor klaar.
**Onze eigen modellen op Printables** (GEZIEN, api.printables.com met curl, 23 dec 08:44)
| Model | Online sinds | Downloads | Likes | Weergaven* |
|---|---|---|---|---|
| Dummy 13 joints | 3 dec | 20 | 6 | 116 |
| VRoid-kit D | 6 dec | 8 | 0 | 72 |
| VRoid G / gratis add-on | 14 dec / 27 nov | 5 / 5 | 0 / 0 | 33 / 25 |
| Pasproef kogels | 25 nov | 3 | 0 | 32 |
| Zwaard / pinproef | 7 dec / 29 nov | 2 / 2 | 0 / 0 | 12 / 14 |
| **Alle 7** | | **45** | **6** | **304** |

- **Kliks naar ons:** geen enkel bezoek aan dortus.com met bron Printables of Thingiverse sinds 10 dec, van Thangs 2 (GEZIEN, `meters/bronnen.csv`). Gumroad: 1 bezoek van Printables, 17 t/m 21 dec (GEZIEN, `meters/winkels-2026-12-22.md`). Kliks naar extensions.blender.org kunnen wij niet zien.
- **Thingiverse, Thangs, MakerWorld:** niet gekeken, gewone curl krijgt 403. Downloads daar alleen in Chrome te lezen.

**Beweegbare dieren van anderen op Printables** (GEZIEN, 16 zoekwoorden, ruwe keuze op naam)
| Groep | Aantal | Downloads: kwart / midden / driekwart | Weergaven*, midden |
|---|---|---|---|
| Alle makers, alle jaren | 485 | 52 / 190 / 653 | 671 |
| Kleine makers (tot 25 volgers), alle jaren | 231 | 29 / 105 / 325 | 424 |
| Kleine makers, sinds 24 okt 2026 | 28 | 1 / **2** / 8 | 12 |

- 22 van die 28 nieuwe modellen kregen minder dan 10 downloads. Uitschieters: een kat (98) en een kerst-teckel (76), allebei met een duidelijk thema. Het dichtst bij onze hond, "dog action figure" van 9 dec: 4 en 1 downloads. De grote aantallen gaan naar print-in-place; onze hond heeft 10 losse delen.
- **Verwachting (GOK):** 5 tot 20 downloads in een maand en hooguit 1 bezoek aan onze site.
- *Het veld heet `displayCount`; dat het paginaweergaven zijn, is een GOK.
## Pakket, alleen gebruiken na de 3 vragen
**Naam:** `Poseable Dog: 9 Joints, 10 Parts, Articulated Figure` (Thangs, hooguit 50 tekens: `Poseable Dog, 9 Joints, Articulated Figure`)
**Samenvatting:** `A dog that lifts a paw, bends its legs and tilts its head. Cute or creepy? You decide. 10 parts, 9 joints.`
**Tags:** dog, puppy, animal, pet, articulated, poseable, figure, toy, balljoint, hinge. **Categorie:** Action Figures & Statues. **Licentie:** CC BY 4.0 (eigen ontwerp). **Soort:** origineel, geen remix.
```
Lift a paw, tilt the head, strike a pose. Cute or creepy? Tell us in the comments. 10 parts, 9 joints, about 172 mm tall and 189 mm long.
- Neck, shoulders and hips: ball joints, up to 20 degrees each way
- Front and back knees: hinges, up to 120 degrees
- The tail is fixed

Our printing advice: 0.2 mm layers, supports on, and print the fit test first, because every printer is different. If a joint feels too tight, don't force it: a part can break. The neck has the thinnest socket wall, about 1.8 mm.

We did not print this dog ourselves; if you do, we'd love to see a make. The pictures are 3D renders.

Want joints like these in your own model? Click Joints is our add-on for Blender. The free version places ball and pin joints one at a time; the hinges with end stops are in Pro: https://dortus.com/click-joints/?utm_source=printables-hond&utm_medium=free-model&utm_campaign=cute-creepy
```
**Link:** per plek een eigen bron: `printables-hond`, `thangs-hond`. Printables-link met curl 200 (GEZIEN). Maten en gewrichten: `hond.log` en M18 (GEZIEN). **Zin over printen:** "We did not print ... we'd love to see a make" staat al gekeurd bij de VRoid-kit.

| Plek | Regels over reclame en links | Besluit |
|---|---|---|
| Printables | Voorwaarden geven 403, niet gelezen. Eigen modellen met een link onderaan staan er sinds 25 nov | eerste keus, een link onderaan |
| Thangs | Echte foto "whenever possible", geen eis (GEZIEN 11 dec). Regel over links onbekend, eerst in Chrome lezen | tweede keus |
| Thingiverse | Weigert door AI gemaakte modellen (DERDEN, all3dp, `geplaatst.md` 3 dec) | niet doen |
| MakerWorld | Minstens 3 foto's van een echte print; "advertising or marketing content" verboden (GEZIEN, wiki.bambulab.com) | niet doen |

**Beelden die nog moeten komen** (hond in een kleur, zonder merknaam): 1. hoofdbeeld 4:3, poot omhoog en kop scheef; 2. de 10 delen los naast elkaar; 3. knie dichtbij, gestrekt en gebogen. `renders/paneel-hond.png` (staand, delen uit elkaar) kan als vierde.
**Nog nodig voor plaatsen:** a) STL's via het script, uitslag GOED; b) een pasproef met kogels van 10,5 mm. Niet zomaar de strip van 25 nov linken: op 15 dec werd de komopening 98% in plaats van 85%, kijk eerst of die strip mee is veranderd; c) slicer-controle; d) keuring en blinde test van het hoofdbeeld.
## Script: `m54-gratishond-2312.py` (ernaast, niet in Blender gedraaid)
`blender -b --factory-startup C:/Users/thijs/Projects/dortus-uitgaven/winkelset-2212/figuren/hond.blend --python <pad>/m54-gratishond-2312.py -- <lege map>`
Schrijft 10 STL's, print per deel maat en volume, en zegt FOUT bij open randen, losse stukken, omgekeerde vlakken, een ontbrekend deel of een hond die niet 51,5 x 189,2 x 172,5 mm is. De keuring is buiten Blender getest met nagemaakte STL's: 1 goede en 5 foute sets, alle 6 juist beoordeeld (GEZIEN). `--keur <map>` keurt zonder Blender.
