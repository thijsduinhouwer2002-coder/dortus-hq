# Lus Click Joints Pro: knie buigt tot de stop (#841, Beeldmaker, 4 dec 2026)

Waarom: de lat van Pro vraagt "een korte lus van een knie die stopt" (`organisatie/lat/click-joints-pro.md`, punt 3 onder de winkelpagina). FLIP Fluids heeft 13 lussen op de winkelpagina, Split 3D Print 7 gif of film in de tekst, wij nul.

## Beelden
| Bestand | Wat |
|---|---|
| `beelden/knie-lus.gif` | 960x540, 67 beeldjes op 12 per seconde, 5,6 s, ±0,9 MB, eindeloos. Voor de tekst op Superhive en Gumroad. |
| `beelden/knie-lus.mp4` | 1920x1080, zelfde lus, H.264. |
| `beelden/knie-stop-1920x1080.jpg` | stilstaand: knie op de stop (blinde test). |
| `beelden/knie-voorbij-1920x1080.jpg` | stilstaand: 15° voorbij de stop, onderbeen rood (blinde test). |
| `beelden/knie-lus.json` | hoeken per beeldje zoals de add-on ze meldde, stop 120° (119,96 gemeten), 10 delen, 9 gewrichten (GEZIEN). |

Titel "Every hinge knows its stop." met één regel: Figure from rig meet hoe ver elke knie en elleboog buigt; buig je verder dan de stop, dan kleurt de add-on het deel rood.

## Hoe gemaakt (alles echt)
- Figuur: het aangeklede MakeHuman-figuur (CC0 1.0, `commercie/filmpjes/studio/modellen/makehuman-base-LICENTIE.md`), zelfde als het goedgekeurde bewijsbeeld r6.
- Gewrichten: de echte knop Figure from rig van Click Joints Pro 1.2.12 (zip van main). Linkerknie met de Bend-schuif van de add-on (`cj_scharnier_pose`), 0° tot 135° in stappen van 7,5°, plus 119,9° (de add-on kleurt 120,0° al rood, want de gemeten stop is 119,96°). Rood voorbij de stop is het materiaal dat de add-on zelf zet, niet bijgekleurd.
- Eén camera voor alle beeldjes: het beeldje op 120° zet camera, vloer en buigvlak van de boog (`camera.json`), de rest leest die in.
- Render: Blender 5.3.0, Cycles 48 samples, in `.github/workflows/pro-lus-knie.yml`, release `pro-lus-knie-1`. Renders, geen foto van een print, geen AI-beeld.
- Opmaak, gif en mp4: `python3 bron/lus_opmaak.py <map met kNNNN-heel.png/json uit de release> <fontmap met Bricolage.ttf en Inter.ttf> ontwerp/click-joints/bron/icoon.svg beelden`.

Blinde test: set `organisatie/blindtest/sets/click-joints-pro-lus-knie.json` (Cleave, CatPin, Split 3D Print, zelfde als de eerdere Pro-galerijbeelden).
