"""Wat zonder Blender te toetsen is aan het concept 0.1.16:  python toets_zonder_blender.py [andere zip]
Leest de code UIT de zip en draait hem met nagemaakte Blender-objecten, naast die van 0.1.15-c. Stopt bij de eerste fout.
Niet te toetsen zonder Blender: de echte cursor, de snede, het beeld. Dat doen proef_e30.py en proef_beeld.py."""
import ast
import os
import re
import sys
import tomllib
import types
import zipfile
from types import SimpleNamespace as NS
from unittest.mock import MagicMock

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
import bouw_zip      # noqa: E402

Z = zipfile.ZipFile(sys.argv[1] if len(sys.argv) > 1 else bouw_zip.NIEUW)
C = zipfile.ZipFile(bouw_zip.OUD)
INIT_PRO = os.path.join(HIER, "..", "e2e", "betaald", "init_betaald.py")
N = [0]


def eis(naam, goed, gezien=""):
    if not goed:
        sys.exit(f"FOUT  {naam}  {gezien}")
    N[0] += 1
    print("goed  " + naam)


def tekst(z, naam):
    return z.read(naam).decode("utf-8")


# ---------- 1. manifest, regels 6.1 en 6.3, changelog (zelfde woordenlijst als bij 0.1.15-c)
m = tomllib.loads(tekst(Z, "blender_manifest.toml"))
eis("manifest: alleen de versie anders dan 0.1.15-c", {**m, "version": "0.1.15"} == tomllib.loads(tekst(C, "blender_manifest.toml")) and m["version"] == "0.1.16")
VERKOOP = re.compile(r"\bpro\b|(?<!Bambu )\bstudio\b|\bprice\b|\bbuy\b|\bpurchase\b|\bsale\b|discount|upgrade|donat|gumroad|superhive|jinxxy|booth|"
                     r"click cuts|click bind|flick|[$€£]\d|\u2014|\u2013", re.I)


def teksten(z):
    """Alle tekst die een gebruiker kan zien, per bestand."""
    uit = []
    for n in z.namelist():
        if not n.endswith(".py"):
            uit.append((n, tekst(z, n)))
            continue
        boom = ast.parse(tekst(z, n), n)
        uitleg = {id(k.body[0].value) for k in ast.walk(boom) if isinstance(k, (ast.Module, ast.ClassDef, ast.FunctionDef))
                  and k.body and isinstance(k.body[0], ast.Expr)}
        uit += [(n, k.value) for k in ast.walk(boom) if isinstance(k, ast.Constant) and isinstance(k.value, str) and id(k) not in uitleg]
    return uit


eis("geen Pro, prijs, winkel of ander product in de zip", not [t for t in teksten(Z) if VERKOOP.search(t[1])], [t for t in teksten(Z) if VERKOOP.search(t[1])])
woord = re.compile(r"\bpro\b|betaald|\bpaid\b", re.I)      # ook niet in uitleg bij de code, zoals toets_direct_zip.py eist
eis("ook in de uitleg bij de code geen Pro", not [n for n in Z.namelist() if woord.search(tekst(Z, n))])
adres = re.compile(r"https?://[^\s\"')]+")
eis("geen nieuwe links", {a for _, t in teksten(Z) for a in adres.findall(t)} == {a for _, t in teksten(C) for a in adres.findall(t)})
with open(os.path.join(HIER, "CHANGELOG-0.1.16.md"), encoding="utf-8") as f:
    kop, notes = f.read().split("\n", 1)
eis("changelog: kop, onder 1024 tekens, geen verkoop", kop.startswith("## 0.1.16 ") and len(notes.strip()) <= 1024 and not VERKOOP.search(notes), len(notes.strip()))


