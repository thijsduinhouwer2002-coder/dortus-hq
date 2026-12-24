"""Randgevallen en veiligheden buiten Blender, met de nagedane Blender (nepblender.py). Draai met de python van Blender 4.2 en 5.3:
  <blender>/python/bin/python.exe -B -X utf8 test_nep.py"""
import sys

import numpy as np

sys.dont_write_bytecode = True
import nepblender as nb  # noqa: E402
import click_bind as cb  # noqa: E402
from click_bind import controle, hulp, kern, snel  # noqa: E402

fout = 0


def ok(naam, waar, extra=""):
    global fout
    fout += not waar
    print("goed" if waar else "FOUT", naam, extra)


def koker(a, b, straal, n=12, m=10):
    """Dichte buis van a naar b."""
    a, b = np.array(a, float), np.array(b, float)
    d = (b - a) / np.linalg.norm(b - a)
    u = np.cross(d, [0.3, 0.9, 0.1])
    u /= np.linalg.norm(u)
    v = np.cross(d, u)
    h = np.arange(n) * 2 * np.pi / n
    P = np.concatenate([a + (b - a) * k / m + straal * (np.cos(h)[:, None] * u + np.sin(h)[:, None] * v) for k in range(m + 1)] + [[a, b]])
    T = []
    for k in range(m):
        for i in range(n):
            p, q = k * n + i, k * n + (i + 1) % n
            T += [[p, q, p + n], [q, q + n, p + n]]
    T += [[len(P) - 2, (i + 1) % n, i] for i in range(n)] + [[len(P) - 1, m * n + i, m * n + (i + 1) % n] for i in range(n)]
    return P, np.array(T)


def pop(schaal=1.0, m=None):
    """Lijf, twee armen, twee benen, elk een eigen mesh, met een wortel op de vloer en een IK-doel op de pols."""
    bot = [("Root", -1, (0, 0, 0), (0, .2, 0)), ("Heup", 0, (0, 0, 1), (0, 0, 1.2)), ("Borst", 1, (0, 0, 1.2), (0, 0, 1.6)), ("Hoofd", 2, (0, 0, 1.6), (0, 0, 1.9))]
    delen = [((0, 0, .95), (0, 0, 1.9), .14)]
    for s, x in (("L", 1), ("R", -1)):
        k = len(bot)
        bot += [("Arm." + s, 2, (x * .2, 0, 1.5), (x * .5, 0, 1.5)), ("Onderarm." + s, k, (x * .5, 0, 1.5), (x * .8, 0, 1.5)), ("Hand." + s, k + 1, (x * .8, 0, 1.5), (x * .95, 0, 1.5)),
                ("Been." + s, 1, (x * .12, 0, .95), (x * .12, -.02, .5)), ("Scheen." + s, k + 3, (x * .12, -.02, .5), (x * .12, 0, .1)), ("Voet." + s, k + 4, (x * .12, 0, .1), (x * .12, -.2, .03)),
                ("doel." + s, 0, (x * .8, 0, 1.5), (x * .8, .1, 1.5))]
        delen += [((x * .15, 0, 1.5), (x * 1., 0, 1.5), .05), ((x * .12, 0, 1.0), (x * .12, 0, 0), .07)]
    objs = [nb.mesh(f"deel{i}", P * schaal, T, m) for i, (P, T) in enumerate(koker(*d) for d in delen)]
    arm = nb.rig([b[0] for b in bot], [b[1] for b in bot], np.array([b[2] for b in bot]) * schaal, np.array([b[3] for b in bot]) * schaal)
    return objs, arm, [b[0] for b in bot]


klassiek = []


def nep_klassiek(objs, arm, botten, r, *a):
    klassiek.append(1)
    return [(o, np.eye(len(botten), dtype=np.float32)[np.zeros(len(o.data.vertices), int)]) for o in objs], 0


kern._klassiek = nep_klassiek
print("numpy", np.__version__, "python", sys.version.split()[0])
objs, arm, namen = pop()
g = objs[0].vertex_groups.new(name="klant")
g.add([0, 1], .4, "REPLACE")
co = [o.data.vertices.velden["co"].copy() for o in objs]
r = kern.bind(objs, arm)
W = nb.gewichten(objs, namen)
ok("snelle methode, geen terugval", r["methode"] == "fast" and not klassiek, r.get("snel_fout", ""))
ok("wortel op de vloer en IK-doelen overgeslagen", r["hulpbotten"] == ["Root", "doel.L", "doel.R"], str(r["hulpbotten"]))
t = nb.rig(["Root", "Position", "Heup", "Borst", "Dij", "Knie", "Voet", "Teen", "Hoofd", "Arm"], [-1, 0, 1, 2, 2, 4, 0, 6, 3, 3],
           np.array([[0, 0, 0], [0, 0, 0], [0, 0, 1], [0, 0, 1.3], [.1, 0, 1], [.1, 0, .5], [.1, 0, .08], [.1, -.1, .02], [0, 0, 1.6], [.2, 0, 1.5]], float),
           np.array([[0, .1, 0], [0, .1, 0], [0, 0, 1.3], [0, 0, 1.6], [.1, 0, .5], [.1, 0, .1], [.1, -.1, .02], [.1, -.2, .02], [0, 0, 1.9], [.6, 0, 1.5]], float))
