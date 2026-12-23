"""Droge test, zonder Blender en zonder Surface Heat:  <blender 5.3>/5.3/python/bin/python.exe -B -X utf8 test_zonder_blender.py"""
import contextlib
import io
import json
import os
import sys
import tempfile
import types
import zipfile
from types import SimpleNamespace as N

import numpy as np

sys.dont_write_bytecode = True
HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
import proef  # noqa: E402
import shd  # noqa: E402
import maat  # noqa: E402

fout = 0


def ok(naam, waar, extra=""):
    global fout
    fout += not waar
    print("goed" if waar else "FOUT", naam, extra)


def gooit(soort, doe):
    try:
        doe()
    except soort:
        return True
    except BaseException as x:  # noqa: BLE001
        print("   andere fout:", type(x).__name__, x)
    return False


NEP = [sys.executable, os.path.join(HIER, "nep_shd.py")]
tmp = tempfile.TemporaryDirectory()
T = tmp.name

# 1. de uitslag van M27 narekenen uit de ruwe bestanden
oud = {n: proef.m27.lees(os.path.join(proef.OUD, n + ".json")) for n in proef.FIGUREN}
o = [maat.oordeel_figuur(u["routes"])[0] for u in oud.values()]
ok("M27 nagerekend: 11 winst, 5 gelijk, 4 verlies", [o.count(x) for x in ("WINST", "GELIJK", "VERLIES")] == [11, 5, 4], str(len(o)))
s = [min(shd.streng(maat, u["routes"]["click_bind"], u["routes"][k]) for k in ("automatisch", "splitsen")) for u in oud.values()]
print("     streng geteld tegen Automatic Weights en splitsen:", {k: s.count(v) for k, v in (("beter", 1), ("gelijk", 0), ("slechter", -1))},
      "slechter:", [n for n, v in zip(oud, s) if v < 0])

# 2. schrijven, programma, teruglezen (nepprogramma), ook met een komma in de botnaam en vlakken met 3 tot 5 hoeken
P = np.array([[0, 0, 0], [0, 0, 1], [0, 0, 2], [1, 0, 2], [2, 0, 2]], dtype=float)
botten = [("been, links", (0, 0, 0), (0, 0, 1.2)), ("arm", (.4, 0, 2), (2, 0, 2))]
kolom = {"arm": 0, "been, links": 1}
W, sec = shd.bind(NEP, os.path.join(T, "w"), P, [[0, 1, 2], [0, 1, 2, 3], [0, 1, 2, 3, 4]], botten, kolom)
ok("gewichten komen bij het juiste punt en bot terug", W.argmax(1).tolist() == [1, 1, 0, 0, 0] and W.sum() == 5, W.argmax(1).tolist())
ok("werkmap opgeruimd", not os.path.exists(os.path.join(T, "w")))
ok("programma ontbreekt: alles stopt, geen winst voor ons", gooit(shd.Kapot, lambda: shd.bind([os.path.join(T, "weg.exe")], os.path.join(T, "w"), P, [], botten, kolom)))
ok("programma valt om: telt als mislukking, stopt niet", gooit(RuntimeError, lambda: shd.bind([sys.executable, "-c", "raise SystemExit(3)"], os.path.join(T, "w"), P, [], botten, kolom)))
ok("onbekend bot terug: alles stopt", gooit(shd.Kapot, lambda: shd.bind(NEP, os.path.join(T, "w"), P, [], botten, {"arm": 0})))

# 3. de zip: genest, 2.7 overslaan, andere standaardwaarden weigeren
INIT = 'bl_info = {"version": (3, 4, 2)}\ndef f():\n' + "".join(f"    bpy.types.Scene.{k} = Prop(name='x', default={v!r})\n" for k, v in proef.VERWACHT.items())


def maakzip(naam, init):
    binnen = io.BytesIO()
    with zipfile.ZipFile(binnen, "w") as z:
        z.writestr("surface_heat_diffuse_skinning/__init__.py", init)
        for b in ("x64", "x86"):
            z.writestr(f"surface_heat_diffuse_skinning/bin/Windows/{b}/shd.exe", b"nep")
    with zipfile.ZipFile(os.path.join(T, naam), "w") as z:
        z.writestr("shd-blender-addon/addon/latest/shd.zip", binnen.getvalue())
        z.writestr("shd-blender-addon/addon/2.7/shd.zip", binnen.getvalue())
    return os.path.join(T, naam)


with contextlib.redirect_stdout(io.StringIO()):
    exe = proef.uitpakken(maakzip("a.zip", INIT), os.path.join(T, "a"))
ok("zip in zip: de nieuwste x64 gevonden", exe.replace("\\", "/").endswith("bin/Windows/x64/shd.exe") and "latest" in exe)
ok("andere standaardwaarden: stoppen", gooit(shd.Kapot, lambda: proef.uitpakken(maakzip("b.zip", INIT.replace("default=128", "default=256")), os.path.join(T, "b"))))

# 4. de hele meting van M27 met onze wissels, op een nagemaakt skelet (Blender zelf is nagebootst)
fig = next(f for f in json.load(open(os.path.join(proef.M27, "figuren.json"), encoding="utf-8")) if f["id"] == "riggedfigure")
pl = {fig["bovenarm"]: (.2, 0, 1.5), fig["onderarm"]: (.5, 0, 1.5), fig["dij"]: (-.1, 0, 1), fig["knie"]: (-.1, 0, .5), fig["voet"]: (-.1, 0, .05)}
st = {fig["bovenarm"]: (.5, 0, 1.5), fig["onderarm"]: (.8, 0, 1.5), fig["dij"]: (-.1, 0, .5), fig["knie"]: (-.1, 0, .05), fig["voet"]: (-.1, -.15, 0)}
if fig.get("teen"):
    pl[fig["teen"]], st[fig["teen"]] = (-.1, -.15, 0), (-.1, -.2, 0)
