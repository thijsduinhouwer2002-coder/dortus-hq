"""F1: het nieuwe stuk van 0.2.5 (bewaren, modifier, rig, weigeren) in gewone Python, met de nagedane Blender van E11.
De voxelhuid en heat weighting zelf zijn vervangen door "dichtstbijzijnde bot"; dat stuk is niet veranderd en vraagt echt Blender.
  python -B -X utf8 test_zonder_blender.py [map met click_bind]     zonder map: de zip in ../dist
Laatste regel: ZONDER BLENDER GOED of FOUT."""
import atexit
import glob
import os
import shutil
import sys
import tempfile
import zipfile
from types import SimpleNamespace as N

import numpy as np

sys.dont_write_bytecode = True
HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, "..", "..", "concept-030", "proef"))
import nepblender as nb  # noqa: E402
from mathutils import Vector  # noqa: E402

if len(sys.argv) > 1:
    MAP = os.path.abspath(sys.argv[1])
else:
    MAP = tempfile.mkdtemp(prefix="f1_")
    atexit.register(shutil.rmtree, MAP, ignore_errors=True)
    zipfile.ZipFile(glob.glob(os.path.join(HIER, "..", "dist", "*.zip"))[0]).extractall(os.path.join(MAP, "click_bind"))
sys.path.insert(0, MAP)
import click_bind as cb  # noqa: E402
from click_bind import kern  # noqa: E402

if not os.path.abspath(cb.__file__).startswith(MAP):
    raise SystemExit(f"verkeerde click_bind: {cb.__file__}")
bpy, fout = nb.bpy, []


def proef(naam, goed, extra=""):
    print("GOED" if goed else "FOUT", naam, extra)
    if not goed:
        fout.append(naam)


class Groep(nb.Groep):
    def remove(self, idx):
        for i in idx:
            self.w.pop(i, None)

    def add(self, idx, w, soort):
        self.w.update(dict.fromkeys(idx, float(np.float32(w))))


class Punten(nb.Punten):
    def __iter__(self):
        for v, c in zip(super().__iter__(), self.velden["co"]):
            v.co = Vector(c)
            yield v


class Mesh(N):
    """Mesh met eigen velden en groepen op de mesh zelf, zoals in Blender sinds 3.0."""
    def __init__(self, **k):
        super().__init__(**k)
        self.props = {}

    def get(self, k, d=None):
        return self.props.get(k, d)

    def __setitem__(self, k, v):
        self.props[k] = v

    def __delitem__(self, k):
        del self.props[k]

    def __contains__(self, k):
        return k in self.props

    __eq__, __hash__ = object.__eq__, object.__hash__

    def as_pointer(self):
        return id(self)

    def copy(self):
        m = Mesh(**{**vars(self), "vertices": Punten(range(len(self.vertices)), **self.vertices.velden), "groepen": nb.Groepen(), "users": 0})
        m.props = dict(self.props)
        m.vertices.obj = N(vertex_groups=m.groepen)
        for g in self.groepen:
            k = Groep(g.name)
            k.w = dict(g.w)
            m.groepen.append(k)
        m.groepen._tel()
        DATA.meshes.append(m)
        return m


class Lijst(list):
    def remove(self, x):
        del self[next(i for i, y in enumerate(self) if y is x)]


class Objecten(Lijst):
    def new(self, naam, me):
        self.append(N(name=naam, vertex_groups=me.groepen, data=me))
        return self[-1]


class Ding(N):
    """Vergelijkt op identiteit, zoals objecten en modifiers in Blender."""
    __eq__, __hash__ = object.__eq__, object.__hash__


class Obj(Ding):
    vertex_groups = property(lambda s: s.data.groepen)


class Mods(Lijst):
    def new(self, naam, soort):
        self.append(mod(naam, None))
        return self[-1]


def mod(naam, rig):
    return Ding(name=naam, type="ARMATURE", object=rig, use_vertex_groups=True)


DATA = bpy.data = N(objects=Objecten(), meshes=Lijst())
nb.Groep = Groep


