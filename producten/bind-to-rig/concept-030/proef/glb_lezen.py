"""Kleine eigen lezer voor .glb en .vrm: punten, driehoeken, skelet en de gewichten van de maker. Alleen numpy.

Alles komt in een ruimte met Z omhoog, zoals in Blender. Per primitive blijven alleen de gebruikte punten over, in
oplopende volgorde; daardoor klopt het aantal punten met de import van Blender.
"""
import json
import struct

import numpy as np

SOORT = {5120: "i1", 5121: "u1", 5122: "<i2", 5123: "<u2", 5125: "<u4", 5126: "<f4"}
AANTAL = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}


class Glb:
    def __init__(self, pad):
        with open(pad, "rb") as f:
            b = f.read()
        if b[:4] != b"glTF":
            raise ValueError("geen glb-bestand")
        pos, self.bin = 12, b""
        while pos + 8 <= len(b):
            n, soort = struct.unpack("<II", b[pos:pos + 8])
            stuk = b[pos + 8:pos + 8 + n]
            if soort == 0x4E4F534A:
                self.j = json.loads(stuk)
            elif soort == 0x004E4942:
                self.bin = stuk
            pos += 8 + n

    def _ruw(self, view, begin, soort, aantal, k):
        v = self.j["bufferViews"][view]
        dt = np.dtype(SOORT[soort])
        begin += v.get("byteOffset", 0)
        stap = v.get("byteStride", 0) or dt.itemsize * k
        if stap == dt.itemsize * k:
            return np.frombuffer(self.bin, dt, aantal * k, begin).reshape(aantal, k)
        return np.lib.stride_tricks.as_strided(
            np.frombuffer(self.bin, dt, 1, begin), (aantal, k), (stap, dt.itemsize)).copy()

    def lees(self, i):
        a = self.j["accessors"][i]
        k = AANTAL[a["type"]]
        if "bufferView" in a:
            x = self._ruw(a["bufferView"], a.get("byteOffset", 0), a["componentType"], a["count"], k)
        else:
            x = np.zeros((a["count"], k), dtype=SOORT[a["componentType"]])
        if "sparse" in a:
            s, x = a["sparse"], x.copy()
            i0 = self._ruw(s["indices"]["bufferView"], s["indices"].get("byteOffset", 0), s["indices"]["componentType"], s["count"], 1)
            x[i0[:, 0]] = self._ruw(s["values"]["bufferView"], s["values"].get("byteOffset", 0), a["componentType"], s["count"], k)
        if a.get("normalized"):
            x = x.astype(np.float64) / np.iinfo(x.dtype).max
        return x


def _lokaal(n):
    if "matrix" in n:
        return np.array(n["matrix"], dtype=float).reshape(4, 4).T
    x, y, z, w = n.get("rotation", (0, 0, 0, 1))
    R = np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
                  [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
                  [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])
    M = np.eye(4)
    M[:3, :3] = R * np.array(n.get("scale", (1, 1, 1)), dtype=float)
    M[:3, 3] = n.get("translation", (0, 0, 0))
    return M


OMHOOG = np.array([[1, 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, 0], [0, 0, 0, 1]], dtype=float)


def _staarten(botten, oud, bind, kop):
    """Staart per bot zoals de import van Blender hem kiest met "Temperance" (vnode.py): langs de as het dichtst bij het midden
    van de kinderen, lengte tot het dichtstbijzijnde kind; een eindbot neemt draaiing en lengte van zijn ouder over."""
    rijtje, uit, klaar = {b: i for i, b in enumerate(botten)}, np.array(kop), {}

    def doe(j):
        if j in klaar:
            return klaar[j]
        R = bind[j][:3, :3] / np.linalg.norm(bind[j][:3, :3], axis=0)
        kids = [kop[rijtje[k]] - kop[rijtje[j]] for k in botten if oud.get(k) == j]
        kids = [k for k in kids if np.linalg.norm(k) > 0.004]
        if kids:
            c = R.T @ np.sum(kids, axis=0)
            as_ = np.zeros(3)
            as_[np.abs(c).argmax()] = np.sign(c[np.abs(c).argmax()])
            r = as_, min(np.linalg.norm(k) for k in kids)
        elif oud.get(j) in rijtje:
            r = doe(oud[j])
        else:
            r = np.array([0, 1.0, 0]), 1.0
        klaar[j] = r
        uit[rijtje[j]] = kop[rijtje[j]] + R @ r[0] * r[1]
        return r
    for j in botten:
        doe(j)
    return uit


