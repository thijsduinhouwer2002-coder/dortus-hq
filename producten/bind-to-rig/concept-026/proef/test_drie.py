"""E47: try three ways (drie.py) in gewone Python, met de nagedane Blender van E11. Heat weighting en de voxelkopie zelf vragen echt
Blender (h_proeven.py); hier gaat het om kiezen, afvallen, opruimen, handen en gescheiden houdingen.
  python -B -X utf8 test_drie.py [ook figuren]     met "ook figuren": de keuzehoudingen op echte figuren van de HP
Laatste regel: DRIE GOED of FOUT."""
import os
import sys

for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "2")
from types import SimpleNamespace as N

import numpy as np

sys.dont_write_bytecode = True
HIER = os.path.dirname(os.path.abspath(__file__))
BTR = os.path.abspath(os.path.join(HIER, "..", ".."))
sys.path.insert(0, os.path.join(BTR, "concept-030", "proef"))
import nepblender as nb  # noqa: E402
sys.path.insert(0, os.path.abspath(os.path.join(HIER, "..")))
import click_bind as cb  # noqa: E402
from click_bind import drie, kern  # noqa: E402

assert "concept-026" in os.path.abspath(cb.__file__), cb.__file__
bpy, fout = nb.bpy, []


def proef(naam, goed, extra=""):
    print("GOED" if goed else "FOUT", naam, extra, flush=True)
    if not goed:
        fout.append(naam)


class Lijst(list):
    def remove(self, x):
        del self[next(i for i, y in enumerate(self) if y is x)]


class Ding(N):
    __eq__, __hash__ = object.__eq__, object.__hash__

    def as_pointer(self):
        return id(self)


DATA = bpy.data = N(objects=Lijst(), meshes=Lijst())
MENS = [("Heup", -1, (0, 0, 1), (0, 0, 1.2)), ("Borst", 0, (0, 0, 1.2), (0, 0, 1.6)), ("Hoofd", 1, (0, 0, 1.6), (0, 0, 1.9))]
for _s, _x in (("L", 1), ("R", -1)):
    n = len(MENS)
    MENS += [("Arm." + _s, 1, (_x * .2, 0, 1.5), (_x * .5, 0, 1.5)), ("Onderarm." + _s, n, (_x * .5, 0, 1.5), (_x * .8, 0, 1.5)),
             ("Hand." + _s, n + 1, (_x * .8, 0, 1.5), (_x * .95, 0, 1.5)), ("Been." + _s, 0, (_x * .12, 0, .95), (_x * .12, -.02, .5)),
             ("Scheen." + _s, n + 3, (_x * .12, -.02, .5), (_x * .12, 0, .1)), ("Voet." + _s, n + 4, (_x * .12, 0, .1), (_x * .12, -.2, .03))]
NAMEN = [x[0] for x in MENS]
arm = nb.rig(NAMEN, [x[1] for x in MENS], np.array([x[2] for x in MENS], float), np.array([x[3] for x in MENS], float))


def buis(a, b, r, m=10, n=8):
    a, b = np.array(a, float), np.array(b, float)
    d = (b - a) / np.linalg.norm(b - a)
    u = np.cross(d, [.3, .9, .1])
    u /= np.linalg.norm(u)
    v, h = np.cross(d, u), np.arange(n) * 2 * np.pi / n
    P = np.concatenate([a + (b - a) * k / m + r * (np.cos(h)[:, None] * u + np.sin(h)[:, None] * v) for k in range(m + 1)])
    return P, [[k * n + i, k * n + (i + 1) % n, k * n + n + (i + 1) % n, k * n + n + i] for k in range(m) for i in range(n)]


LIJF = [((0, 0, .95), (0, 0, 1.9), .14)] + [d for x in (1, -1) for d in (((x * .1, 0, 1.5), (x * 1., 0, 1.5), .05), ((x * .12, 0, 1.0), (x * .12, 0, 0), .07))]


def figuur():
    P, F, n = [], [], 0
    for d in LIJF:
        p, f = buis(*d)
        P.append(p)
        F += [[i + n for i in x] for x in f]
        n += len(p)
    P = np.concatenate(P)
    o = nb.mesh("lijf", P, np.array([t for f in F for t in (f[:3], [f[0], f[2], f[3]])]))
    o.data.polygons = [N(vertices=f) for f in F]
    return o, P, F