def koker(a, b, r=.05, m=12):
    a, b, h = np.array(a, float), np.array(b, float), np.arange(8) * np.pi / 4
    P = np.concatenate([a + (b - a) * k / m + r * np.stack([np.cos(h), np.sin(h), 0 * h], 1) for k in range(m + 1)])
    return P, np.array([[k * 8 + i, k * 8 + (i + 1) % 8, k * 8 + 8 + i] for k in range(m) for i in range(8)])


def figuur(naam="Lijf"):
    P, T = koker((0, 0, 0), (0, 0, 2))
    Q, U = koker((1, 0, 1), (1.5, 0, 1), .02)  # het zwaard, een los stuk
    R, V = koker((1, 0, .8), (1.5, 0, .8), .02)  # een tweede los stuk
    o = nb.mesh(naam, np.concatenate([P, Q, R]), np.concatenate([T, U + len(P), V + len(P) + len(Q)]))
    m = Mesh(**vars(o.data), groepen=nb.Groepen(), library=None, override_library=None, name=naam + "Mesh")
    m.vertices = Punten(range(len(m.vertices)), **m.vertices.velden)
    m.vertices.obj = N(vertex_groups=m.groepen)
    k = {x: v for x, v in vars(o).items() if x not in ("data", "vertex_groups", "modifiers")}
    o = Obj(**k, data=m, library=None, parent_type="OBJECT", parent_bone="", matrix_parent_inverse=None, modifiers=Mods())
    DATA.meshes.append(m)
    return o, np.arange(len(P)), np.arange(len(P), len(P) + len(Q))  # het tweede stuk: zwaard + len(Q)


def rig(naam="Rig", extra=()):
    n = [("Heup", -1, (0, 0, .5), (0, 0, 1)), ("Borst", 0, (0, 0, 1), (0, 0, 1.5)), ("Hoofd", 1, (0, 0, 1.5), (0, 0, 2)),
         ("IK_voet", -1, (0, 0, .1), (0, 0, .3)), ("weapon_socket", 1, (1, 0, 1), (1.5, 0, 1)), *extra]
    a = nb.rig([x[0] for x in n], [x[1] for x in n], np.array([x[2] for x in n], float), np.array([x[3] for x in n], float))
    return Ding(**{**vars(a), "name": naam, "parent": None})


# het deel dat Blender nodig heeft: dichtstbijzijnde bot
def overzetten(boom, punten, normaal=None):
    P = np.array([p[:] for p in punten])
    d = np.stack([np.linalg.norm(P - (np.array(k[:]) + np.array(s[:])) / 2, axis=1) for k, s in boom], 1)
    W = 1 / (d + .05) ** 4
    return (W / W.sum(1, keepdims=True)).astype(np.float32), d.min(1)


kern._wereld_bmesh = lambda objs, *a: None
kern.voxelmaat = lambda *a: .01
kern._huid = lambda *a: (N(data=N(polygons=[])), 0)
kern._heat = lambda huid, arm, botten: np.array([[1.0]])
kern._randen = lambda me: np.zeros((0, 2), int)
kern._weg = lambda h: None
kern.handen = lambda arm: []


def bind(o, arm, **k):
    kern._boom = lambda huid, W: [(b.head_local, b.tail_local) for b in arm.data.bones if b.use_deform]
    kern._overzetten = overzetten
    r = kern.bind([o], arm, delen="OFF", langs=False, **k)
    return r, " | ".join(cb.melding(r, 1)[0])


def groep(x, n):
    g = x.get(n)
    return None if g is None else {i: w for i, w in g.w.items() if w > 0}


def matrix(o, n):
    return nb.gewichten([o], n)


BOTTEN = ["Heup", "Borst", "Hoofd"]
arm = rig()
schoon, lijf, zwaard = figuur("Schoon")
r, tekst = bind(schoon, arm)
W0 = matrix(schoon, BOTTEN)
proef("zonder oude gewichten: geen kopie, geen extra melding", len(DATA.meshes) == 1 and "Old weights" not in tekst and "socket" not in tekst.replace("weapon_socket", ""), tekst)
proef("elk punt gewicht, som 1", abs(W0.sum(1) - 1).max() < 1e-5)

