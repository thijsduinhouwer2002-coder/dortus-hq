"""Droge test, zonder Blender: python -B -X utf8 test_droog.py. Blender zelf is nagebootst; schrijft alleen in een tijdelijke map."""
import contextlib
import io
import json
import os
import sys
import tempfile
import time
import types
from types import SimpleNamespace as N

import numpy as np

sys.dont_write_bytecode = True
HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
import draai_gratis as d  # noqa: E402
import maat  # noqa: E402

fouten = 0


def ok(naam, waar, extra=""):
    global fouten
    fouten += not waar
    print("goed" if waar else "FOUT", naam, extra)


tmp = tempfile.TemporaryDirectory()
T = tmp.name

# ------------------------------------------------------------------ 1. de route zelf, op een nagebootste Blender
fig = next(f for f in json.load(open(os.path.join(d.M27, "figuren.json"), encoding="utf-8")) if f["id"] == "kaykit-knight")
B = {fig["bovenarm"]: ((.2, 0, 1.5), (.5, 0, 1.5), None), fig["onderarm"]: ((.5, 0, 1.5), (.8, 0, 1.5), fig["bovenarm"]),
     fig["dij"]: ((-.1, 0, 1), (-.1, 0, .5), None), fig["knie"]: ((-.1, 0, .5), (-.1, 0, .05), fig["dij"]),
     fig["voet"]: ((-.1, 0, .05), (-.1, -.15, 0), fig["knie"]), fig["teen"]: ((-.1, -.15, 0), (-.1, -.2, 0), fig["voet"]),
     "kneeIK.l": ((.1, -.3, .5), (.1, -.4, .5), None)}
KOL = {b: i for i, b in enumerate(B)}


class Vecs(list):
    def foreach_get(self, naam, uit):
        uit[:] = np.array([getattr(v, naam) if naam == "co" else v for v in self]).ravel()

    foreach_get_waarde = foreach_get


class Kenmerk:
    def __init__(self, x):
        self.x, self.data = np.array(x), self

    def foreach_get(self, _, uit):
        uit[:] = self.x


class Ob:
    """Een object: co, vlakken, stuknummer per punt, en gewichten per punt."""
    type, teller = "MESH", 10

    def __init__(self, co, vlak, stuk, merk, W=None):
        Ob.teller += 1
        self.nr, self.gekozen, self.matrix_world, self.W = Ob.teller, False, np.eye(4), W
        self.zet(co, vlak, stuk, merk)

    def zet(self, co, vlak, stuk, merk):
        self.co, self.vlak, self.stuk, self.merk = np.array(co, dtype=float), [list(v) for v in vlak], np.array(stuk), np.array(merk)
        self.data = N(vertices=range(len(self.co)), polygons=[N(vertices=v) for v in self.vlak], attributes={"m27_stuk": Kenmerk(self.stuk)}, users=1)

    def select_set(self, x):
        self.gekozen = x

    def as_pointer(self):
        return self.nr


def strook(k, s, nr, n0, m=12):
    """Een strook vierkanten met open naden: elk vlak heeft zijn eigen vier punten, zoals na een glTF-import."""
    k, s = np.array(k, float), np.array(s, float)
    z = np.array([0, .03, 0]) if abs((s - k)[1]) < .1 else np.array([.03, 0, 0])
    co, vl = [], []
    for i in range(m):
        a, b = k + (s - k) * i / m, k + (s - k) * (i + 1) / m
        vl.append([len(co) + j for j in range(4)])
        co += [a - z, a + z, b + z, b - z]
    return co, vl


BRONNEN, wie, n0 = [], [], 0
for nr, delen in enumerate(([fig["bovenarm"], fig["onderarm"]], [fig["dij"], fig["knie"], fig["voet"], fig["teen"]])):
    co, vl = [], []
    for b in delen:
        c, v = strook(*B[b][:2], nr, n0)
        vl += [[i + len(co) for i in x] for x in v]
        co += c
        wie += [KOL[b]] * len(c)
    BRONNEN.append(Ob(co, vl, [nr] * len(co), range(n0, n0 + len(co))))
    n0 += len(co)
W0 = np.eye(len(B), dtype=np.float32)[wie]
P = np.concatenate([o.co for o in BRONNEN])
wereldbot = lambda p: np.array(p, dtype=float)  # noqa: E731


class Wereld:
    def __matmul__(self, v):
        return np.array(v, dtype=float)


