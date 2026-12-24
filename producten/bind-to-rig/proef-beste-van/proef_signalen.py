"""E47: kleine proef buiten Blender. Drie eigen manieren op dezelfde figuren, daarna: wijst elk signaal de betere van twee aan?
  python -B proef_signalen.py <figuur> ...      een proces per figuur houdt het geheugen klein
Manieren: k03 (kern van 0.3), afstand (gewicht naar 1/afstand^4, vier botten), warmte (warmte over het oppervlak, eigen code)."""
import json
import os
import sys

sys.dont_write_bytecode = True
HIER = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HIER, os.path.join(HIER, "..", "concept-030", "proef")]
import meet_nep as mn  # noqa: E402
import numpy as np  # noqa: E402
from click_bind import posecontrole  # noqa: E402

import signalen as sg  # noqa: E402

maat = mn.maat


def top4(W):
    W = np.where(W >= -np.partition(-W, 3, axis=1)[:, 3:4], W, 0) if W.shape[1] > 4 else W
    return W / np.maximum(W.sum(1, keepdims=True), 1e-12)


def warmte(P, e, D, H, keer=300):
    """(L + h) w = h p, met h = 1 / afstand^2 en p = dichtstbijzijnde bot. Geconjugeerde gradienten, alle botten tegelijk."""
    n = len(P)
    l = np.maximum(np.linalg.norm(P[e[:, 0]] - P[e[:, 1]], axis=1) / H, 1e-3)
    k = 1 / l ** 2
    gr = np.bincount(e.ravel(), minlength=n)
    k = k / np.maximum(np.sqrt(gr[e[:, 0]] * gr[e[:, 1]]), 1)
    d = np.maximum(D.min(1) / H, 5e-3)
    h = 1 / d ** 2
    B = np.zeros(D.shape)
    B[np.arange(n), D.argmin(1)] = h
    dia = h + np.bincount(e[:, 0], k, n) + np.bincount(e[:, 1], k, n)

    def A(X):
        Y = dia[:, None] * X
        for j in range(X.shape[1]):
            Y[:, j] -= np.bincount(e[:, 0], k * X[e[:, 1], j], n) + np.bincount(e[:, 1], k * X[e[:, 0], j], n)
        return Y
    gebruikt = np.flatnonzero(B.any(0))
    b = B[:, gebruikt]
    X = np.zeros_like(b)
    R = b.copy()
    Z = R / dia[:, None]
    p, rz = Z.copy(), (R * Z).sum(0)
    for _ in range(keer):
        Ap = A(p)
        a = rz / np.maximum((p * Ap).sum(0), 1e-30)
        X += a * p
        R -= a * Ap
        if np.abs(R).max() < 1e-4 * h.max():
            break
        Z = R / dia[:, None]
        rz2 = (R * Z).sum(0)
        p = Z + rz2 / np.maximum(rz, 1e-30) * p
        rz = rz2
    W = np.zeros(D.shape)
    W[:, gebruikt] = np.maximum(X, 0)
    return W


def een(naam):
    d, H, M, R = mn.laad(naam)
    P, nm = d["P"], d["namen"]
    u, r, Wk = mn.een(naam)
    weg = set(r["hulpbotten"])
    D = sg.afstanden(P, np.asarray(d["kop"]), np.asarray(d["staart"]))
    Db = D.copy()
    Db[:, [i for i, n in enumerate(nm) if n in weg]] = 1e3 * H
    Ws = {"k03": Wk.astype(float), "afstand": top4(1 / np.maximum(Db / H, 1e-3) ** 4), "warmte": top4(warmte(P, R, Db, H))}
    objs, arm = mn.scene(d)
    uit = {}
    for k, W in dict(Ws, maker=d["W"].astype(float)).items():
        m = maat.meet(P, R, d["W"], W, M, H)
        s = sg.signalen(P, R, W, D, nm, H)
        delen, i = [], 0
        for o in objs:
            j = i + len(o.data.vertices)
            delen.append(W[i:j])
            i = j
        w, g = posecontrole.controle(objs, delen, arm, nm, H)
        uit[k] = dict(m, **s, posecontrole=100 * g, waarschuwt=len(w))
    return uit


if __name__ == "__main__":
    doel = os.path.join(HIER, "signalen-uitslag.json")
    for n in sys.argv[1:]:
        u = een(n)
        al = json.load(open(doel)) if os.path.exists(doel) else {}
        al[n] = u
        json.dump(al, open(doel, "w"), indent=1)
        for k, x in u.items():
            print(f"{n:22}{k:9}", {q: round(x[q], 3) for q in ("fout_pct", "rek_extra_pct", "rek_max_pct", "posecontrole", "ver", "sprong", "scheef", "leeg_deel")}, flush=True)