# ---------- 2. met de schakelaar uit is de code die van 0.1.15-c: bewijs op de code zelf, elke regel
class Uit(ast.NodeTransformer):
    """Vult EERSTE_HULP[0] = False in en laat weg wat dan nooit draait."""
    def visit_Subscript(self, k):
        self.generic_visit(k)
        naam = k.value.attr if isinstance(k.value, ast.Attribute) else getattr(k.value, "id", "")
        return ast.Constant(False) if naam == "EERSTE_HULP" else k

    def visit_BoolOp(self, k):
        self.generic_visit(k)
        fout = [isinstance(w, ast.Constant) and w.value is False for w in k.values]
        if isinstance(k.op, ast.And):
            return ast.Constant(False) if fout[0] else k
        k.values = [w for w, x in zip(k.values, fout) if not x]
        return k.values[0] if len(k.values) == 1 else k

    def visit_If(self, k):
        self.generic_visit(k)
        return k.orelse if isinstance(k.test, ast.Constant) and k.test.value is False else k


def kaal(z, naam, weg=()):
    """De code als boom, met de schakelaar uit en zonder de nieuwe, dan ongebruikte namen uit `weg`."""
    boom = Uit().visit(ast.parse(tekst(z, naam)))
    for k in ast.walk(boom):
        if isinstance(k, (ast.Module, ast.ClassDef)):
            k.body = [s for s in k.body if (s.targets[0].id if isinstance(s, ast.Assign) and isinstance(s.targets[0], ast.Name) else getattr(s, "name", "")) not in weg]
    return boom


NIEUW_G = {"EERSTE_HULP", "is_model", "startkubus", "onder_cursor", "_wijs_aan"}
g = kaal(Z, "gewricht.py", NIEUW_G)
eis("gewricht.py met de schakelaar uit is regel voor regel 0.1.15-c", ast.dump(g) == ast.dump(kaal(C, "gewricht.py")))
eis("  en gebruikt dan niets van het nieuwe", not NIEUW_G & {k.attr if isinstance(k, ast.Attribute) else getattr(k, "id", "") for k in ast.walk(g)})
v = kaal(Z, "voorbeeld.py", {"breng_in_beeld", "invoke"})
v.body = [s for s in v.body if ast.unparse(s) != "from . import gewricht"]
eis("voorbeeld.py ook, op de nieuwe knopstap na", ast.dump(v) == ast.dump(kaal(C, "voorbeeld.py")))
knop = next(k for k in ast.walk(kaal(Z, "voorbeeld.py")) if isinstance(k, ast.FunctionDef) and k.name == "invoke")
eis("  en die knopstap doet dan alleen execute", [ast.unparse(s) for s in knop.body] == ["uit = self.execute(context)", "return uit"])
eis("rekenbestanden gelijk aan 0.1.15-c", all(Z.read(n) == C.read(n) for n in C.namelist() if n not in bouw_zip.ANDERS))


# ---------- nagemaakt Blender
class V(tuple):
    def __new__(cls, *a):
        return super().__new__(cls, a[0] if len(a) == 1 else a)

    def __sub__(self, a):
        return V(x - y for x, y in zip(self, a))

    length = property(lambda s: sum(x * x for x in s) ** 0.5)

    def copy(self):
        return self


class M:
    """Alleen verschuiven en schalen."""
    def __init__(self, s=1.0, t=(0, 0, 0)):
        self.s, self.t = s, t

    def inverted_safe(self):
        return M(1 / self.s, tuple(-c / self.s for c in self.t))

    def __matmul__(self, a):
        if isinstance(a, M):
            return M(self.s * a.s, tuple(self.s * x + y for x, y in zip(a.t, self.t)))
        return V(self.s * x + y for x, y in zip(a, self.t))


