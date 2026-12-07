#!/usr/bin/env python3
"""Plan voor de kitdienst-Short (#1021, Regisseur 7 dec 2026): per zin van de stem (tijden.json van tijden.py) stukken
uit de echte staande opname van regisseur-67/neem_op.sh (film.json delen, min start.txt) of een kaart (kaarten.py),
met zoom [t, cx, cy, breedte] in pixels van de opname (1080x1920) en grote ondertitels per paar woorden.
    python3 maak_plan.py <tijden.json> <kaartenmap> <plan.json>"""
import json
import sys
from pathlib import Path

# per zin: lijst van (deel of kaart, start t.o.v. het deel, aandeel van de zin, zoom)
ZINNEN = {
    1: [("eind_weergave", -0.4, 1.0, [[0, 520, 1000, 760], [9, 520, 1000, 640]])],
    2: [("start", 0.0, 1.0, [[0, 540, 960, 1080], [9, 540, 900, 860]])],
    3: [("knop", -1.0, 0.5, [[0, 540, 960, 1080], [1.0, 860, 300, 560]]),
        ("expl", -0.1, 0.5, [[0, 450, 1000, 760], [5, 450, 1000, 700]])],
    4: [("expl_eind", 0.0, 0.4, [[0, 520, 1000, 1000], [1.2, 860, 1450, 420]]),
        ("knie", 1.6, 0.6, [[0, 420, 1100, 900], [0.8, 380, 1080, 640]])],
    5: [("kaart:delen.jpg", 0, 1.0, [1.0, 1.06])],
    6: [("kaart:fittest.jpg", 0, 1.0, [1.0, 1.08])],
    7: [("kaart:uitelkaar.jpg", 0, 1.0, [1.0, 1.06])],
    8: [("kaart:eind.jpg", 0, 1.0, [1.0, 1.04])],
}
HOOK = {"regels": ["YOUR VRCHAT AVATAR", "AS A FIGURE,", "BUT NO BLENDER?"], "g": 84, "y": 270, "geel": [2]}


def groepen(tekst, max_tekens=16):
    uit, nu = [], []
    for w in tekst.split():
        if nu and (len(" ".join(nu + [w])) > max_tekens or nu[-1].endswith((",", ":", "?", "."))):
            uit.append(nu)
            nu = []
        nu.append(w)
    if nu:
        uit.append(nu)
    return [" ".join(g) for g in uit]


def main():
    tijden, kaarten, uit = json.loads(Path(sys.argv[1]).read_text()), Path(sys.argv[2]).resolve(), Path(sys.argv[3])
    zinnen = tijden["zinnen"]
    stukken, subs = [], []
    for i, z in enumerate(zinnen):
        van = 0.0 if i == 0 else (zinnen[i - 1]["eind"] + z["begin"]) / 2
        tot = tijden["lengte"] if i == len(zinnen) - 1 else (z["eind"] + zinnen[i + 1]["begin"]) / 2
        t = van
        delen = ZINNEN[z["nr"]]
        for j, (deel, plus, aandeel, zoom) in enumerate(delen):
            eind = tot if j == len(delen) - 1 else t + (tot - van) * aandeel
            if deel.startswith("kaart:"):
                stukken.append({"naam": f"zin {z['nr']}: {deel}", "beeld": str(kaarten / deel[6:]), "kenburns": zoom,
                                "film_tot": round(eind, 3)})
            else:
                stukken.append({"naam": f"zin {z['nr']}: {deel}", "van": deel, "van_plus": plus,
                                "film_tot": round(eind, 3), "zoom": zoom})
            t = eind
        if i == 0:
            subs.append(dict(HOOK, van=0.0, tot=round(z["eind"] + 0.15, 3)))
            continue
        gs = groepen(z["tekst"])
        tekens = sum(len(g) for g in gs)
        tz = z["begin"]
        for k, g in enumerate(gs):
            dt = (z["eind"] - z["begin"]) * len(g) / tekens
            subs.append({"van": round(tz, 3), "tot": round(tz + dt if k < len(gs) - 1 else z["eind"] + 0.15, 3),
                         "regels": [g.upper()], "g": 92, "y": 1480})
            tz += dt
    plan = {"uitleg": "Regisseur 69 (#1021): gemaakt door maak_plan.py uit tijden.json.", "pijl_schaal": 1.6,
            "stukken": stukken, "ondertitels": subs}
    uit.write_text(json.dumps(plan, indent=1, ensure_ascii=False))
    print(f"plan: {len(stukken)} stukken, {len(subs)} ondertitels, {tijden['lengte']:.1f} s")


if __name__ == "__main__":
    main()