ket = {fig["onderarm"]: fig["bovenarm"], fig["knie"]: fig["dij"], fig["voet"]: fig["knie"], fig.get("teen"): fig["voet"]}


class Mat:
    def __matmul__(self, v):
        return np.array(v, dtype=float)


bot = {n: N(name=n, head_local=pl[n], tail_local=st[n], use_deform=True, parent=None) for n in pl}
for n, b in bot.items():
    b.parent = bot.get(ket.get(n))
arm = N(matrix_world=Mat(), data=N(bones=list(bot.values())), select_set=lambda x: None, as_pointer=lambda: 1)
kol = {n: i for i, n in enumerate(pl)}
pts, W0 = [], []
for n in pl:
    for t in np.linspace(.05, .95, 20):
        pts.append(np.array(pl[n]) * (1 - t) + np.array(st[n]) * t)
        W0.append(np.eye(len(pl))[kol[n]])
pts, W0 = np.array(pts), np.array(W0, dtype=np.float32)
mesh = N(data=N(vertices=pts, polygons=[N(vertices=[i, i + 1, i + 2]) for i in range(0, len(pts) - 2, 3)]), type="MESH",
         select_set=lambda x: None, as_pointer=lambda: 2)
bpy = types.ModuleType("bpy")
bpy.app = N(background=True, version_string="nep")
bpy.context, bpy.data, bpy.ops = N(mode="OBJECT"), N(objects=[]), N()
mu = types.ModuleType("mathutils")
mu.kdtree = N()
sys.modules.update(bpy=bpy, mathutils=mu)
uit = os.path.join(T, "riggedfigure.json")
for cb in ("nee", "ja"):
    sys.argv = ["x", "--", "riggedfigure", uit, T, "programma=" + json.dumps(NEP), "meetcb=" + cb]
    import meet_shd
    ns, start = meet_shd.draai()
    ns.update(laden=lambda f: (arm, [mesh]), kopieen=lambda b: list(b), wereld=lambda ob: ob.data.vertices, opruimen=lambda x: None,
              randen=lambda b: np.array([(i, i + 1) for i in range(len(pts) - 1)]), gewichten=lambda *a, **k: (W0, None),
              automatisch=lambda *a: (np.zeros_like(W0), .1, {"foutmeldingen": 1}), click_bind=lambda *a: (W0, .1, {}))
    with contextlib.redirect_stdout(io.StringIO()):
        exec(start, ns)
    u = json.load(open(uit, encoding="utf-8"))
    ok(f"volledige gang, Click Bind opnieuw: {cb}", proef.compleet(u) and ("click_bind" in u["routes"]) == (cb == "ja") and "splitsen" not in u["routes"], str(list(u["routes"])))
r = u["routes"]["surface_heat_1"]
ok("nepprogramma geeft de gewichten van de maker terug: 0 fout", r["fout_pct"] == 0 and r["pp"] == 100, str(r))
ok("Automatic Weights mislukt in dezelfde gang", maat.mislukt(u["routes"]["automatisch"]))

# 5. het oordeel op 20 nagemaakte uitslagen
a = N(uit=os.path.join(T, "oordeel"), cb=None)
os.makedirs(a.uit)


def zet(naam, sh, **meer):
    u = json.loads(json.dumps(oud[naam]))
    u["routes"] = {"automatisch": u["routes"]["automatisch"], **{f"surface_heat_{i + 1}": x for i, x in enumerate(sh)}}
    u.update(meer)
    json.dump(u, open(os.path.join(a.uit, naam + ".json"), "w", encoding="utf-8"))


def lees_oordeel():
    b = io.StringIO()
    with contextlib.redirect_stdout(b):
        rc = proef.oordeel(a)
    return rc, b.getvalue()


stuk = {"geweigerd": "x"}
goed = {"leeg": 0, "leeg_deel": 0, "fout_pct": 0.0, "rek_extra_pct": 0.0, "tijd_s": .3}
for n in proef.FIGUREN:
    zet(n, [stuk] * 3)
rc, t = lees_oordeel()
ok("Surface Heat mislukt overal: het oordeel van M27 blijft 11, 5, 4 en STOPPEN", rc == 1 and "11 winst, 5 gelijk, 4 verlies van 20" in t)
for n in proef.FIGUREN:
    zet(n, [goed] * 3)
rc, t = lees_oordeel()
ok("Surface Heat overal volmaakt: geen winst voor Click Bind", rc == 1 and "20 figuren: 0 beter" in t, t.split("\n")[-5])
zet("xbot", [goed, stuk, stuk])
ok("wisselende uitkomst wordt gemeld en de middelste telt", "zwak: xbot" in lees_oordeel()[1] and shd.middelste(maat, [stuk, goed, stuk]) is stuk)
zet("imp", [goed] * 3, punten=1)
rc, t = lees_oordeel()
ok("ander figuur telt niet mee en geeft geen oordeel", rc == 2 and "Telt niet mee: imp: punten" in t)
sci = oud["scifi-soldaat"]["routes"]
ok("streng: scifi-soldaat is slechter, bij M27 gelijk", shd.streng(maat, sci["click_bind"], sci["automatisch"]) == -1)
tmp.cleanup()
print(f"\n{fout} fout")
raise SystemExit(bool(fout))