class Ob(dict):
    """Een blok van lo tot hi in eigen maten."""
    def __init__(self, name, lo=(0, 0, 0), hi=(1, 1, 1), zie=True, soort="MESH", mat=None, punten=100, gekozen=False, **k):
        super().__init__(k)
        self.name, self.type, self.zie, self.matrix_world, self.gekozen = name, soort, zie, mat or M(), gekozen
        self.lo, self.hi, self.modifiers, self.parent, self.users_collection = lo, hi, [], None, [MagicMock()]
        self.bound_box = [(x, y, z) for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])]
        self.data = NS(polygons=[0] * punten, vertices=[0] * (8 if name.startswith("Cube") else punten))
        self.dimensions = V((b - a) * self.matrix_world.s for a, b in zip(lo, hi))

    __hash__ = object.__hash__

    def __eq__(self, a):
        return self is a

    def visible_get(self):
        return self.zie

    def select_get(self):
        return self.gekozen

    def select_set(self, aan):
        self.gekozen = aan

    def evaluated_get(self, _dg):
        return self

    def closest_point_on_mesh(self, p, depsgraph=None):
        q = [min(max(c, a), b) for c, a, b in zip(p, self.lo, self.hi)]
        if tuple(q) == tuple(p):      # binnen: naar het dichtste vlak
            i, w = min(((i, w) for i in range(3) for w in (self.lo[i], self.hi[i])), key=lambda x: abs(p[x[0]] - x[1]))
            q[i] = w
        return True, V(q), V((0, 0, 1)), 0


class Lijst(list):
    active = None

    def get(self, naam):
        return next((o for o in self if o is not None and o.name == naam), None)


class Scene(dict):
    pass


def wereld(objecten, actief, cursor=(9, 9, 9), stand="OBJECT", **inst):
    lijst = Lijst(objecten)
    lijst.active = actief
    s = Scene()
    s.objects, s.cursor = lijst, NS(location=V(cursor))
    s.click_joints = NS(**{**dict(uit_elkaar=True, soort="KOGEL", formaat="STL", as_bron="KIJK", exportmap=""), **inst})
    s.collection = MagicMock()

    class Ctx:
        scene, view_layer, mode, area = s, NS(objects=lijst), stand, MagicMock(type="VIEW_3D")
        region, preferences, window_manager = NS(width=285), NS(system=NS(ui_scale=1.0)), MagicMock()
        active_object = property(lambda _: lijst.active if lijst.active is not None and lijst.active.visible_get() else None)

        def evaluated_depsgraph_get(self):
            return None
    c = Ctx()
    sys.modules["bpy"].context = c
    return c


class Bewaakt(Exception):
    """De knop komt voorbij alle nieuwe controles, bij de rekenkern van 0.1.15."""


def maak_bpy():
    b = MagicMock()
    b.types.Operator = b.types.Panel = b.types.PropertyGroup = object
    return b


def laad(z, pakket, namen, init=None, manifest=None):
    """Zet een zip neer als pakket met de echte code van `namen`; de andere modules zijn nagemaakt."""
    pk = types.ModuleType(pakket)
    pk.__path__, pk.__package__ = [], pakket
    sys.modules[pakket] = pk
    for n in z.namelist():
        naam = n[:-3]
        if n.endswith(".py") and naam != "__init__" and naam not in namen:
            sys.modules[f"{pakket}.{naam}"] = nep = MagicMock(KLASSEN=())
            setattr(pk, naam, nep)
    pk.eigenschappen.eenheid_per_mm = lambda s: 0.001      # nieuw bestand: meters
    pk.cursor_lid.RAND_MM = 0.5
    pk.maat.TE_DUN = "Too thin here for a ball joint. Try a thicker spot."
    pk.passing.ICONEN, pk.passing.fit_tekst = {"groen": "CHECKMARK"}, lambda k, w: "Good fit"
    pk.exporteer.hint = lambda s: None
    pk.schaal.buiten_bereik = lambda o, s: False
    pk.gesloten.rig_van = lambda o: None
    pk.gesloten.figuur_delen = lambda c, o: ([o] + [x for x in c.view_layer.objects if x is not None and x is not o and x.type == "MESH" and x.gekozen and x.zie], [])
    for naam in namen:
        mod = types.ModuleType(f"{pakket}.{naam}")
        mod.__package__ = pakket
        sys.modules[f"{pakket}.{naam}"] = mod
        exec(compile(tekst(z, naam + ".py"), f"{pakket}/{naam}.py", "exec"), mod.__dict__)
        setattr(pk, naam, mod)
    if init is not None:
        pk.meld.manifest = lambda: (tomllib.loads(manifest)["name"], "0")
        pk.__dict__["__name__"] = pakket
        exec(compile(init, f"{pakket}/__init__.py", "exec"), pk.__dict__)
    return pk


