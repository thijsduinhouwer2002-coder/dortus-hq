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
E2E = os.path.join(bouw_zip.omhoog("e2e"), "e2e")
INIT_PRO = os.path.join(E2E, "betaald", "init_betaald.py")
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
INTERN = re.compile(r"\b(daan|lotte|bram|chris|olaf|iris|codex|claude|regisseur|controleur|kapitein|hoofdchat|masterplan|kopers?\w*|klant\w*|(na)?keuring|besluit|"
                    r"opdracht|GOK|ronde [a-z0-9]|\w+ronde R\d|meetrun|e2e|nachtproef|tussenreactie|kan-?punt|conversie|downloads?|reviews op|cleave|split 3d|jointlab|"
                    r"click cuts|figure from rig|concurrent\w*|ontwerp\.md|architectuur|toetsen_\w+)\b|\b(?-i:GEZIEN|DERDEN)\b|\brun \d|\bissue\b|#\d{3,4}\b|"
                    r"\b(moet|punt|kan) \d|\b\d{1,2} (nov|dec)\b|\(R\d+", re.I)
eis("geen interne opmerkingen in de zip, ook niet in de uitleg", not [n for n in Z.namelist() if INTERN.search(tekst(Z, n))],
    [(n, INTERN.search(tekst(Z, n)).group(0)) for n in Z.namelist() if INTERN.search(tekst(Z, n))])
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

    def visit_IfExp(self, k):
        self.generic_visit(k)
        return k.orelse if isinstance(k.test, ast.Constant) and k.test.value is False else k

    def visit_ImportFrom(self, k):      # alleen nodig om de schakelaar te kunnen lezen
        return None if ast.unparse(k) == "from . import gewricht" else k

    def visit_If(self, k):
        self.generic_visit(k)
        return k.orelse if isinstance(k.test, ast.Constant) and k.test.value is False else k


def naam_van(s):
    doel = s.targets[0] if isinstance(s, ast.Assign) else s.target if isinstance(s, ast.AnnAssign) else s
    return getattr(doel, "id", getattr(doel, "name", ""))


def kaal(z, naam, weg=()):
    """De code als boom, met de schakelaar uit en zonder de nieuwe, dan ongebruikte namen uit `weg`."""
    boom = Uit().visit(ast.parse(tekst(z, naam)))
    for k in ast.walk(boom):      # uitleg in de code telt niet mee, zie bouw_zip.zonder_uitleg
        if isinstance(k, (ast.Module, ast.ClassDef, ast.FunctionDef)) and ast.get_docstring(k) is not None:
            k.body = k.body[1:] or [ast.Pass()]
        if isinstance(k, (ast.Module, ast.ClassDef)):
            k.body = [s for s in k.body if naam_van(s) not in weg]
    return boom


NIEUW_G = {"EERSTE_HULP", "DUN", "KUBUS", "BOUWVORMEN", "BEZIG", "bezig", "net", "melding_bij", "is_model", "startkubus", "onder_cursor", "_wijs_aan"}
g = kaal(Z, "gewricht.py", NIEUW_G)
eis("gewricht.py met de schakelaar uit is regel voor regel 0.1.15-c", ast.dump(g) == ast.dump(kaal(C, "gewricht.py")))
eis("  en gebruikt dan niets van het nieuwe", not NIEUW_G & {k.attr if isinstance(k, ast.Attribute) else getattr(k, "id", "") for k in ast.walk(g)})
v = kaal(Z, "voorbeeld.py", {"breng_in_beeld", "invoke"})
eis("voorbeeld.py ook, op de nieuwe knopstap na", ast.dump(v) == ast.dump(kaal(C, "voorbeeld.py")))
sch = kaal(Z, "schaal.py", {"VRAAG", "RAAKT", "MAX_DELEN", "figuur_maat", "houd", "description"})
sch.body = [s for s in sch.body if ast.unparse(s) not in ("from bpy.props import BoolProperty", "from mathutils import Vector")]
eis("schaal.py ook, op de nieuwe functies na", ast.dump(sch) == ast.dump(kaal(C, "schaal.py")))
zet = next(k for k in ast.walk(kaal(Z, "schaal.py")) if isinstance(k, ast.FunctionDef) and k.name == "description")
eis("  en Convert to mm houdt dan zijn uitleg", ast.unparse(zet.body[0]) == "return 'Do not convert: joints are made at this size' if properties.houd else cls.bl_description")
mg = [k for k in ast.walk(kaal(Z, "gesloten.py")) if isinstance(k, ast.FunctionDef) and k.name == "invoke"]
eis("  en Make watertight via de knop doet dan alleen execute", [[ast.unparse(s) for s in k.body] for k in mg] == [["return self.execute(context)"]])
knop = next(k for k in ast.walk(kaal(Z, "voorbeeld.py")) if isinstance(k, ast.FunctionDef) and k.name == "invoke")
eis("  en die knopstap doet dan alleen execute", [ast.unparse(s) for s in knop.body] == ["uit = self.execute(context)", "return uit"])
eis("gesloten.py met de schakelaar uit is regel voor regel 0.1.15-c", ast.dump(kaal(Z, "gesloten.py", {"invoke"})) == ast.dump(kaal(C, "gesloten.py")))
eis("rekenbestanden: code gelijk aan 0.1.15-c", all(bouw_zip.zonder_uitleg(Z.read(n)) == bouw_zip.zonder_uitleg(C.read(n)) for n in C.namelist() if n not in bouw_zip.CODE))


