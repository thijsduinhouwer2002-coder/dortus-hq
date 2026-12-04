# Galerijbeeld Click Cuts: naad van dichtbij (#861, Beeldmaker, 4 dec 2026)

Waarom: galerijbeeld 1 in de winkels (`ontwerp/cuts-galerij/beelden/nummer-paard-*`) laat het nummer 5-9 bijna onleesbaar zien en noemt 48 pennen; de add-on maakt nu op hetzelfde paard 51 pennen (GEZIEN `ontwerp/cuts-lus-splits/beelden/splits-lus.json`). Dit beeld vervangt het, met het nummer groot en leesbaar (kan-punt 2 van Daan in #855, ook gevraagd door Gemini).

## Beelden
| Bestand | Wat |
|---|---|
| `beelden/naad-1920x1080.jpg` | Gumroad (en itch.io). |
| `beelden/naad-2400x1200.jpg` | Superhive, zelfde inhoud breder. |
| `beelden/naad.json` | wat de add-on meldde: 3 gaten tussen stuk 9 en 12, pen 5 mm, gat 5,4 mm (speling 0,2 mm per kant), gat 6,3 mm diep, nummer 9-12 van 8 mm hoog en 0,6 mm diep (GEZIEN). |

Titel "Every part knows where it goes." met: Split to fit adds pins and pin holes to every cut and engraves a part number on each cut face. Cijfers: 5 mm pins, 0.20 mm clearance; 9-12 on part 9 meets 12-9 on part 12 (beide nummers staan zo in de add-on).

## Hoe gemaakt (alles echt)
- Model: Horse Statue 01 van Poly Haven, [polyhaven.com/a/horse_statue_01](https://polyhaven.com/a/horse_statue_01), licentie CC0. Geen AI-beeld.
- Snijden: de echte knop Split to fit van Click Cuts (zip van main via `producten/blender-splitser/e2e/maak_zip.sh`, Bambu Lab A1), via de functies van `ontwerp/cuts-hoofdbeeld/bron/hoofdbeeld.py`. Kleuren per stuk van de add-on. Nummers en gaten zijn geometrie van de add-on (Engrave numbers staat standaard aan).
- Alleen voor het beeld: stuk 9 en 12 samen 50 graden om de hoogte-as gedraaid, stuk 12 90 mm opgetild langs de snede, de pennen half in de gaten van stuk 9 (het gat is half de pen plus 0,3 mm diep). Snijvlakken plat geschaduwd (Smooth by Angle 30 graden).
- Render: Blender 5.3.0 lokaal, Cycles 80 samples: `NAAD_A=9 NAAD_B=12 NAAD_ROT_Z=-50 NAAD_DRAAI=-0.5 NAAD_KANTEL=1.4 NAAD_OP=90 NAAD_LENS=100 NAAD_X0=0.55 NAAD_X1=0.88 NAAD_Y0=0.2 NAAD_Y1=0.8 blender -b --factory-startup --python bron/naad_render.py -- click_cuts.zip horse_statue_01 naad.png 80 100`. Render, geen foto van een print.
- Opmaak: `python3 bron/naad_opmaak.py naad.png <fontmap> producten/blender-splitser/merk/icoon.svg beelden s100.png` (s100.png/json: het paard in 12 stukken uit release cuts-lus-splits-1). Letters Bricolage Grotesque en Inter (OFL, google/fonts).

Blinde test: `organisatie/blindtest/sets/click-cuts-galerij-naad.json`, tegen de galerijbeelden van Cleave, Split 3D Print en SnapSplit (zelfde concurrenten als nummer-paard).

## Uitslag ronde 1 (4 dec ±16:05 NL)
`organisatie/blindtest/uitslag/click-cuts-galerij-naad-2026-12-04-1604.md`, rechter gemini-3.5-flash: **GESLAAGD**, plek 1,0 in beide rondes ("auto-engraved matching part numbers combined with specified pin clearances"). Het oude `nummer-paard` haalde 2,0 bij Gemini tegen dezelfde concurrenten. Wensen van Gemini voor later: schermbeeld van het paneel (bestaat al als galerijbeeld `paneel`), andere verbinders (magneten en D-pennen bestaan al als galerijbeeld).
