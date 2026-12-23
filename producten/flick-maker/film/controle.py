"""Controle zonder Blender, een paar tellen per film.
  python controle.py <werkmap> <film> vooraf            rekent alle standen door; fout = niet renderen
  python controle.py <werkmap> <film> schets            zelfde, plus schets-<film>.png: tien grove beelden om de compositie te bekijken
  python controle.py <werkmap> <film> beelden <map>     keurt gerenderde beelden: niets leeg, naam leesbaar op 360 breed
Afsluitcode 1 bij een fout."""
import glob, hashlib, json, os, sys
import numpy as np
from PIL import Image, ImageDraw
sys.dont_write_bytecode = True
import beweging as B
if len(sys.argv) < 4: sys.exit(__doc__)
WERK, NR, WAT = sys.argv[1:4]; F = B.Film(NR, WERK); fout = []
def eis(goed, tekst):
    if not goed: fout.append(tekst)
def zeg(t): print(f"[controle] film {NR}: {t}")
def naamvak(z, standen, cam):
    n = z.m["naam"]; h = n["hoogte"] / 2 + n["half"]; p = np.array([[x, z.kader["greep"][2] * 0.9, q, 1] for x in (-h, h) for q in (n["z0"] - n["half"], n["z1"] + n["half"])])
    return B.projectie((p @ standen["greep"].T)[:, :3], cam)
def grootte(z, standen, cam):                              # letterhoogte in beeldpunten op 360 breed
    n = z.m["naam"]; p = np.array([[-n["hoogte"] / 2, 0, z.midden, 1], [n["hoogte"] / 2, 0, z.midden, 1]]); q = B.projectie((p @ standen["greep"].T)[:, :3], cam); return float(np.linalg.norm(q[0] - q[1])) / 3
VERBODEN = ("printed", "print it works", "it clicks", "lightsaber", "star wars", "jedi", "zelda", "minecraft", "anime", " ai ")
def vooraf():
    f = F.f; zin = " ".join(t["zin"] for t in f["tekst"]).lower(); woorden = len(zin.split())
    eis(woorden <= 6, f"{woorden} woorden in beeld, hooguit 6"); eis(8 <= f["seconden"] <= 12, "duur moet 8 tot 12 seconden zijn"); eis(not any(v in f" {zin} " for v in VERBODEN), "verboden woord in de tekst")
    eis(f["tekst"][0]["van"] == 0, "de eerste tekst moet er vanaf beeld 1 staan")
    a = F.staat(0); vak = []
    for i, s in a["zwaarden"]: q = np.clip(B.projectie(F.z[i].hoeken(s), a["cam"]), (0, 0), (B.BR, B.HO)); vak.append(np.ptp(q, 0))
    breed = max(v[0] for v in vak) / B.BR; eis(breed > 0.6, f"eerste beeld bijna leeg: het voorwerp vult {breed:.0%} van de breedte")
    beweegt = [n for n in range(1, B.FPS) if F.snel(n) > 1.0 or (a["letters"] is not None and F.staat(n)["letters"] != a["letters"])]; eis(beweegt, "geen beweging in de eerste seconde")
    uiterst = 0.0
    for n in range(F.N):
        st = F.staat(n)
        for i, s in st["zwaarden"]:
            z = F.z[i]
            for k in range(1, z.n):                          # nooit verder uit dan de vaste stop, nooit door de vorige heen naar beneden
                M = np.linalg.inv(s[f"koker{k - 1}"]) @ s[f"koker{k}"]; uiterst = max(uiterst, M[2, 3] / z.slag); eis(-0.5 < M[2, 3] < z.slag + 0.5, f"beeld {n}: koker {k} staat {M[2, 3]:.1f} mm uit, slag is {z.slag:.1f}")
        if fout: break
    eis(uiterst > 0.99, "het zwaard schuift nergens helemaal uit")
    maten = []
    for n in F.naam_beeld:
        st = F.staat(n)
        for i, s in st["zwaarden"]: v = naamvak(F.z[i], s, st["cam"]); g = grootte(F.z[i], s, st["cam"]); maten.append(g); eis(g >= 16, f"beeld {n}: letters {g:.0f} beeldpunten hoog op 360 breed, minstens 16"); eis(v.min() > 20 and v[:, 0].max() < B.BR - 20, f"beeld {n}: naam valt buiten beeld")
    laagst = 0
    for n in F.wijd_beeld:
        st = F.staat(n)
        for i, s in st["zwaarden"]:
            q = B.projectie(F.z[i].hoeken(s), st["cam"]); eis(q[:, 0].min() > 0.04 * B.BR and q[:, 0].max() < 0.96 * B.BR and q[:, 1].min() > 0.20 * B.HO and q[:, 1].max() < 0.86 * B.HO, f"beeld {n}: uitgeschoven zwaard past niet in het vak ({q.min(0).round()} tot {q.max(0).round()})")
            zinnen = [t["zin"] for t in f["tekst"] if t["van"] <= n / B.FPS < t["tot"]]; onder = 400 if not any("\n" in q for q in zinnen) else 500; eis(not zinnen or q[:, 1].min() > onder, f"beeld {n}: de punt komt tot {q[:, 1].min():.0f} en raakt de tekst (die loopt tot {onder})")
            if F.z[i].m["naam"]: laagst = min(laagst or 99, grootte(F.z[i], s, st["cam"]))
    # sluit het einde aan op het begin? alleen beoordelen wat in beeld is
    if F.f["regie"] != "acht":
        b = F.staat(F.N); z = F.z[0]; w = lambda st: B.projectie((np.array([[0, 0, z.kader["koker0"][5] - 20, 1], [0, 0, 0, 1]]) @ st["zwaarden"][0][1]["koker0"].T)[:, :3], st["cam"]); d = float(np.abs(w(a) - w(b)).max()); eis(d < 12, f"einde en begin verschillen {d:.0f} beeldpunten")
    if F.f["regie"] == "naam":
        s = a["zwaarden"][0][1]; eis(B.projectie(F.z[0].naad(s, 1), a["cam"])[0, 0] > B.BR + 10, "in het eerste beeld is het eind van de dichte kling te zien, dan verspringt de lus")
    rook = sum(F.snel(n) > 16 for n in range(F.N))
    zeg(f"{F.N} beelden, {woorden} woorden, letters {min(maten):.0f} tot {max(maten):.0f} beeldpunten hoog op 360 breed" + f" ({laagst:.0f} als hij helemaal uit staat)" if maten else f"{F.N} beelden, {woorden} woorden, geen naam in deze film")
    zeg(f"eerste beeld {breed:.0%} gevuld in de breedte, {rook} beelden met bewegingsvaagheid")

