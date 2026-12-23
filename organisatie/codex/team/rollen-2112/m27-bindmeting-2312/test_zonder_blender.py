"""Test zonder Blender. Draai met de Python van Blender 5.3 (die heeft numpy en zstandard):
  <blender>/5.3/python/bin/python.exe -X utf8 test_zonder_blender.py"""
import json
import os

import numpy as np

import draai
import maat
import model_lezen

HIER = os.path.dirname(os.path.abspath(__file__))
fout = 0


def ok(naam, waar, extra=""):
    global fout
    fout += not waar
    print("goed" if waar else "FOUT", naam, extra)


# 1. de lijst klopt met de bestanden
lijst = json.load(open(os.path.join(HIER, "figuren.json"), encoding="utf-8"))
ok("20 figuren, 10 bekend en 10 nieuw", [sum(f["groep"] == g and not f["reserve"] for f in lijst) for g in ("bekend", "nieuw")] == [10, 10])
for f in lijst:
    p = os.path.join("C:/Users/thijs/Projects", f["pad"])
    r = (model_lezen.blend if p.endswith(".blend") else model_lezen.glb)(p)
    namen = {b[0] for b in r["bones"]} if p.endswith(".blend") else set(r["namen"])
    nodig = [f[k] for k in ("bovenarm", "onderarm", "dij", "knie", "voet", "teen") if f[k]] + list(f.get("ouders", {}).values())
    mist = [n for n in nodig if n not in namen]
    if p.endswith(".blend"):
        mist += [o for o in f["objecten"] if "OB" + o not in {n for n, _ in r["obs"]}]
        punten = sum(v for n, v in r["obs"] if n[2:] in f["objecten"])
        mist += ["mirror"] if "MirrorModifierData" in r["mods"] else []
    else:
        punten = "-"
    ok(f["id"], not mist, f"mist {mist}" if mist else f"punten {punten}, {os.path.getsize(p) / 1048576:.0f} MB, {f['licentie']}")

# 2. de maten, op een poppetje van staafjes
kop = {"romp": (0, 0, 1), "arm": (.2, 0, 1.5), "ond": (.5, 0, 1.5), "dij": (-.1, 0, 1), "knie": (-.1, 0, .5), "voet": (-.1, 0, .05), "teen": (-.1, -.1, 0)}
kop = {k: np.array(v, dtype=float) for k, v in kop.items()}
ouder = {"romp": None, "arm": "romp", "ond": "arm", "dij": "romp", "knie": "dij", "voet": None, "teen": "voet"}
fig = dict(bovenarm="arm", onderarm="ond", dij="dij", knie="knie", voet="voet", teen="teen", ouders={"voet": "knie"})
pose = maat.houding(kop, kop, ouder, fig)
q = lambda b, p: (pose[b] @ np.array([*p, 1.0]))[:3]  # noqa: E731
ok("arm gaat omhoog, 65 graden", np.allclose(q("arm", kop["ond"]), (.2 + .3 * np.cos(np.radians(65)), 0, 1.5 + .3 * np.sin(np.radians(65)))))
ok("knie gaat naar voren (-Y)", q("dij", kop["knie"])[1] < -.2)
ok("voet gaat achter de knie en loopt mee", q("voet", kop["voet"])[1] > q("dij", kop["knie"])[1] and np.allclose(q("voet", kop["voet"]), q("knie", kop["voet"])))
botten = list(kop)
rng = np.random.default_rng(1)
P, eig = [], []
for b, a_, z_ in (("romp", (0, 0, 1), (0, 0, 1.8)), ("arm", kop["arm"], kop["ond"]), ("ond", kop["ond"], (.8, 0, 1.5)),
                  ("dij", kop["dij"], kop["knie"]), ("knie", kop["knie"], kop["voet"]), ("voet", kop["voet"], kop["teen"])):
    for t in np.linspace(0, 1, 50):
        P.append(np.array(a_) * (1 - t) + np.array(z_) * t)
        eig.append(botten.index(b))
