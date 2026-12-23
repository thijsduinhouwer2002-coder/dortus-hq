"""M22: wat zonder Blender kan. python -X utf8 test_zonder_blender.py [map met modellen]

1. alleen hulp.py wijkt af van dist/click_bind-0.2.3.zip; met de schakelaar uit is de lijst gelijk
2. welke botten elk model met en zonder schakelaar overslaat (skelet uit de glb; staart van een bot = eerste kind)
3. een voet die aan de vloerwortel hangt, wordt nooit overgeslagen
4. oordeel.py geeft JA, NEE, BEWEZEN en WEERLEGD op verzonnen cijfers waar dat moet
"""
import copy
import glob
import json
import os
import struct
import sys
import types
import zipfile

import numpy as np

HIER = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HIER, *[".."] * 5))
MAP = sys.argv[1] if len(sys.argv) > 1 else os.path.join(REPO, "..", "dortus-uitgaven", "click-bind-modellen")
sys.path.insert(0, HIER)
sys.dont_write_bytecode = True
import oordeel as O  # noqa: E402


def module(naam, bron):
    m = types.ModuleType(naam)
    exec(compile(bron, naam, "exec"), m.__dict__)
    return m


class V:
    def __init__(self, a):
        self.a = np.asarray(a, dtype=float)
        self.z = float(self.a[2])

    def __getitem__(self, i):
        return self.a[i]


class Een:
    def __matmul__(self, p):
        return p


class Bot:
    def __init__(self, naam, kop, ouder):
        self.name, self.kop, self.parent, self.children, self.use_deform = naam, np.asarray(kop, float), ouder, [], True
        if ouder:
            ouder.children.append(self)

    head_local = property(lambda s: V(s.kop))
    tail_local = property(lambda s: V(s.children[0].kop if s.children else s.kop))
    children_recursive = property(lambda s: [x for c in s.children for x in [c, *c.children_recursive]])


def rig(botten):
    return types.SimpleNamespace(matrix_world=Een(), data=types.SimpleNamespace(bones=botten))


def uit_glb(pad):
    with open(pad, "rb") as fh:
        b = fh.read()
    g = json.loads(b[20:20 + struct.unpack("<I", b[12:16])[0]])
    N, J = g["nodes"], {j for s in g.get("skins", []) for j in s["joints"]}
    kind = {c for n in N for c in n.get("children", [])}
    botten = []

    def matrix(n):
        if "matrix" in n:
            return np.array(n["matrix"], float).reshape(4, 4).T
        x, y, z, w = n.get("rotation", (0, 0, 0, 1))
        M = np.eye(4)
        M[:3, :3] = np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
                              [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
                              [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]]) * n.get("scale", (1, 1, 1))
        M[:3, 3] = n.get("translation", (0, 0, 0))
        return M

    def loop(i, M, ouder):
        M = M @ matrix(N[i])
        if i in J:
            ouder = Bot(N[i].get("name", str(i)), (M[0, 3], -M[2, 3], M[1, 3]), ouder)  # glTF: Y omhoog
            botten.append(ouder)
        for c in N[i].get("children", []):
            loop(c, M, ouder)

    for i in range(len(N)):
        if i not in kind:
            loop(i, np.eye(4), None)
    return rig(botten)


def lijsten(h, arm):
    r = []
    for aan in (False, True):
        h.VLOERKETEN = aan
        r.append(h.standaard(arm))
    h.VLOERKETEN = False
    return r


n_fout = 0


def toets(goed, tekst):
    global n_fout
    n_fout += not goed
    print(("GOED  " if goed else "FOUT  ") + tekst)


# 1
z = zipfile.ZipFile(os.path.join(REPO, "producten", "bind-to-rig", "dist", "click_bind-0.2.3.zip"))
code = {n: open(os.path.join(HIER, "code", "click_bind", n), "rb").read() for n in z.namelist() if not n.endswith("/")}
anders = [n for n in code if z.read(n) != code[n]]
toets(anders == ["hulp.py"], f"afwijkend van 0.2.3: {anders}")
oud, nieuw = module("hulp_oud", z.read("hulp.py")), module("hulp_nieuw", code["hulp.py"])

