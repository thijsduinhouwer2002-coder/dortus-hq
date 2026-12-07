#!/usr/bin/env python3
"""Plan voor de Short (#1012, Regisseur 7 dec 2026): per zin van de stem (tijden.json van tijden.py) de stukken uit de
echte opname (film.json delen van cuts_prop.py) met 9:16 uitsneden, plus grote ondertitels per paar woorden.
Uitsneden boven het paneel volgen de echte muis op het klikmoment (muis.txt), dus het plan past op elke opname.
    python3 maak_plan.py <opnamemap> <tijden.json> <plan.json>"""
import json
import sys
from pathlib import Path

FPS = 30
CW = 607   # breedste 9:16 uitsnede uit 1920x1080 (1080 * 9 / 16)

# per zin: stukken (deel, start ten opzichte van het deel, aandeel van de zin, soort uitsnede)
#   soort "3d": midden van de weergave; "muis": rond de echte muis op het moment van het deel; "muis_vast": idem, vaste plek
ZINNEN = {
    1: [("start", 0.2, 1.0, "3d", 1.0)],
    2: [("knop Bambu Lab A1 mini", -0.35, 0.42, "muis", 0.9), ("knop Split to fit", -1.1, 0.58, "muis", 0.9)],
    3: [("uitslag", -0.2, 0.36, "muis", 0.85), ("delen", 0.0, 0.64, "3d", 1.0)],
    # zin 4: ingezoomd op het snijvlak (pengat en nummer zitten linksonder in de weergave, proef Actions 7 dec 12:40)
    4: [("vlak dichtbij", -0.5, 0.62, "punt", 0.7, (560, 570)), ("pennen", 0.4, 0.38, "3d", 1.0)],
    # zin 5: kleinere uitsnede, anders zakt het vinkje Exploded view (onderaan het scherm) achter de ondertitel
    5: [("knop Exploded view", -0.7, 0.4, "muis", 0.6), ("uit elkaar", 0.2, 0.6, "3d", 1.0)],
    6: [("knop Make fit test", -0.6, 0.35, "muis", 0.9), ("proef dichtbij", -0.3, 0.65, "3d", 1.0)],
    7: [("knop Export parts", -0.7, 0.45, "muis", 0.9), ("geexporteerd", 0.1, 0.55, "muis", 0.9)],
    8: [("eind", 0.1, 1.0, "3d", 1.0)],
}


def muis_op(muis, t):
    k = int(round(t * FPS))
    while k not in muis and k > 0:
        k -= 1
    return muis.get(k, (960, 540))


def woorden_groepen(tekst, max_tekens=16):
    groepen, nu = [], []
    for w in tekst.split():
        if nu and (len(" ".join(nu + [w])) > max_tekens or nu[-1].endswith((",", ":", "?"))):
            groepen.append(nu)
            nu = []
        nu.append(w)
    if nu:
        groepen.append(nu)
    return [" ".join(g) for g in groepen]


def main():
    opn, tijden_pad, uit = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    film = json.loads((opn / "film.json").read_text())
    d = film["delen"]
    muis = {}
    for regel in (opn / "muis.txt").read_text().split("\n"):
        p = regel.split()
        if len(p) == 3:
            muis[int(round(float(p[0]) * FPS))] = (int(p[1]), int(p[2]))
    wx, wy, ww, wh = film["metingen"]["weergave"]
    tijden = json.loads(tijden_pad.read_text())
    zinnen = tijden["zinnen"]
    stukken, subs = [], []
    for i, z in enumerate(zinnen):
        van = 0.0 if i == 0 else (zinnen[i - 1]["eind"] + z["begin"]) / 2
        tot = tijden["lengte"] if i == len(zinnen) - 1 else (z["eind"] + zinnen[i + 1]["begin"]) / 2
        t = van
        for j, (deel, plus, aandeel, soort, schaal, *punt) in enumerate(ZINNEN[z["nr"]]):
            eind = tot if j == len(ZINNEN[z["nr"]]) - 1 else t + (tot - van) * aandeel
            if deel not in d:
                raise SystemExit(f"deel ontbreekt in film.json: {deel}")
            duur = eind - t
            w = int(CW * schaal)
            if soort == "3d":
                px = film["metingen"].get("paneel", [wx + ww])[0]
                # vóór N is de weergave het hele vak (hamer op het midden ervan), daarna loopt hij tot het paneel
                cx = wx + ww // 2 if d[deel] < d.get("toets N", 0) else (wx + px) // 2
                cy = wy + wh // 2
                zoom = [[0, cx, cy, w], [round(duur, 3), cx, cy, int(w * 0.94)]]
            elif soort == "punt":   # vaste plek in de weergave
                cx, cy = punt[0]
                zoom = [[0, cx, cy, w], [round(duur, 3), cx, cy, int(w * 0.94)]]
            else:
                mx, my = muis_op(muis, d[deel] + plus + min(duur * 0.7, 1.0))
                zoom = [[0, mx - 60, my + 120, w]]
            stukken.append({"naam": f"zin {z['nr']}: {deel}", "van": deel, "van_plus": plus, "film_tot": round(eind, 3),
                            "zoom": zoom})
            t = eind
        groepen = woorden_groepen(z["tekst"])
        tekens = sum(len(g) for g in groepen)
        tz = z["begin"]
        for k, g in enumerate(groepen):
            dt = (z["eind"] - z["begin"]) * len(g) / tekens
            sub = {"van": round(tz, 3), "tot": round(tz + dt if k < len(groepen) - 1 else max(z["eind"], tz + dt) + 0.15, 3),
                   "regels": [g.upper()], "g": 96, "y": 1430}
            if i == 0:   # hook: vanaf het eerste beeld, groot en geel, twee regels
                sub = {"van": 0.0, "tot": round(z["eind"] + 0.15, 3), "regels": ["PROP TOO BIG", "FOR YOUR PRINTER?"],
                       "g": 104, "y": 560, "geel": [0]}
                subs.append(sub)
                break
            subs.append(sub)
            tz += dt
    plan = {"uitleg": "Regisseur 68 (#1012): gemaakt door maak_plan.py uit film.json, muis.txt en tijden.json.",
            "pijl_schaal": 2.0, "stukken": stukken, "ondertitels": subs}
    uit.write_text(json.dumps(plan, indent=1, ensure_ascii=False))
    print(f"plan: {len(stukken)} stukken, {len(subs)} ondertitels, {tijden['lengte']:.1f} s")


if __name__ == "__main__":
    main()