# ---------- nagemaakt Blender
class V(tuple):
    def __new__(cls, *a):
        return super().__new__(cls, a[0] if len(a) == 1 else a)

    def __sub__(self, a):
        return V(x - y for x, y in zip(self, a))

    length = property(lambda s: sum(x * x for x in s) ** 0.5)

    def dot(self, a):
        return sum(x * y for x, y in zip(self, a))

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
        self.lo, self.hi, self.modifiers, self.parent, self.users_collection, self.library = lo, hi, [], None, [MagicMock()], None
        self.children, self.constraints, self.material_slots = [], [], []
        self.bound_box = [(x, y, z) for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])]
        self.data = NS(polygons=[0] * punten, edges=[0] * punten, vertices=[NS(co=V(h)) for h in self.bound_box] + [NS(co=V(lo))] * (punten - 8), library=None)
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
        q, n = [min(max(c, a), b) for c, a, b in zip(p, self.lo, self.hi)], None
        if tuple(q) == tuple(p):      # binnen: naar het dichtste vlak
            i, w = min(((i, w) for i in range(3) for w in (self.lo[i], self.hi[i])), key=lambda x: abs(p[x[0]] - x[1]))
            q[i] = w
            n = [0, 0, 0]
            n[i] = 1 if w == self.hi[i] else -1
        return True, V(q), V(n or [c - d for c, d in zip(p, q)]), 0


class NepBVH:
    """Meet op het blok zelf, in wereldmaten, zoals de BVH in _plaats."""
    def __init__(self, ob):
        self.ob = ob

    def find_nearest(self, p):
        m = self.ob.matrix_world
        _, q, n, i = self.ob.closest_point_on_mesh(m.inverted_safe() @ p)
        q = m @ q
        return q, n, i, (q - p).length


class Lijst(list):
    active = None

    def get(self, naam):
        return next((o for o in self if o is not None and o.name == naam), None)


class Scene(dict):
    pass


def wereld(objecten, actief, cursor=(9, 9, 9), stand="OBJECT", schaal=1.0, **inst):
    lijst = Lijst(objecten)
    lijst.active = actief
    s = Scene()
    s.objects, s.cursor = lijst, NS(location=V(cursor))
    s.click_joints = NS(**{**dict(uit_elkaar=True, soort="KOGEL", formaat="STL", as_bron="KIJK", exportmap=""), **inst})
    s.collection, s.unit_settings = MagicMock(), NS(scale_length=schaal, system="METRIC", length_unit="METERS")

    class Ctx:
        scene, view_layer, mode, area = s, NS(objects=lijst, update=lambda: None), stand, MagicMock(type="VIEW_3D")
        region, preferences, window_manager = NS(width=285), NS(system=NS(ui_scale=1.0)), MagicMock()
        workspace = MagicMock()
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
    pk.eigenschappen.eenheid_per_mm = lambda s: 0.001 / s.unit_settings.scale_length
    pk.cursor_lid.RAND_MM = 0.5
    pk.maat.TE_DUN = "Too thin here for a ball joint. Try a thicker spot."
    pk.passing.ICONEN, pk.passing.fit_tekst = {"groen": "CHECKMARK"}, lambda k, w: "Good fit"
    pk.exporteer.hint = lambda s: None
    pk.cursor_lid.passing, sys.modules[f"{pakket}.uit_elkaar"].echte_matrix = pk.passing, lambda o: o.matrix_world
    for naam, functie in (("passing", "binnen"), ("cursor_lid", "op_huid")):      # deze twee metingen zijn de echte code uit de zip
        ruimte = {"RAND_MM": 0.5}
        exec(compile(ast.Module([k for k in ast.parse(tekst(z, naam + ".py")).body if getattr(k, "name", "") == functie], []), naam, "exec"), ruimte)
        setattr(getattr(pk, naam), functie, ruimte[functie])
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
for n in ("numpy",):
    sys.modules[n] = MagicMock()
MODS = ("schaal", "gesloten", "gewricht", "paneel", "voorbeeld")
nieuw, oud = laad(Z, "cj16", MODS), laad(C, "cj15", MODS)
HULP = nieuw.gewricht.EERSTE_HULP
eis("schakelaar staat uit tot __init__.py hem aanzet", HULP == [False])

# ---------- 3. wie krijgt het nieuwe gedrag?
man = tekst(Z, "blender_manifest.toml")
pk = laad(Z, "gratis", ("gesloten", "gewricht"), tekst(Z, "__init__.py"), man)
pk.register()
eis("gratis build: schakelaar aan na aanzetten", pk.gewricht.EERSTE_HULP == [True])
meldcode = types.ModuleType("meldcode")
exec(compile(tekst(Z, "meld.py"), os.path.join(HIER, "geen-map", "meld.py"), "exec"), meldcode.__dict__)
meldcode.__file__ = os.path.join(HIER, "geen-map", "meld.py")
eis("meld.manifest geeft zonder manifest nog steeds Click Joints terug", meldcode.manifest() == ("Click Joints", "unknown"))
pk = laad(Z, "kapot", ("gesloten", "gewricht"), tekst(Z, "__init__.py"), man)
pk.meld.manifest = meldcode.manifest
pk.register()
eis("  en dan blijft de schakelaar uit", pk.gewricht.EERSTE_HULP == [False])
with open(INIT_PRO, encoding="utf-8") as f:
    init_pro = f.read()