class NepLayout:
    def __init__(self, log=None):
        self.log = [] if log is None else log

    def _kind(self, *_a, **_k):
        return NepLayout(self.log)

    box = column = row = split = grid_flow = _kind

    def panel(self, idname, default_closed=False):
        self.log.append(("panel", idname, default_closed))
        return self._kind(), self._kind()

    def label(self, text="", icon="NONE", **_k):
        self.log.append(("label", text, icon))

    def prop(self, _d, naam, **_k):
        self.log.append(("prop", naam))

    def operator(self, idname, text=None, **_k):
        ns = NS()
        self.log.append(("op", idname, text, ns))
        return ns


sys.modules["bpy"] = maak_bpy()
for n in ("bmesh", "bpy.props", "mathutils", "mathutils.bvhtree"):
    sys.modules[n] = MagicMock()
sys.modules["mathutils"].Vector = V
MODS = ("gewricht", "paneel", "voorbeeld")
nieuw, oud = laad(Z, "cj16", MODS), laad(C, "cj15", MODS)
HULP = nieuw.gewricht.EERSTE_HULP
eis("schakelaar staat uit tot __init__.py hem aanzet", HULP == [False])

# ---------- 3. wie krijgt het nieuwe gedrag?
man = tekst(Z, "blender_manifest.toml")
pk = laad(Z, "gratis", ("gewricht",), tekst(Z, "__init__.py"), man)
pk.register()
eis("gratis build: schakelaar aan na aanzetten", pk.gewricht.EERSTE_HULP == [True])
with open(INIT_PRO, encoding="utf-8") as f:
    init_pro = f.read()
sys.modules["ander.betaald"] = MagicMock()      # zoals e2e/maak_zip.sh Pro bouwt: zelfde bestanden, eigen naam, stuk achter __init__.py
pk = laad(Z, "ander", ("gewricht",), "", man)
pk.betaald = sys.modules["ander.betaald"]
exec(compile(tekst(Z, "__init__.py") + init_pro, "ander/__init__.py", "exec"), pk.__dict__)
pk.meld.manifest = lambda: (re.search(r'^name = "(.*)"', re.sub(r"(?m)^name = .*", 'name = "Click Joints Pro"', man), re.M).group(1), "0")
pk.register()
eis("Pro-build uit dezelfde bron: schakelaar blijft uit", pk.gewricht.EERSTE_HULP == [False] and pk.betaald.register.called)
with open(os.path.join(HIER, "..", "e2e", "maak_zip.sh"), encoding="utf-8") as f:
    eis("  en maak_zip.sh geeft Pro nog steeds die eigen naam", 's/^name = .*/name = "Click Joints Pro"/' in f.read())


# ---------- 4. het paneel
def teken(pakket, ctx):
    pakket.paneel.kogel_plek_tekst = lambda i, s: "Ball centre"
    n = NepLayout()
    pakket.paneel.CLICK_JOINTS_PT_paneel.draw(NS(layout=n), ctx)
    return n.log


def plat(log):
    return [r[:3] for r in log]


def regels(log):
    return " ".join(r[1] for r in log if r[0] == "label")


def knoppen(log):
    return [r[2] for r in log if r[0] == "op"]


FIG = ((-.068, -.014, 0), (.068, .014, .117))
kubus = Ob("Cube", (-1, -1, -1), (1, 1, 1))
f1 = Ob("Sample character", *FIG, cj_voorbeeld=True)
a = Ob("Fig_A", *FIG, cj_deel="A", cj_bron="Fig", cj_passing="groen", cj_wand_mm=2.0)
b = Ob("Fig_B", *FIG, cj_deel="B", cj_bron="Fig", cj_passing="groen", cj_wand_mm=2.0)
bron = Ob("Fig", *FIG, zie=False)
lijf, been = Ob("Body", gekozen=True), Ob("Leg", gekozen=True)
rig = Ob("Armature", soort="ARMATURE")
TAFERELEN = {"leeg": ([], None), "kubus": ([kubus], kubus), "voorbeeld": ([kubus, f1], f1), "kubus voor voorbeeld": ([kubus, f1], kubus), "eerste paar": ([bron, a, b], a),
             "delen": ([lijf, been], lijf), "open": ([Ob("X", cj_gesloten=False)], None), "skelet": ([rig, lijf], rig)}
