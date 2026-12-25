"""Kijkbeeld zonder Blender: zet de figuren in de houding, met gezicht en lampen uit plan.py, en tekent ze per pixel (numpy). Voor uitsnede, blik, lach en belichting.
python voorkijk.py <G.glb> <D.glb> <houdingenmap> <uitmap> <schaal> <beeld-uitsnede-licht ...>
Geen schaduwen, geen weerkaatsing, effen achtergrond: het echte beeld is dus iets donkerder. Meldt per beeld hoeveel procent van het figuur boven 250 zit."""
import io, json, os, struct, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import plan
C = np.array([[1, 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, 0], [0, 0, 0, 1.]]); X90 = C.copy(); Z = np.array((0, 0, 1.))
lin = lambda c: np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4); srgb = lambda c: np.where(c <= .0031308, c * 12.92, 1.055 * np.clip(c, 1e-9, None) ** (1 / 2.4) - .055)


TAB = lin(np.arange(256) / 255.)


def draai(as_, a):
    x, y, z = as_; K = np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]]); return np.eye(3) + np.sin(a) * K + (1 - np.cos(a)) * K @ K


class Figuur:
    def __init__(s, pad):
        b = open(pad, "rb").read(); n = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + n]); bin_ = b[28 + n:]
        def ruw(v, o, t, k, cnt):
            v = j["bufferViews"][v]; o += v.get("byteOffset", 0); z = np.dtype(t).itemsize * k; st = v.get("byteStride") or z
            m = np.lib.stride_tricks.as_strided(np.frombuffer(bin_, "u1", offset=o, count=st * (cnt - 1) + z), (cnt, z), (st, 1)); return np.ascontiguousarray(m).view(t).reshape(cnt, k)
        T = {5120: "i1", 5121: "u1", 5122: "<i2", 5123: "<u2", 5125: "<u4", 5126: "<f4"}
        def acc(i):
            a = j["accessors"][i]; k = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}[a["type"]]; t = T[a["componentType"]]
            m = ruw(a["bufferView"], a.get("byteOffset", 0), t, k, a["count"]) if "bufferView" in a else np.zeros((a["count"], k), t)
            if "sparse" in a: q = a["sparse"]; m = m.copy(); m[ruw(q["indices"]["bufferView"], q["indices"].get("byteOffset", 0), T[q["indices"]["componentType"]], 1, q["count"])[:, 0]] = ruw(q["values"]["bufferView"], q["values"].get("byteOffset", 0), t, k, q["count"])
            return m
        N = j["nodes"]; s.ouder = {c: i for i, q in enumerate(N) for c in q.get("children", [])}; s.naam = [q.get("name", "") for q in N]; s.glob = {}
        def lok(q):
            m = np.eye(4); x, y, z, w = q.get("rotation", (0, 0, 0, 1)); m[:3, :3] = np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]]) * np.array(q.get("scale", (1, 1, 1))); m[:3, 3] = q.get("translation", (0, 0, 0)); return m
        def g(i):
            if i not in s.glob: s.glob[i] = (g(s.ouder[i]) if i in s.ouder else np.eye(4)) @ lok(N[i])
            return s.glob[i]
        for i in range(len(N)): g(i)
        s.bot = sorted({k for sk in j["skins"] for k in sk["joints"]} | {i for i in range(len(N)) if s.naam[i] == "Root"}); s.rust = {i: C @ s.glob[i] @ C.T @ X90 for i in s.bot}; s.delen = []; beeld = {}
        for q in N:
            if "mesh" not in q or "skin" not in q: continue
            me = j["meshes"][q["mesh"]]; sk = j["skins"][q["skin"]]["joints"]; ibm = acc(j["skins"][q["skin"]]["inverseBindMatrices"]).reshape(-1, 4, 4).transpose(0, 2, 1); mn = me.get("extras", {}).get("targetNames") or me["primitives"][0].get("extras", {}).get("targetNames") or []
            for p in me["primitives"]:
                A = p["attributes"]; J = acc(A["JOINTS_0"]).astype(int); W = acc(A["WEIGHTS_0"]).astype(float); W /= W.sum(1, keepdims=True).clip(1e-9); mt = j["materials"][p["material"]]; pb = mt.get("pbrMetallicRoughness", {}); kl = np.array(pb.get("baseColorFactor", (1, 1, 1, 1)), float); tex = None
                if "baseColorTexture" in pb:
                    i = j["textures"][pb["baseColorTexture"]["index"]]["source"]
                    if i not in beeld: v = j["bufferViews"][j["images"][i]["bufferView"]]; q_ = np.asarray(Image.open(io.BytesIO(bin_[v.get("byteOffset", 0):v.get("byteOffset", 0) + v["byteLength"]])).convert("RGBA")); beeld[i] = q_
                    tex = beeld[i]
                mor = {nm.split("Fcl_")[-1]: acc(t["POSITION"]) for nm, t in zip(mn, p.get("targets", [])) if "Fcl_" in nm}
                s.delen.append(dict(sk=sk, ibm=ibm, P=acc(A["POSITION"]).astype(float), N=acc(A["NORMAL"]).astype(float), J=J, W=W, F=acc(p["indices"]).reshape(-1, 3).astype(int), uv=acc(A["TEXCOORD_0"]).astype(float), kl=kl, tex=tex, mor=mor, stand=mt.get("alphaMode", "OPAQUE"), huid=any(q in mt["name"] for q in ("FACE", "EYE", "SKIN")), naam=mt["name"]))

    def zet(s, basis, plek, extra=(), lach={}):
        """extra = [(bot, 3x3 in de wereld)], elk om het eigen begin van het bot."""
        s.pose = {}; s.plek = np.array(plek, float).reshape(4, 4); extra = dict(extra)
        def h(i):
            if i in s.pose: return s.pose[i]
            o = s.ouder.get(i); B = np.array(basis.get(s.naam[i], np.eye(4))).reshape(4, 4); m = s.pose[i] = (h(o) @ np.linalg.inv(s.rust[o]) if o in s.rust else np.eye(4)) @ s.rust[i] @ B
            if s.naam[i] in extra: m[:3, :3] = extra[s.naam[i]] @ m[:3, :3]
            return m
        for i in s.bot: h(i)
        s.net = []
        for q in s.delen:
            P = q["P"].copy()
            for k, w in lach.items():
                if k in q["mor"]: P += w * q["mor"][k]
            M = np.stack([s.plek @ s.pose[b] @ np.linalg.inv(X90) @ C @ q["ibm"][k] for k, b in enumerate(q["sk"])]); V = np.einsum("vkij,vk->vij", M[q["J"]], q["W"]); s.net.append((np.einsum("vij,vj->vi", V[:, :3, :3], P) + V[:, :3, 3], np.einsum("vij,vj->vi", V[:, :3, :3], q["N"]), q))

    def p(s, naam): return (s.plek @ s.pose[s.naam.index("J_Bip_" + naam)])[:3, 3]