o, P, F = figuur()
D = np.stack([np.linalg.norm(P - np.clip(((P - k) @ (s - k)) / ((s - k) @ (s - k)), 0, 1)[:, None] * (s - k) - k, axis=1)
              for k, s in ((np.array(x[2], float), np.array(x[3], float)) for x in MENS)], axis=1)


def gewicht(macht):
    W = 1 / (D + .01) ** macht
    return kern.beperk((W / W.sum(1, keepdims=True)).astype(np.float32))


goed, stug = gewicht(4), np.eye(len(NAMEN), dtype=np.float32)[D.argmin(1)]
slecht = goed.copy()
slecht[200] = np.eye(len(NAMEN))[NAMEN.index("Voet.R")]  # een punt op een arm hangt aan de voet: dat rekt ver uit
hoogte = float(np.ptp(P[:, 2]))


def draai(eigen, kopie, los, handen=(), **k):
    """beste() met verzonnen andere manieren. Een functie wordt aangeroepen, een matrix gewoon teruggegeven."""
    echt = drie._dichte_kopie, drie._losse_delen
    doe = lambda w: (lambda *a: w(*a) if callable(w) else w.copy())  # noqa: E731
    drie._dichte_kopie, drie._losse_delen = doe(kopie), doe(los)
    try:
        kl, r = drie.beste([(o, eigen)], arm, NAMEN, hoogte, handen, **k)
        return kl[0][1], r
    finally:
        drie._dichte_kopie, drie._losse_delen = echt


def kapot(*_a):
    DATA.objects.append(Ding(name="cb_try"))
    DATA.meshes.append(Ding(name="cb_try"))
    raise RuntimeError("stuk")


def leeg(*_a):
    w = goed.copy()
    w[:30] = 0
    return w


van_klant = Ding(name="cb_try")  # een object van de gebruiker met toevallig dezelfde naam
DATA.objects.append(van_klant)
hs = drie.houdingen(arm, NAMEN, hoogte)
proef("twee houdingen gevonden", [h[0] for h in hs] == ["arms forward", "legs apart"], [sorted(h[1]) for h in hs])
# zonder links/rechts-regel, want die past een andere manier aan en hier gaat het om precies dezelfde gewichten
W, r = draai(slecht, goed, slecht, los_houden=False)
proef("de manier met de kleinste rek wint", r["gekozen"] == "copy" and np.allclose(W, goed) and r["rek"]["copy"] < r["rek"]["own"], r["rek"])
proef("melding noemt de winnaar in gewone taal", "Used the weights from a temporary closed copy" in drie.regel(r) and "own way 18%" in drie.regel(r), drie.regel(r))
W, r = draai(goed, goed, goed, los_houden=False)
proef("gelijk: de eigen manier blijft, precies dezelfde gewichten", r["gekozen"] == "own" and W is goed, drie.regel(r))
W, r = draai(slecht, kapot, goed)
proef("een manier die stukloopt valt af, de ander telt nog", r["gekozen"] == "parts" and "stuk" in r["afgevallen"]["copy"])
proef("alles van de mislukte manier is weg, het object van de klant niet", DATA.objects == [van_klant] and not DATA.meshes)
W, r = draai(slecht, kapot, leeg)
proef("allebei weg: eigen gewichten blijven precies staan", r["gekozen"] == "own" and W is slecht and "without weight" in r["afgevallen"]["parts"], drie.regel(r))
stil = goed.copy()
arm_l = [NAMEN.index(x) for x in ("Arm.L", "Onderarm.L", "Hand.L")]
stil[:, 1] += stil[:, arm_l].sum(1)
stil[:, arm_l] = 0
W, r = draai(slecht, stil, kapot)
proef("een arm die niet meebeweegt telt niet als goed", r["gekozen"] == "own" and r["afgevallen"]["copy"].startswith("does not bend: ") and "Arm.L" in r["afgevallen"]["copy"], (r["afgevallen"]["copy"], r["rek"]))
# de vier gevallen van keuring E56: fout, en op de rek alleen niet of nauwelijks te zien
K = lambda *n: [NAMEN.index(x) for x in n]  # noqa: E731


def hang(W0, van, naar, deel=1.0):
    X = W0.copy()
    X[:, naar] += deel * X[:, van].sum(1)
    X[:, van] *= 1 - deel
    return X


