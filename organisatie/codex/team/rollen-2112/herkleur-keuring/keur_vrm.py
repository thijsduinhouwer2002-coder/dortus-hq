"""Keurt een herkleurde VRM tegen het origineel. Onafhankelijk van de bouwer: leest alleen de twee bestanden.
  python -I keur_vrm.py VOOR.vrm NA.vrm --materiaal 10 [--materiaal 12] [--masker MASKER.png] [--marge 4] [--json UIT.json]
Zonder --materiaal mag er niets veranderd zijn. Uitgang 0 = goed, 1 = afgekeurd, 2 = niet te lezen."""
import argparse, hashlib, io, json, math, re, struct, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
Image.MAX_IMAGE_PIXELS = 20000 * 20000
COMP = {5120: "i1", 5121: "u1", 5122: "<i2", 5123: "<u2", 5125: "<u4", 5126: "<f4"}
NUM = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT2": 4, "MAT3": 9, "MAT4": 16}
# Grenzen voor schaduw en plooien: GOK, geijkt op toets.py (zie LEESMIJ).
RANG_MIN, PLOOI_MIN, CONTRAST_MIN, CONTRAST_MAX, KLEM_MAX = 0.90, 0.80, 0.35, 3.0, 0.05
FOUT, WAARSCHUWING, GOED = [], [], []


def eis(ok, tekst, detail=""):
    (GOED if ok else FOUT).append(tekst if ok else f"{tekst}: {detail}" if detail else tekst)
    return ok


class Glb:
    def __init__(s, pad):
        d = open(pad, "rb").read()
        s.fouten = f = []
        if len(d) < 20 or d[:4] != b"glTF":
            raise ValueError("geen glTF-binair bestand")
        _, versie, lengte = struct.unpack_from("<4sII", d, 0)
        if versie != 2: f.append(f"versie {versie}, moet 2 zijn")
        if lengte != len(d): f.append(f"kop zegt {lengte} bytes, bestand heeft {len(d)}")
        pos, delen = 12, []
        while pos + 8 <= len(d):
            n, soort = struct.unpack_from("<II", d, pos)
            if n % 4: f.append(f"blok op {pos} niet op 4 bytes uitgelijnd")
            if pos + 8 + n > len(d): f.append(f"blok op {pos} loopt buiten het bestand")
            delen.append((soort, d[pos + 8:pos + 8 + n])); pos += 8 + n
        if not delen or delen[0][0] != 0x4E4F534A: raise ValueError("eerste blok is geen JSON")
        s.j = json.loads(delen[0][1].decode("utf-8"))
        s.b = delen[1][1] if len(delen) > 1 and delen[1][0] == 0x004E4942 else b""
        buf = s.j.get("buffers", [])
        if len(buf) != 1 or "uri" in buf[0]: f.append("verwacht precies één ingesloten buffer")
        elif not 0 <= len(s.b) - buf[0]["byteLength"] <= 3: f.append(f"buffer {buf[0]['byteLength']} bytes, blok {len(s.b)}")
        for i, v in enumerate(s.j.get("bufferViews", [])):
            if v.get("byteOffset", 0) + v["byteLength"] > len(s.b): f.append(f"bufferView {i} loopt buiten de buffer")
        for i in range(len(s.j.get("accessors", []))):
            try: s.acc(i)
            except Exception as e: f.append(f"accessor {i}: {e}")

    def view(s, i):
        v = s.j["bufferViews"][i]; o = v.get("byteOffset", 0)
        return s.b[o:o + v["byteLength"]]

    def acc(s, i):
        a = s.j["accessors"][i]; dt = np.dtype(COMP[a["componentType"]]); k = NUM[a["type"]]; n = a["count"]
        if "bufferView" in a:
            v = s.j["bufferViews"][a["bufferView"]]; o = v.get("byteOffset", 0) + a.get("byteOffset", 0)
            if o % dt.itemsize: raise ValueError("niet uitgelijnd")
            stap = v.get("byteStride") or dt.itemsize * k
            if n and a.get("byteOffset", 0) + stap * (n - 1) + dt.itemsize * k > v["byteLength"]: raise ValueError("loopt buiten zijn bufferView")
            r = np.ndarray((n, k), dt, s.b, o, (stap, dt.itemsize)).copy()
        else:
            r = np.zeros((n, k), dt)
        if "sparse" in a:
            q = a["sparse"]; ix, w = q["indices"], q["values"]
            I = np.frombuffer(s.view(ix["bufferView"]), COMP[ix["componentType"]], q["count"], ix.get("byteOffset", 0))
            r[I] = np.frombuffer(s.view(w["bufferView"]), dt, q["count"] * k, w.get("byteOffset", 0)).reshape(-1, k)
        return r

    def beeld_bytes(s, i):
        m = s.j["images"][i]
        if "bufferView" not in m: raise ValueError("textuur niet ingesloten")
        return s.view(m["bufferView"])