o, lijf, zwaard = figuur()
o.vertex_groups.new("eigen").add([1], .4, "REPLACE")
o.vertex_groups.new("Borst").add(list(range(40)), .77, "REPLACE")
o.vertex_groups.new("IK_voet").add(list(range(8)), .5, "REPLACE")
o.vertex_groups.new("weapon_socket").add(zwaard.tolist(), 1., "REPLACE")
o.vertex_groups["weapon_socket"].add(zwaard.tolist(), .995, "REPLACE")  # net boven de grens van 0,99
o.vertex_groups["Borst"].add(zwaard.tolist(), .005, "REPLACE")
half = zwaard + len(zwaard)  # een heel los stuk, maar voor 0,6 aan de socket: onder de grens
o.vertex_groups["weapon_socket"].add(half.tolist(), .6, "REPLACE")
o.vertex_groups["Borst"].add(half.tolist(), .4, "REPLACE")
o.vertex_groups["weapon_socket"].add([50, 51, 52, 60, 61], 1., "REPLACE")  # losse huidpunten helemaal aan de socket
o.vertex_groups["weapon_socket"].add([53], .6, "REPLACE")
o.vertex_groups["Borst"].add([53], .4, "REPLACE")
oud = {g.name: dict(g.w) for g in o.vertex_groups}
n0 = len(DATA.meshes)
r, tekst = bind(o, arm)
kop = [m for m in DATA.meshes if m.get("click_bind_copy")]
proef("een kopie, alles staat erin, blijft in het bestand", len(kop) == 1 and len(DATA.meshes) == n0 + 1 and kop[0].use_fake_user
      and {g.name: g.w for g in kop[0].groepen} == oud and kop[0].name == "Lijf before Click Bind", [m.name for m in kop])
proef("melding noemt de kopie, de socket en het stuurbot", all(s in tekst for s in ("'Lijf before Click Bind'", "socket: weapon_socket", "helper bones: IK_voet")), tekst)
W = matrix(o, BOTTEN)
proef("de nieuwe mesh blijft ook in het bestand als je teruggaat", o.data.use_fake_user and "stays in the file" in tekst)
proef("lijf krijgt dezelfde gewichten als zonder oud werk", np.array_equal(W[lijf], W0[lijf]))
proef("zwaard blijft helemaal aan de socket", groep(o.vertex_groups, "weapon_socket") == dict.fromkeys(zwaard.tolist(), float(np.float32(.995))) and not W[zwaard].any())
proef("een los stuk met 0,6 aan de socket en losse huidpunten met 1,0 worden gewoon gebonden", np.array_equal(W[half], W0[half]) and abs(W[[50, 53, 60]].sum(1) - 1).max() < 1e-5)
proef("stuurbot trekt niet meer, zijn groep blijft staan", groep(o.vertex_groups, "IK_voet") == {})
proef("eigen groep van de klant blijft", groep(o.vertex_groups, "eigen") == {1: oud["eigen"][1]})
proef("geen punt telt als leeg", r["lege_punten"] == 0)
n1 = len(DATA.meshes)
_, tekst = bind(o, arm)
proef("nog een keer binden: geen nieuwe kopie, zelfde gewichten", len(DATA.meshes) == n1 and np.array_equal(matrix(o, BOTTEN), W) and "Old weights saved" not in tekst)
o.vertex_groups["Heup"].add([5], .33, "REPLACE")
bind(o, arm)
proef("tussendoor zelf geschilderd: dat werk komt in een tweede kopie", len(DATA.meshes) == n1 + 1 and any(abs(groep(m.groepen, "Heup").get(5, 0) - .33) < 1e-6 for m in DATA.meshes if m.get("click_bind_copy") and groep(m.groepen, "Heup")))
eerste = kop[0]
o.data = eerste  # de gebruiker gaat terug naar zijn oude werk en drukt opnieuw
_, tekst = bind(o, arm)
over = [m for m in DATA.meshes if m.get("click_bind_copy") and m is not eerste and {g.name: g.w for g in m.groepen} == oud]
proef("terug naar de kopie en opnieuw binden: het oude werk is er nog, onder dezelfde naam", len(over) == 1 and over[0].name == "Lijf before Click Bind" and eerste.name == "Lijf" and eerste.get("click_bind_copy") is None and over[0].use_fake_user)
proef("niets tijdelijks achtergelaten", not DATA.objects)

