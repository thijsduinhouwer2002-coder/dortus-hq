# C5: bron en controle (shorts reeks C, week 18 dec 2026)

Video: `c5.mp4`, GEZIEN 16.17 s, 1080x1920, 30 bps, stem am_michael.
Titel: Her Neck Can't Be a Hinge: the Ball Joint on This 30 cm VRoid Figure, in Blender

| Tijd | Zin | Beeld |
|---|---|---|
| 0.00 s | A neck can't be a hinge. | nek.mp4 0.3-1.8 s |
| 1.48 s | A head tilts, nods and turns. | nek.mp4 1.5-3.5 s |
| 3.75 s | So the neck gets a ball joint. | nek.mp4 2.5-4.5 s |
| 5.57 s | On this figure, 20 degrees each way. | nek.mp4 0.0-2.0 s |
| 8.15 s | The ball sits on top of the neck. | vroid-neck-nieuw-kit.mp4 5.0-7.0 s |
| 10.11 s | The socket is inside the head. | vroid-neck-nieuw-kit.mp4 7.0-9.4 s |
| 12.03 s | Put it back, and she can look around. | vroid-neck-nieuw-kit.mp4 9.43-11.4 s |
| 14.02 s | Ball for the neck, hinge for the knee. | clip-2-knee-stop.mp4 6.6-9.0 s |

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