sys.modules["ander.betaald"] = MagicMock()      # zoals e2e/maak_zip.sh Pro bouwt: zelfde bestanden, eigen naam, stuk achter __init__.py
pk = laad(Z, "ander", ("gesloten", "gewricht"), "", man)
pk.betaald = sys.modules["ander.betaald"]
exec(compile(tekst(Z, "__init__.py") + init_pro, "ander/__init__.py", "exec"), pk.__dict__)
pk.meld.manifest = lambda: (re.search(r'^name = "(.*)"', re.sub(r"(?m)^name = .*", 'name = "Click Joints Pro"', man), re.M).group(1), "0")
pk.register()
eis("Pro-build uit dezelfde bron: schakelaar blijft uit", pk.gewricht.EERSTE_HULP == [False] and pk.betaald.register.called)
with open(os.path.join(E2E, "maak_zip.sh"), encoding="utf-8") as f:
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
kubus = Ob("Cube", (-1, -1, -1), (1, 1, 1), punten=8)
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
    c.scene["cj_melding"], c.scene["cj_laatste_export"] = ["Too thin", nieuw.gewricht.melding_bij(c)], ["C:/x/a.stl"]
    HULP[0] = False
    eis(f"paneel met schakelaar uit gelijk aan 0.1.15-c: {naam}", plat(teken(nieuw, c)) == plat(teken(oud, c)))
HULP[0] = True
for naam in ("leeg", "kubus", "voorbeeld", "kubus voor voorbeeld", "eerste paar"):
    obs, act = TAFERELEN[naam]
    c = wereld(obs, act, schaal=.1)
    eis(f"paneel met schakelaar aan, nog niets misgegaan, ook gelijk: {naam}", plat(teken(nieuw, c)) == plat(teken(oud, c)))
t = teken(nieuw, wereld([lijf, been], lijf))
eis("twee dichte delen gekozen: knop Join 2 parts into one, en Check mesh blijft bereikbaar", "Join 2 parts into one" in knoppen(t) and knoppen(t).count("Check mesh") == 1)
eis("  het paneel zegt niet dat ze al samen zijn, wel wat er met de delen gebeurt", "+ 1 part selected" in regels(t) and "joined into one" not in regels(t)
    and "Makes one copy, can take minutes. Save first. Your parts stay, hidden." in regels(t))
eis("  en die knop is Make watertight", ("op", "click_joints.maak_gesloten", "Join 2 parts into one") in plat(t))
fig2, fig3 = Ob("Body2", *FIG, gekozen=True), Ob("Leg2", *FIG, gekozen=True)
kubus.gekozen = True
t = teken(nieuw, wereld([kubus, fig2, fig3], fig2))
eis("alles gekozen, ook de startkubus: die telt niet mee en dat staat er", "Join 2 parts into one" in knoppen(t) and "Left out: Cube (start cube)" in regels(t))
t = teken(nieuw, wereld([kubus, fig2, fig3], kubus))
eis("  ook als de kubus zelf het gekozen object is", "Join 2 parts into one" in knoppen(t) and "Left out: Cube (start cube)" in regels(t))
eis("  met eronder wat je doet als hij er wel bij hoort", "Left out: Cube (start cube) Part of your model? Rename it." in regels(t))
leeg = [Ob(f"Empty{i}", *FIG, punten=8, gekozen=True) for i in range(4)]
for o in leeg:
    o.data.polygons.clear()
t = teken(nieuw, wereld([fig2, fig3] + leeg + [kubus], fig2))
eis("  ook als er meer dan drie delen buiten blijven", "Left out: Cube (start cube)" in regels(t))
kubus.name = "Torso"
eis("  en na hernoemen telt hij mee", "Join 3 parts into one" in knoppen(teken(nieuw, wereld([kubus, fig2, fig3], fig2))))
kubus.name = "Cube"
kubus.gekozen = False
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
g.BVHTree.FromBMesh = lambda _bm: NepBVH(sys.modules["bpy"].context.active_object)
g.is_gesloten = lambda o, dg=None: (not o.get("open"), 12 if o.get("open") else 0)


def klik(ctx, in_beeld=True):
    """(uitslag, meldingen); uitslag KERN = door naar de rekenkern van 0.1.15."""
    k = Knop(in_beeld)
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
eis("  en tekent het paneel opnieuw", c.area.tag_redraw.called)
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
dicht = Ob("Near", (.3, .0001, 0), (.4, .1, .1))
for volgorde in ([romp, arm, dicht], [romp, dicht, arm]):
    c = wereld(volgorde, romp, (.35, 0, .05))
    klik(c)
    eis("twee delen vlak naast elkaar, geen van beide gekozen: het dichtste wint", c.active_object is arm)
half = Ob("Small", (30, 0, 0), (40, 10, 10), mat=M(0.01))
c = wereld([romp, half], romp, (.35, 0, .05))
eis("deel met eigen schaal wordt ook gevonden", klik(c)[0] == "KERN" and c.active_object is half)
c = wereld([romp, arm], romp, (.35, -.002, .05))
NAAST = "Nothing was cut: the 3D cursor is not on your model. Shift + right-click the spot where you want the joint, then click Place joint."
eis("cursor 2 mm naast de arm telt niet als erop", (klik(c), c.active_object) == (("CANCELLED", [("WARNING", NAAST)]), romp))
for mm, erop in ((.4, True), (.6, False), (1.2, False)):
    c = wereld([romp, arm], romp, (.35, -mm / 1000, .05))
    klik(c)
    eis(f"  grens 0,5 mm: {mm} mm ernaast telt {'wel' if erop else 'niet'}", (c.active_object is arm) == erop)