botten = {b: N(name=b, head_local=x[0], tail_local=x[1], use_deform=True, parent=None) for b, x in B.items()}
for b, x in B.items():
    botten[b].parent = botten.get(x[2])


class Botten(dict):
    def __iter__(self):
        return iter(self.values())


arm = N(matrix_world=Wereld(), data=N(bones=Botten(botten)), select_set=lambda x: None, as_pointer=lambda: 1, type="ARMATURE", gekozen=False)
SCENE, LOG = [], []


def vind(p, vlak):
    ouder = list(range(p))

    def top(i):
        while ouder[i] != i:
            i = ouder[i]
        return i
    for v in vlak:
        for i in v[1:]:
            ouder[top(i)] = top(v[0])
    return np.array([top(i) for i in range(p)])


def gekozen():
    return [o for o in SCENE if o.gekozen]


def remove_doubles(threshold):
    LOG.append("samenvoegen")
    for o in gekozen():
        _, eerste, inv = np.unique(np.round(o.co / threshold).astype(int), axis=0, return_index=True, return_inverse=True)
        o.zet(o.co[eerste], [[inv.ravel()[i] for i in v] for v in o.vlak], o.stuk[eerste], o.merk[eerste])


def separate(type):  # noqa: A002
    LOG.append("splitsen")
    for o in gekozen():
        groep = vind(len(o.co), o.vlak)
        nieuw = []
        for g in np.unique(groep):
            i = np.flatnonzero(groep == g)
            om = {int(x): k for k, x in enumerate(i)}
            nieuw.append((o.co[i], [[om[int(x)] for x in v] for v in o.vlak if int(v[0]) in om], o.stuk[i], o.merk[i]))
        o.zet(*nieuw[0])
        for x in nieuw[1:]:
            SCENE.append(Ob(*x))
            SCENE[-1].gekozen = True


def join():
    LOG.append("weer samen")
    a, *rest = gekozen()
    n = len(a.co)
    co, vl, st, me, W = [a.co], list(a.vlak), [a.stuk], [a.merk], [a.W]
    for o in rest:
        vl += [[i + n for i in v] for v in o.vlak]
        n += len(o.co)
        for lijst, x in ((co, o.co), (st, o.stuk), (me, o.merk), (W, o.W)):
            lijst.append(x)
        SCENE.remove(o)
    a.zet(np.concatenate(co), vl, np.concatenate(st), np.concatenate(me))
    a.W = np.concatenate(W)


def ctrl_p(arm_, objs):
    """Bone Heat nagebootst: elk punt krijgt het bot van de maker, tenzij de stuurbot meedoet: dan gaat de teen daarheen."""
    LOG.append("binden")
    for o in objs:
        o.W = W0[o.merk].copy()
        if botten["kneeIK.l"].use_deform:
            t = o.W[:, KOL[fig["teen"]]] > 0
            o.W[t] = np.eye(len(B))[KOL["kneeIK.l"]]
    return 0


class KD:
    def __init__(self, n):
        self.p = []

    def insert(self, p, i):
        self.p.append(p)

    def balance(self):
        self.a = np.array(self.p)

    def find(self, p):
        x = np.linalg.norm(self.a - p, axis=1)
        return None, int(x.argmin()), float(x.min())


def kopieen(b):
    uit = [Ob(o.co, o.vlak, o.stuk, o.merk) for o in b]
    SCENE.extend(uit)
    return uit


def opruimen(objs):
    for o in objs:
        SCENE.remove(o)


bpy = types.ModuleType("bpy")
bpy.app = N(background=True, version_string="nep")
bpy.context = N(mode="OBJECT", view_layer=N(objects=SCENE))
bpy.data = N(objects=SCENE)
bpy.ops = N(object=N(mode_set=lambda mode: None, join=join), mesh=N(select_all=lambda action: None, remove_doubles=remove_doubles, separate=separate))
mu = types.ModuleType("mathutils")
mu.kdtree = N(KDTree=KD)
sys.modules.update(bpy=bpy, mathutils=mu)
SCENE.extend(BRONNEN)
oudpad, uit = os.path.join(T, "oud.json"), os.path.join(T, "kaykit-knight.json")
json.dump({"routes": {"click_bind": {"hulpbotten": ["kneeIK.l"]}}}, open(oudpad, "w"))
sys.argv = ["x", "--", "kaykit-knight", uit, T, "oud=" + oudpad, "tijd=900", "alles=ja"]
import meet_gratis as mg  # noqa: E402