def paar(f, w, map_):
    """Zelfde stappen als zet() in touchset.py."""
    houding, zweef = w["houding"], w.get("zweef")
    if houding == "rust": volg = "GD"; basis = [{}, {}]; plek = [np.eye(4), np.eye(4)]; plek[0][0, 3], plek[1][0, 3] = .70, -.70
    else: J = json.load(open(f"{map_}/{plan.HOUDING[houding]}.json")); volg = [n[0] for n in J["paar"].split("+")]; basis = J["botten"]; plek = J["plek"]
    R = [f[n] for n in volg]
    for r, b, q in zip(R, basis, plek): r.zet(b, q)
    d = R[1].p("C_Hips") - R[0].p("C_Hips"); d[2] = 0; d /= np.linalg.norm(d); V = np.cross(d, Z); teen = R[0].p("L_ToeBase") - R[0].p("L_Foot"); teen = teen @ V / np.linalg.norm(teen[:2]); naast = abs(teen) > .5
    if teen < -.2: V = -V
    if w.get("achter"): V = -V
    for r, n, b, q, ander in zip(R, volg, basis, plek, (d, -d)): r.zet(b, q, plan.hoofd(w["hoofd"][n], V if naast else ander, ander if naast else V, draai) if "hoofd" in w else (), w.get("lach", {}))
    mid = (R[0].p("C_Hips") + R[1].p("C_Hips")) / 2; mid[2] = 0; O = np.stack([np.cross(Z, V), -V, Z]); hk = min(((np.linalg.norm(R[0].p(a + "_Middle1") - R[1].p(b + "_Middle1")), a, b) for a in "LR" for b in "LR"))
    hand = sum(r.p(k + q) for r, k in zip(R, hk[1:]) for q in ("_Middle1", "_Hand")) / 4
    if zweef: s = d * .075 + V * .02 + Z * .012; R[1].net = [(P + s, N, q) for P, N, q in R[1].net]
    return R, O, mid, O @ (hand - mid), hk


