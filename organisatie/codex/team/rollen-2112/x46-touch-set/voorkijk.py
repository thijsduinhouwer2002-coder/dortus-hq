"""Kladbeeld zonder Blender: zet de figuren in de houding (numpy) en tekent ze plat, om uitsnede en houding te keuren voor er iets draait.
python voorkijk.py <G.glb> <D.glb> <houdingenmap> <uitmap> [beeld-uitsnede ...]   Licht, schaduw, haarglans en gezichtsstand zitten er niet in."""
import io, json, os, struct, sys
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import plan
C = np.array([[1, 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, 0], [0, 0, 0, 1.]]); X90 = np.array([[1, 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, 0], [0, 0, 0, 1.]])


class Figuur:
    def __init__(s, pad):
        b = open(pad, "rb").read(); n = struct.unpack("<I", b[12:16])[0]; j = s.j = json.loads(b[20:20 + n]); bin_ = b[28 + n:]
        def acc(i):
            a = j["accessors"][i]; v = j["bufferViews"][a["bufferView"]]; t = {5120: "i1", 5121: "u1", 5122: "<i2", 5123: "<u2", 5125: "<u4", 5126: "<f4"}[a["componentType"]]; k = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}[a["type"]]
            o = v.get("byteOffset", 0) + a.get("byteOffset", 0); st = v.get("byteStride") or np.dtype(t).itemsize * k; m = np.lib.stride_tricks.as_strided(np.frombuffer(bin_, "u1", offset=o, count=st * (a["count"] - 1) + np.dtype(t).itemsize * k), (a["count"], np.dtype(t).itemsize * k), (st, 1)); return np.ascontiguousarray(m).view(t).reshape(a["count"], k)
        N = j["nodes"]; s.ouder = {c: i for i, q in enumerate(N) for c in q.get("children", [])}; s.naam = [q.get("name", "") for q in N]
        def lok(q):
            m = np.eye(4); x, y, z, w = q.get("rotation", (0, 0, 0, 1)); m[:3, :3] = np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]]) * np.array(q.get("scale", (1, 1, 1))); m[:3, 3] = q.get("translation", (0, 0, 0)); return m
        s.glob = {}
        def g(i):
            if i not in s.glob: s.glob[i] = (g(s.ouder[i]) if i in s.ouder else np.eye(4)) @ lok(N[i])
            return s.glob[i]
        for i in range(len(N)): g(i)
        s.bot = sorted({k for sk in j["skins"] for k in sk["joints"]} | {i for i in range(len(N)) if s.naam[i] == "Root"}); s.rust = {i: C @ s.glob[i] @ C.T @ X90 for i in s.bot}; s.delen = []; beeld = {}
        for q in N:
            if "mesh" not in q or "skin" not in q: continue
            sk = j["skins"][q["skin"]]["joints"]; ibm = acc(j["skins"][q["skin"]]["inverseBindMatrices"]).reshape(-1, 4, 4).transpose(0, 2, 1)
            for p in j["meshes"][q["mesh"]]["primitives"]:
                A = p["attributes"]; P = np.c_[acc(A["POSITION"]), np.ones(j["accessors"][A["POSITION"]]["count"])]; J = acc(A["JOINTS_0"]).astype(int); W = acc(A["WEIGHTS_0"]).astype(float); W /= W.sum(1, keepdims=True).clip(1e-9); F = acc(p["indices"]).reshape(-1, 3).astype(int); uv = acc(A["TEXCOORD_0"]); mt = j["materials"][p["material"]]; pb = mt.get("pbrMetallicRoughness", {}); kl = np.array(pb.get("baseColorFactor", (1, 1, 1, 1)))
                if "baseColorTexture" in pb:
                    i = j["textures"][pb["baseColorTexture"]["index"]]["source"]
                    if i not in beeld: v = j["bufferViews"][j["images"][i]["bufferView"]]; beeld[i] = np.array(Image.open(io.BytesIO(bin_[v.get("byteOffset", 0):v.get("byteOffset", 0) + v["byteLength"]])).convert("RGBA").resize((1024, 1024)))
                    c = uv[F].mean(1) % 1; kl = beeld[i][(c[:, 1] * 1023).astype(int), (c[:, 0] * 1023).astype(int)] * kl
                else: kl = np.tile(kl * 255, (len(F), 1))
                s.delen.append((np.array(sk), ibm, P, J, W, F, kl, "MASK" == mt.get("alphaMode") or "BLEND" == mt.get("alphaMode")))

    def zet(s, basis, plek, draai=None):
        s.pose = {}
        def h(i):
            if i in s.pose: return s.pose[i]
            o = s.ouder.get(i); B = np.array(basis.get(s.naam[i], np.eye(4))).reshape(4, 4)
            s.pose[i] = (h(o) @ np.linalg.inv(s.rust[o]) if o in s.rust else np.eye(4)) @ s.rust[i] @ B
            if draai and s.naam[i] in draai: m = s.pose[i]; p = m[:3, 3].copy(); a = draai[s.naam[i]]; R = np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]]); m[:3, :3] = R @ m[:3, :3]; m[:3, 3] = p
            return s.pose[i]
        for i in s.bot: h(i)
        s.plek = np.array(plek).reshape(4, 4); uit = []
        for sk, ibm, P, J, W, F, kl, m in s.delen:
            M = np.stack([s.plek @ s.pose[b] @ np.linalg.inv(X90) @ C @ ibm[k] for k, b in enumerate(sk)]); uit.append((np.einsum("vkij,vk,vj->vi", M[J], W, P)[:, :3], F, kl, m))
        s.net = uit

    def p(s, naam): return (s.plek @ s.pose[s.naam.index("J_Bip_" + naam)])[:3, 3]