P, eig = np.array(P), np.array(eig)
W0 = np.zeros((len(P), len(botten)))
W0[np.arange(len(P)), eig] = 1
M = np.stack([pose[b] for b in botten])
rand = np.array([(i, i + 1) for i in range(len(P) - 1) if (i + 1) % 50])
h = float(np.ptp(P[:, 2]))
nd = maat.naden(P, h)
ok("naden gevonden op elleboog, knie en voet", len(nd) >= 3, str(len(nd)))
rand = np.concatenate([rand, nd])
meet = lambda W: dict(maat.meet(P, rand, W0, W, M, h), tijd_s=1.0)  # noqa: E731
zelf, stil = meet(W0), meet(np.zeros_like(W0))
ok("gewichten van de maker: 0 fout, 0 extra rek, pp 100", (zelf["fout_pct"], zelf["rek_extra_pct"], zelf["pp"], zelf["tv"]) == (0, 0, 100, 100))
ok("helemaal geen gewicht: mislukt, ook al is de rek 0", maat.mislukt(stil) and stil["rek_max_pct"] == 0 and stil["fout_pct"] > 90)
Wr = np.zeros_like(W0)
Wr[:, 0] = 1
romp = meet(Wr)
ok("alles aan de romp: niet mislukt maar wel verlies van de maker", not maat.mislukt(romp) and maat.vergelijk(zelf, romp) == 1, str(romp))
Ws = W0.copy()
Ws[120] = 0
Ws[120, 0] = 1
scheur = meet(Ws)
ok("een los punt op het verkeerde bot geeft rek", scheur["rek_extra_pct"] > 2 and maat.vergelijk(zelf, scheur) == 1, str(scheur["rek_extra_pct"]))
Wn = W0.copy()
Wn[W0[:, botten.index("ond")] > 0] = np.eye(len(botten))[0]
ok("open naad telt als rek", meet(Wn)["rek_extra_pct"] > 5)

# 3. het oordeel
nee = {"geweigerd": "x"}
of = maat.oordeel_figuur
ok("CB goed, gratis mislukt = WINST", of({"automatisch": stil, "splitsen": nee, "click_bind": zelf})[0] == "WINST")
ok("gratis splitsen ook goed = GELIJK", of({"automatisch": stil, "splitsen": zelf, "click_bind": zelf}) == ("GELIJK", "splitsen"))
ok("CB geweigerd, gratis goed = VERLIES", of({"automatisch": zelf, "splitsen": nee, "click_bind": nee})[0] == "VERLIES")
ok("CB onbruikbaar, gratis mislukt = GELIJK", of({"automatisch": stil, "splitsen": nee, "click_bind": romp})[0] == "GELIJK")
L = lambda w, g, v, wn: [("nieuw", "WINST")] * wn + [("nieuw", "GELIJK")] * (10 - wn) + [("bekend", "WINST")] * (w - wn) + [("bekend", "VERLIES")] * v + [("bekend", "GELIJK")] * (g - 10 + wn)  # noqa: E731
ok("12 winst, 3 verlies, 5 nieuw = DOORGAAN", maat.oordeel_lijst(L(12, 5, 3, 5))[0] == "DOORGAAN", maat.oordeel_lijst(L(12, 5, 3, 5))[1])
ok("11 winst = STOPPEN", maat.oordeel_lijst(L(11, 9, 0, 5))[0] == "STOPPEN")
ok("winst alleen op bekende figuren = STOPPEN", maat.oordeel_lijst(L(13, 7, 0, 4))[0] == "STOPPEN")
ok("te weinig figuren = GEEN OORDEEL", maat.oordeel_lijst(L(12, 5, 3, 5)[:15])[0] == "GEEN OORDEEL")

# 4. reserves schuiven in vaste volgorde door
maak = lambda f: {"id": f["id"], "groep": f["groep"], "status": "ONGELDIG" if f["id"] in ("vroid-d", "imp") else "KLAAR", "routes": {"automatisch": stil, "splitsen": zelf, "click_bind": zelf}}  # noqa: E731
u = [x["id"] for x in draai.kies_lijst(lijst, maak)]
ok("ongeldig figuur wordt vervangen door de eerste reserve", len(u) == 20 and "vroid-e" in u and "tps-soldaat" in u and "kaykit-mage" not in u)
vast = draai.afronden({"status": "BEZIG", "routes": {"automatisch": stil, "splitsen": zelf}}, "te lang", 900)
ok("Click Bind loopt vast = VERLIES, niet ongeldig", draai.geldig(vast) and of(vast["routes"])[0] == "VERLIES")
half = draai.afronden({"status": "BEZIG", "routes": {"automatisch": stil}}, "te lang", 900)
ok("splitsen loopt vast = ongeldig, geen winst", not draai.geldig(half))
draai.oordeel([maak(f) for f in lijst[1:3]], [], HIER)
print("\n%d fout" % fout)
raise SystemExit(bool(fout))