lui, stijf_been, wissel, knie, elleboog = goed.copy(), stug.copy(), None, goed.copy(), goed.copy()
for z in "LR":
    lui = hang(hang(lui, K("Arm." + z, "Onderarm." + z, "Hand." + z), 1, .7), K("Been." + z, "Scheen." + z, "Voet." + z), 0, .7)
    knie = hang(knie, K("Scheen." + z, "Voet." + z), NAMEN.index("Been." + z))
    elleboog = hang(elleboog, K("Onderarm." + z, "Hand." + z), NAMEN.index("Arm." + z))
wissel = stug.copy()
for x in ("Been", "Scheen", "Voet"):
    wissel[:, K(x + ".L", x + ".R")] = stug[:, K(x + ".R", x + ".L")]
for naam, fout_, woorden in (("armen en benen gaan voor 30% mee", lui, ("shoulder", "hip")), ("benen verwisseld", wissel, ("hip Been.L", "knee Scheen.R")),
                             ("knie buigt niet", knie, ("knee Scheen.L", "knee Scheen.R")), ("elleboog buigt niet", elleboog, ("elbow Onderarm.L", "elbow Onderarm.R"))):
    W, r = draai(goed, fout_, kapot)
    proef(f"E56, {naam}: valt af", r["gekozen"] == "own" and W is goed and all(w in r["afgevallen"]["copy"] for w in woorden) and not r["stijf"]["own"],
          f"rek eigen {r['rek']['own']}, fout {r['rek']['copy']}; {r['afgevallen']['copy']}")
    W, r = draai(fout_, goed, kapot)
    proef(f"E56, {naam}: is de eigen manier zo, dan wint de goede", r["gekozen"] == "copy" and "own way did not bend every joint" in drie.regel(r), drie.regel(r))
W, r = draai(goed, kapot, kapot)
proef("beide weg: dat staat in de melding", "The other two ways did not work on this model" in drie.regel(r), drie.regel(r))
proef("alleen de eigen manier bij Smooth, Separate parts of een groot model, en dat wordt gezegd",
      all(w in drie.regel({"gekozen": "own", "alleen_eigen": drie.alleen_eigen(*x)}) for x, w in (((10, "ON", False), "Separate parts"), ((10, "OFF", False), "Separate parts"), ((10, "AUTO", True), "Smooth"), ((40001, "AUTO", False), "40,001 vertices")))
      and drie.alleen_eigen(40000, "AUTO", False) == "")
half = goed.copy()
half[P[:, 0] > .3] = np.eye(len(NAMEN), dtype=np.float32)[NAMEN.index("Arm.R")] * .3 + .7 * half[P[:, 0] > .3]
aan, uit_ = (draai(slecht, half, kapot, los_houden=x, alles=True)[1]["W"]["copy"] for x in (True, False))
proef("Keep left and right apart geldt ook voor de andere manieren", aan[P[:, 0] > .3][:, NAMEN.index("Arm.R")].max() == 0 and uit_[P[:, 0] > .3][:, NAMEN.index("Arm.R")].max() > .2)
sec, drie.MAX_SEC = drie.MAX_SEC, -1


def traag(_P, _F, _a, _b, klok):
    klok()
    return goed


W, r = draai(slecht, traag, traag)
drie.MAX_SEC = sec
proef("te traag: valt af", r["gekozen"] == "own" and set(r["afgevallen"].values()) == {"too slow"})


def ctrlc(*_a):
    DATA.objects.append(Ding(name="cb_try"))
    raise KeyboardInterrupt


try:
    draai(slecht, ctrlc, goed)
    proef("afbreken komt door", False)
except KeyboardInterrupt:
    proef("afbreken komt door en alles is opgeruimd", DATA.objects == [van_klant])
hand = [("Hand.L", nb.Vector((.9, 0, 1.5)), .12)]
W, r = draai(slecht, stug, stug, hand)
bij = (P[:, 0] > .9) & (goed[:, NAMEN.index("Hand.L")] > .9)
proef("de fijne hand van de eigen manier blijft", r["gekozen"] != "own" and np.abs(W[bij] - goed[bij]).max() < .12 and np.abs(W[P[:, 0] < .5] - stug[P[:, 0] < .5]).max() < 1e-6 and bij.sum() > 5, int(bij.sum()))
proef("som 1 en hooguit 4 botten", abs(W.sum(1) - 1).max() < 1e-5 and (W > 0).sum(1).max() <= 4)
kaal = nb.rig(["a", "b"], [-1, 0], np.array([(0, 0, 0), (0, 0, 1.)]), np.array([(0, 0, 1.), (0, 0, 2)]))
kl, r = drie.beste([(o, goed[:, :2])], kaal, ["a", "b"], hoogte)
proef("rig zonder armen en benen: niets proberen, eigen manier", r["gekozen"] == "own" and kl[0][1].shape[1] == 2 and not r["sec"])

