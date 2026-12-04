# Lus Click Cuts: paard valt uit in stukken die passen (#853, Beeldmaker, 4 dec 2026)

Waarom: weekdoel Click Cuts is de eerste betaalde verkoop. De lat (`organisatie/lat/click-cuts.md`, regel Galerij) zegt: Cleave 3 YouTube-films, Split 3D Print veel beelden per functie; wij nul lussen. De lus van Pro (#841) haalde plek 1 in de eerlijke set; deze doet hetzelfde voor Click Cuts: in een paar tellen zie je wat de ene klik doet.

## Beelden
| Bestand | Wat |
|---|---|
| `beelden/splits-lus.gif` | 960x540, 12 beeldjes per seconde, eindeloos. Voor de tekst op Superhive en Gumroad. |
| `beelden/splits-lus.mp4` | 1920x1080, zelfde lus, H.264. |
| `beelden/splits-heel-1920x1080.jpg` | eerste beeld: paard heel en grijs naast het gouden bouwvolume (blinde test). |
| `beelden/splits-uit-1920x1080.jpg` | stilstaand: de stukken het verst uit elkaar, met pennen (blinde test). |
| `beelden/splits-lus.json` | stukken, pennen, grootste stuk en status per stuk zoals de add-on ze meldde (GEZIEN). |

Titel "Too big to print? One click." (haak van het geslaagde Gumroad-vierkant) met één regel: Split to fit cuts your model into parts that fit your printer bed, with pins, holes and part numbers added for you.

## Hoe gemaakt (alles echt)
- Model: Horse Statue 01 van Poly Haven, [polyhaven.com/a/horse_statue_01](https://polyhaven.com/a/horse_statue_01), licentie CC0 ([polyhaven.com/license](https://polyhaven.com/license)). Zelfde paard als het hoofdbeeld. Geen AI-beeld.
- Snijden: de echte knop Split to fit van Click Cuts (zip van main, Bambu Lab A1, bed 256 mm), via de functies van `ontwerp/cuts-hoofdbeeld/bron/hoofdbeeld.py`. Kleuren per stuk zijn die van de add-on. Alleen voor het beeld: de stukken schuiven uit elkaar (tot 0,42 van de afstand tot het midden, zoals het hoofdbeeld) en elke pen staat halverwege zijn gatenpaar.
- Eén camera voor alle beeldjes: berekend op de verste stand, in elke job gelijk.
- Render: Blender 5.3.0, Cycles 48 samples, in `.github/workflows/cuts-lus-splits.yml`, release `cuts-lus-splits-1`. Renders, geen foto van een print.
- Opmaak, gif en mp4: `python3 bron/lus_opmaak.py <map met sNNN.png/json uit de release> <fontmap met Bricolage.ttf en Inter.ttf> producten/blender-splitser/merk/icoon.svg beelden`. Letters: Bricolage Grotesque en Inter (OFL, google/fonts).

Blinde test: set `organisatie/blindtest/sets/click-cuts-lus-splits.json` tegen de hoofdbeelden van Cleave, Split 3D Print en SnapSplit.

## Uitslag ronde 1 (4 dec ±13:00 NL)
`organisatie/blindtest/uitslag/click-cuts-lus-splits-2026-12-04-1256.md`, rechter gemini-3.5-flash:
- Uit elkaar (`splits-uit-1920x1080.jpg`): **GESLAAGD**, plek 1,0 in beide rondes ("directly solves the bed-size problem by displaying the printer bounding box and automatically calculating parts and pins").
- Heel (`splits-heel-1920x1080.jpg`): NIET GESLAAGD, plek 2,5 ("fails to show the actual model cut into pieces").

Daarom begint de lus nu op het beeld uit elkaar (regel 9: het eerste beeld van een film moet geslaagd zijn), dan in elkaar, heel en grijs, klik, weer uit elkaar. Het eerste beeldje van de gif is `splits-uit` (GEZIEN, vergeleken). Het hele paard staat nooit los als beeld in de winkel. Alleen `bron/lus_opmaak.py` opnieuw gedraaid, renders gelijk.
