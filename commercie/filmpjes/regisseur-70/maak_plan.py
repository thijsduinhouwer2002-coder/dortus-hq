#!/usr/bin/env python3
"""Plan voor de Short knip-webtool (#1060, Regisseur ma 7 dec 2026): per zin van de stem (tijden.json van tijden.py)
de stukken uit de echte opname (film.json delen van webtool_opname.py) met 9:16 uitsneden, plus grote ondertitels.
Gebouwd op regisseur-68/maak_plan.py.
    python3 maak_plan.py <opnamemap> <tijden.json> <plan.json>"""
import json
import sys
from pathlib import Path

FPS = 30
CW = 607   # breedste 9:16 uitsnede uit 1920x1080
SUB_Y = 1600

# per zin: (deel, start ten opzichte van het deel, aandeel van de zin, soort uitsnede, schaal[, punt])
#   "3d": de 3D-weergave (zwaard staand in beeld); "muis": rond de echte muis; "punt": vaste plek (dx, dy vanaf het
#   midden van de weergave)
ZINNEN = {
    1: [("delen", 0.5, 1.0, "3d", 0.62)],
    2: [("knop voorbeeld", -0.8, 0.55, "muis", 0.8), ("model geladen", 0.1, 0.45, "muis", 0.8)],
    3: [("printerlijst", -0.2, 0.6, "lijst", 0.95), ("knop Split", -0.7, 0.4, "muis", 0.8)],
    4: [("draaien", -0.2, 1.0, "3dhoog", 0.857)],
    5: [("dichtbij", -0.9, 0.5, "punt", 0.48, (20, 40)), ("bestanden", -0.5, 0.5, "bestanden", 0.95)],
    6: [("knop zip", -0.9, 1.0, "muis", 0.85)],
    7: [("draaien", 2.6, 1.0, "3dhoog", 0.857)],
    8: [("delen", 0.3, 1.0, "3dhoog", 0.857, {"bron_sec": 0.9})],
}
# zin 5 valt weg (keuring #1210, zie tijden.py SCHRAP); de regel hierboven blijft voor als er ooit een beter beeld is
EIND = ["FREE, NO BLENDER", "DORTUS.COM/TOOLS/SPLIT"]
SUB_HOOG = 200    # "3dhoog": het zwaard staat onder in beeld, de ondertitel bovenin erboven (keuring #1210 moet 1)


def muis_op(muis, t):
    k = int(round(t * FPS))
    while k not in muis and k > 0:
        k -= 1
    return muis.get(k, (960, 540))


def woorden_groepen(tekst, max_tekens=16):
    groepen, nu = [], []
    for w in tekst.split():
        if nu and (len(" ".join(nu + [w])) > max_tekens or nu[-1].endswith((",", ":", "?", "."))):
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
    vcx, vcy = wx + ww / 2, wy + wh / 2
    lx, ly, lw, lh = film["metingen"]["printerlijst_vak"]
    tijden = json.loads(tijden_pad.read_text())
    zinnen = tijden["zinnen"]
    stukken, subs = [], []
    for i, z in enumerate(zinnen):
        van = 0.0 if i == 0 else (zinnen[i - 1]["eind"] + z["begin"]) / 2
        tot = tijden["lengte"] if i == len(zinnen) - 1 else (z["eind"] + zinnen[i + 1]["begin"]) / 2
        t = van
        for j, (deel, plus, aandeel, soort, schaal, *punt) in enumerate(ZINNEN[z["nr"]]):
            extra = punt.pop() if punt and isinstance(punt[-1], dict) else {}
            eind = tot if j == len(ZINNEN[z["nr"]]) - 1 else t + (tot - van) * aandeel
            if deel not in d:
                raise SystemExit(f"deel ontbreekt in film.json: {deel}")
            duur = eind - t
            w = int(CW * schaal)
            if soort == "3dhoog":   # uitsnede tot de onderrand van het scherm: zwaard onder, vrije strook boven voor tekst
                h0, h1 = w * 16 / 9, int(w * 0.97) * 16 / 9
                zoom = [[0, vcx, 1080 - h0 / 2, w], [round(duur, 3), vcx, 1080 - h1 / 2, int(w * 0.97)]]
            elif soort == "3d":     # alleen de 3D-weergave, het staande zwaard vult de hoogte
                zoom = [[0, vcx, vcy, w], [round(duur, 3), vcx, vcy, int(w * 0.95)]]
            elif soort == "punt":
                cx, cy = vcx + punt[0][0], vcy + punt[0][1]
                zoom = [[0, cx, cy, w], [round(duur, 3), cx, cy, int(w * 0.92)]]
            elif soort == "bestanden":   # uitslag en bestandenlijst onder de zipknop (na het scrollen)
                zx, zy = film["metingen"]["zipvak"][:2]
                zoom = [[0, zx + 255, zy + 150, w], [round(duur, 3), zx + 255, zy + 150, int(w * 0.96)]]
            elif soort == "lijst":  # de open printerlijst onder het vak
                cx, cy = lx + 250, ly + lh + 150
                zoom = [[0, cx, cy, w], [round(duur, 3), cx, cy, int(w * 0.96)]]
            else:
                mx, my = muis_op(muis, d[deel] + plus + min(duur * 0.7, 1.0))
                zoom = [[0, mx + 90, my + 140, w], [round(duur, 3), mx + 90, my + 140, int(w * 0.96)]]
            stukken.append({"naam": f"zin {z['nr']}: {deel}", "van": deel, "van_plus": plus, "film_tot": round(eind, 3),
                            "zoom": zoom, **extra})
            t = eind
        if i == 0:   # hook: vanaf het eerste beeld, groot en geel, twee regels
            subs.append({"van": 0.0, "tot": round(z["eind"] + 0.15, 3), "regels": ["MODEL TOO BIG", "FOR YOUR PRINTER?"],
                         "g": 100, "y": 330, "geel": [0]})
            continue
        if i == len(zinnen) - 1:   # eindbeeld: genummerd zwaard stil, het adres groot om over te typen
            subs.append({"van": round(z["begin"] - 0.1, 3), "tot": round(tijden["lengte"] + 1, 3), "regels": EIND,
                         "g": 72, "y": 190, "geel": [1]})
            continue
        hoog = all(st[3] == "3dhoog" for st in ZINNEN[z["nr"]])
        groepen = woorden_groepen(z["tekst"])
        tekens = sum(len(g) for g in groepen)
        tz = z["begin"]
        for k, g in enumerate(groepen):
            dt = (z["eind"] - z["begin"]) * len(g) / tekens
            last = k == len(groepen) - 1
            subs.append({"van": round(tz, 3), "tot": round(max(z["eind"], tz + dt) + 0.15 if last else tz + dt, 3),
                         "regels": [g.upper()], "g": 96,
                         "y": 330 if z["nr"] == 5 else (SUB_HOOG if hoog else SUB_Y)})   # zin 5: bestandenlijst staat onderaan, tekst bovenin
            tz += dt
    plan = {"uitleg": "Regisseur 70 (#1060): gemaakt door maak_plan.py uit film.json, muis.txt en tijden.json.",
            "pijl_schaal": 1.6, "stukken": stukken, "ondertitels": subs}
    uit.write_text(json.dumps(plan, indent=1, ensure_ascii=False))
    print(f"plan: {len(stukken)} stukken, {len(subs)} ondertitels, {tijden['lengte']:.1f} s")


if __name__ == "__main__":
    main()