# losse delen: verdelen, lassen, elk punt terug op zijn plek
gemaakt = []


def nep_maak(p, f):
    x = Ding(name="cb_try", P=p, F=f)
    gemaakt.append(x)
    DATA.objects.append(x)
    return x


def nep_heat(objs, _arm, _botten):
    """Zet in kolom 0 een getal dat alleen van de plek afhangt, zodat een verwisseling opvalt."""
    uit = []
    for x in objs:
        assert max(i for f in x.F for i in f) == len(x.P) - 1 and len(x.P) > 0
        w = np.zeros((len(x.P), 2), dtype=np.float32)
        w[:, 0] = 1 + x.P[:, 0] + 2 * x.P[:, 2]
        uit.append(w)
    return uit


echt = drie._maak, drie._heat, kern._weg
drie._maak, drie._heat, kern._weg = nep_maak, nep_heat, DATA.objects.remove
W = drie._losse_delen(P, F, None, ["a", "b"], lambda: None)
proef("losse delen: vijf stukken, elk punt zijn eigen gewicht", len(gemaakt) == 5 and np.allclose(W[:, 0], 1 + P[:, 0] + 2 * P[:, 2], atol=1e-5))
proef("losse delen: alle hulpobjecten weg", DATA.objects == [van_klant])
gemaakt.clear()
Q = np.concatenate([P[f] for f in F])  # elk vlak los, zoals een hard model uit een .glb
G = [[4 * i + k for k in range(4)] for i in range(len(F))]
oud, drie.MAX_STUKKEN = drie.MAX_STUKKEN, 100
W = drie._losse_delen(Q, G, None, ["a", "b"], lambda: None)
proef("te veel losse vlakken: eerst lassen, dan weer vijf stukken", len(gemaakt) == 5 and np.allclose(W[:, 0], 1 + Q[:, 0] + 2 * Q[:, 2], atol=1e-3), len(gemaakt))
drie.MAX_STUKKEN = 3
try:
    drie._losse_delen(Q, G, None, ["a", "b"], lambda: None)
    proef("ook na lassen te veel stukken: valt af", False)
except drie.ValtAf:
    proef("ook na lassen te veel stukken: valt af", True)
drie.MAX_STUKKEN = oud
drie._maak, drie._heat, kern._weg = echt
q = nb.mesh("los", Q, np.array([[4 * i, 4 * i + 1, 4 * i + 2] for i in range(len(F))]))
q.data.polygons = []
_, _, E3 = drie._figuur([q])
proef("naden tellen mee: punten op dezelfde plek zijn verbonden", (np.linalg.norm(Q[E3[:, 0]] - Q[E3[:, 1]], axis=1) < 1e-9).sum() > len(F))

# de keuze mag de meethouding van M27 niet gebruiken
sys.path.insert(0, os.path.abspath(os.path.join(HIER, "..")))
import scheiding  # noqa: E402
fig = dict(bovenarm="Arm.L", onderarm="Onderarm.L", dij="Been.R", knie="Scheen.R", voet="Voet.R")
g = scheiding.graden(arm, NAMEN, hoogte, fig, drie)
proef("elke keuzehouding wijkt bij elk meetbot minstens 25 graden af van de meethouding", min(g.values()) >= 25, g)
if len(sys.argv) > 1:
    cb.snel = None  # meet_nep hoort bij 0.3 en vraagt erom; hier niet nodig
    import meet_nep as mn  # noqa: E402  laadt figuren van de HP; kern komt uit concept-026
    for naam in ("cesiumman", "kaykit-knight", "robotexpressive", "soldier"):
        d, H, _M, _R = mn.laad(naam)
        _objs, a = mn.scene(d)
        _pad, fig = mn.meet.figuur(naam)
        fig = {k: (mn.meet.zoek(d["namen"], v) if k in ("bovenarm", "onderarm", "dij", "knie", "voet", "teen") else v) for k, v in fig.items()}
        g = scheiding.graden(a, d["namen"], H, fig, drie)
        proef(f"{naam}: houdingen gescheiden", g and min(g.values()) >= 25, g)
print("DRIE", "FOUT: " + "; ".join(fout) if fout else "GOED")
sys.exit(bool(fout))