# een kopie die daarna veranderd is telt niet als bewaard; en bij een fout tijdens het schrijven blijft de kopie
o, lijf, zwaard = figuur("Stuk")
o.vertex_groups.new("Borst").add([1, 2, 3], .5, "REPLACE")
oud = {g.name: dict(g.w) for g in o.vertex_groups}
echt, kern._schrijf = kern._schrijf, lambda *a: 1 / 0
try:
    bind(o, arm)
except ZeroDivisionError:
    pass
kern._schrijf = echt
k = [m for m in DATA.meshes if m.name.startswith("Stuk before")]
proef("fout tijdens het schrijven: de kopie blijft", len(k) == 1 and {g.name: g.w for g in k[0].groepen} == oud, len(k))
k[0].groepen[0].w[1] = .9
bind(o, arm)
proef("een kopie die later veranderd is telt niet: het werk krijgt een nieuwe", sum({g.name: g.w for g in m.groepen} == oud for m in DATA.meshes if m.get("click_bind_copy")) == 1)


# rigs. De gekozen rig heeft hier 15 botten die meedoen
def botrij(namen, naam):
    return Ding(**{**vars(nb.rig(namen, [-1] + list(range(len(namen) - 1)), np.array([(0, 0, .5 + .1 * i) for i in range(len(namen))]),
                                 np.array([(0, 0, .6 + .1 * i) for i in range(len(namen))]))), "name": naam, "parent": None})


B15 = [f"Bot{i:02d}" for i in range(15)]
VLOER = ["Vloer"]  # de wortel op de vloer: die slaat Click Bind over en telt niet mee voor de grens
arm15 = botrij(VLOER + B15, "Nieuw")


def met(*rigs, arm=arm15, **k):
    o = figuur()[0]
    o.modifiers += [mod(f"M{i}", r) for i, r in enumerate(rigs)]
    vars(o).update(k)
    try:
        r, t = bind(o, arm)
    except ValueError as e:
        return o, None, str(e)
    return o, r, t