# 2
verwacht = {"D": {"Global", "Position"}, "E": {"Global", "Position"}, "F": {"Global", "Position"}, "Fox": {"b_Root_00"}}
modellen = sorted(glob.glob(os.path.join(MAP, "*.glb")) + glob.glob(os.path.join(MAP, "mix", "*.glb")))
toets(len(modellen) > 0, f"{len(modellen)} modellen gevonden")
for pad in modellen:
    naam, arm = os.path.splitext(os.path.basename(pad))[0], uit_glb(pad)
    uit, aan = lijsten(nieuw, arm)
    extra = set(aan) - set(uit)
    toets(uit == oud.standaard(arm) and extra == verwacht.get(naam, set()) and set(uit) <= set(aan),
          f"{naam}: {len(arm.data.bones)} botten, al overgeslagen {len(uit)}, extra {sorted(extra) or 'geen'}")

# 3: wortel op de vloer, met heup en twee losse voeten eraan
w = Bot("Wortel", (0, 0, 0), None)
b = [w, Bot("Foot.L", (.1, 0, .02), w), Bot("Foot.R", (-.1, 0, .02), w), Bot("Hips", (0, 0, 1), w)]
for i in range(6):
    b.append(Bot(f"Spine{i}", (0, 0, 1.1 + i / 10), b[-1]))
uit, aan = lijsten(nieuw, rig(b))
toets(set(uit) == set(aan) == {"Wortel"}, f"voeten aan de wortel blijven meedoen, overgeslagen: {sorted(aan)}")


# 4
def nep(naam, vroid):
    goed = {"rek_max": 0.5, "rek_p99": 0.1, "rek_h": 0.0, "afw_max": 1.0, "afw_p95": 0.3}
    slecht = {"rek_max": 500.0, "rek_p99": 200.0, "rek_h": 5.0, "afw_max": 9.0, "afw_p95": 6.0} if vroid else goed
    nul = {"schoen_gem": 0.0, "schoen_max": 0.0, "alles_max": 0.0}
    bind = {"lege_punten": 0, "delen": "off", "handen": [], "pose_waarschuwingen": [], "pose_rek": 0.05,
            "gewicht_tegen_voor": {"max": 0.0}}
    sets = {"eigen": dict.fromkeys(goed, 0.0), "voor": dict(slecht), "voor2": dict(slecht), "na": dict(goed)}
    return {"model": naam, "bind": {v: copy.deepcopy(bind) for v in ("voor", "voor2", "na")},
            "overgeslagen": {"voor": ["Root"], "na": ["Global", "Position", "Root"] if vroid else ["Root"]},
            "gewicht_vloer": {"voor": {"schoen_gem": 0.14, "schoen_max": 0.7, "alles_max": 0.7} if vroid else nul, "na": nul},
            "poses": {"knie_a": {"sets": {"schoen_a": sets},
                                 "rand": {"slechter_>5pp": 0, "slechter_>20pp": 0, "beter_>5pp": 9}}}}


def vers():
    return {n: nep(n, n in O.VROID) for n in ("D", "E", "F", "Knight", "Xbot")}


c, r = O.oordeel(vers())
toets(c == 0 and any("=> BEWEZEN" in x for x in r), "alles beter: JA en BEWEZEN")
m = vers()
for n in O.VROID:
    m[n]["poses"]["knie_a"]["sets"]["schoen_a"]["na"]["rek_max"] = 480.0
c, r = O.oordeel(m)
toets(c == 1 and any("=> WEERLEGD" in x for x in r), "gewicht weg maar scheur blijft: NEE en WEERLEGD")
gevallen = {
    "een leeg punt erbij": lambda m: m["Xbot"]["bind"]["na"].update(lege_punten=1),
    "posecontrole waarschuwt": lambda m: m["E"]["bind"]["na"].update(pose_waarschuwingen=["x"]),
    "posecontrole rek omhoog": lambda m: m["F"]["bind"]["na"].update(pose_rek=0.06),
    "randen aan de dij slechter": lambda m: m["D"]["poses"]["knie_a"]["rand"].update({"slechter_>20pp": 1}),
    "zelfde lijst, andere gewichten": lambda m: m["Knight"]["bind"]["na"].update(gewicht_tegen_voor={"max": 0.2}),
    "schoen te ver van zijn plek": lambda m: m["D"]["poses"]["knie_a"]["sets"]["schoen_a"]["na"].update(afw_max=5.1),
}
for tekst, maak in gevallen.items():
    m = vers()
    maak(m)
    toets(O.oordeel(m)[0] == 1, tekst + ": NEE")
m = vers()
del m["F"]
toets(O.oordeel(m)[0] == 2, "model ontbreekt: niet compleet")
print("KLAAR,", n_fout, "fout")
sys.exit(bool(n_fout))
