# C7: bron en controle (shorts reeks C, week 18 dec 2026)

Video: `c7.mp4`, GEZIEN 14,02 s, 1080x1920, 30 bps, stem am_michael.
Titel: Her Skeleton Decided Where to Cut This 30 cm Figure, in Blender

| Tijd | Zin | Beeld |
|---|---|---|
| 0.00 s | The bones decide where to cut. | s6-botten 0,0-1,75 s: figuur op de sokkel, delen schuiven uit elkaar |
| 1.88 s | Your avatar already has a skeleton. | s6-botten 1,9-3,88 s: 1,4 s alleen het skelet van de rig (camera draait), dan de figuur terug |
| 4.29 s | Each big bend in the rig becomes a joint. | s6-botten 3,9-6,6 s: delen komen één voor één los, witte knopen op de gewrichten |
| 6.95 s | The joints go where the bones bend. | s6-botten 6,6-8,5 s: camera naar de schouder |
| 8.93 s | A ball at the shoulder. | c-werk/s3-schouder.mp4 0,3-2,0 s: de Blender-stap (viewport) |
| 10.34 s | A hinge at the knee. | s6-knie 0-2,1 s: in de studio buigt de echte scheen van de kit om de knie, groot 0–135° bovenin |
| 11.73 s | Ten parts, cut right at the bones. | s7-delen 0-3,5 s: tien delen ver uit elkaar, "10 PARTS" onder de sokkel |

Vijfde versie (17 dec, besluit Codex): herbruikbare studioscène, `c-bron/render_kit.py` met STUDIO=1 (EEVEE met schaduw, drie vlaklampen, sokkel op een groene snijmat met raster van 10 en 50 mm, donkere wand). De tien STL's uit release printkit-d-30cm; het skelet uit de VRoid-rig van `werk/d-figuur.blend` (RIG_BLEND), getekend van bot naar bot. Scène als bestand: `dortus-lokaal/week-1218/c35/studio-kit.blend` (BEWAAR=pad). Montage `c-bron/plan-C7-studio2.json` (zesde versie: knie in de studio, figuur groter, hoofd onder de hookkop). Contactblad 4 bps: `contactblad-studio.jpg`. De kleuren en de sokkel zitten niet in de printbestanden.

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
C7 (17 dec, tweede versie): huisstijl van de hoofdchat, `opname_c.py` met STIJL=1: per deel een filamentkleur (Solid met matcap basic_side), donkere gradiënt, sokkel, geen Blender-UI; de labels tekent Pro zelf.
Alleen echte schermopnames uit Blender, geen AI-beeld:
- `commercie/filmpjes/ruw-voor-codex/d-*.mp4`: Blender 5.3, Pro 1.2.30, AvatarSample_D 300 mm (zie `../pilot-pro/voorlees.md`).
- `dortus-site/click-joints/media/clips/clip-2,3,4,5`: echte schermopnames (gekeurd 14 dec, `commercie/plaatsrij/2026-12-14-clips-week.md`); de bovenbalk met merknaam en de onderregel zijn weggesneden.
- Eigen opnames 17 dec (rood, heup, delen, botten, nek, fitpan, fitscharnier): Blender 5.3.0, Pro 1.2.30, AvatarSample_D 300 mm uit `werk/d`, script `c-bron/opname_c.py`; de knie gaat voorbij de eindstop met de echte Bend-schuif van Pro (stap 3 van het paneel).
- Fit test strip: eigen opname 17 dec, Blender 5.3.0, Pro 1.2.30 in een lege scene (`c-bron/bouw_fit.py`, `c-bron/rec_fit.py`).
Stem: Kokoro-82M v1.0, stem am_michael (besluit 8 dec), alleen stem, geen muziek. Montage: `c-bron/maak_c.py` met `c-bron/plan-<n>.json`.