gezicht = botrij(["Kaak", "Oog"], "Gezicht")
o, r, tekst = met(gezicht, arm15)
proef("gezichtsrig zonder gelijke botten: elke modifier houdt zijn rig, met waarschuwing", [m.object for m in o.modifiers] == [gezicht, arm15] and "Still follows rig 'Gezicht' too" in tekst and cb.melding(r, 1)[1], tekst)
proef("een lege modifier wordt gebruikt, anders komt er een nieuwe", all([m.object for m in met(*x)[0].modifiers] == [gezicht, arm15] for x in ((gezicht, None), (gezicht,))))
oude = botrij(VLOER + B15[:12] + ["Extra"], "Oude rig")  # 12 van 15 = 0,80: vervanging
o, r, tekst = met(oude, parent=oude)
proef("0,80 gelijke botnamen: overnemen met melding", [m.object for m in o.modifiers] == [arm15] and o.modifiers[0].name == "M0" and o.parent is arm15 and "Moved to rig 'Nieuw' from 'Oude rig'" in tekst and "Still follows" not in tekst and "Parent" not in tekst, tekst)
o, r, tekst = met(oude, arm15)
proef("oude en nieuwe rig allebei al aanwezig: de oude blijft niet hangen", [m.object for m in o.modifiers] == [arm15] and o.modifiers[0].name == "M1")
o, _, _ = met(oude, gezicht)
proef("overnemen laat de gezichtsrig staan", [m.object for m in o.modifiers] == [arm15, gezicht])
half = botrij(VLOER + B15[:11] + ["Extra"], "Halve rig")  # 11 van 15 = 0,73: twijfel
o, r, tekst = met(half)
proef("0,73 gelijke botnamen: weigeren, niets veranderd", r is None and [m.object for m in o.modifiers] == [half] and not o.vertex_groups and "'Halve rig'" in tekst and "replaces" in tekst, tekst)
face = botrij(["Kaak", B15[7]], "Face rig")
o, r, tekst = met(face)
proef("gezichtsrig met een gelijk bot: weigeren met advies dat het gezicht heel laat", r is None and [m.object for m in o.modifiers] == [face] and "turn off Deform on that bone in 'Face rig'" in tekst and "Bot07" in tekst, tekst)
face.data.bones[1].use_deform = False
o, r, tekst = met(face)
proef("na dat advies lukt het en blijft de gezichtsrig", r is not None and [m.object for m in o.modifiers] == [face, arm15])
o, _, _ = met()
n = len(DATA.meshes)
r, tekst = bind(o, botrij(VLOER + B15, "Nieuwer"))
proef("naar een andere rig na Click Bind: ook ons eigen resultaat eerst bewaard", len(DATA.meshes) == n + 1 and "Old weights saved" in tekst and "Moved to rig 'Nieuwer' from 'Nieuw'" in tekst)

# ouders
_, r, tekst = met(parent=arm15, parent_type="BONE", parent_bone="Bot03")
proef("bot als ouder: duidelijke waarschuwing met de naam", "Taken off its bone: 'Lijf' (was on 'Bot03')" in tekst and cb.melding(r, 1)[1], tekst)
empty = Ding(name="Groep", parent=None)
proef("Empty als ouder: melding", "Parent is now the rig: 'Lijf' (was 'Groep')" in met(parent=empty)[2])
onder = botrij(VLOER + B15, "Onder")
onder.parent = empty
proef("rig onder dezelfde Empty, of rig al de ouder: geen melding", "Parent" not in met(arm=onder, parent=empty)[2] and "Parent" not in met(parent=arm15)[2])


def weigert(o, arm, *woorden):
    voor = len(DATA.meshes), len(o.modifiers), len(o.vertex_groups)
    try:
        bind(o, arm)
    except ValueError as e:
        return all(w in str(e) for w in woorden) and voor == (len(DATA.meshes), len(o.modifiers), len(o.vertex_groups)), str(e)
    return False, "niet geweigerd"


for wat in ("object", "mesh", "override"):
    o, _, _ = figuur()
    if wat == "object":
        o.library = N()
    setattr(o.data, "override_library" if wat == "override" else "library", N())
    proef(f"gelinkt ({wat}): weigeren met uitleg", *weigert(o, arm, "linked from another file", "Make Local"))

# welke rig
r1, r2, m1 = rig("Rig1"), rig("Rig2"), figuur()[0]
keus = lambda actief, *s: cb._rig(N(active_object=actief, selected_objects=list(s)))  # noqa: E731
proef("actief maar niet geselecteerd: de geselecteerde rig telt", keus(r1, m1, r2)[0] is r2)
proef("alleen het figuur geselecteerd: weigeren met naam", keus(r1, m1)[0] is None and "'Rig1'" in keus(r1, m1)[1], keus(r1, m1)[1])
proef("twee rigs geselecteerd, geen van beide actief: weigeren met namen", keus(m1, m1, r1, r2)[0] is None and "'Rig2'" in keus(m1, m1, r1, r2)[1], keus(m1, m1, r1, r2)[1])
proef("actief en geselecteerd: gewoon die", keus(r1, m1, r1, r2)[0] is r1 and keus(m1, m1, r2)[0] is r2)
print("ZONDER BLENDER", "FOUT: " + "; ".join(fout) if fout else "GOED")
sys.exit(bool(fout))