def paar(f, houding, map_, kijkaan=0, zweef=False, achter=False):
    if houding == "rust": R = [f["G"], f["D"]]; E = np.eye(4); basis = [{}, {}]; plek = [E.copy(), E.copy()]; plek[0][0, 3], plek[1][0, 3] = .70, -.70
    else: J = json.load(open(f"{map_}/{plan.HOUDING[houding]}.json")); R = [f[n[0]] for n in J["paar"].split("+")]; basis = J["botten"]; plek = J["plek"]
    for r, b, q in zip(R, basis, plek): r.zet(b, q)
    d = R[1].p("C_Hips") - R[0].p("C_Hips"); d[2] = 0; d /= np.linalg.norm(d); V = np.cross(d, (0, 0, 1.)); t = R[0].p("L_ToeBase") - R[0].p("L_Foot")
    if t @ V < -.03: V = -V                    # naast elkaar: camera aan de kant waar ze heen kijken
    if achter: V = -V
    if kijkaan:
        for r, b, q, doel in zip(R, basis, plek, (d, -d)): a = np.radians(kijkaan) * np.sign(np.cross(V, doel)[2]); r.zet(b, q, {"J_Bip_C_Neck": a * .4, "J_Bip_C_Head": a * .6})
    if zweef: R[1].plek = R[1].plek.copy(); s = d * .075 + V * .02 + np.array((0, 0, .012)); R[1].plek[:3, 3] += s; R[1].net = [(P + s, F, k, m) for P, F, k, m in R[1].net]
    x = np.cross((0, 0, 1.), V); mid = (R[0].p("C_Hips") + R[1].p("C_Hips")) / 2; mid[2] = 0; O = np.stack([x, -V, (0, 0, 1.)]); hk = min(((np.linalg.norm(R[0].p(a + "_Middle1") - R[1].p(b + "_Middle1")), a, b) for a in "LR" for b in "LR"))
    hand = sum(r.p(k + q) for r, k in zip(R, hk[1:]) for q in ("_Middle1", "_Hand")) / 4 - (s / 2 if zweef else 0)
    return R, O, mid, O @ (hand - mid), hk


def teken(f, naam, uitsnede, map_, schaal=.5, doek=(95, 140, 140)):
    w = plan.BEELD[naam]; R, O, mid, hand, hk = paar(f, w["houding"], map_, w["kijkaan"], w.get("zweef"), w.get("achter")); k = w[uitsnede]; doel, plek = plan.camera(k, hand, (0, 0, 0)); W, H = (round(q * schaal) for q in w["px"]); z = np.array(doel) - plek; ver = np.linalg.norm(z); z /= ver; x = np.cross(z, (0, 0, 1.)); x /= np.linalg.norm(x); y = np.cross(x, z); T = []
    for r in R:
        for P, F, kl, m in r.net:
            q = (P - mid) @ O.T - plek; c = np.c_[q @ x, q @ y, q @ z]; s = np.c_[W / 2 + c[:, 0] / c[:, 2] * k["lens"] / 24 * H, H / 2 - c[:, 1] / c[:, 2] * k["lens"] / 24 * H]; t = c[F]; n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); n /= np.linalg.norm(n, axis=1, keepdims=True).clip(1e-12); L = .72 + .28 * np.abs(n[:, 2])
            for i in np.nonzero((t[:, :, 2].min(1) > .05) & (~np.array(m) | (kl[:, 3] > 110)))[0]: T.append((t[i, :, 2].mean(), s[F[i]], kl[i, :3] * L[i]))
    b = Image.new("RGB", (W * 2, H * 2), doek); d = ImageDraw.Draw(b)
    for _, s, kl in sorted(T, key=lambda q: -q[0]): d.polygon([tuple(q * 2) for q in s], fill=tuple(int(q) for q in kl))
    return b.resize((W, H), Image.LANCZOS), hand, hk


if __name__ == "__main__":
    G, D, map_, uit, *w = sys.argv[1:]; f = {"G": Figuur(G), "D": Figuur(D)}
    for q in w or [f"{n}-{u}" for n in plan.BEELD for u in plan.UITSNEDE]:
        n, _, u = q.rpartition("-"); b, hand, hk = teken(f, n, u, map_); b.save(f"{uit}/{q}.jpg", quality=90); print(q, b.size, "hand", hand.round(3), "afstand middelhandjes", round(hk[0], 3), hk[1:], "hoogte", [round(max(P[:, 2].max() for P, *_ in r.net) - min(P[:, 2].min() for P, *_ in r.net), 3) for r in f.values()], flush=True)