def lampen(l, a, hand, gez):
    """Zelfde lampen als touchset.py: (plek, watt, kleur). gez = midden van het gezicht rechts."""
    return [(p, w, np.array(k)) for p, w, k in plan.lampen(l, hand, gez)], l["wereld"] * np.array(a["vul"])


def teken(f, naam, uitsnede, licht, map_, schaal=.5, over=2):
    w = plan.BEELD[naam]; l = plan.LICHT[licht]; R, O, mid, hand, hk = paar(f, w, map_); k = w[uitsnede]; doel, plek = plan.camera(k, hand, (0, 0, 0)); W, H = (round(q * schaal) * over for q in w["px"])
    z = np.array(doel) - plek; z /= np.linalg.norm(z); x = np.cross(z, Z); x /= np.linalg.norm(x); y = np.cross(x, z); gez = max((O @ (r.p("C_Head") - mid) for r in R), key=lambda q: q[0]); L, wereld = lampen(l, plan.ACHTER["teal"], hand, gez)
    zb = np.full((H, W), 1e9, "f4"); wie = np.full((H, W), -1); BB = np.zeros((H, W, 3), "f4"); LIJST = []; kleur = np.tile(np.array((.075, .235, .235)), (H, W, 1)); fig = np.zeros((H, W), bool); laat = []
    def verf(q, uv):
        al = np.tile(q["kl"], (len(uv), 1))
        if q["tex"] is not None: h_, w_ = q["tex"].shape[:2]; t = q["tex"][(uv[:, 1] % 1 * h_).astype(int) % h_, (uv[:, 0] % 1 * w_).astype(int) % w_]; al = np.c_[al[:, :3] * TAB[t[:, :3]], al[:, 3] * t[:, 3] / 255]
        return al
    def belicht(q, al, nn, pp):
        nn = nn / np.linalg.norm(nn, axis=1, keepdims=True).clip(1e-9); nn = nn * (np.sign((nn * (np.array(plek) - pp)).sum(1, keepdims=True)) + 1e-9); E = np.tile(wereld, (len(pp), 1))
        for lp, watt, lk in L: r = np.array(lp) - pp; r2 = (r * r).sum(1, keepdims=True); E += watt / (np.pi ** 2 * r2) * ((nn * r).sum(1, keepdims=True) / np.sqrt(r2)).clip(0) * lk
        return al[:, :3] * (E * .95 + (l["huid"] if q["huid"] else l["stof"]))
    def tri(k, meng):
        s, zc, n, p, uv, q = LIJST[k]; x0, x1 = max(0, int(s[:, 0].min())), min(W, int(s[:, 0].max()) + 2); y0, y1 = max(0, int(s[:, 1].min())), min(H, int(s[:, 1].max()) + 2)
        if x0 >= x1 or y0 >= y1: return
        (ax, ay), (bx, by), (cx, cy) = s.tolist(); det = (by - cy) * (ax - cx) + (cx - bx) * (ay - cy)
        if abs(det) < 1e-9: return
        gx = np.arange(x0, x1) + .5; gy = np.arange(y0, y1)[:, None] + .5; a = ((by - cy) * (gx - cx) + (cx - bx) * (gy - cy)) / det; b = ((cy - ay) * (gx - cx) + (ax - cx) * (gy - cy)) / det; c = 1 - a - b
        zz = a * zc[0] + b * zc[1] + c * zc[2]; sn = (slice(y0, y1), slice(x0, x1)); m = (a >= -1e-6) & (b >= -1e-6) & (c >= -1e-6) & (zz < zb[sn] + (1e-4 if meng else 0))
        if not m.any(): return
        if meng:
            B = np.c_[a[m], b[m], c[m]]; al = verf(q, B @ uv); g = al[:, 3:4]; kleur[sn][m] = kleur[sn][m] * (1 - g) + belicht(q, al, B @ n, B @ p) * g; return
        if q["stand"] == "MASK": B = np.c_[a[m], b[m], c[m]]; m[m] = verf(q, B @ uv)[:, 3] > .5
        zb[sn][m] = zz[m]; wie[sn][m] = k; BB[sn][m] = np.stack([a[m], b[m], c[m]], 1)
    for r in R:
        for P, N, q in r.net:
            p = (P - mid) @ O.T; n = N @ O.T; v = p - plek; zc = v @ z; s = np.c_[W / 2 + (v @ x) / zc * k["lens"] / 24 * H, H / 2 - (v @ y) / zc * k["lens"] / 24 * H]; F = q["F"]; b = s[F]; F = F[(zc[F].min(1) > .05) & (b[:, :, 0].max(1) > 0) & (b[:, :, 0].min(1) < W) & (b[:, :, 1].max(1) > 0) & (b[:, :, 1].min(1) < H)]
            for t in F:
                LIJST.append((s[t], zc[t], n[t], p[t], q["uv"][t], q))
                if q["stand"] == "BLEND": laat.append((-zc[t].mean(), len(LIJST) - 1))
                else: tri(len(LIJST) - 1, False)
    iy, ix = np.nonzero(wie >= 0); fig[iy, ix] = True; k_ = wie[iy, ix]; B = BB[iy, ix][:, :, None]; uit = np.zeros((len(iy), 3))
    for q in {id(LIJST[t][5]): LIJST[t][5] for t in np.unique(k_)}.values():
        m = np.nonzero(np.array([LIJST[t][5] is q for t in k_.tolist()]))[0]; T = [LIJST[t] for t in k_[m].tolist()]; uit[m] = belicht(q, verf(q, (np.stack([t[4] for t in T]) * B[m]).sum(1)), (np.stack([t[2] for t in T]) * B[m]).sum(1), (np.stack([t[3] for t in T]) * B[m]).sum(1))
    kleur[iy, ix] = uit
    for _, t in sorted(laat): tri(t, True)
    u = (srgb(kleur.clip(0, 1)) * 255).round().astype("u1"); b = Image.fromarray(u).resize((W // over, H // over), Image.BOX); a = np.asarray(b); m = np.asarray(Image.fromarray(fig.astype("u1") * 255).resize(b.size, Image.BOX)) > 127
    return b, hand, hk, 100 * (a.max(2) > 250)[m].mean(), 100 * (a.min(2) > 250)[m].mean()


if __name__ == "__main__":
    G, D, map_, uit, sch, *w = sys.argv[1:]; f = {"G": Figuur(G), "D": Figuur(D)}
    for q in w:
        n, u, l = q.rsplit("-", 2); b, hand, hk, hel, wit = teken(f, n, u, l, map_, float(sch)); b.save(f"{uit}/{q}.png"); print(q, b.size, "hand", hand.round(3), "afstand", round(hk[0], 3), f"boven 250: {hel:.1f}% in een kleur, {wit:.1f}% helemaal wit", flush=True)
