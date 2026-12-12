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
| dortus.com/click-joints/ hero (poster van de video) | droom-poster.jpg 1280x720 (nep-rok) | `dortus-uitgaven/recept-video/vervang/droom-poster.jpg`, ook `commercie/filmpjes/recept/vervang/droom-poster.jpg` | KLEDING OK (rok 0.38 ver, was 0.63), kapitein meet nog | LIVE 12 dec (dortus-site 383a998, curl: 0x droom.mp4, og 200); blinde test GESLAAGD, Daan ja als eerlijkheidsfix |
| dortus.com/click-joints/ og:image | og-droom-1200.jpg 1200x630 | `dortus-uitgaven/recept-video/vervang/og-droom-1200.jpg` | idem | idem |
| dortus.com/click-joints/ hero video | droom.mp4 | geen video (Thijs): poster hierboven op zijn plek, video weg | | |

Voorstel tekst bij de still (vervangt aria-label en og:image:alt van de video): "Render of a VRoid sample avatar as Click Joints Pro parts, hands on hips, standing on a cutting mat on a desk."

Oud naast nieuw: `dortus-uitgaven/recept-video/vervang/oud-nieuw-hero.jpg`. Nog te doen, in deze volgorde: winkelhoofdbeelden (Gumroad Pro 04/07, Superhive 00, itch Pro 00, BOOTH Pro 02), creators-stills en posters, figuren-2.jpg, de rest van de galerijen.

## Winkelhoofdbeelden (zelfde naam en maat als in marketing/wachtrij; bron winkels: zelfde render, `opmaak_winkels.py`)
Nieuw: `commercie/filmpjes/recept/vervang/winkels/` (openbaar voor de blinde test). Oud naast nieuw: `dortus-uitgaven/recept-video/vervang/oud-nieuw-winkels.jpg`. Kleding: zelfde .blend, KLEDING OK. Blinde tests: sets `*-vervang-*` in `organisatie/blindtest/sets/`.

| Plek | Oud bestand | Nieuw bestand | Keuring |
|---|---|---|---|
| Gumroad Pro hoofdbeeld (galerij 04, 07, 14) | marketing/wachtrij/2026-12-12-eerste-16x9-en-1920x1080.jpg | vervang/winkels/2026-12-12-eerste-16x9-en-1920x1080.jpg | Daan ja (eerlijkheidsfix), blinde test GESLAAGD (Gemini 1.0) |
| Superhive Pro uitgelicht (00, 05) | 2026-12-12-eerste-2x1-en-2400x1200.jpg | vervang/winkels/2026-12-12-eerste-2x1-en-2400x1200.jpg | Daan ja (eerlijkheidsfix), blinde test GESLAAGD (Gemini 1.0) |
| itch Pro cover en galerij (00, 01, 03) | 2026-12-12-eerste-itch-cover-en-630x500.jpg, eerste-16x9-en | vervang/winkels/2026-12-12-eerste-itch-cover-en-630x500.jpg | Daan ja (eerlijkheidsfix), blinde test GESLAAGD (Gemini 1.0) |
| BOOTH Pro (02, 03) | 2026-12-12-eerste-vierkant-ja-1200x1200.jpg, eerste-16x9-ja | vervang/winkels/2026-12-12-eerste-vierkant-ja-1200x1200.jpg, eerste-16x9-ja | Daan ja (eerlijkheidsfix), blinde test GESLAAGD (Gemini 1.0) |
| itch Pro JA-cover (indien gebruikt) | 2026-12-12-eerste-itch-cover-ja-630x500.jpg | vervang/winkels/2026-12-12-eerste-itch-cover-ja-630x500.jpg | |
| Gumroad gratis (02, 03), free-vroid-figure (02) | 2026-12-12-gratis-16x9-en-1920x1080.jpg | vervang/winkels/2026-12-12-gratis-16x9-en-1920x1080.jpg | Daan ja (eerlijkheidsfix), blinde test GESLAAGD (Gemini 1.0) |
| itch gratis (02, 03) | 2026-12-12-gratis-itch-cover-en-630x500.jpg | vervang/winkels/2026-12-12-gratis-itch-cover-en-630x500.jpg | Daan ja (eerlijkheidsfix), blinde test GESLAAGD (Gemini 1.0) |
| BOOTH gratis (02) | 2026-12-12-gratis-vierkant-ja-1200x1200.jpg | vervang/winkels/2026-12-12-gratis-vierkant-ja-1200x1200.jpg | Daan ja (eerlijkheidsfix), blinde test GESLAAGD (Gemini 1.0) |
| varianten met gewrichtsbolletjes (T-pose) | eerste-*-gewrichten-* | geen vervanger (lat: geen T-pose); weghalen of een still van gewone galerijbeelden | |
| Gumroad Pro video t8ie1vjj (droomclip) | 2026-12-12-droom-16x9-en-720p.mov | geen video (Thijs): weghalen | |