ns, start, vang, standen = mg.draai()


def kies(actief, rest):
    for o in SCENE:
        o.gekozen = any(o is x for x in rest)
    SCENE.sort(key=lambda o: o is not actief)  # het actieve object vooraan


def gewichten(objs, kolom, n, merk=True):
    if any(o is BRONNEN[0] for o in objs):
        return W0, None
    return np.concatenate([o.W for o in objs]), None


ns.update(laden=lambda f: (arm, BRONNEN), kopieen=kopieen, wereld=lambda o: o.co, opruimen=opruimen, kies=kies, ctrl_p=ctrl_p, gewichten=gewichten,
          randen=lambda b: np.array([(i, i + 1) for i in range(0, len(P) - 1, 2)]), click_bind=lambda *a: (W0, .1, {}),
          automatisch=lambda *a: (np.zeros_like(W0), .1, {"foutmeldingen": 1}), splitsen=lambda *a: (W0, .1, {}))
with contextlib.redirect_stdout(io.StringIO()):
    exec(start, ns)
u = json.load(open(uit, encoding="utf-8"))
r = u["routes"]
ok("alle manieren gemeten, in deze volgorde", list(r) == ["automatisch", "splitsen", "samenvoegen", "gratis_eerlijk", "gratis_stap4", "click_bind"], str(list(r)))
ok("geen manier omgevallen", not [k for k, x in r.items() if "geweigerd" in x], str([x["geweigerd"] for x in r.values() if "geweigerd" in x]))
if fouten:
    raise SystemExit(1)
ok("volgorde van de gids: samenvoegen, splitsen, binden, weer samen", LOG[2:5] == ["samenvoegen", "splitsen", "binden"] and "weer samen" in LOG[5:6], str(LOG))
ok("naden dicht: minder punten en minder delen dan open vlakken", r["gratis_eerlijk"]["punten_na_samenvoegen"] < len(P) and r["gratis_eerlijk"]["delen"] < 72,
   f"{len(P)} naar {r['gratis_eerlijk']['punten_na_samenvoegen']}, {r['gratis_eerlijk']['delen']} delen")
ok("stuurbot doet mee: tenen fout", r["gratis_eerlijk"]["fout_pct"] > 5, str(r["gratis_eerlijk"]["fout_pct"]))
ok("stap 4: stuurbot uit, elk punt vindt zijn eigen gewicht terug", r["gratis_stap4"]["fout_pct"] < 1.5 and r["gratis_stap4"]["deform_uit"] == 1, str(r["gratis_stap4"]))
ok("Deform staat daarna weer aan", botten["kneeIK.l"].use_deform)
ok("scene weer schoon, bron ongemoeid", len(SCENE) == 2 and np.array_equal(np.concatenate([o.co for o in BRONNEN]), P))
ok("alle standen voor het beeld bewaard", list(standen) == ["splitsen", "samenvoegen", "gratis_eerlijk", "gratis_stap4", "click_bind"])
k, s, o, f = vang["houding"]
kijk = mg.kijkrichting(k, s, f)
ok("kijkt van voren, aan de linkerkant van het figuur", kijk[1] < 0 < kijk[0], str(kijk.round(2)))
Q = maat.beweeg(P, W0, vang["M"])
mid, sch = mg.kader(Q, kijk, 1.12, .8)
re = np.array([-kijk[1], kijk[0], 0])
ok("hele figuur past in beeld", (abs((Q - mid) @ re) < sch * .8 / 2).all() and (abs((Q - mid)[:, 2]) < sch / 2).all())
ap = mg.armpunten(W0, vang["kolom"], o, f["onderarm"])
ok("close-up neemt alleen de onderarm", ap.sum() == 48, str(ap.sum()))
kant = np.asarray(Q[ap].mean(0))
ok("geheven onderarm staat hoog", kant[2] > 1.7, str(kant.round(2)))

# ------------------------------------------------------------------ 2. de starter: slot, tijd, hervatten, tabel
teller = os.path.join(T, "teller")
os.environ["NEP_TELLER"] = teller
d.m27.blender_draait, d.m27.vrij_mb = lambda: False, lambda: 9999


def gestart():
    return open(teller).read().split() if os.path.exists(teller) else []