def verschillen(a, b, pad=""):
    """Alle paden waar twee JSON-waarden verschillen."""
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            p = f"{pad}/{k}"
            if k not in b: yield p, "ontbreekt na herkleuren"
            elif k not in a: yield p, "is nieuw"
            else: yield from verschillen(a[k], b[k], p)
    elif isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b): yield pad, f"{len(a)} werd {len(b)} stuks"
        for i, (x, y) in enumerate(zip(a, b)): yield from verschillen(x, y, f"{pad}/{i}")
    elif isinstance(a, bool) != isinstance(b, bool) or a != b:
        yield pad, f"{str(a)[:50]!r} werd {str(b)[:50]!r}"


SOORT = [  # (naam in de uitslag, patroon op het JSON-pad); eerste treffer telt
    ("licentie en meta", r"^/extensions/(VRM|VRMC_vrm)/meta|^/asset/copyright"),
    ("gezichtsuitdrukkingen", r"^/extensions/VRM/blendShapeMaster|^/extensions/VRMC_vrm/expressions"),
    ("veerbotten", r"^/extensions/VRM/secondaryAnimation|^/extensions/VRMC_springBone"),
    ("menselijke botten", r"^/extensions/VRM/humanoid|^/extensions/VRMC_vrm/humanoid"),
    ("kijkrichting en eerste persoon", r"^/extensions/VRM/firstPerson|^/extensions/VRMC_vrm/(lookAt|firstPerson)"),
    ("materiaalvelden", r"^/extensions/VRM/materialProperties|^/materials"),
    ("knopen", r"^/(nodes|scenes?)(/|$)"), ("huid", r"^/skins"), ("animaties", r"^/animations"),
    ("meshes en vormdoelen", r"^/meshes"), ("texturen en samplers", r"^/(textures|samplers|images)"),
    ("rest van het bestand", r"")]


def keur_json(v, n):
    for k in v.j.get("extensions", {}): eis(k in n.j.get("extensions", {}), f"VRM-gegevens {k} aanwezig", "hele blok weg, dit is geen VRM meer")
    a, b = json.loads(json.dumps(v.j)), json.loads(json.dumps(n.j))
    for x in (a, b):  # plek in de buffer mag schuiven, de inhoud toetsen we apart
        x.pop("buffers", None); x.pop("bufferViews", None)
        for m in x.get("images", []): m.pop("bufferView", None)
        for q in x.get("accessors", []):
            for k in ("bufferView", "byteOffset", "sparse"): q.pop(k, None)
    ga, gb = a.get("asset", {}).pop("generator", None), b.get("asset", {}).pop("generator", None)
    if ga != gb: WAARSCHUWING.append(f"asset.generator: {ga!r} werd {gb!r}")
    per = {naam: [] for naam, _ in SOORT}
    for p, w in verschillen(a, b):
        per[next(naam for naam, r in SOORT if re.search(r, p))].append(f"{p} {w}")
    for naam, l in per.items(): eis(not l, f"{naam} gelijk", f"{len(l)} verschil(len), eerst: {'; '.join(l[:3])}")