g.ruim_op = MagicMock()
g.vormen.bol.reset_mock()
klik(wereld([f1], f1, (0, 0, 5)))
eis("  en laat niets achter: hulpcollectie weg, geen rode bol", g.ruim_op.called and not g.vormen.bol.called)
eis("cursor midden in het lid mag gewoon", klik(wereld([f1], f1, (0, 0, .05)))[0] == "KERN")
eis("as met de hand op 3D cursor: geen nieuwe weigering", klik(wereld([f1], f1, (0, 0, 5), as_bron="CURSOR"))[0] == "KERN")
KUBUS = "The start cube is in the way. Click the cube and press H to hide it. Then Shift + right-click the spot on your model and click Place joint."
r = klik(wereld([kubus, f1], f1, (0, -1, 0)))
eis("cursor op de startkubus: zegt dat, snijdt niets", r == ("CANCELLED", [("WARNING", KUBUS)]))
kubus.material_slots.append(NS(material=NS(name="Material")))
f1.material_slots.append(NS(material=NS(name="Material.001")))
eis("  ook met zijn gewone materiaal, en een model met een eigen kopie daarvan", klik(wereld([kubus, f1], f1, (0, -1, 0)))[1] == [("WARNING", KUBUS)])
vloer, weg = Ob("Plane", (-5, -5, -.1), (5, 5, 0)), Ob("Hidden", *FIG, zie=False)
eis("  en met een vloer erbij", klik(wereld([kubus, f1, vloer], f1, (0, -1, 0)))[1] == [("WARNING", KUBUS)])
eis("een verborgen model telt niet: dan is de kubus zelf het model", klik(wereld([kubus, weg], kubus, (0, -1, 0), schaal=.1))[0] == "KERN")
r = klik(wereld([kubus, f1], kubus, (0, 0, 5)))
eis("startkubus gekozen, cursor nergens op: ook", r == ("CANCELLED", [("WARNING", KUBUS)]))
eis("kubus alleen in het bestand mag je snijden", klik(wereld([kubus], kubus, (0, -1, 0), schaal=.1))[0] == "KERN")
eis("  maar op 2 meter komt eerst de vraag over de maat", klik(wereld([kubus], kubus, (0, -1, 0)))[1][0][1].startswith("Nothing was changed: your model is 2000 mm in size."))


def blok(naam, x0, x1, **k):
    return Ob(naam, (x0, -.1, -.1), (x1, .1, .1), punten=8, **k)


KUB = ((-1, -1, -1), (1, 1, 1))
armen = [blok("Cube.001", .9, 1.5), blok("Cube.002", -1.5, -.9)]
EIGEN = {"geschaald tot romp, met armen": (Ob("Cube", *KUB, punten=8, mat=M(.05)), armen + [f1]),
         "net aangepast tot romp": (Ob("Cube", (-.2, -.1, 0), (.2, .1, .5), punten=8), [f1]),
         "verschoven": (Ob("Cube", *KUB, punten=8, mat=M(1, (0, 0, .5))), [f1]),
         "met modifier": (Ob("Cube", *KUB, punten=8), [f1]),
         "fijner net in dezelfde maat": (Ob("Cube", *KUB, punten=98), [f1]),
         "onveranderd, met zelfgebouwde armen": (Ob("Cube", *KUB, punten=8), armen),
         "onveranderd, ander model staat ernaast": (Ob("Cube", *KUB, punten=8), [Ob("Mine", (3, 0, 0), (4, 1, 1))]),
         "andere naam": (Ob("Cube.001", *KUB, punten=8), [f1]),
         "onveranderd, model overlapt alleen in de breedte": (Ob("Cube", *KUB, punten=8), [Ob("Mine", (0, 3, 3), (.5, 4, 4))]),
         "met kind": (Ob("Cube", *KUB, punten=8), [f1]), "met ouder": (Ob("Cube", *KUB, punten=8), [f1]), "met constraint": (Ob("Cube", *KUB, punten=8), [f1]),
         "met eigen materiaal": (Ob("Cube", *KUB, punten=8), [f1]), "zelfde materiaal als een ander deel": (Ob("Cube", *KUB, punten=8), [Ob("Head", *FIG)]),
         "gebruikt door een ander deel": (Ob("Cube", *KUB, punten=8), [Ob("Head2", *FIG)])}
for vorm in ("Sphere", "Icosphere", "Cylinder.003", "Cone", "Torus", "Plane", "Suzanne"):
    EIGEN[f"onveranderd, met een {vorm} erdoorheen"] = (Ob("Cube", *KUB, punten=8), [Ob(vorm, (-.5, -.5, -.5), (.5, .5, 1.5))])
