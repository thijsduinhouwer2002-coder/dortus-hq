# Vervangers voor de beelden met de nep-rok (za 12 dec 2026, recept-video)

Opdracht hoofdchat 12 dec: elk beeld van `commercie/concurrentie/2026-12-12-nep-rok-check.md` krijgt een vervanger met dezelfde naam, maat en verhouding. Bron: echte delen uit Pro 1.2.25 (rok met dikte in de delen), `figuur_kern.py` zonder band, label Render, geen T-pose. Plaatsen doet de hoofdchat.

Stand za 12 dec avond: Pro 1.2.25 is live (kapitein). Eerste plek (hero /click-joints/) heeft een vervanger; keuring ronde 1 nee (pose, grijze mond, blinde test), ronde 2 loopt; blinde test `organisatie/blindtest/sets/click-joints-hero-vervang-nep-rok.json`. Kleding-controle door de kapitein gevraagd. Niets hieronder plaatsen tot er "GEKEURD" staat.

Besluit hoofdchat 12 dec: alleen stills, geen nieuwe video's (Thijs). Op een videoplek komt de still als poster en gaat de video weg.

Pijplijn (alles in `commercie/filmpjes/recept/`):
1. `bouw_figuur.py <zip 1.2.25> avatar_d.glb figuur.blend` (CJ_HOOGTE 300). Let op: de ORIG-kopieën voor de kleur staan verborgen tijdens het bouwen, anders neemt Make watertight ze mee en valt de rok alsnog weg (GEZIEN 12 dec).
2. `blender -b figuur.blend --python toets_kleding.py`: moet KLEDING OK geven.
3. `proef_a.py` met `POSE=SCHEEF SHIFT_X=-0.36 AFSTAND=0.56 RX=1600 RY=900 BEELDEN=0` (bureau, snijmat, Render).
4. `opmaak_vervang.py render.png uitmap en`: zelfde naam, maat en tekst als het origineel.
Grens van de delen die zichtbaar blijft: schouders zijn kogels van ±20 graden, dus armen kunnen niet langs het lijf; twee happen van de heupscharnieren in de voorzoom.

Controle per beeld: `commercie/filmpjes/recept/toets_kleding.py` op het .blend van de render moet KLEDING OK geven. Op Pro 1.2.24 geeft hij `KLEDING ONTBREEKT [('F00_001_01_Bottoms_01_CLOTH', 0.63, 0.25)]` (GEZIEN 12 dec): de toets vangt de nep-rok.

| Plek | Oud bestand | Nieuw bestand | Kleding | Keuring |
|---|---|---|---|---|
| dortus.com/click-joints/ hero (poster van de video) | droom-poster.jpg 1280x720 (nep-rok) | `dortus-uitgaven/recept-video/vervang/droom-poster.jpg`, ook `commercie/filmpjes/recept/vervang/droom-poster.jpg` | KLEDING OK (rok 0.38 ver, was 0.63), kapitein meet nog | ronde 1 nee, ronde 2 loopt, blinde test loopt |
| dortus.com/click-joints/ og:image | og-droom-1200.jpg 1200x630 | `dortus-uitgaven/recept-video/vervang/og-droom-1200.jpg` | idem | idem |
| dortus.com/click-joints/ hero video | droom.mp4 | geen video (Thijs): poster hierboven op zijn plek, video weg | | |

Voorstel tekst bij de still (vervangt aria-label en og:image:alt van de video): "Render of a VRoid sample avatar as Click Joints Pro parts, hands on hips, standing on a cutting mat on a desk."

Oud naast nieuw: `dortus-uitgaven/recept-video/vervang/oud-nieuw-hero.jpg`. Nog te doen, in deze volgorde: winkelhoofdbeelden (Gumroad Pro 04/07, Superhive 00, itch Pro 00, BOOTH Pro 02), creators-stills en posters, figuren-2.jpg, de rest van de galerijen.
