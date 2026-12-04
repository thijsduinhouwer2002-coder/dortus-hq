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

## Ronde 2 (4 dec ±10:00 NL, Beeldmaker)
Daans kan 1, 2 en 4 uit #843: gif met bayer-dither (rustiger), stop en 135° elk 17 beeldjes stil (±1,4 s, lus nu 6,75 s), donkere rand om het getal op de boog. Blinde test tegen de snijtools (Cleave, CatPin, Split 3D Print): NIET GESLAAGD, Gemini 4,0 en 4,0, "rather than splitting and keying" (`uitslag/click-joints-pro-lus-knie-2026-12-04-0945.md`). Daarom, zoals de hoofdchat op 3 dec zei, een eerlijke set tegen gewrichten-add-ons (`sets/click-joints-pro-lus-knie-gewricht.json`: JointLab, NB Figure Joints, Cut Flex): Gemini 3,0 en 2,5, steeds "show the actual joint mechanism and cutouts". Nu op elk beeldje een rond venster met het kniescharnier zoals de add-on het snijdt, uit elkaar getrokken (`beelden/knie-scharnier.png` en `.json`, shot knie van `pro-bewijsbeeld/bron/bewijs_render.py`, Blender 5.3.0 lokaal, Pro-zip van main):

    BW_R3=1 BW_FIGUUR=mens BW_KNIE_HOEK=20 BW_KNIE_R=13 blender -b --factory-startup --python ontwerp/pro-bewijsbeeld/bron/bewijs_render.py -- /tmp/click_joints_betaald.zip <uit> b knie 48 100
    LUS_KNIE=<uit>/b-knie.png python3 bron/lus_opmaak.py <map uit release pro-lus-knie-1> <fontmap> ontwerp/click-joints/bron/icoon.svg beelden
