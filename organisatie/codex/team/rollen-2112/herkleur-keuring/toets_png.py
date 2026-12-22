"""Toetst keur_png.py: goede herkleuringen slagen, kapotte vallen af om de juiste reden.
  python -I toets_png.py AvatarSample_D.vrm      (haalt de texturen uit de VRM; tijdelijke bestanden, laat niets achter)"""
import io, json, os, struct, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageFilter
KEUR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "keur_png.py")
ROZE, BLAUW, ZWART, GEEL, WIT = (240, 130, 180), (70, 130, 220), (45, 45, 60), (225, 185, 80), (235, 235, 235)


def verf(a, doel, M=None, k=.7):
    """Eerlijke herkleuring: licht en donker blijven, het gemiddelde wordt de gekozen kleur."""
    M = a[..., 3] > 8 if M is None else M; rgb = a[..., :3].astype(float); y = rgb @ [.299, .587, .114]; z = M & (a[..., 3] > 8)
    d = np.array(doel, float); dy = d @ [.299, .587, .114]; v = (y - y[z].mean()) * k; op, neer = 255 - dy, dy  # zacht afvlakken, zodat niets dichtloopt
    q = (dy + np.where(v > 0, op * np.tanh(v / max(op, 1)), neer * np.tanh(v / max(neer, 1))))[..., None]
    n = np.where(q <= dy, d * q / dy, d + (255 - d) * (q - dy) / (255 - dy)); uit = a.copy(); uit[..., :3][M] = np.clip(np.round(n), 0, 255)[M]; return uit


