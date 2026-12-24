"""F1: het nieuwe stuk van 0.2.5 (bewaren, modifier, rig, weigeren) in gewone Python, met de nagedane Blender van E11.
De voxelhuid en heat weighting zelf zijn vervangen door "dichtstbijzijnde bot"; dat stuk is niet veranderd en vraagt echt Blender.
  python -B -X utf8 test_zonder_blender.py [map met click_bind]     zonder map: de zip in ../dist
Laatste regel: ZONDER BLENDER GOED of FOUT."""
import glob
import os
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


class Obj(N):
    vertex_groups = property(lambda s: s.data.groepen)
    __eq__, __hash__ = object.__eq__, object.__hash__


DATA = bpy.data = N(objects=Objecten(), meshes=Lijst())
nb.Groep = Groep


def koker(a, b, r=.05, m=12):
    a, b, h = np.array(a, float), np.array(b, float), np.arange(8) * np.pi / 4
    P = np.concatenate([a + (b - a) * k / m + r * np.stack([np.cos(h), np.sin(h), 0 * h], 1) for k in range(m + 1)])
    return P, np.array([[k * 8 + i, k * 8 + (i + 1) % 8, k * 8 + 8 + i] for k in range(m) for i in range(8)])


def figuur(naam="Lijf"):
    P, T = koker((0, 0, 0), (0, 0, 2))
    Q, U = koker((1, 0, 1), (1.5, 0, 1), .02)
    o = nb.mesh(naam, np.concatenate([P, Q]), np.concatenate([T, U + len(P)]))
    m = Mesh(**vars(o.data), groepen=nb.Groepen(), library=None, override_library=None, name=naam + "Mesh")
    m.vertices = Punten(range(len(m.vertices)), **m.vertices.velden)
    m.vertices.obj = N(vertex_groups=m.groepen)
    k = {x: v for x, v in vars(o).items() if x not in ("data", "vertex_groups")}
    o = Obj(**k, data=m, library=None, parent_type="OBJECT", parent_bone="", matrix_parent_inverse=None)
    DATA.meshes.append(m)
    return o, np.arange(len(P)), np.arange(len(P), len(P) + len(Q))


def rig(naam="Rig", extra=()):
    n = [("Heup", -1, (0, 0, .5), (0, 0, 1)), ("Borst", 0, (0, 0, 1), (0, 0, 1.5)), ("Hoofd", 1, (0, 0, 1.5), (0, 0, 2)),
         ("IK_voet", -1, (0, 0, .1), (0, 0, .3)), ("weapon_socket", 1, (1, 0, 1), (1.5, 0, 1)), *extra]
    a = nb.rig([x[0] for x in n], [x[1] for x in n], np.array([x[2] for x in n], float), np.array([x[3] for x in n], float))
    a.name = naam
    a.data.library = None
    return a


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
o.vertex_groups["weapon_socket"].add([50], .2, "REPLACE")
o.vertex_groups["Borst"].add([50], .8, "REPLACE")
oud = {g.name: dict(g.w) for g in o.vertex_groups}
n0 = len(DATA.meshes)
r, tekst = bind(o, arm)
kop = [m for m in DATA.meshes if m.get("click_bind_copy")]
proef("een kopie, alles staat erin, blijft in het bestand", len(kop) == 1 and len(DATA.meshes) == n0 + 1 and kop[0].use_fake_user
      and {g.name: g.w for g in kop[0].groepen} == oud and kop[0].name == "Lijf before Click Bind", [m.name for m in kop])
proef("melding noemt de kopie, de socket en het stuurbot", all(s in tekst for s in ("'Lijf before Click Bind'", "socket: weapon_socket", "helper bones: IK_voet")), tekst)
W = matrix(o, BOTTEN)
proef("lijf krijgt dezelfde gewichten als zonder oud werk", np.array_equal(W[lijf], W0[lijf]))
proef("zwaard blijft helemaal aan de socket", groep(o.vertex_groups, "weapon_socket") == dict.fromkeys(zwaard.tolist(), 1.) and not W[zwaard].any())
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

# modifiers
o, _, _ = figuur()
gezicht = rig("Gezicht")
gezicht.data.bones[:] = gezicht.data.bones[:1]
gezicht.data.bones[0].name = "Kaak"
o.modifiers += [N(name="G", type="ARMATURE", object=gezicht, use_vertex_groups=True), N(name="L", type="ARMATURE", object=arm, use_vertex_groups=True)]
bind(o, arm)
proef("twee rigs: elke modifier houdt zijn eigen rig", [m.object for m in o.modifiers] == [gezicht, arm])
o, _, _ = figuur()
o.modifiers += [N(name="G", type="ARMATURE", object=gezicht, use_vertex_groups=True), N(name="leeg", type="ARMATURE", object=None, use_vertex_groups=True)]
bind(o, arm)
proef("een lege modifier wordt gebruikt", [m.object for m in o.modifiers] == [gezicht, arm])
o, _, _ = figuur()
o.modifiers += [N(name="G", type="ARMATURE", object=gezicht, use_vertex_groups=True)]
bind(o, arm)
proef("anders een nieuwe", [m.object for m in o.modifiers] == [gezicht, arm])


def weigert(o, arm, *woorden):
    voor = len(DATA.meshes), len(o.modifiers), len(o.vertex_groups)
    try:
        bind(o, arm)
    except ValueError as e:
        return all(w in str(e) for w in woorden) and voor == (len(DATA.meshes), len(o.modifiers), len(o.vertex_groups)), str(e)
    return False, "niet geweigerd"


o, _, _ = figuur()
o.modifiers += [N(name="Armature", type="ARMATURE", object=rig("Oude rig"), use_vertex_groups=True)]
proef("andere rig met dezelfde botnamen: weigeren met naam", *weigert(o, arm, "'Oude rig'", "Heup"))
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
