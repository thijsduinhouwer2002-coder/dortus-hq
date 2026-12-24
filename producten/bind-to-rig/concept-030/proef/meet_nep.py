"""De echte kern.bind van de add-on op figuren met gewichten van de maker, buiten Blender (nepblender.py), met de maten van M27.

  python -B meet_nep.py afstel | toets | <naam> ...
"""
import os

for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "2")
import sys
import time

import numpy as np

sys.dont_write_bytecode = True
HIER = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HIER, os.path.join(HIER, "..", "..", "proef-snelle-kern")]
import glb_lezen  # noqa: E402,F401  de verbeterde lezer eerst, dan pakt meet.py die ook
import nepblender as nb  # noqa: E402
import meet  # noqa: E402
import maat  # noqa: E402
from click_bind import kern, snel  # noqa: E402

BEWAARD = {}


def laad(naam):
    if naam not in BEWAARD:
        pad, fig = meet.figuur(naam)
        d = meet.laden(pad, stijf=naam == "robotexpressive")
        nm, H = d["namen"], float(np.ptp(d["P"][:, 2]))
        for k in ("bovenarm", "onderarm", "dij", "knie", "voet", "teen"):
            if fig.get(k):
                fig[k] = meet.zoek(nm, fig[k])
        pose = maat.houding(dict(zip(nm, d["kop"])), dict(zip(nm, d["staart"])),
                            {a: (nm[o] if o >= 0 else None) for a, o in zip(nm, d["ouder"])}, fig)
        BEWAARD[naam] = d, H, np.stack([pose[a] for a in nm]), meet.randen(d["T"], d["P"], H)
    return BEWAARD[naam]


def scene(d):
    """Een object per mesh, met een eigen matrix, zodat de omrekening ook meedoet."""
    M = np.eye(4)
    M[:3, :3] = np.array([[0, -1, 0], [1, 0, 0], [0, 0, 1]]) * 0.5
    M[:3, 3] = 1, 2, 3
    objs = []
    for o in np.unique(d["obj"]):
        i = np.flatnonzero(d["obj"] == o)
        t = d["T"][(d["T"][:, 0] >= i[0]) & (d["T"][:, 0] <= i[-1])] - i[0]
        objs.append(nb.mesh(f"m{o}", d["P"][i], t, M))
    return objs, nb.rig(d["namen"], d["ouder"], d["kop"], d["staart"])


def een(naam, opt=None, **std):
    d, H, M, R = laad(naam)
    objs, arm = scene(d)
    oud = dict(snel.STD)
    snel.STD.update(std)
    t = time.process_time()
    try:
        r = kern.bind(objs, arm, **(opt or {}))
    finally:
        snel.STD.clear()
        snel.STD.update(oud)
    t = time.process_time() - t
    W = nb.gewichten(objs, d["namen"])
    u = maat.meet(d["P"], R, d["W"], W, M, H)
    u.update(cpu=t, tel4=int((W > 0).sum(1).max()))
    return u, r, W


def tabel(namen, varianten):
    print(" " * 24 + " | ".join(f"{k:^26}" for k in varianten) + " |  pp, tv, fout, rek, cpu")
    som = {k: [] for k in varianten}
    for n in namen:
        s = f"{n:24}"
        for k, o in varianten.items():
            u, r, _ = een(n, **o)
            x = u["pp"], u["tv"], u["fout_pct"], u["rek_extra_pct"], u["cpu"]
            som[k].append(x)
            s += "%5.1f %5.1f %5.1f %5.1f %3.1f | " % x
        print(s, r["methode"], r.get("snel_fout", ""), "leeg", u["leeg"], "max", u["tel4"], "delen", r["delen"], r["hulpbotten"][:6],
              r["pose_waarschuwingen"], r.get("pose_fout", ""), flush=True)
    print(f"{'gemiddeld':24}" + "".join("%5.1f %5.1f %5.1f %5.1f %3.1f | " % tuple(np.mean(v, axis=0)) for v in som.values()))


if __name__ == "__main__":
    tabel(sum([meet.LIJST.get(x, [x]) for x in sys.argv[1:]], []), {"0.3.0": {}})