EIGEN["met modifier"][0].modifiers.append(NS(type="SUBSURF"))
EIGEN["met kind"][0].children.append(f1)
EIGEN["met ouder"][0].parent = Ob("Empty", soort="EMPTY")
EIGEN["met constraint"][0].constraints.append(NS(type="COPY_LOCATION"))
EIGEN["met eigen materiaal"][0].material_slots.append(NS(material=NS(name="Robot blue")))
STAAL = NS(name="Material")
EIGEN["zelfde materiaal als een ander deel"][0].material_slots.append(NS(material=STAAL))
EIGEN["zelfde materiaal als een ander deel"][1][0].material_slots.append(NS(material=STAAL))
EIGEN["gebruikt door een ander deel"][1][0].modifiers.append(NS(type="BOOLEAN", object=EIGEN["gebruikt door een ander deel"][0]))
for naam, (eigen, rest) in EIGEN.items():
    m, plek = eigen.matrix_world, V((0, eigen.lo[1], (eigen.lo[2] + eigen.hi[2]) / 2))
    c = wereld([eigen] + rest, eigen, m @ plek, schaal=.1)
    eis(f"eigen model dat Cube heet, {naam}: gewoon snijden", klik(c)[0] == "KERN" and c.active_object is eigen)
    eigen.gekozen, gekozen = True, [o.select_set(True) for o in rest]
    eis("  en telt mee in Join", f"Join {1 + len(rest)} parts into one" in knoppen(teken(nieuw, c)))
    for o in rest:
        o.gekozen = False
rood = Ob("Body_joint_too_thin", (.3, 0, 0), (.4, .1, .1), cj_passing="rood")
c = wereld([rood, arm], rood, (.35, 0, .05))
eis("rood draadbolletje gekozen: snijdt het deel eronder", klik(c)[0] == "KERN" and c.active_object is arm)
r = klik(wereld([rood], rood, (.35, 0, .05)))
eis("alleen een rood bolletje over: niet snijden", r[0] == "CANCELLED" and r[1][0][1].startswith("Shift + right-click the spot"))
eis("leeg bestand en alleen een skelet: knop grijs", klik(wereld([], None))[0] == "GRIJS" and klik(wereld([rig], rig))[0] == "GRIJS")
eis("skelet in Pose Mode: knop grijs, zoals 0.1.15", klik(wereld([rig, arm], rig, stand="POSE"))[0] == "GRIJS")
c = wereld([romp, arm], romp, (.35, 0, .05), stand="EDIT_MESH")
eis("in Edit Mode geen ander deel kiezen", klik(c) == ("CANCELLED", [("WARNING", NAAST)]) and c.active_object is romp)

# ---------- 6. muur b2 en de reden die blijft staan, van klik tot paneel
glb = deel("Robot", 0, open=True)
c = wereld([glb, ver], glb, (.05, 0, .05))
r = klik(c)
t = teken(nieuw, c)
OPEN = "Robot has open or bad edges (12), so it cannot be cut yet. Click Make watertight under 1 Place. Then Shift + right-click the spot again and click Place joint."
eis("open .glb: melding noemt Make watertight en die knop staat er nu", r[1][0][1] == OPEN and "Make watertight" in knoppen(t) and "Mesh is not watertight" in regels(t))
eis("  Check mesh blijft ernaast bereikbaar", knoppen(t).count("Check mesh") == 1)
eis("  reden staat ook in het paneel, onder Place joint", OPEN in regels(t) and [x[1] for x in t if x[0] != "prop"].index("click_joints.plaats")
    < next(i for i, x in enumerate([x for x in t if x[0] != "prop"]) if x[1].startswith("Robot has open")))
eis("  regels passen in de zijbalk", max(len(x[1]) for x in t if x[0] == "label" and x[1] in OPEN) <= 34)
c.view_layer.objects.active = ver
eis("  reden weg zodra je een ander object kiest (zoals na Make watertight)", OPEN not in regels(teken(nieuw, c)))
c.view_layer.objects.active = glb
c.scene.unit_settings.scale_length = .1
eis("  reden weg na Convert to mm", OPEN not in regels(teken(nieuw, c)))
c.scene.unit_settings.scale_length = 1.0
eis("  en anders blijft hij staan", OPEN in regels(teken(nieuw, c)))


def hersteld(t):
    """Niets zegt nog dat het model open is, en Check mesh is de grote knop."""
    return "watertight" not in regels(t) and OPEN not in regels(t) and "Make watertight" not in knoppen(t) and knoppen(t).count("Check mesh") == 1


glb["open"] = False
glb.data.polygons.append(0)
eis("gebruiker dicht het gat zelf: de bewering is meteen weg, zonder klik", hersteld(teken(nieuw, c)))
glb.data.polygons.pop()
for soort in ("vertices", "edges"):
    getattr(glb.data, soort).append(0)
    eis(f"  ook als alleen het aantal {soort} verandert", hersteld(teken(nieuw, c)))
    getattr(glb.data, soort).pop()
# nu een herstel dat je aan de aantallen niet ziet, zoals omgekeerde vlakken
eis("  herstel zonder ander aantal vlakken: nog niet te zien", not hersteld(teken(nieuw, c)))
eis("  Place joint ziet het wel en zet het merk op goed", klik(c)[0] == "KERN" and glb["cj_gesloten"] is True and hersteld(teken(nieuw, c)))


class Check(nieuw.gesloten.CLICK_JOINTS_OT_controleer):
    def report(self, *_a):
        pass