def laden(pad, stijf=False):
    """stijf: neem ook stukken zonder skin mee die aan een bot hangen; die horen helemaal bij dat bot. Geeft een dict: P (punten), T (driehoeken), W (gewicht punt x bot, van de maker), namen, ouder (-1 is geen),
    kop (wereldpunt per bot), obj (objectnummer per punt)."""
    g = Glb(pad)
    if {"EXT_meshopt_compression", "KHR_draco_mesh_compression"} & set(g.j.get("extensionsRequired", [])):
        raise ValueError("samengeperst bestand, deze lezer kan dat niet")
    N = g.j["nodes"]
    oud = {c: i for i, n in enumerate(N) for c in n.get("children", [])}
    wereld = {}

    def w(i):
        if i not in wereld:
            wereld[i] = (w(oud[i]) if i in oud else OMHOOG) @ _lokaal(N[i])
        return wereld[i]
    skins = g.j["skins"]
    botten = []
    for s in skins:
        botten += [j for j in s["joints"] if j not in botten]
    kol = {j: k for k, j in enumerate(botten)}
    # bindstand: de eerste skin die een bot kent, bepaalt waar het bot staat
    kop = np.full((len(botten), 3), np.nan)
    basis, scheef, bind = [], 0.0, {}
    for s in skins:
        ibm = g.lees(s["inverseBindMatrices"]).astype(float).reshape(-1, 4, 4).transpose(0, 2, 1)
        n_nu = np.array([w(j) @ m for j, m in zip(s["joints"], ibm)])
        # de ligging die de meeste botten delen; een enkel bot kan in rust anders staan dan bij het binden
        r = np.round(n_nu.reshape(len(n_nu), -1), 3)
        _, eerste, tel = np.unique(r, axis=0, return_index=True, return_counts=True)
        G = n_nu[eerste[tel.argmax()]]
        if len(tel) > 1:  # het bestand staat in een andere houding dan bij het binden. Blender houdt dan het wortelbot vast en
            # zet de rest terug in de bindstand; de meeste stemmen nemen (E2) gaf bij tps-soldaat en robotexpressive een scheef figuur
            G = n_nu[next(i for i, j in enumerate(s["joints"]) if oud.get(j) not in s["joints"])]
        basis.append(G)
        for j, m, x in zip(s["joints"], ibm, n_nu):
            bind.setdefault(j, G @ np.linalg.inv(m))
            h = (G @ np.linalg.inv(m))[:3, 3]
            if np.isnan(kop[kol[j], 0]):
                kop[kol[j]] = h
            scheef = max(scheef, float(np.linalg.norm(kop[kol[j]] - h)))
    staart = _staarten(botten, oud, bind, kop)
    ouder = []
    for j in botten:
        x = oud.get(j)
        while x is not None and x not in kol:
            x = oud.get(x)
        ouder.append(kol[x] if x is not None else -1)
    P, T, W, obj, n0, nr = [], [], [], [], 0, 0
    for ni, n in enumerate(N):
        if "mesh" not in n or ("skin" not in n and not stijf):
            continue
        if "skin" in n:
            joints, G = skins[n["skin"]]["joints"], basis[n["skin"]]
            vert, bot = np.array([kol[j] for j in joints]), None
        else:
            bot = ni
            while bot is not None and bot not in kol:
                bot = oud.get(bot)
            if bot is None:
                continue
            h = w(bot)  # van rust naar bindstand, als die verschillen
            G = bind[bot] @ np.linalg.inv(h) @ w(ni)
        for pr in g.j["meshes"][n["mesh"]]["primitives"]:
            at = pr["attributes"]
            if pr.get("mode", 4) != 4 or (bot is None and "JOINTS_0" not in at):
                continue
            p = g.lees(at["POSITION"]).astype(float)
            t = (g.lees(pr["indices"])[:, 0] if "indices" in pr else np.arange(len(p))).astype(np.int64)
            t = t[: len(t) // 3 * 3].reshape(-1, 3)
            t = t[(t < len(p)).all(axis=1)].ravel()  # een enkel bestand verwijst naar punten die er niet zijn
            uniek, t = np.unique(t, return_inverse=True)
            X = np.zeros((len(uniek), len(botten)), dtype=np.float32)
            if bot is not None:
                X[:, kol[bot]] = 1
            for c in range(4 if bot is None else 0):
                if f"JOINTS_{c}" not in at:
                    break
                ji, wi = g.lees(at[f"JOINTS_{c}"])[uniek], g.lees(at[f"WEIGHTS_{c}"])[uniek]
                for q in range(4):
                    np.add.at(X, (np.arange(len(uniek)), vert[ji[:, q]]), wi[:, q])
            P.append(p[uniek] @ G[:3, :3].T + G[:3, 3])
            T.append(t.reshape(-1, 3) + n0)
            W.append(X)
            obj.append(np.full(len(uniek), nr))
            n0 += len(uniek)
        nr += 1
    W = np.concatenate(W)
    som = W.sum(axis=1, keepdims=True)
    return {"P": np.concatenate(P), "T": np.concatenate(T), "W": np.where(som > 1e-6, W / np.maximum(som, 1e-12), 0),
            "namen": [N[j].get("name", f"bot{j}") for j in botten], "ouder": np.array(ouder), "kop": kop, "staart": staart,
            "obj": np.concatenate(obj), "scheef": scheef}