def driehoeken(z, naam):
    if naam == "knop": return None
    b = open(os.path.join(z.map, naam + ".stl"), "rb").read(); d = np.frombuffer(b, np.dtype([("n", "<3f4"), ("p", "<9f4"), ("a", "<u2")]), offset=84); return d["p"].reshape(-1, 3, 3).astype(float)
def schets():
    """Grof plat beeld, alleen om stand en uitsnede te zien. Zegt niets over licht of kleur in Blender."""
    from montage import tekstbeeld
    rij = B.proefbeelden(F); vel = Image.new("RGB", (5 * 270, 2 * 480), (240, 224, 200)); net = {}
    for m, n in enumerate(rij):
        st = F.staat(n); im = Image.new("RGB", (540, 960), (238, 214, 184)); t = ImageDraw.Draw(im); y = B.HO / 2 - (B.TAFEL - st["cam"][1]) * B.BR / st["cam"][2]; t.rectangle((0, y / 2, 540, 960), fill=(222, 186, 148)); vlak = []
        for i, s in st["zwaarden"]:
            z = F.z[i]
            for naam, M in s.items():
                kl = z.kleuren["kling"]; kl = z.kleuren["kleur"] if not naam.startswith("koker") else (kl[int(naam[5:])] if isinstance(kl, list) else kl)
                if naam == "knop": k = z.m["knop"]; p = np.array([[x, 0, q + k["op"], 1] for x, q in k["omtrek"]]); vlak.append((0.0, B.projectie((p @ M.T)[:, :3], st["cam"]) / 2, z.kleuren["knop"], 0.9)); continue
                d = net.setdefault((i, naam), driehoeken(z, naam)); p = (np.concatenate([d, np.ones((*d.shape[:2], 1))], 2) @ M.T)[:, :, :3]; no = np.cross(p[:, 1] - p[:, 0], p[:, 2] - p[:, 0]); no /= np.linalg.norm(no, axis=1)[:, None] + 1e-9; voor = no[:, 1] < 0
                q = B.projectie(p[voor].reshape(-1, 3), st["cam"]).reshape(-1, 3, 2) / 2; licht = np.clip(0.35 - 0.45 * no[voor] @ [0.5, 0.75, -0.55] * 1.2 + 0.2, 0.25, 1.1)
                vlak += [(a, b, kl, c) for a, b, c in zip(p[voor][:, :, 1].mean(1), q, licht)]
        for _, q, kl, li in sorted(vlak, key=lambda v: -v[0]): t.polygon([tuple(v) for v in q], fill=tuple(min(255, int(int(kl[j:j + 2], 16) * li)) for j in (1, 3, 5)))
        for x, _, zz, r, a in st["stof"]: c = B.projectie(np.array([x, 0, zz]), st["cam"])[0] / 2; r = r * 540 / st["cam"][2]; t.ellipse((c[0] - r, c[1] - r, c[0] + r, c[1] + r), outline=(255, 255, 255))
        ov = tekstbeeld(F, n).resize((540, 960)); im.paste(ov, (0, 0), ov); im = im.resize((270, 480), Image.LANCZOS); ImageDraw.Draw(im).text((4, 466), f"{n}", fill=(0, 0, 0)); vel.paste(im, (m % 5 * 270, m // 5 * 480))
    uit = os.path.join(WERK, f"schets-{NR}.png"); vel.save(uit); zeg(f"schets: {uit}")

def beelden(map_):
    rij = sorted(glob.glob(os.path.join(glob.escape(map_), "beeld_[0-9][0-9][0-9][0-9].png"))); eis(rij, f"geen beelden in {map_}")
    nrs = [int(os.path.basename(p)[6:10]) for p in rij]; eis(nrs and nrs[0] == 0, "het eerste beeld (0000) ontbreekt"); leeg, licht = [], []
    for n, p in zip(nrs, rij):
        g = np.asarray(Image.open(p).convert("L").resize((90, 160)), float) / 255
        if g.std() < 0.03 or g.mean() < 0.06: leeg.append(n)
        licht.append(g.mean())
    eis(not leeg, f"leeg of zwart: beeld {leeg[:8]}")
    for n in [x for x in F.naam_beeld if x in nrs]:
        im = Image.open(rij[nrs.index(n)]).convert("RGB"); im = im.resize((360, 640), Image.LANCZOS); st = F.staat(n)
        for i, s in st["zwaarden"]:
            v = naamvak(F.z[i], s, st["cam"]) / 3; c = np.asarray(im.convert("L").crop((int(v[:, 0].min()), int(v[:, 1].min()), int(v[:, 0].max()) + 1, int(v[:, 1].max()) + 1)), float) / 255
            d = float(np.percentile(c, 85) - np.percentile(c, 15)); zeg(f"beeld {n} {F.z[i].id}: verschil tussen letter en greep {d:.2f}"); eis(d >= 0.22, f"beeld {n}: de naam steekt te weinig af ({d:.2f}, minstens 0.22)")
    m = float(np.mean(licht)) if licht else 0; zeg(f"{len(rij)} beelden bekeken, gemiddelde helderheid {m:.2f} (goed is 0.55 tot 0.82)" + (f"; probeer EXPO={2.2 * np.log2(0.70 / max(m, 0.02)):+.1f}" if licht and not 0.55 <= m <= 0.82 else ""))

def stempel():
    """Verandert er iets aan model, beweging of licht, dan krijgt de film een nieuwe map en lopen oude en nieuwe beelden nooit door elkaar."""
    h = hashlib.sha1("".join([z.m["stempel"] for z in F.z] + [json.dumps(z.kleuren) for z in F.z] + [json.dumps({k: v for k, v in F.f.items() if k != "tekst"})] + [os.environ.get(k, "") for k in ("EXPO", "LICHT", "SAMPLES", "VAAG")]).encode())
    for f in ("beweging.py", "flick_film.py"): h.update(open(os.path.join(B.HIER, f), "rb").read())
    return h.hexdigest()[:8]
if WAT == "stempel": print(stempel()); sys.exit(0)
vooraf() if WAT in ("vooraf", "schets") else None
if WAT == "schets": schets()
elif WAT == "beelden": beelden(sys.argv[4])
elif WAT != "vooraf": sys.exit(__doc__)
for f in fout: zeg("FOUT " + f)
if fout: sys.exit(1)
zeg("GOED")