nieuw.gesloten.is_gesloten = g.is_gesloten
glb["open"] = True
klik(c)
glb["open"] = False
Check().execute(c)
eis("  Check mesh ook, en de oude reden is dan weg", glb["cj_gesloten"] is True and hersteld(teken(nieuw, c)))
glb["open"] = True
del glb["cj_net"]
Check().execute(c)
eis("  Check mesh op een open model: Make watertight en Check mesh allebei", {"Make watertight", "Check mesh"} <= set(knoppen(teken(nieuw, c))))
glb["open"] = False
eis("  een merk dat Check mesh zette, zet Place joint op goed zodra het model dicht is", klik(c)[0] == "KERN" and hersteld(teken(nieuw, c)))
c = wereld([glb], glb, (.05, 0, .05))
glb["open"] = True
del glb["cj_gesloten"], glb["cj_net"]
HULP[0] = False
r = klik(c)
eis("schakelaar uit: weigering met de tekst van 0.1.15-c, geen merk en geen reden bewaard", r == ("CANCELLED", [("ERROR", "The mesh Robot is not watertight (12 edges "
    "without exactly 2 faces). Click Make watertight first.")]) and "cj_gesloten" not in glb and "cj_net" not in glb and "cj_melding" not in c.scene)
c = wereld([romp, arm], romp, (.35, 0, .05))
eis("schakelaar uit: gekozen deel blijft staan, ook via de knop", klik(c)[0] == "KERN" and c.active_object is romp)


class Maak(nieuw.gesloten.CLICK_JOINTS_OT_maak_gesloten):
    def report(self, *_a):
        pass


def samen(objecten, actief, hulp):
    """Klik op Join: (namen die in de kopie gaan, namen die daarna nog te zien zijn)."""
    HULP[0], gebruikt = hulp, []

    def kopie(_c, delen, _voxel, naam):
        gebruikt.extend(o.name for o in delen)
        k = Ob(naam, cj_voxel=0.0)
        k.modifiers = MagicMock()
        objecten.append(k)
        c.view_layer.objects.append(k)
        return k, 0
    nieuw.gesloten.dichte_kopie = kopie
    c = wereld(objecten, actief, voxel_mm=.5)
    for o in objecten:
        o.gekozen, o.zie, o.hide_set = True, True, lambda aan, o=o: setattr(o, "zie", not aan)
    Maak().execute(c)
    eis(f"  Join met {actief.name} gekozen, hulp {hulp}: niets gewist, de kopie is gekozen", all(o in c.view_layer.objects for o in objecten) and c.active_object is objecten[-1])
    return gebruikt, [o.name for o in objecten if o.zie]


eis("Join laat de startkubus buiten de kopie en verbergt alleen de delen", samen([kubus, fig2, fig3], fig2, True) == (["Body2", "Leg2"], ["Cube", "Body2_gesloten"]))
eis("  ook als de kubus het gekozen object is", samen([kubus, fig2, fig3], kubus, True) == (["Body2", "Leg2"], ["Cube", "Body2_gesloten"]))
eis("  schakelaar uit: zoals 0.1.15-c, met de kubus erbij", samen([kubus, fig2, fig3], fig2, False)[0] == ["Body2", "Cube", "Leg2"])
HULP[0] = True
g.STIL[0] = True
k = Knop()
c = wereld([f1], f1)
g.meld(k, {"WARNING"}, "x")
eis("stille stand schrijft ook niets in het paneel", not k.meld and "cj_melding" not in c.scene)
g.STIL[0] = False
g.meld(k, {"INFO"}, "Joint placed. Good fit")
eis("een gelukt gewricht zet geen waarschuwing in het paneel", "cj_melding" not in c.scene)

# ---------- 6b. de maat van het hele figuur (muur gevonden in Blender 5.3: 0.1.16 sneed en exporteerde een figuur van 1,7 m)
def ridder(**k):
    """Zes losse delen, samen 1,7 m hoog en elk kleiner dan 0,5 m."""
    m = {"LegL": ((-.2, -.1, 0), (-.02, .1, .4)), "LegR": ((.02, -.1, 0), (.2, .1, .4)), "Body": ((-.2, -.1, .42), (.2, .1, .85)), "Head": ((-.2, -.1, .87), (.2, .1, 1.3)),
         "Helm": ((-.2, -.1, 1.3), (.2, .1, 1.7)), "ArmL": ((-.6, -.1, .5), (-.21, .1, .8))}
    return {n: Ob(n, *x, **k) for n, x in m.items()}


sch_ = nieuw.schaal
r_ = ridder()
been_ = r_["LegL"]
OP_BEEN = (-.1, -.1, .2)
VRAAG = ("Nothing was changed: your model is 1700 mm in size. Click Convert to mm under 1 Place first. If 1700 mm is right, click Keep 1700 mm there.")
c = wereld(list(r_.values()), r_["Head"], OP_BEEN)
eis("los been van een figuur van 1,7 m: Place joint snijdt niet en noemt de maat van het hele figuur", klik(c) == ("CANCELLED", [("WARNING", VRAAG)]) and c.active_object is been_)
eis("  elke keer opnieuw, niet alleen de eerste keer", klik(c) == ("CANCELLED", [("WARNING", VRAAG)]))
t = teken(nieuw, c)
eis("  het paneel toont de maat, Convert to mm en Keep, en de reden", "Model is 1700 mm in size" in regels(t) and {"Convert to mm", "Keep 1700 mm"} <= set(knoppen(t)) and VRAAG in regels(t))
eis("  alleen Keep houdt de maat, Convert niet", [getattr(x[3], "houd", False) for x in t if x[1] == "click_joints.zet_om_mm"] == [False, True])
eis("  Convert staat boven Make watertight of Join", [x[1] for x in t if x[0] == "op"].index("click_joints.zet_om_mm") < [x[1] for x in t if x[0] == "op"].index("click_joints.controleer"))
eis("  0.1.15-c zei bij dat been niets", "in size" not in regels(teken(oud, c)))