for naam, (obs, act) in TAFERELEN.items():
    c = wereld(obs, act if act is not None or not obs else obs[0])
    c.scene["cj_melding"], c.scene["cj_laatste_export"] = ["Too thin", act.name if act else ""], ["C:/x/a.stl"]
    HULP[0] = False
    eis(f"paneel met schakelaar uit gelijk aan 0.1.15-c: {naam}", plat(teken(nieuw, c)) == plat(teken(oud, c)))
HULP[0] = True
for naam in ("leeg", "kubus", "voorbeeld", "kubus voor voorbeeld", "eerste paar"):
    obs, act = TAFERELEN[naam]
    c = wereld(obs, act)
    eis(f"paneel met schakelaar aan, nog niets misgegaan, ook gelijk: {naam}", plat(teken(nieuw, c)) == plat(teken(oud, c)))
t = teken(nieuw, wereld([lijf, been], lijf))
eis("twee dichte delen gekozen: knop Join 2 parts into one in plaats van Check mesh", "Join 2 parts into one" in knoppen(t) and "Check mesh" not in knoppen(t))
eis("  en die knop is Make watertight", ("op", "click_joints.maak_gesloten", "Join 2 parts into one") in plat(t))
c = wereld([lijf], lijf)
eis("voor de eerste export geen knop voor de map", "Open export folder" not in knoppen(teken(nieuw, c)))
c.scene["cj_laatste_export"] = [os.path.join("C:", "mijn map", "a.stl"), "b"]
t = teken(nieuw, c)
eis("na export: knop opent de map van het bestand", next(r[3] for r in t if r[2:3] == ("Open export folder",)).filepath == os.path.join("C:", "mijn map"))
eis("  en de regel over 100%", "Print at 100%. Scaling changes the gap in the joint." in regels(t))


# ---------- 5. Place joint tot aan de rekenkern
class Knop(nieuw.gewricht.CLICK_JOINTS_OT_plaats):
    kijk_richting = (0, 1, 0)

    def __init__(self, in_beeld=True):
        self.in_beeld, self.meld = in_beeld, []

    def report(self, soort, tekst):
        self.meld.append(("".join(soort), tekst))


def kern_bereikt(*_a, **_k):
    raise Bewaakt


g = nieuw.gewricht
g.naar_echt = lambda c, o: None
g.solver_naam = lambda: "MANIFOLD"
g.as_en_punt = lambda c, inst, kijk=None: (c.scene.cursor.location, V((0, 1, 0)), inst.as_bron)
g.cursor_naar_lid = kern_bereikt
g.gespiegeld = lambda o: False
g.cursor_lid.op_huid = lambda bvh, p, u: getattr(g, "raakt", False)
g.passing.binnen = lambda bvh, p: getattr(g, "erin", False)
g.is_gesloten = lambda o, dg=None: (not o.get("open"), 12 if o.get("open") else 0)


def klik(ctx, in_beeld=True, raakt=True, erin=False, knop=Knop):
    """(uitslag, meldingen); uitslag KERN = door naar de rekenkern van 0.1.15."""
    g.raakt, g.erin = raakt, erin
    k = knop(in_beeld)
    if not k.poll(ctx):
        return "GRIJS", []
    try:
        return "".join(k.execute(ctx)), k.meld
    except Bewaakt:
        return "KERN", k.meld


def deel(naam, x, **k):
    return Ob(naam, (x, 0, 0), (x + .1, .1, .1), **k)


