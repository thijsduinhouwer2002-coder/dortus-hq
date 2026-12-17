# C3: bron en controle (shorts reeks C, week 18 dec 2026)

Video: `c3.mp4`, GEZIEN 14,68 s, 1080x1920, 30 bps, stem am_michael. Versie 17 dec in de studio (zelfde scène als C7).
Titel: 0.10 or 0.30 mm? Print These 5 Test Joints Before Your VRoid Figure

| Tijd | Zin | Beeld |
|---|---|---|
| 0.00 s | Which gap does your printer need? | f3val: de VRoid-figuur op de sokkel, de strip ervoor op de snijmat; de vijf koppen vallen een voor een op hun kogel, camera gaat naar de strip |
| 1.86 s | Every printer prints a bit different. | f3wijd 0-1,5 s: strip met de benen van de figuur erachter, camera draait |
| 3.97 s | So print a fit test first. | f3wijd 1,4-2,8 s |
| 5.76 s | Five ball joints, from 0.10 to 0.30 millimeters. | f3langs: dicht langs de getallen 0.10, 0.15, 0.20, 0.25, 0.30 op de koppen |
| 10.32 s | Keep the one that turns without wobble. | f3draai: de kop 0.25 draait op zijn kogel |
| 12.66 s | Then type that number in Clearance. | k3-clearance 0,9-3,3 s: het echte veld Clearance (mm) van Pro gaat van 0.20 naar 0.25 |

Beeld: Fit test strip van Pro 1.2.30 (`werk/fit/beide.blend`, `bouw_fit.py`) en de tien STL's van printkit-d-30cm, samen in de studioscène van C7: `render_kit.py` scene fitkit met STUDIO=1 GLAD=1 (EEVEE met schaduw, sokkel op een groene snijmat, donkere wand, gladde schaduw op hoek). De koppen staan in het bestand naast hun voet (printopstelling); voor het beeld zet het script elke kop op zijn kogel: top van de kom op de top van de kogel plus de speling. Het vallen en draaien is een beweging in Blender, geen bewijs dat een print zo draait. Het slot is een schermopname van het N-paneel van Pro 1.2.30 in Blender 5.3 (`rec_clearance.py`). Montage `plan-C3-studio.json`, contactblad 4 bps `contactblad-studio.jpg`.

## Feiten en bronnen
- Knie: scharnier met eindstop op 135 graden (GEZIEN `producten/blender-gewrichten/click_joints/betaald/figuur.py`, PRESETS KNEE 135; gemeten bereik 134,96 graden op AvatarSample_D 300 mm in `commercie/filmpjes/pilot-pro/bron-controle.json`, Pro 1.2.30). Ellebogen worden in stem en tekst niet genoemd.
- Rood voorbij de grens met "+N° past limit" (GEZIEN `betaald/scharnier_boog.py` regel 146).
- Standaard Clearance 0,20 mm (GEZIEN `eigenschappen.py`, speling_mm default 0.2; ook in beeld in het paneel).
- Fit test strip: vijf gewrichten van 0,10 tot 0,30 mm, getal bovenop, plus "Fit test: hinge" (GEZIEN `betaald/testkaart.py`: SPELINGEN, UITLEG "Print all five. Use the clearance of the one that turns without wobble.").
- AvatarSample_D op 300 mm: 10 delen, 9 gewrichten, schouders en nek kogel, knieën en ellebogen scharnier, heupen scharnier 0 tot 56 en 0 tot 60 (GEZIEN `commercie/filmpjes/pilot-pro/bron-controle.json`).
- Nek: kogel, plus en min 20 graden op AvatarSample_D 300 mm (GEZIEN `pilot-pro/bron-controle.json` en het label "Neck ±20°" dat Pro zelf in beeld tekent). De kogel zit op de nek, de kom in het hoofd (GEZIEN `codex-vroid-af/vroid-neck-nieuw-kit.mp4`). "Een hoofd kantelt, knikt en draait" is uitleg, geen meting.
- Heupen op VRoid als scharnier naar voren omdat de dijen te dicht op elkaar zitten (GEZIEN `producten/blender-gewrichten/KAART.md`, #881).
- Bestandslijst met 10 STL's (GEZIEN in clip-4, demo-pro-1, `commercie/plaatsrij/2026-12-14-clips-week.md`: "10 STL's in export_nieuw").
- Algemene printkennis zonder getal ("elke printer is anders", "te strak draait niet, te los flapt") is uitleg, geen meting van ons. Niet geprint door ons; geen uitspraak dat iets klikt.

## Beeld
Alleen echte schermopnames uit Blender, geen AI-beeld:
- `commercie/filmpjes/ruw-voor-codex/d-*.mp4`: Blender 5.3, Pro 1.2.30, AvatarSample_D 300 mm (zie `../pilot-pro/voorlees.md`).
- `dortus-site/click-joints/media/clips/clip-2,3,4,5`: echte schermopnames (gekeurd 14 dec, `commercie/plaatsrij/2026-12-14-clips-week.md`); de bovenbalk met merknaam en de onderregel zijn weggesneden.
- Eigen opnames 17 dec (rood, heup, delen, botten, nek, fitpan, fitscharnier): Blender 5.3.0, Pro 1.2.30, AvatarSample_D 300 mm uit `werk/d`, script `c-bron/opname_c.py`; de knie gaat voorbij de eindstop met de echte Bend-schuif van Pro (stap 3 van het paneel).
- Fit test strip: eigen opname 17 dec, Blender 5.3.0, Pro 1.2.30 in een lege scene (`c-bron/bouw_fit.py`, `c-bron/rec_fit.py`).
Stem: Kokoro-82M v1.0, stem am_michael (besluit 8 dec), alleen stem, geen muziek. Montage: `c-bron/maak_c.py` met `c-bron/plan-<n>.json`.