def rollen(g):
    """Waar elke accessor voor dient, zodat de melding zegt wat er stuk is."""
    r = {}
    for m in g.j.get("meshes", []):
        for p in m["primitives"]:
            for k, i in p["attributes"].items(): r[i] = "gewichten" if k.startswith(("JOINTS", "WEIGHTS")) else "vorm (punten, normalen, UV)"
            if "indices" in p: r[p["indices"]] = "vorm (punten, normalen, UV)"
            for t in p.get("targets", []):
                for i in t.values(): r[i] = "vormdoelen van gezicht en lijf"
    for s in g.j.get("skins", []):
        if "inverseBindMatrices" in s: r[s["inverseBindMatrices"]] = "huidmatrices"
    for an in g.j.get("animations", []):
        for s in an["samplers"]: r[s["input"]] = r[s["output"]] = "animatiegegevens"
    return r


def keur_data(v, n):
    r, fout = rollen(v), {}
    na = len(v.j.get("accessors", []))
    for i in range(na):
        naam = r.get(i, "overige gegevens"); fout.setdefault(naam, [])
        try: gelijk = v.acc(i).tobytes() == n.acc(i).tobytes()
        except Exception as e: gelijk = False
        if not gelijk: fout[naam].append(i)
    for naam, l in fout.items(): eis(not l, f"{naam} byte voor byte gelijk", f"accessors {l[:6]} anders")


def tex_van(g, m):
    """Texturen van materiaal m: {beeldnummer: {rol}}. Rol kleur = hoofdkleur of schaduwkleur."""
    uit, T = {}, g.j.get("textures", [])
    def bij(t, rol):
        if t is None or not 0 <= t < len(T): return
        s = T[t].get("source", T[t].get("extensions", {}).get("KHR_texture_basisu", {}).get("source"))
        if s is not None: uit.setdefault(s, set()).add(rol)
    def loop(x, naam=""):
        if isinstance(x, dict):
            for k, w in x.items():
                if k.endswith("Texture") and isinstance(w, dict) and "index" in w: bij(w["index"], k)
                else: loop(w, k)
    loop(g.j["materials"][m])
    P = g.j.get("extensions", {}).get("VRM", {}).get("materialProperties", [])
    if m < len(P):
        for k, t in P[m].get("textureProperties", {}).items(): bij(t, k)
    return uit


KLEUR = {"baseColorTexture", "_MainTex"}; SCHADUW = {"shadeMultiplyTexture", "_ShadeTexture"}