def run(map_, nep="goed", **meer):
    os.environ["NEP"] = nep
    a = N(**{**dict(alleen=None, groep=None, opnieuw=False, tabel=False, tijd=30, wacht=1, uit=os.path.join(T, map_), slot=os.path.join(T, "slot"), pauze=.05,
                    blender=[sys.executable, os.path.join(HIER, "nep_blender.py")]), **meer})
    b = io.StringIO()
    with contextlib.redirect_stdout(b):
        try:
            rc = d.gang(a)
        except SystemExit as x:
            rc = str(x)
    return rc, b.getvalue()


rc, t = run("a")
ok("alle 20 gedraaid, KayKit eerst", rc == 0 and gestart()[:3] == d.KAYKIT and len(gestart()) == 20 and set(gestart()) == set(d.FIGUREN))
ok("tussentabel na KayKit en eindtabel opgeslagen", all(os.path.exists(os.path.join(T, "a", x)) for x in ("tabel-kaykit.md", "tabel.md")))
ok("slot weer vrij", not os.path.exists(os.path.join(T, "slot")))
ok("telling van M27 klopt nog: 11, 5, 4 en streng 11, 4, 5", "M27: 11 beter, 5 gelijk, 4 slechter (11 beter, 4 gelijk, 5 slechter)" in t)
ok("volmaakte gratis route: Click Bind nergens beter", "eerlijk alleen: 0 beter" in t and "manieren nu: 0 beter" in t)
rc, _ = run("a")
ok("tweede keer: niets opnieuw", rc == 0 and len(gestart()) == 20)
os.remove(os.path.join(T, "a", "imp.json"))
run("a")
ok("alleen wat ontbreekt wordt gedaan", gestart()[20:] == ["imp"])
run("a", alleen="imp", opnieuw=True)
ok("--opnieuw doet een figuur over", gestart()[21:] == ["imp"])
rc, t = run("b", "zelfde", groep="kaykit")
ok("zelfde uitslag als gratis oud: KayKit blijft 3 beter", rc == 0 and "manieren nu: 3 beter" in t, t.split("\n")[-6])
t0 = time.time()
rc, t = run("c", "hangt", groep="kaykit", tijd=2)
ok("hangt: gestopt op de tijdslimiet, telt niet mee, gaat door", rc == 2 and time.time() - t0 < 30 and t.count("te lang") >= 3 and not os.path.exists(os.path.join(T, "slot")))
rc, t = run("e", "om", groep="kaykit")
ok("valt om: gemeld, de andere twee gemeten", rc == 2 and "gestopt (3)" in t and "2 van 3 figuren" in t)
os.mkdir(os.path.join(T, "slot"))
n = len(gestart())
rc, t = run("f", groep="kaykit", wacht=.005)
ok("slot van een ander: wachten, niets starten, slot blijft staan", "slot van een ander" in str(rc) and len(gestart()) == n and os.path.exists(os.path.join(T, "slot")), str(rc))
d.leeft = lambda pid: False
d.schrijf(os.path.join(T, "f", "slot-is-van-ons.json"), {"pid": 1, "tijd": os.stat(os.path.join(T, "slot")).st_mtime_ns})
rc, t = run("f", groep="kaykit")
ok("eigen slot na een harde stop: opgeruimd en verder", rc == 0 and "afgebroken run opgeruimd" in t)
open(os.path.join(T, "f", "STOP"), "w").close()
rc, _ = run("f", alleen="imp")
ok("STOP werkt", "STOP gevonden" in str(rc))
d.m27.blender_draait = lambda: True
rc, _ = run("g", groep="kaykit", wacht=.005)
ok("andere Blender: wachten", "een andere Blender" in str(rc))

# ------------------------------------------------------------------ 3. het plakken
from PIL import Image  # noqa: E402

pan = os.path.join(T, "b", "kaykit-knight-panelen")
os.makedirs(pan)
for z in ("heel", "hand"):
    for i, k in enumerate(("maker", "splitsen", "gratis_eerlijk")):
        Image.new("RGB", mg.MAAT_PX, (60 * i, 90, 90)).save(os.path.join(pan, f"{z}-{k}.png"))
d.plak("kaykit-knight", os.path.join(T, "b"), d.m27.lees(os.path.join(T, "b", "kaykit-knight.json")))
ok("beeld geplakt, drie kolommen en twee rijen", Image.open(os.path.join(T, "b", "kaykit-knight.jpg")).size == (3 * 486 - 6, 64 + 2 * 606 - 6))
tmp.cleanup()
print(f"\n{fouten} fout")
raise SystemExit(bool(fouten))