romp, arm, ver = deel("Body", 0), deel("Arm", .3), deel("Hat", .6)
c = wereld([romp, arm, ver, rig], romp, (.35, 0, .05))
romp.gekozen = True
eis("cursor op de arm, romp gekozen: snijdt de arm", klik(c)[0] == "KERN" and c.active_object is arm and arm.gekozen and not romp.gekozen)
eis("  en noemt een dicht deel niet open", "cj_gesloten" not in arm and "cj_melding" not in c.scene)
c = wereld([romp, arm, rig], rig, (.35, 0, .05))
eis("skelet gekozen: knop niet grijs, snijdt de arm", klik(c)[0] == "KERN" and c.active_object is arm)
c = wereld([romp, arm], romp, (.35, 0, .05))
romp.gekozen = arm.gekozen = True
klik(c)
eis("samen gekozen delen blijven samen gekozen", c.active_object is arm and romp.gekozen and arm.gekozen)
c = wereld([romp, arm], romp, (.35, 0, .05))
eis("vanuit een script (in_beeld uit) blijft het gekozen deel staan", klik(c, in_beeld=False)[0] == "KERN" and c.active_object is romp)
dubbel = deel("Coat", .3)
c = wereld([dubbel, arm], arm, (.35, 0, .05))
eis("twee delen op dezelfde plek: het gekozen deel wint", klik(c)[0] == "KERN" and c.active_object is arm)
half = Ob("Small", (30, 0, 0), (40, 10, 10), mat=M(0.01))
c = wereld([romp, half], romp, (.35, 0, .05))
eis("deel met eigen schaal wordt ook gevonden", klik(c)[0] == "KERN" and c.active_object is half)
c = wereld([romp, arm], romp, (.35, -.002, .05))
eis("cursor 2 mm naast de arm telt niet als erop", (klik(c, raakt=False), c.active_object) == (("CANCELLED", [("WARNING", "The 3D cursor is not on Body. Shift + right-click the spot on "
    "your model, then click Place joint.")]), romp))
g.ruim_op = MagicMock()
g.vormen.bol.reset_mock()
klik(wereld([f1], f1, (0, 0, 5)), raakt=False)
eis("  en laat niets achter: hulpcollectie weg, geen rode bol", g.ruim_op.called and not g.vormen.bol.called)
eis("cursor midden in het lid mag gewoon", klik(wereld([f1], f1, (0, 0, .05)), raakt=False, erin=True)[0] == "KERN")
eis("as met de hand op 3D cursor: geen nieuwe weigering", klik(wereld([f1], f1, (0, 0, 5), as_bron="CURSOR"), raakt=False)[0] == "KERN")
KUBUS = "The start cube is in front of your model."
r = klik(wereld([kubus, f1], f1, (0, -1, 0)))
eis("cursor op de startkubus: zegt dat, snijdt niets", r[0] == "CANCELLED" and r[1][0][1].startswith(KUBUS))
r = klik(wereld([kubus, f1], kubus, (0, 0, 5)))
eis("startkubus gekozen, cursor nergens op: ook", r[0] == "CANCELLED" and r[1][0][1].startswith(KUBUS))
eis("kubus alleen in het bestand mag je snijden", klik(wereld([kubus], kubus, (0, -1, 0)))[0] == "KERN")
eigen = Ob("Cube.001", (-1, -1, -1), (1, 1, 1))
eis("eigen kubus met een andere naam ook", klik(wereld([eigen, f1], eigen, (0, -1, 0)))[0] == "KERN")
rood = Ob("Body_joint_too_thin", (.3, 0, 0), (.4, .1, .1), cj_passing="rood")
c = wereld([rood, arm], rood, (.35, 0, .05))
eis("rood draadbolletje gekozen: snijdt het deel eronder", klik(c)[0] == "KERN" and c.active_object is arm)
r = klik(wereld([rood], rood, (.35, 0, .05)))
eis("alleen een rood bolletje over: niet snijden", r[0] == "CANCELLED" and r[1][0][1].startswith("Shift + right-click the spot"))
eis("leeg bestand en alleen een skelet: knop grijs", klik(wereld([], None))[0] == "GRIJS" and klik(wereld([rig], rig))[0] == "GRIJS")
eis("skelet in Pose Mode: knop grijs, zoals 0.1.15", klik(wereld([rig, arm], rig, stand="POSE"))[0] == "GRIJS")
c = wereld([romp, arm], romp, (.35, 0, .05), stand="EDIT_MESH")
eis("in Edit Mode geen ander deel kiezen", klik(c)[0] == "KERN" and c.active_object is romp)