ok("wortel onder een wortel weg, voet met teen onder de wortel niet", list(hulp.standaard(t)) == ["Root", "Position"], str(hulp.standaard(t)))
ok("elk punt gewicht, som 1, hooguit 4", abs(W.sum(1) - 1).max() < 1e-4 and (W > 0).sum(1).max() <= 4 and r["lege_punten"] == 0)
ok("figuur niet veranderd", all((a == o.data.vertices.velden["co"]).all() for a, o in zip(co, objs)))
ok("groep van de klant blijft", objs[0].vertex_groups.get("klant").w == {0: .4, 1: .4})
ok("Deform hersteld, modifier en ouder gezet", all(b.use_deform for b in arm.data.bones) and all(o.parent is arm and [m.object for m in o.modifiers] == [arm] for o in objs))
ok("posecontrole draait en is stil", r["pose_waarschuwingen"] == [] and "pose_fout" not in r, str(r.get("pose_fout")))
x = W[len(co[0]):len(co[0]) + len(co[1])]  # linkerarm
ok("arm-L hangt alleen aan armbotten links en borst", x[:, [i for i, n in enumerate(namen) if n.endswith(".R") or n.startswith("Been")]].max() == 0)
regels, waarschuwing = cb.melding(r, len(objs))
ok("melding zonder waarschuwing", not waarschuwing and not any("Hands" in x for x in regels), " | ".join(regels))
kern.bind(objs, arm)
ok("nog een keer binden: zelfde gewichten, een modifier", np.abs(nb.gewichten(objs, namen) - W).max() < 1e-6 and len(objs[0].modifiers) == 1)
for s in (0.01, 100.0):
    o2, a2, _ = pop(s)
    kern.bind(o2, a2)
    ok(f"schaal {s}: zelfde gewichten", np.abs(nb.gewichten(o2, namen) - W).max() < 0.02)
M = np.eye(4)
M[:3, :3] = np.array([[0, -1, 0], [1, 0, 0], [0, 0, 1]]) * 3.0
M[:3, 3] = 5, -2, 1
o3, a3, _ = pop(1.0, M)
kern.bind(o3, a3)
ok("object met eigen draaiing en schaal: zelfde gewichten", np.abs(nb.gewichten(o3, namen) - W).max() < 0.02)
# terugval
for naam, P, T in (("geen vlakken", co[0], np.zeros((0, 3), int)), ("ongeldig punt", np.where(np.arange(len(co[0]))[:, None] == 3, np.nan, co[0]), koker((0, 0, 0), (0, 0, 1), .1)[1])):
    klassiek.clear()
    o = nb.mesh("x", np.nan_to_num(P), T)
    o.data.vertices.velden["co"] = P
    hoek = kern._pose.controle
    kern._pose.controle = lambda *a: ([], 0.0)
    r = kern.bind([o], pop()[1])
    kern._pose.controle = hoek
    ok(f"{naam}: valt terug op de oude methode, met reden", klassiek == [1] and r["methode"] == "classic" and r["snel_fout"], r.get("snel_fout", ""))
    ok("   de melding zegt het", any("classic method used" in x for x in cb.melding(dict(r, handen=[]), 1)[0]))
klassiek.clear()
oud = snel.MAX_CELLEN
snel.MAX_CELLEN = 100
r = kern.bind(pop()[0], pop()[1])
snel.MAX_CELLEN = oud
ok("te groot: terugval", klassiek == [1], r["snel_fout"])
klassiek.clear()
r = kern.bind(pop()[0], pop()[1], methode="CLASSIC")
ok("Classic gekozen: geen melding van terugval", klassiek == [1] and "snel_fout" not in r)
# weigeren
o4, a4, _ = pop()
q = o4[0].vertex_groups.new(name="Heup")
q.lock_weight = True
ok("vergrendelde groep geweigerd", "locked" in " ".join(controle.problemen(o4, a4)))
try:
    kern.bind(o4, a4)
    ok("bind weigert ook zelf", False)
except ValueError:
    ok("bind weigert ook zelf", o4[1].vertex_groups == [] and o4[0].parent is None)
# losse punten, een los vlak, een bot
P, T = koker((0, 0, 0), (0, 0, 1), .1)
P = np.concatenate([P, [[.3, 0, .5], [3, 3, 3]]])
W, _ = snel.gewichten(P, T, [[0, 0, .1], [0, 0, .5]], [-1, 0], ["a", "b"])
ok("losse punten krijgen ook gewicht", abs(W.sum(1) - 1).max() < 1e-5)
W, _ = snel.gewichten([[0, 0, 0], [1, 0, 0], [0, 1, 0]], [[0, 1, 2]], [[0, 0, 0]], [-1], ["a"])
ok("een driehoek en een bot", (W == 1).all())
W, _ = snel.gewichten(P, T, [[50, 0, .1], [50, 0, .5]], [-1, 0], ["a", "b"])
ok("rig ver naast het figuur: geen lege punten", abs(W.sum(1) - 1).max() < 1e-5)
W, _ = snel.gewichten(P, T, [[0, 0, .1], [0, 0, .5]], [-1, 0], ["eye.L", "eye.R"])
ok("alleen oogbotten", abs(W.sum(1) - 1).max() < 1e-5)
print("KLAAR", fout, "fout")
sys.exit(bool(fout))