def uv_masker(g, mats, maat, marge):
    """Pixels die driehoeken met deze materialen gebruiken (met wrap), plus marge."""
    W, H = maat; im = Image.new("L", maat); dr = ImageDraw.Draw(im)
    for mesh in g.j.get("meshes", []):
        for p in mesh["primitives"]:
            if p.get("material") not in mats or p.get("mode", 4) != 4: continue
            mat = g.j["materials"][p["material"]]; t = mat.get("pbrMetallicRoughness", {}).get("baseColorTexture", {})
            x = t.get("extensions", {}).get("KHR_texture_transform", {})
            a = p["attributes"].get(f"TEXCOORD_{x.get('texCoord', t.get('texCoord', 0))}")
            if a is None: continue
            uv = g.acc(a).astype(float); ct = g.j["accessors"][a]["componentType"]
            if ct in (5121, 5123): uv /= {5121: 255, 5123: 65535}[ct]
            sc, of, ro = x.get("scale", [1, 1]), x.get("offset", [0, 0]), x.get("rotation", 0)
            u, w = uv[:, 0] * sc[0], uv[:, 1] * sc[1]
            uv = np.c_[math.cos(ro) * u + math.sin(ro) * w + of[0], -math.sin(ro) * u + math.cos(ro) * w + of[1]]
            P = g.j.get("extensions", {}).get("VRM", {}).get("materialProperties", [])
            if p["material"] < len(P) and P[p["material"]].get("vectorProperties", {}).get("_MainTex", [0, 0, 1, 1]) != [0, 0, 1, 1]:
                WAARSCHUWING.append(f"materiaal {p['material']}: verschoven _MainTex, het gebied kan niet kloppen")
            I = g.acc(p["indices"])[:, 0] if "indices" in p else np.arange(len(uv))
            tri = uv[I[:len(I) // 3 * 3].reshape(-1, 3)]; tri = tri[np.isfinite(tri).all((1, 2))]
            tri = np.unique(np.round(tri - np.floor(tri.min(1, keepdims=True) + 1e-9), 7), axis=0)
            for q in tri:
                hoog = np.minimum(np.floor(q.max(0) - 1e-9), 3).astype(int)
                for ox in range(hoog[0] + 1):
                    for oy in range(hoog[1] + 1):
                        pt = [((c[0] - ox) * W - .5, (c[1] - oy) * H - .5) for c in q]; dr.polygon(pt, fill=255, outline=255)
    if marge: im = im.filter(ImageFilter.MaxFilter(2 * marge + 1))
    return np.asarray(im) > 0


def licht(rgb):
    """CIE L* (0 tot 100) uit sRGB."""
    c = rgb.astype(np.float32) / 255; c = np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
    y = c @ np.array([.2126, .7152, .0722], np.float32); return np.where(y > .008856, 116 * np.cbrt(y) - 16, 903.3 * y)


def vaag(x, m, r):
    """Gemiddelde in een vierkant van 2r+1, alleen over pixels in masker m."""
    def som(q):
        c = np.pad(np.cumsum(np.cumsum(np.pad(q.astype(np.float64), r), 0), 1), ((1, 0), (1, 0))); k = 2 * r + 1
        return c[k:, k:] - c[:-k, k:] - c[k:, :-k] + c[:-k, :-k]
    return som(x * m) / np.maximum(som(m), 1)


def corr(a, b):
    a, b = a - a.mean(), b - b.mean(); d = math.sqrt((a * a).sum() * (b * b).sum()); return float((a * b).sum() / d) if d > 0 else 0.0


def rang(x):
    _, inv, n = np.unique(np.round(x, 1), return_inverse=True, return_counts=True); return (np.cumsum(n) - (n - 1) / 2)[inv]


def keur_schaduw(A, B, m, naam, tegel=128):
    """Blijven schaduw (grote lijn) en plooien (fijn) in het herkleurde gebied? Per tegel en over alles."""
    La, Lb = licht(A[..., :3]), licht(B[..., :3]); r = max(2, min(A.shape[:2]) // 64)
    Da, Db = La - vaag(La, m, r), Lb - vaag(Lb, m, r); rij = []
    def meet(z):
        w = m[z]; a, b, da, db = La[z][w], Lb[z][w], Da[z][w], Db[z][w]
        return dict(licht_voor=round(float(a.mean()), 1), licht_na=round(float(b.mean()), 1), rang=round(corr(rang(a), rang(b)), 3),
                    plooi=round(corr(da, db), 3), contrast=round(float(db.std() / max(da.std(), 1e-6)), 2), plooi_voor=float(da.std()))
    alles = meet(np.s_[:, :])
    for y in range(0, m.shape[0], tegel):
        for x in range(0, m.shape[1], tegel):
            z = np.s_[y:y + tegel, x:x + tegel]; aantal = int(m[z].sum())
            if aantal >= 400:
                q = meet(z)
                if q["plooi_voor"] >= 1.0: rij.append((aantal, q))   # effen tegels zeggen niets
    slecht = sum(g for g, q in rij if q["plooi"] < PLOOI_MIN or not CONTRAST_MIN <= q["contrast"] <= CONTRAST_MAX)
    deel = slecht / max(1, sum(g for g, _ in rij)); klem = lambda X: float(((X[..., :3][m] == 0) | (X[..., :3][m] == 255)).all(1).mean())
    extra = klem(B) - klem(A)
    print(f"  schaduw {naam}: licht {alles['licht_voor']} naar {alles['licht_na']}, volgorde {alles['rang']}, plooien {alles['plooi']}, "
          f"contrast x{alles['contrast']}, slechte tegels {deel:.0%} van {len(rij)}, extra zwart of wit {extra:.1%}")
    if alles["plooi_voor"] < 0.5: WAARSCHUWING.append(f"{naam}: origineel is bijna effen, schaduw niet te beoordelen"); return alles
    eis(alles["rang"] >= RANG_MIN, f"{naam}: licht en donker in dezelfde volgorde", f"{alles['rang']} (minstens {RANG_MIN})")
    eis(alles["plooi"] >= PLOOI_MIN and deel <= .2, f"{naam}: plooien blijven", f"overeenkomst {alles['plooi']}, {deel:.0%} van de tegels slecht")
    eis(CONTRAST_MIN <= alles["contrast"] <= CONTRAST_MAX, f"{naam}: contrast van de plooien blijft", f"x{alles['contrast']} (tussen {CONTRAST_MIN} en {CONTRAST_MAX})")
    eis(extra <= KLEM_MAX, f"{naam}: geen dichtgelopen zwart of wit", f"{extra:.1%} extra")
    return alles


def keur_beelden(v, n, mats, masker, marge):
    nb = len(v.j.get("images", []))
    if nb != len(n.j.get("images", [])): return
    mag, rol = {}, {}
    for m in mats:
        for b, r in tex_van(v, m).items():
            if r & (KLEUR | SCHADUW): mag.setdefault(b, set()).add(m); rol.setdefault(b, set()).update(r)
    print("  mag veranderen: " + (", ".join(f"beeld {b} ({v.j['images'][b].get('name')})" for b in sorted(mag)) or "geen enkel beeld"))
    anders = []
    for i in range(nb):
        naam = f"beeld {i} ({v.j['images'][i].get('name')})"
        try: x, y = v.beeld_bytes(i), n.beeld_bytes(i)
        except Exception as e: eis(False, f"{naam} leesbaar", str(e)); continue
        if x == y: continue
        try: p, q = Image.open(io.BytesIO(x)), Image.open(io.BytesIO(y)); p.load(); q.load()
        except Exception as e: eis(False, f"{naam} leesbaar", str(e)); continue
        if not eis((p.size, p.mode, p.format) == (q.size, q.mode, q.format), f"{naam}: maat en soort gelijk", f"{p.size, p.mode, p.format} werd {q.size, q.mode, q.format}"): continue
        for k in ("gamma", "srgb", "icc_profile", "chromaticity", "transparency"):
            if p.info.get(k) != q.info.get(k): eis(False, f"{naam}: kleurprofiel gelijk", k)
        A, B = np.asarray(p.convert("RGBA")), np.asarray(q.convert("RGBA")); d = (A != B).any(2)
        if not d.any(): WAARSCHUWING.append(f"{naam}: opnieuw ingepakt, pixels gelijk"); continue
        anders.append(i)
        if not eis(i in mag, f"{naam}: mocht veranderen", f"{int(d.sum())} pixels anders, hoort niet bij het gekozen materiaal"): continue
        eis((A[..., 3] == B[..., 3]).all(), f"{naam}: doorzichtigheid gelijk", f"{int((A[..., 3] != B[..., 3]).sum())} pixels")
        eigen = uv_masker(v, mag[i], p.size, 0); ruim = uv_masker(v, mag[i], p.size, marge)
        ander = {m for m in range(len(v.j["materials"])) if m not in mats and i in tex_van(v, m)}
        if ander:
            w = uv_masker(v, ander, p.size, 0) & ~eigen
            eis(not (d & w).any(), f"{naam}: andere materialen op dit beeld onaangeroerd", f"{int((d & w).sum())} pixels van materiaal {sorted(ander)}")
            if (uv_masker(v, ander, p.size, 0) & eigen).any(): WAARSCHUWING.append(f"{naam}: materiaal {sorted(ander)} gebruikt dezelfde pixels en kleurt dus mee")
        if masker is not None:
            M = np.asarray(Image.open(masker).convert("L").resize(p.size, Image.NEAREST)) > 0
            eis(not (d & ~M).any(), f"{naam}: buiten het masker elke pixel gelijk", f"{int((d & ~M).sum())} pixels anders"); ruim = ruim | M; eigen = eigen & M
        buiten = d & ~ruim
        if buiten.any(): (FOUT if masker is not None else WAARSCHUWING).append(f"{naam}: {int(buiten.sum())} pixels anders die geen enkel vlak van de keuze gebruikt")
        zicht = eigen & (A[..., 3] > 8)
        if zicht.sum() < 400: WAARSCHUWING.append(f"{naam}: gebied te klein om schaduw te meten"); continue
        geraakt = (d & zicht).sum() / zicht.sum()
        if geraakt < .5: WAARSCHUWING.append(f"{naam}: maar {geraakt:.0%} van het gekozen gebied is veranderd")
        keur_schaduw(A, B, zicht & d if geraakt < .5 else zicht, naam)
    if mats: eis(bool(anders), "er is echt iets herkleurd", "geen enkele pixel anders")
    for b in mag:   # hoofdkleur en schaduwkleur in twee aparte beelden: beide mee
        if b not in anders: WAARSCHUWING.append(f"beeld {b} ({v.j['images'][b].get('name')}, {'/'.join(sorted(rol[b]))}) van het gekozen materiaal is niet veranderd")


def tint(v, mats):
    """De schaduwkleur is een materiaalveld en blijft staan: meld het als die sterk gekleurd is."""
    P = v.j.get("extensions", {}).get("VRM", {}).get("materialProperties", [])
    for m in mats:
        c = P[m].get("vectorProperties", {}).get("_ShadeColor") if m < len(P) else v.j["materials"][m].get("extensions", {}).get("VRMC_materials_mtoon", {}).get("shadeColorFactor")
        if c and max(c[:3]) - min(c[:3]) > .15: WAARSCHUWING.append(f"materiaal {m}: vaste schaduwkleur {[round(x, 2) for x in c[:3]]} kleurt de schaduwkant ook na herkleuren; met eigen ogen bekijken")


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("voor"); ap.add_argument("na"); ap.add_argument("--materiaal", type=int, action="append", default=[])
    ap.add_argument("--masker"); ap.add_argument("--marge", type=int, default=4); ap.add_argument("--json"); o = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    try: v = Glb(o.voor)
    except Exception as e: print("ORIGINEEL NIET LEESBAAR:", e); return 2
    if v.fouten: print("ORIGINEEL al ongeldig:", "; ".join(v.fouten[:3])); return 2
    if any(not 0 <= m < len(v.j["materials"]) for m in o.materiaal): print("materiaalnummer bestaat niet"); return 2
    E = v.j.get("extensions", {}); soort = "VRM 1.0" if "VRMC_vrm" in E else "VRM 0.x" if "VRM" in E else "geen VRM"
    print(f"{soort}, {len(v.j.get('nodes', []))} knopen, {len(v.j.get('images', []))} beelden; gekozen: {[v.j['materials'][m].get('name') for m in o.materiaal]}")
    if soort == "geen VRM": print("origineel heeft geen VRM-gegevens"); return 2
    M = E.get("VRMC_vrm", E.get("VRM", {})).get("meta", {})
    if M.get("modification") == "prohibited" or re.search("ND|Prohibited", str(M.get("licenseName", ""))): WAARSCHUWING.append("de licentie van deze avatar staat aanpassen of verspreiden mogelijk niet toe")
    try: n = Glb(o.na)
    except Exception as e: FOUT.append(f"container geldig: {e}"); n = None
    if n is not None:
        eis(not n.fouten, "container geldig", "; ".join(n.fouten[:3])); keur_json(v, n)
        try: keur_data(v, n); keur_beelden(v, n, o.materiaal, o.masker, o.marge); tint(v, o.materiaal)
        except Exception as e: FOUT.append(f"vergelijken lukte niet: {e!r}")
    for w in dict.fromkeys(WAARSCHUWING): print("LET OP ", w)
    for f in FOUT: print("FOUT   ", f)
    print(f"UITSLAG: {'AFGEKEURD' if FOUT else 'GOED'} ({len(GOED)} goed, {len(FOUT)} fout, {len(set(WAARSCHUWING))} let op)")
    if o.json: json.dump({"goed": not FOUT, "fout": FOUT, "let_op": WAARSCHUWING, "goede_punten": GOED}, open(o.json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return 1 if FOUT else 0


if __name__ == "__main__":
    sys.exit(main())