# ---------- 6. muur b2 en de reden die blijft staan, van klik tot paneel
glb = deel("Robot", 0, open=True)
c = wereld([glb, ver], glb, (.05, 0, .05))
r = klik(c)
t = teken(nieuw, c)
eis("open .glb: melding noemt Make watertight en die knop staat er nu", "Click Make watertight first" in r[1][0][1] and "Make watertight" in knoppen(t) and "Check mesh" not in knoppen(t))
eis("  reden staat ook in het paneel, onder Place joint", r[1][0][1] in regels(t) and [x[1] for x in t if x[0] != "prop"].index("click_joints.plaats")
    < next(i for i, x in enumerate([x for x in t if x[0] != "prop"]) if x[1].startswith("The mesh Robot")))
eis("  regels passen in de zijbalk", max(len(x[1]) for x in t if x[0] == "label" and x[1] in r[1][0][1]) <= 34)
c.view_layer.objects.active = ver
eis("  reden weg zodra je een ander object kiest (zoals na Make watertight)", r[1][0][1] not in regels(teken(nieuw, c)))
c.view_layer.objects.active = glb
glb["open"] = False
klik(c)
t = teken(nieuw, c)
eis("  na een nieuwe klik is de oude reden weg", "The mesh Robot" not in regels(t))
glb["cj_gesloten"] = False
klik(c)
eis("  een merk dat Check mesh zette, wist Place joint niet", glb["cj_gesloten"] is False)
c = wereld([glb], glb, (.05, 0, .05))
glb["open"] = True
del glb["cj_gesloten"]
HULP[0] = False
r = klik(c)
eis("schakelaar uit: zelfde weigering, geen merk en geen reden bewaard", r[0] == "CANCELLED" and "cj_gesloten" not in glb and "cj_melding" not in c.scene)
c = wereld([romp, arm], romp, (.35, 0, .05))
eis("schakelaar uit: gekozen deel blijft staan, ook via de knop", klik(c)[0] == "KERN" and c.active_object is romp)
HULP[0] = True
g.STIL[0] = True
k = Knop()
c = wereld([f1], f1)
g.meld(k, {"WARNING"}, "x")
eis("stille stand schrijft ook niets in het paneel", not k.meld and "cj_melding" not in c.scene)
g.STIL[0] = False
g.meld(k, {"INFO"}, "Joint placed. Good fit")
eis("een gelukt gewricht zet geen waarschuwing in het paneel", "cj_melding" not in c.scene)

# ---------- 7. voorbeeldfiguur in beeld
vb = nieuw.voorbeeld
ops = sys.modules["bpy"].ops.view3d.view_selected
vb.maak_figuur = lambda ctx: f1


class Laad(vb.CLICK_JOINTS_OT_voorbeeld):
    def report(self, *_a):
        pass


def beeld(aan, via, soort="VIEW_3D"):
    HULP[0] = aan
    ops.reset_mock()
    c = wereld([f1], f1)
    c.area = MagicMock(type=soort, regions=[NS(type="UI"), NS(type="WINDOW")])
    type(c).temp_override = MagicMock()
    eis(f"  laden lukt (hulp {aan}, {via}, {soort})", (Laad().invoke(c, None) if via == "knop" else Laad().execute(c)) == {"FINISHED"})
    if ops.called:
        eis("  Frame Selected op het 3D-beeld, niet op de zijbalk", type(c).temp_override.call_args.kwargs["region"].type == "WINDOW")
    return ops.called


eis("knop Load sample character brengt het figuur in beeld", beeld(True, "knop"))
eis("script, andere build of ander venster: beeld blijft staan", not beeld(True, "script") and not beeld(False, "knop") and not beeld(True, "knop", "IMAGE_EDITOR"))
print(f"ALLES GOED: {N[0]} toetsen")