class Zet(sch_.CLICK_JOINTS_OT_zet_om_mm):
    houd = False

    def report(self, *_a):
        pass


eis("  Convert to mm mag, ook met het been gekozen, en kijkt naar het hele figuur", Zet.poll(c) and Zet().execute(c) == {"FINISHED"} and abs(c.scene.unit_settings.scale_length - .1) < 1e-9)
t = teken(nieuw, c)
eis("  daarna: vraag en reden weg, en gewoon snijden", "in size" not in regels(t) and VRAAG not in regels(t) and klik(c)[0] == "KERN")
c = wereld(list(r_.values()), been_, OP_BEEN)
klik(c)
k = Zet()
k.houd = True
eis("Keep 1700 mm: maat blijft, vraag weg, snijden mag", k.execute(c) == {"FINISHED"} and c.scene.unit_settings.scale_length == 1.0 and "in size" not in regels(teken(nieuw, c)) and klik(c)[0] == "KERN")
c.scene.unit_settings.scale_length = 10.0
eis("  maar bij een andere eenheid vraagt hij opnieuw", klik(c)[0] == "CANCELLED")
c = wereld(list(r_.values()), been_, OP_BEEN)
eis("een script (in_beeld uit) krijgt de vraag niet", klik(c, in_beeld=False)[0] == "KERN")
deel_ = Ob("LegL_B", *((-.2, -.1, 0), (-.02, .1, .4)), cj_deel="B", cj_bron="LegL")
c = wereld([deel_] + [r_["Body"], r_["Head"], r_["Helm"]], deel_, OP_BEEN)
eis("al gesneden deel: geen vraag en geen Convert meer, want die verandert ook de speling", klik(c)[0] == "KERN" and "Convert to mm" not in knoppen(teken(nieuw, c)))
groot_ = Ob("Fig_B", (-.2, -.1, .2), (.2, .1, 1.7), cj_deel="B", cj_bron="Fig")
c = wereld([groot_], groot_, (0, -.1, 1))
eis("  ook als dat deel zelf nog 1,5 m is", klik(c)[0] == "KERN" and "Convert to mm" not in knoppen(teken(nieuw, c)))


def maat(ob, *rest):
    c = wereld([ob, *rest], ob)
    return round(sch_.maat_mm(ob, c.scene))


pop = Ob("Mini", (0, 0, 0), (.04, .04, .1))
eis("los figuur: gewoon zijn eigen maat", maat(pop) == 100)
eis("  een tweede figuur een eindje verderop telt niet mee", maat(pop, Ob("Mini2", (.1, 0, 0), (.14, .04, .1))) == 100)
eis("  een vloer, de startkubus, een verborgen of al gesneden deel ook niet", maat(pop, Ob("Plane", (-5, -5, 0), (5, 5, 0)), kubus, Ob("Big", *KUB, zie=False), Ob("Old_A", *KUB, cj_deel="A")) == 100)
eis("  een deel met een kier van 4 mm wel", maat(pop, Ob("Hat", (0, 0, .104), (.04, .04, .15))) == 150)
eis("  via een ander deel ook, in elke volgorde", maat(pop, Ob("C", (0, 0, .2), (.04, .04, .3)), Ob("B", (0, 0, .1), (.04, .04, .2))) == 300)
aan_rig, ver_weg = Ob("Shoe", *FIG), Ob("Hair", (0, 0, .5), (.1, .1, .6))
aan_rig.parent = ver_weg.parent = Ob("Armature", soort="ARMATURE")
eis("  delen op dezelfde rig horen bij elkaar, ook met een gat ertussen", maat(aan_rig, ver_weg) == 600)
eis("  een scene met meer dan 300 meshes: alleen het gekozen object", maat(pop, *[Ob(f"Tree{i}", (0, 0, 0), (1, 1, 1)) for i in range(301)]) == 100)
eis("te klein figuur (2 mm): ook de vraag", klik(wereld([Ob("Tiny", (0, 0, 0), (.002, .002, .002))], None, (0, 0, .001)))[1][0][1].startswith("Nothing was changed: your model is 2 mm"))
oog = Ob("Eye", (0, 0, .05), (.003, .003, .053))
eis("klein deel van een goed figuur: geen vraag meer", klik(wereld([pop, oog], oog, (0, 0, .051)))[0] == "KERN")

# ---------- 6c. teken van leven: het paneel zegt het onder de knop voor het rekenen begint
teken_nu = []
sys.modules["bpy"].ops.wm.redraw_timer = lambda **_k: teken_nu.append(regels(teken(nieuw, sys.modules["bpy"].context)))
WERK = "Working. This can take minutes. Blender does not respond until it is done."


class KnopNep(Knop):
    fout = False

    def execute(self, context):
        self.tijdens = regels(teken(nieuw, context))
        if self.fout:
            raise Bewaakt
        return {"FINISHED"}


c = wereld([f1], f1)
k = KnopNep()
eis("Place joint via de knop: eerst getekend, dan pas gerekend", k.invoke(c, None) == {"FINISHED"} and k.in_beeld is True and len(teken_nu) == 1 and WERK in teken_nu[0])
eis("  daarna weer weg, ook uit de statusbalk", WERK not in regels(teken(nieuw, c)) and c.workspace.status_text_set.call_args_list[-1].args == (None,)
    and "does not respond" in c.workspace.status_text_set.call_args_list[0].args[0])
k = KnopNep()
k.fout = True
try:
    k.invoke(c, None)
except Bewaakt:
    pass