def main():
    if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    d = open(sys.argv[1], "rb").read(); n, = struct.unpack_from("<I", d, 12); j = json.loads(d[20:20 + n]); b = d[28 + n:]; mis = 0
    def uit_vrm(i): v = j["bufferViews"][j["images"][i]["bufferView"]]; return np.asarray(Image.open(io.BytesIO(b[v.get("byteOffset", 0):][:v["byteLength"]])).convert("RGBA")).copy()
    haar, trui, broek = uit_vrm(24), uit_vrm(17), uit_vrm(19)
    with tempfile.TemporaryDirectory() as T:
        for m in ("voor", "na"): os.mkdir(os.path.join(T, m))
        def zet(m, naam, a, **k): p = os.path.join(T, m, naam); (a if isinstance(a, Image.Image) else Image.fromarray(a)).save(p, compress_level=1, **k); return p
        def proef(naam, reden, a, x, kleur, M=None, na="t.png", **k):
            nonlocal mis; va, nb, uit = zet("voor", "t.png", a), zet("na", na, x, **k), os.path.join(T, "u.json"); c = [sys.executable, "-I", KEUR, va, nb, "--kleur", "#%02x%02x%02x" % kleur, "--json", uit]
            if M is not None: mp = os.path.join(T, "m.png"); Image.fromarray((M * 255).astype(np.uint8)).save(mp); c += ["--masker", mp]
            draai(naam, reden, c, uit); os.remove(nb)
        def draai(naam, reden, c, uit):
            nonlocal mis
            if os.path.exists(uit): os.remove(uit)
            r = subprocess.run(c, capture_output=True, text=True, encoding="utf-8"); f = json.load(open(uit, encoding="utf-8"))["fout"] if os.path.exists(uit) else ["GEEN UITSLAG " + r.stderr[-300:]]
            ok = (r.returncode == 0 and not f) if reden is None else (r.returncode == 1 and any(reden in q for q in f)); mis += not ok
            print("OK  " if ok else "MIS ", "moet slagen  |" if reden is None else "moet afvallen|", naam, "|", f[0][:170] if f else "goed", f"(+{len(f) - 1} meer)" if len(f) > 1 else "")
            for l in r.stdout.splitlines():
                if l.startswith("  ") and (reden is None or not ok): print("       " + l.strip())
        proef("bruin haar naar roze", None, haar, verf(haar, ROZE), ROZE)
        proef("trui naar bijna zwart", None, trui, verf(trui, ZWART, k=.5), ZWART); proef("trui naar okergeel", None, trui, verf(trui, GEEL, k=.7), GEEL)
        proef("broek naar wit", None, broek, verf(broek, WIT, k=1.0), WIT); proef("broek naar blauw", None, broek, verf(broek, BLAUW), BLAUW)
        # Rood vlak met plooien op een grijze ondergrond, met zachte rand: het lastige geval voor kleurranden.
        yy, xx = np.mgrid[:512, :512]; zacht = np.asarray(Image.fromarray(((np.hypot(xx - 256, yy - 256) < 150) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))) / 255.
        pl = 1 + .18 * np.sin(xx / 9) + .1 * np.sin(yy / 23); grond = np.array([120, 125, 120]) * pl[..., None]; vlak = lambda c: np.array(c) * pl[..., None]
        maak = lambda c: np.dstack([np.clip(np.round(grond * (1 - zacht[..., None]) + vlak(c) * zacht[..., None]), 0, 255).astype(np.uint8), np.full((512, 512), 255, np.uint8)])
        S, MR = maak((190, 40, 45)), zacht > 0; goed = maak(BLAUW); proef("vlak met zachte rand, overgang mee", None, S, goed, BLAUW, MR)
        rond = zacht > .9; proef("masker te krap, rode streep blijft", "kleurrand", S, np.where(rond[..., None], goed, S), BLAUW, rond)
        proef("rand binnen het masker niet mee", "kleurrand", S, np.where((zacht > .98)[..., None], goed, S), BLAUW, zacht > .02)
        M = np.zeros(trui.shape[:2], bool); M[600:1400, 500:1500] = True; deel = verf(trui, BLAUW, M); proef("stuk van de trui met masker", None, trui, deel, BLAUW, M)
        x = deel.copy(); x[100, 100, 0] ^= 1; proef("één pixel buiten het gebied", "buiten het gebied", trui, x, BLAUW, M)
        r = verf(haar, ROZE); x = r.copy(); x[300, 200, 3] ^= 1; proef("één alfapixel anders", "alfa pixel voor pixel", haar, x, ROZE)
        gat = haar.copy(); gat[:200, :, 3] = 0; x = verf(gat, ROZE); x[:200, :, :3] = 0; proef("doorzichtige pixels zwart gemaakt (canvas)", "buiten het gebied", gat, x, ROZE)
        half = haar.copy(); half[..., 3] = 90; x = verf(half, ROZE); g = np.zeros(haar.shape[:2], bool); g[:, :200] = True; y = half.copy(); y[g] = x[g]; q = y.astype(float); q[..., :3] = np.round(np.round(q[..., :3] * 90 / 255) * 255 / 90); q = np.clip(q, 0, 255).astype(np.uint8)
        proef("halfdoorzichtig afgerond (canvas)", "buiten het gebied", half, q, ROZE, g)
        proef("alfakanaal weg", "alfakanaal", haar, r[..., :3], ROZE); proef("halve maat", "afmeting", haar, r[::2, ::2], ROZE); proef("andere naam", "zelfde bestandsnaam", haar, r, ROZE, na="t (1).png")
        proef("1 bit per pixel", "kleurdiepte", haar, Image.fromarray(r[..., :3]).convert("L").convert("1"), ROZE); proef("vreemd kleurprofiel", "kleurprofiel", haar, r, ROZE, icc_profile=b"nep-profiel" * 20)
        proef("effen vlak", "plooien blijven", haar, np.dstack([np.full(haar.shape[:2] + (3,), ROZE, np.uint8), haar[..., 3]]), ROZE)
        proef("verkeerde kleur (blauw in plaats van roze)", "gekozen kleur", haar, verf(haar, BLAUW), ROZE); proef("slappe kleur, half bruin gebleven", "gekozen kleur", haar, np.dstack([((haar[..., :3].astype(int) + r[..., :3]) // 2).astype(np.uint8), haar[..., 3]]), ROZE)
        proef("alleen vermenigvuldigd, veel te donker", "even licht", haar, np.dstack([(haar[..., :3].mean(2, keepdims=True) / 255 * np.array(GEEL)).astype(np.uint8), haar[..., 3]]), GEEL); proef("niets gedaan", "echt iets herkleurd", haar, haar, ROZE)
        # Hele map met FBX ernaast.
        for m, h in (("voor", haar), ("na", r)): zet(m, "haar.png", h); zet(m, "trui.png", trui); open(os.path.join(T, m, "avatar.fbx"), "wb").write(b"Kaydara FBX Binary  \0" + bytes(500))
        os.remove(os.path.join(T, "voor", "t.png")); uit = os.path.join(T, "u.json"); c = [sys.executable, "-I", KEUR, os.path.join(T, "voor"), os.path.join(T, "na"), "--gekozen", "haar.png", "--kleur", "#%02x%02x%02x" % ROZE, "--json", uit]
        draai("map met FBX, alleen haar", None, c, uit); open(os.path.join(T, "na", "avatar.fbx"), "ab").write(b"x"); draai("FBX een byte langer", "avatar.fbx onaangeroerd", c, uit)
        os.rename(os.path.join(T, "na", "trui.png"), os.path.join(T, "na", "Trui.PNG")); draai("andere textuur hernoemd", "dezelfde namen", c, uit)
    print("KLAAR:", "alles zoals verwacht" if not mis else f"{mis} NIET zoals verwacht"); return 1 if mis else 0


if __name__ == "__main__":
    sys.exit(main())
