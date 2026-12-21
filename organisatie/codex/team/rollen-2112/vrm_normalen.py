"""Telt per mesh in een .vrm (glTF-binair) hoeveel vlakken naar de as van nek en hoofd wijzen, zonder Blender.
Gebruik: python -I vrm_normalen.py PAD.vrm"""
import json
import struct
import sys

import numpy as np

pad = sys.argv[1]
data = open(pad, "rb").read()
magic, versie, lengte = struct.unpack_from("<4sII", data, 0)
assert magic == b"glTF", magic
pos, js, binb = 12, None, None
while pos < lengte:
    clen, ctype = struct.unpack_from("<II", data, pos)
    stuk = data[pos + 8:pos + 8 + clen]
    if ctype == 0x4E4F534A:
        js = json.loads(stuk)
    elif ctype == 0x004E4942:
        binb = stuk
    pos += 8 + clen

COMP = {5120: "b", 5121: "B", 5122: "h", 5123: "H", 5125: "I", 5126: "f"}
NUM = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}


def acc(i):
    a = js["accessors"][i]
    bv = js["bufferViews"][a["bufferView"]]
    n, k = a["count"], NUM[a["type"]]
    dt = np.dtype("<" + COMP[a["componentType"]])
    start = bv.get("byteOffset", 0) + a.get("byteOffset", 0)
    stride = bv.get("byteStride", 0) or dt.itemsize * k
    if stride == dt.itemsize * k:
        arr = np.frombuffer(binb, dt, n * k, start).reshape(n, k)
    else:
        arr = np.array([np.frombuffer(binb, dt, k, start + j * stride) for j in range(n)])
    return arr.astype(np.float64 if dt.kind == "f" else np.int64)


# Wereldplek van knopen (alleen translatie, rotatie en schaal; VRM 0.x heeft meestal alleen translatie).
def quat_mat(q):
    x, y, z, w = q
    return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
                     [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
                     [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])


def lokaal(nd):
    m = np.eye(4)
    if "matrix" in nd:
        return np.array(nd["matrix"]).reshape(4, 4).T
    r = quat_mat(nd.get("rotation", [0, 0, 0, 1]))
    s = np.diag(nd.get("scale", [1, 1, 1]))
    m[:3, :3] = r @ s
    m[:3, 3] = nd.get("translation", [0, 0, 0])
    return m


ouder = {}
for i, nd in enumerate(js["nodes"]):
    for c in nd.get("children", []):
        ouder[c] = i


def wereld(i):
    m = lokaal(js["nodes"][i])
    while i in ouder:
        i = ouder[i]
        m = lokaal(js["nodes"][i]) @ m
    return m


naam_idx = {nd.get("name", ""): i for i, nd in enumerate(js["nodes"])}
nek_naam = next(n for n in naam_idx if n.endswith("C_Neck"))
hoofd_naam = next(n for n in naam_idx if n.endswith("C_Head"))
nek = wereld(naam_idx[nek_naam])[:3, 3]
hoofd = wereld(naam_idx[hoofd_naam])[:3, 3]
print(f"botten: {nek_naam} {np.round(nek, 4)}, {hoofd_naam} {np.round(hoofd, 4)}")

mesh_knopen = {nd["mesh"]: i for i, nd in enumerate(js["nodes"]) if "mesh" in nd}


def as_punt(p, a, b):
    """Dichtstbijzijnde punt op de lijn door a en b, begrensd tot het stuk van a tot b + 2 x (b - a) (kruin)."""
    d = b - a
    t = np.clip(((p - a) @ d) / (d @ d), -0.5, 3.0)
    return a + t[:, None] * d


for mi, mesh in enumerate(js["meshes"]):
    mnaam = mesh.get("name", f"mesh{mi}")
    knoop = mesh_knopen.get(mi)
    W = wereld(knoop) if knoop is not None else np.eye(4)
    tot = {"n": 0, "naar_as": 0.0, "buiten": 0.0, "opp": 0.0, "nekzone_n": 0, "nekzone_naar": 0.0, "nekzone_opp": 0.0,
           "vn_naar": 0, "vn_tot": 0, "eens": 0}
    for prim in mesh["primitives"]:
        if prim.get("mode", 4) != 4:
            continue
        P = acc(prim["attributes"]["POSITION"])
        P = (W[:3, :3] @ P.T).T + W[:3, 3]
        N = acc(prim["attributes"]["NORMAL"]) if "NORMAL" in prim["attributes"] else None
        idx = acc(prim["indices"]).reshape(-1, 3) if "indices" in prim else np.arange(len(P)).reshape(-1, 3)
        a, b, c = P[idx[:, 0]], P[idx[:, 1]], P[idx[:, 2]]
        fn = np.cross(b - a, c - a)  # normaal uit de windingsvolgorde (zoals Blender de vlaknormaal maakt)
        opp = np.linalg.norm(fn, axis=1) / 2
        goed = opp > 0
        fn, opp, mid = fn[goed], opp[goed], ((a + b + c) / 3)[goed]
        tri = idx[goed]
        naar = as_punt(mid, nek, hoofd) - mid
        wijst = np.einsum("ij,ij->i", fn, naar) > 0  # vlaknormaal wijst naar de as van nek en hoofd
        tot["n"] += len(fn)
        tot["opp"] += opp.sum()
        tot["naar_as"] += opp[wijst].sum()
        # Nekzone: tussen 1 cm onder het nekbot en het hoofdbot, binnen 8 cm van de as (VRoid in meter).
        hoogte = mid[:, 1]
        afst = np.linalg.norm(naar, axis=1)
        zone = (hoogte > nek[1] - 0.01) & (hoogte < hoofd[1]) & (afst < 0.08)
        tot["nekzone_n"] += int(zone.sum())
        tot["nekzone_opp"] += opp[zone].sum()
        tot["nekzone_naar"] += opp[zone & wijst].sum()
        if N is not None:
            vn = N[tri].mean(axis=1)  # gemiddelde opgeslagen vertexnormaal per vlak
            vwijst = np.einsum("ij,ij->i", vn, naar) > 0
            tot["vn_tot"] += len(vn)
            tot["vn_naar"] += int(vwijst.sum())
            tot["eens"] += int((vwijst == wijst).sum())
    if tot["n"] == 0:
        continue
    pz = 100 * tot["nekzone_naar"] / tot["nekzone_opp"] if tot["nekzone_opp"] else float("nan")
    print(f"{mnaam}: {tot['n']} driehoeken; vlaknormaal naar de as: {100 * tot['naar_as'] / tot['opp']:.1f}% van het"
          f" oppervlak; nekzone {tot['nekzone_n']} driehoeken, daarvan {pz:.1f}% (oppervlak) naar de as;"
          f" opgeslagen vertexnormaal naar de as: {100 * tot['vn_naar'] / max(tot['vn_tot'], 1):.1f}% van de driehoeken;"
          f" winding en opgeslagen normaal eens: {100 * tot['eens'] / max(tot['vn_tot'], 1):.1f}%")