eis("  ook weg als het rekenen misgaat", g.BEZIG == [""] and c.workspace.status_text_set.call_args_list[-1].args == (None,))


class MaakNep(nieuw.gesloten.CLICK_JOINTS_OT_maak_gesloten):
    gedaan = 0

    def __init__(self):
        self.meld = []

    def report(self, soort, tekst):
        self.meld.append(tekst)

    def execute(self, context):
        self.gedaan += 1
        return {"FINISHED"}


teken_nu.clear()
k = MaakNep()
eis("Make watertight via de knop: ook", k.invoke(c, None) == {"FINISHED"} and k.gedaan == 1 and WERK in teken_nu[0])
c = wereld(list(r_.values()), been_)
k = MaakNep()
eis("  en op 1,7 m eerst de vraag, want dan wordt het net drie keer zo zwaar", k.invoke(c, None) == {"CANCELLED"} and k.gedaan == 0 and k.meld == [VRAAG])
kubus.gekozen = kubus.zie = True
for o in r_.values():
    o.gekozen = True
c = wereld([kubus] + list(r_.values()), kubus)
k = MaakNep()
eis("  met de startkubus gekozen gaat de vraag over het figuur", k.invoke(c, None) == {"CANCELLED"} and k.meld == [VRAAG] and c.active_object is been_)
kubus.gekozen = False
HULP[0], teken_nu[:] = False, []
k = MaakNep()
eis("  schakelaar uit: geen vraag en geen extra tekenen", k.invoke(c, None) == {"FINISHED"} and k.gedaan == 1 and not teken_nu)
k = KnopNep()
eis("  Place joint ook niet", k.invoke(c, None) == {"FINISHED"} and not teken_nu)
HULP[0] = True

# de drie weigeringen in de rekenkern zelf, elk met de nieuwe en de oude tekst
g.vormen.frame_voor = lambda p, r: M()
MAAT = dict(r=2.0, s=.2, midden_z=1.0, schuif=0.0, open_r=1.0, nek_r=1.0)
g.steel, g.snij = lambda m: (0, 0, 0), lambda *_a: (NS(data={"open": True}), NS(data={"open": True}))
g.een_lid.bereid, g.een_lid.HEEL_VLAK = lambda *_a: (True, None), [False]
g.passing.smalste_breedte = lambda b, f: .02
g.cursor_naar_lid = lambda c, bvh, p, r, u, k: (p, r, "centred in the limb")
KERN = {"te dicht": (35, "groen", "Too close to another joint. Shift + right-click a spot farther away (keep 35 mm between joints), then click Place joint.",
                     "Too close to another joint (keep 35 mm apart)."),
        "te dun": (None, "rood", "Nothing was cut: too thin here for a ball joint. Shift + right-click a thicker spot, then click Place joint. The red wire ball only marks this spot.",
                   "Too thin here for a ball joint. Try a thicker spot. Cursor was on the surface: centred in the limb. Ball centre "),
        "snede mislukt": (None, "groen", "The cut did not work here. Your model is unchanged. Set the 3D cursor a little farther along the limb and click Place joint again.",
                          "The cut gave no watertight parts (bad edges: part A 12, part B 12); the mesh is unchanged.")}
for naam, (mm, kleur, nieuwe, oude) in KERN.items():
    g.te_dicht, g.beste_maat = lambda *_a, mm=mm: mm, lambda *_a, kleur=kleur: (MAAT, kleur, 1.0, "")
    for hulp in (True, False):
        HULP[0] = hulp
        c = wereld([f1], f1, (0, 0, .05), kogel_auto=False, kogel_mm=5.0, speling_mm=.2)
        gezegd = klik(c)[1][0][1]
        eis(f"{naam}: tekst met hulp {hulp}", gezegd == nieuwe if hulp else gezegd.startswith(oude), gezegd)
        eis("  en blijft alleen met hulp in het paneel staan", ("".join(c.scene.get("cj_melding", [""])[:1]) == nieuwe) == hulp)

# ---------- 7. voorbeeldfiguur in beeld
vb = nieuw.voorbeeld
ops = sys.modules["bpy"].ops.view3d.view_selected
vb.maak_figuur = lambda ctx: f1


class Laad(vb.CLICK_JOINTS_OT_voorbeeld):
    def report(self, *_a):
        pass


def beeld(aan, via, soort="VIEW_3D", mag=True):
    HULP[0] = aan
    ops.reset_mock()
    ops.poll.return_value = mag
    c = wereld([f1], f1)
    c.area = MagicMock(type=soort, regions=[NS(type="UI"), NS(type="WINDOW")])
    type(c).temp_override = MagicMock()
    if (Laad().invoke(c, None) if via == "knop" else Laad().execute(c)) != {"FINISHED"}:
        eis("voorbeeld laden", False, (aan, via, soort))
    if ops.called:
        eis("  Frame Selected op het 3D-beeld, niet op de zijbalk", type(c).temp_override.call_args.kwargs["region"].type == "WINDOW")
    return ops.called


eis("knop Load sample character brengt het figuur in beeld", beeld(True, "knop"))
eis("script, andere build of ander venster: beeld blijft staan", not beeld(True, "script") and not beeld(False, "knop") and not beeld(True, "knop", "IMAGE_EDITOR"))
eis("mag Frame Selected even niet, dan wordt het niet geroepen", not beeld(True, "knop", mag=False))
print(f"ALLES GOED: {N[0]} toetsen")
