#!/usr/bin/env python3
"""Schrijft bron.md per Short uit plan, tijdlijn en vaste feiten (reeks C, week 18 dec 2026)."""
import json, subprocess, sys
from pathlib import Path
HIER = Path(__file__).resolve().parent.parent
WERK = Path("C:/Users/thijs/dortus-lokaal/week-1218")
FEITEN = """## Feiten en bronnen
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
"""
for n in sys.argv[1:]:
    m = HIER / n
    tl = json.loads((WERK / f"werk-{n}" / "tijdlijn.json").read_text())
    mp4 = next(m.glob("*.mp4"), None) or next((WERK / n).glob("*.mp4"))
    d = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(mp4)],
                       capture_output=True, text=True).stdout.strip()
    regels = [f"# {n}: bron en controle (shorts reeks C, week 18 dec 2026)", "",
              f"Video: `{mp4.name}`, GEZIEN {float(d):.2f} s, 1080x1920, 30 bps, stem {tl['stem'].get('stemnaam')}.",
              f"Titel: {(m / 'yt.txt').read_text(encoding='utf-8').splitlines()[0]}", "",
              "| Tijd | Zin | Beeld |", "|---|---|---|"]
    for s in tl["stukken"]:
        regels.append(f"| {s['start']:.2f} s | {s['zin']} | {Path(s['bron']).name} {s['van']}-{s['tot']} s |")
    regels += ["", FEITEN]
    (m / "bron.md").write_text("\n".join(regels) + "\n", encoding="utf-8")
    print(n, d)
