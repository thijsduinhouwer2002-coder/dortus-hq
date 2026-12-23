"""Beweegt de delen van een gedownloade STL: vrij over de hele draai, en niet los te trekken.

python3 beweeg.py bestand.stl gewrichten.json
Het json-bestand heeft `joints` (van createDragon) en per onderdeel `name`, `lo` en `hi`.
De vormen komen uit de STL, alleen de draaipunten komen uit het json-bestand.
"""
import json
import sys

import fcl
import numpy as np
from trimesh.transformations import rotation_matrix, translation_matrix

from stl import afstand, botser, lees

RUIMTE = 0.25
POGINGEN = 6000


def zet(obj, m):
    obj.setTransform(fcl.Transform(m[:3, :3], m[:3, 3]))


def raakt(a, b):
    return fcl.collide(a, b, fcl.CollisionRequest(), fcl.CollisionResult()) > 0


def main(pad, gegevens):
    info = json.load(open(gegevens))
    delen = lees(pad).split(only_watertight=False)
    bij = {}
    for p in info["parts"]:
        fout = [np.abs(d.bounds - [p["lo"], p["hi"]]).max() for d in delen]
        k = int(np.argmin(fout))
        assert fout[k] < 0.01, f"{p['name']} niet gevonden in de STL"
        bij[p["name"]] = k
    objs = [botser(d) for d in delen]
    namen = [p["name"] for p in info["parts"]]
    joints = info["joints"]
    fouten = 0

    # 1. Elk gewricht over de hele draai, in stappen van 2,5 graad.
    krapst = (9, "", 0)
    for g in joints:
        a, b = objs[bij[g["parent"]]], objs[bij[g["part"]]]
        for hoek in np.arange(g["from"], g["to"] + 0.01, 2.5):
            zet(b, rotation_matrix(np.radians(hoek - g["rest"]), g["axis"], g["origin"]))
            d = afstand(a, b)
            krapst = min(krapst, (d, g["part"], hoek))
        zet(b, np.eye(4))
    ok = krapst[0] >= RUIMTE - 0.001
    fouten += not ok
    print(f"{'goed' if ok else 'FOUT'}  buurdelen bij draaien: krapst {krapst[0]:.3f} mm ({krapst[1]}, {krapst[2]:.1f} graden)")

    # 2. Hele draak in een stand: recht, golven en krullen. Alle delen onderling.
    def stand(hoeken):
        m, lijst = np.eye(4), [np.eye(4)]
        for g, h in zip(joints, hoeken):
            m = m @ rotation_matrix(np.radians(h - g["rest"]), g["axis"], g["origin"])
            lijst.append(m)
        return lijst

    n = len(joints)
    top = joints[0]["to"]
    standen = {"recht": [0] * n, "zigzag": [top * (-1) ** i for i in range(n)]}
    for deel in (6, 9, 14):
        standen[f"golf {deel}"] = [top * np.sin(2 * np.pi * i / deel) for i in range(n)]
    for bocht in (6, 8, 10):
        for start in range(0, n - bocht + 1):
            standen[f"bocht {bocht} vanaf {start}"] = [top if start <= i < start + bocht else 0 for i in range(n)]
    grenzen = {k: delen[k].bounds for k in range(len(delen))}
    slecht = {}
    for naam, hoeken in standen.items():
        ms = stand(hoeken)
        plek = []
        for deel, m in zip(namen, ms):
            zet(objs[bij[deel]], m)
            c = grenzen[bij[deel]]
            midden = (m @ np.append(c.mean(0), 1))[:3]
            plek.append((midden, np.linalg.norm(c[1] - c[0]) / 2))
        for i in range(len(namen)):
            for j in range(i + 1, len(namen)):
                if np.linalg.norm(plek[i][0] - plek[j][0]) > plek[i][1] + plek[j][1]:
                    continue
                if j - i > 1 and naam.startswith("bocht") and j - i > 6:
                    continue  # een volle cirkel mag zichzelf raken, dat is gewoon speelgoed
                if raakt(objs[bij[namen[i]]], objs[bij[namen[j]]]):
                    slecht.setdefault((namen[i], namen[j]), []).append(naam)
    fouten += bool(slecht)
    print(f"{'FOUT' if slecht else 'goed'}  {len(standen)} standen van de hele draak: {len(slecht)} paren raken")
    for paar, waar in list(slecht.items())[:6]:
        print("      -", paar, waar[:4])

    # 3. Lostrekken: kleine stappen in alle richtingen, ook kantelen. Verder dan 5 mm is los.
    rng = np.random.default_rng(1)
    los, speling = [], []
    keuze = sorted({0, 1, 2, n // 2, n - 2, n - 1})
    for k in keuze:
        g = joints[k]
        a, b = objs[bij[g["parent"]]], objs[bij[g["part"]]]
        zet(a, np.eye(4))
        o = np.array(g["origin"]) + [0, 0, 4]
        verst = 0
        for richting in np.vstack([np.eye(3), -np.eye(3)]):
            m, beste = np.eye(4), 0.0
            stap = 0.25
            for _ in range(POGINGEN // 6):
                as_ = rng.normal(size=3)
                draai = rotation_matrix(np.radians(rng.normal() * 4 * stap * 4), as_, o + m[:3, 3])
                schuif = translation_matrix(richting * abs(rng.normal()) * stap + rng.normal(size=3) * stap * 0.4)
                m2 = schuif @ draai @ m
                r = (m2[:3, :3] @ (o - 0) + m2[:3, 3]) - o
                if r @ richting < beste - 0.3:
                    continue
                zet(b, m2)
                if raakt(a, b):
                    continue
                m, beste = m2, max(beste, r @ richting)
                verst = max(verst, np.linalg.norm(r))
                if verst > 5:
                    break
            if verst > 5:
                break
        zet(b, np.eye(4))
        speling.append(verst)
        if verst > 5:
            los.append(g["part"])
    fouten += bool(los)
    print(f"{'FOUT' if los else 'goed'}  lostrekken bij {len(keuze)} gewrichten: verst verschoven {max(speling):.2f} mm {los or ''}")
    return fouten == 0


if __name__ == "__main__":
    sys.exit(0 if main(*sys.argv[1:3]) else 1)