## dortus.com/click-joints/creators/ (LIVE 12 dec, dortus-site a9b650c, zelf gezet)
4 clips met nep-rok weg (curl: 0 verwijzingen, mp4 404); in de plaats stills click-joints-{en,ja}-{9x16,1x1}.jpg; 16:9-stills, posters en zip (6 beelden) vervangen. Keuring: `commercie/plaatsrij/keuring-2026-12-12-vervang-nep-rok-creators.md` (Daan ja als eerlijkheidsfix). Bron: `opmaak_creators.py`.

## dortus.com home avatar/figuren-2.jpg (LIVE 12 dec, dortus-site 706193d, zelf gezet)
Rechts nu de echte delen uit 1.2.25 uit elkaar (rok met dikte, happen in de zoom zichtbaar). Keuring: `keuring-2026-12-12-vervang-nep-rok-figuren-2.md` (Daan ja als eerlijkheidsfix, 8/8/8). curl: 200, zelfde bestand als lokaal. Bron: `figuren_render.py` + `figuren_opmaak.py`.

## Gratis-winkelbeelden (gratis-*): NIET de versies uit vervang/winkels plaatsen
Kapitein mat: gratis 0.1.9 verliest de rok bij Make watertight. Vervangers met geel label "Made with Pro" / "Pro版で作成" bij de figuur: `commercie/filmpjes/recept/vervang/gratis-pro/` (zelfde namen en maten, bron `opmaak_gratis_pro.py`). Blinde tests click-joints-gratis-*-gratispro-* ingezet; Daan volgt. Hoofdkeuze (figuur zonder rok, gebouwd met gratis 0.1.9) nog open: gratis heeft geen Figure from rig, dus elk gewricht apart plaatsen; niet vandaag.

## Nog open
- MORGEN (hoofdchat 12 dec): gratis-figuur echt met 0.1.9: avatar zonder rok of eigen testfiguur, elk gewricht apart met Place joint zoals een gratis gebruiker; kliks en tijd meten (GEZIEN) voor "Free: joint by joint"; label "Made with Click Joints FREE" + Render; Daan, blinde test, plakkaart. Daarna kan "Made with Pro" van de gratis pagina's. Let op: gratis heeft geen Figure from rig (alleen gewricht.py/een_lid.py/cursor_lid.py), en Make watertight van 0.1.9 houdt dunne kleding niet.
- Gumroad-video t8ie1vjj en de gewrichten-varianten: weghalen door de hoofdchat (geen vervanger).
- Metricool-concepten 13 t/m 17 dec en de geplaatste TikTok 464376919, YouTube B2oYTvPmOfU, 3MZVuNhh-FA, aSZYpGMjmio, 1BLOss691Z8: video's, geen vervanger (Thijs); beslissing hoofdchat.
- Let op (geen nep-rok, wel verouderd): media/results/vroid-* en avatar og-2026-12 tonen de delen van Pro 1.2.21 zonder rok. Dat was toen eerlijk; sinds 1.2.25 houdt Pro de rok. Kan later vervangen worden door een render van de delen uit 1.2.25.

## VRoid-testrenders en og-beelden uit 1.2.25 (LIVE 12 dec, dortus-site 7697b85, zelf gezet)
click-joints/media/results/vroid-{front,exploded,joints}.jpg opnieuw met pro_demo.sh en Pro 1.2.25 (rok blijft, KLEDING OK); avatar/og-2026-12.jpg (ook home) en ja/avatar/og-2026-12.jpg met de nieuwe render en "1.2.25", og-URL met ?v=1225. Teksten op 13 pagina's: 1.2.25 / Blender 5.3.0, "skirt was lost" weg, heupen 0 tot 56 links en 0 tot 60 rechts; Mixamo-testfiguur blijft 1.2.21. Keuring: `keuring-2026-12-12-vroid-results-1225.md` (Daan ja). curl: alle 5 beelden gelijk aan lokaal. avatar/og.jpg en avatar/figuren.jpg worden nergens meer gebruikt (geen html verwijst ernaar).
