"""Meet de snelle kern op figuren met gewichten van de maker.

  python meet.py afstel          de helft waarop is afgesteld
  python meet.py toets           de andere helft, een keer gedraaid na het afstellen
Maten uit m27 (maat.py), dus rechtstreeks naast de meting van Click Bind 0.2.4 op dezelfde figuren te leggen:
  pp    deel van de punten met hetzelfde hoofdbot als de maker (%)
  tv    gemiddelde overlap van alle gewichten (%); de gemiddelde fout is 100 - tv
  fout  punten die in de vaste houding meer dan 2% van de hoogte verkeerd staan, als deel van wat hoort te bewegen
  rek   grootste extra rek van een rand (% van de hoogte)
"""
import os

for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "2")
import json
import statistics
import sys
import time

import numpy as np

HIER = os.path.dirname(os.path.abspath(__file__))
HQ = os.path.abspath(os.path.join(HIER, "..", "..", ".."))
UITG = os.path.join(os.path.dirname(HQ), "dortus-uitgaven")
M27 = os.path.join(HQ, "organisatie", "codex", "team", "rollen-2112", "m27-bindmeting-2312")
sys.dont_write_bytecode = True
sys.path[:0] = [HIER, M27]
import maat  # noqa: E402
from glb_lezen import laden  # noqa: E402
import snelle_kern  # noqa: E402

CB = "click-bind-modellen/"
KAY = dict(bovenarm="upperarm.l", onderarm="lowerarm.l", dij="upperleg.r", knie="lowerleg.r", voet="foot.r", teen="toes.r")
MIX = dict(bovenarm="LeftArm", onderarm="LeftForeArm", dij="RightUpLeg", knie="RightLeg", voet="RightFoot", teen="RightToeBase")
ROB = dict(bovenarm="UpperArm.L", onderarm="LowerArm.L", dij="UpperLeg.R", knie="LowerLeg.R", voet="Foot.R", voor=[0, -1, 0],
           ouders={"Foot.R": "LowerLeg.R"})
EXTRA = {"meshy-survivor": (CB + "mix/Meshy_Survivor.glb", MIX), "kaykit-skeleton-warrior": (CB + "Skeleton_Warrior.glb", KAY),
         "kaykit-rogue": (CB + "Rogue.glb", KAY), "robotexpressive": (CB + "RobotExpressive.glb", ROB)}
LIJST = {
    "afstel": ["vroid-d", "kaykit-barbarian", "riggedfigure", "michelle", "soldier", "meshy-survivor",
               "kaykit-skeleton-warrior", "kaykit-rogue"],
    "toets": ["vroid-f", "kaykit-knight", "kaykit-skeleton-mage", "cesiumman", "xbot", "seed-san", "tps-soldaat",
              "robotexpressive"]}


def figuur(naam):
    if naam in EXTRA:
        pad, fig = EXTRA[naam]
        return os.path.join(UITG, pad), dict(fig)
    with open(os.path.join(M27, "figuren.json"), encoding="utf-8") as f:
        fig = next(x for x in json.load(f) if x["id"] == naam)
    return os.path.join(os.path.dirname(UITG), fig["pad"]), fig


def click_bind(naam):
    p = os.path.join(UITG, "bindmeting-2312", naam + ".json")
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8") as f:
        return json.load(f)["routes"]


def zoek(namen, x):
    """Botnaam uit het bestand, ook met voorvoegsel (mixamorig:)."""
    return x if x in namen else next(n for n in namen if n.endswith(":" + x) or n.endswith("_" + x))


def randen(T, P, hoogte):
    e = np.sort(np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]), axis=1)
    e = np.unique(e[:, 0] * len(P) + e[:, 1])
    return np.concatenate([np.stack([e // len(P), e % len(P)], axis=1), maat.naden(P, hoogte)])


def meet(naam, kern=None, **opt):
    pad, fig = figuur(naam)
    d = laden(pad, stijf=naam == "robotexpressive")
    P, T, W0, namen = d["P"], d["T"], d["W"], d["namen"]
    tijden, cpu = [], []
    for _ in range(opt.pop("keer", 3)):
        t, c = time.perf_counter(), time.process_time()
        W, info = (kern or snelle_kern.bind)(P, T, d["kop"], d["ouder"], namen, **opt)
        tijden.append(time.perf_counter() - t)
        cpu.append(time.process_time() - c)
    hoogte = float(np.ptp(P[:, 2]))
    kop = dict(zip(namen, d["kop"]))
    oud = {n: (namen[o] if o >= 0 else None) for n, o in zip(namen, d["ouder"])}
    for k in ("bovenarm", "onderarm", "dij", "knie", "voet", "teen"):
        if fig.get(k):
            fig[k] = zoek(namen, fig[k])
    pose = maat.houding(kop, kop, oud, fig)
    M = np.stack([pose[n] for n in namen])
    r = maat.meet(P, randen(T, P, hoogte), W0, W, M, hoogte)
    r.update(tijd_s=round(statistics.median(tijden), 3), cpu_s=round(statistics.median(cpu), 3), punten=len(P), botten=len(namen), info=info)
    return r, d, W, M


def main():
    helft = sys.argv[1]
    uit, som = {}, []
    print(f"{'figuur':24}{'punten':>7} | {'snelle kern: tijd':>18}{'cpu':>6}{'pp':>6}{'tv':>6}{'fout':>6}{'rek':>6} | "
          f"{'Click Bind: tijd':>16}{'pp':>6}{'tv':>6}{'fout':>6}{'rek':>6} | oordeel tegen Click Bind")
    for naam in LIJST[helft]:
        r = meet(naam)[0]
        c = (click_bind(naam) or {}).get("click_bind")
        uit[naam] = {"snelle_kern": r, "click_bind_024": c}
        s = f"{naam:24}{r['punten']:7} | {r['tijd_s']:16.2f} s{r['cpu_s']:6.2f}{r['pp']:6}{r['tv']:6}{r['fout_pct']:6.1f}{r['rek_extra_pct']:6.1f} | "
        if c and "pp" in c:
            s += f"{c['tijd_s']:14.1f} s{c['pp']:6}{c['tv']:6}{c['fout_pct']:6.1f}{c['rek_extra_pct']:6.1f} | "
            s += {1: "beter", 0: "gelijk", -1: "slechter"}[maat.vergelijk(r, c)]
            som.append((r, c))
        else:
            s += "na 15 min niet klaar" if c else "niet gemeten met deze maat"
        print(s, flush=True)
    for w, k in (("snelle kern", 0), ("Click Bind", 1)):
        g = lambda x: statistics.mean(p[k][x] for p in som)  # noqa: E731
        print(f"{w}, gemiddeld over dezelfde {len(som)}: pp {g('pp'):.1f}, tv {g('tv'):.1f}, fout {g('fout_pct'):.1f}, "
              f"rek {g('rek_extra_pct'):.1f}, middelste tijd {statistics.median(p[k]['tijd_s'] for p in som):.2f} s")
    print(f"snelle kern, middelste rekentijd (cpu) over alle {len(uit)}: "
          f"{statistics.median(v['snelle_kern']['cpu_s'] for v in uit.values()):.2f} s")
    if "--bewaar" in sys.argv:
        with open(os.path.join(HIER, f"uitslag-{helft}.json"), "w", encoding="utf-8") as f:
            json.dump(uit, f, indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
