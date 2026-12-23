"""Proeven voor de twee fouten die in 0.2.5 hersteld zijn. Alles wordt hier zelf gebouwd, er is geen model nodig.

Draaien:  blender -b --factory-startup --python-exit-code 1 -P herstel_025.py -- [map met click_bind]
Zonder map: de click_bind naast deze proef. Met de map van 0.2.4 horen proef 1, 2 en 3 te zakken, en 4 te slagen.

1. heat: Blenders berekening mislukt op de eerste blokmaat (nagebootst). Click Bind hoort een andere maat te proberen.
2. alles_mislukt: de berekening mislukt bij elke maat. Geen enkel punt mag zonder gewicht blijven.
3. vrij_bot: een jas met wijde mouw, met daarin een schouderbot en onderarmbot maar een bovenarmbot dat net buiten de
   stof valt. De mouw hoort bij de bovenarm te blijven horen, ook als losse delen beschermd worden.
4. losse_delen: een blokpop uit losse, stijve delen houdt elk deel bij zijn eigen bot (dit ging al goed).
"""
import importlib
import os
import sys

import bpy
import numpy as np

HIER = os.path.dirname(os.path.abspath(__file__))
ARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
sys.path.insert(0, ARGS[0] if ARGS else os.path.dirname(HIER))
kern = importlib.import_module("click_bind.kern")
delen = importlib.import_module("click_bind.delen")
uitslag = []


def proef(naam, goed, extra=""):
    uitslag.append(bool(goed))
    print(f"CB_PROEF {naam} {'GOED' if goed else 'FOUT'} {extra}", flush=True)


def leeg():
    for soort in (bpy.data.objects, bpy.data.meshes, bpy.data.armatures):
        for x in list(soort):
            soort.remove(x)


def rig(botten):
    """botten: {naam: (kop, staart, ouder)}"""
    ad = bpy.data.armatures.new("rig")
    arm = bpy.data.objects.new("rig", ad)
    bpy.context.scene.collection.objects.link(arm)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode="EDIT")
    for n, (kop, staart, ouder) in botten.items():
        b = ad.edit_bones.new(n)
        b.head, b.tail = kop, staart
        if ouder:
            b.parent = ad.edit_bones[ouder]
    bpy.ops.object.mode_set(mode="OBJECT")
    return arm


def blokken(naam, dozen, n=6):
    """Een object met een fijn verdeeld blok per doos (laag, hoog). Geeft (object, deelnummer per punt)."""
    vs, fs, nr = [], [], []
    for k, (lo, hi) in enumerate(dozen):
        lo, hi = np.array(lo, float), np.array(hi, float)
        for as_ in range(3):
            u, v = [a for a in range(3) if a != as_]
            for kant in (0, 1):
                b = len(vs)
                for i in range(n + 1):
                    for j in range(n + 1):
                        p = lo.copy()
                        p[as_] = (lo, hi)[kant][as_]
                        p[u] += (hi - lo)[u] * i / n
                        p[v] += (hi - lo)[v] * j / n
                        vs.append(tuple(p))
                        nr.append(k)
                for i in range(n):
                    for j in range(n):
                        f = [b + i * (n + 1) + j, b + (i + 1) * (n + 1) + j, b + (i + 1) * (n + 1) + j + 1, b + i * (n + 1) + j + 1]
                        # buitenkant naar buiten
                        fs.append(f if (kant == 1) == (as_ != 1) else f[::-1])
    me = bpy.data.meshes.new(naam)
    me.from_pydata(vs, [], fs)
    o = bpy.data.objects.new(naam, me)
    bpy.context.scene.collection.objects.link(o)
    return o, np.array(nr)


def gewicht(o, naam):
    g = o.vertex_groups.get(naam)
    W = np.zeros(len(o.data.vertices))
    if g:
        for v in o.data.vertices:
            for x in v.groups:
                if x.group == g.index:
                    W[v.index] = x.weight
    return W


def zonder(o):
    return sum(1 for v in o.data.vertices if sum(g.weight for g in v.groups) <= 1e-6)


POP = {"heup": ((0, 0, 1.0), (0, 0, 1.2), None), "borst": ((0, 0, 1.2), (0, 0, 1.6), "heup"),
       "hoofd": ((0, 0, 1.65), (0, 0, 2.0), "borst")}
for k, x in (("L", 1), ("R", -1)):
    POP.update({f"bovenarm.{k}": ((0.32 * x, 0, 1.5), (0.62 * x, 0, 1.5), "borst"),
                f"onderarm.{k}": ((0.62 * x, 0, 1.5), (0.95 * x, 0, 1.5), f"bovenarm.{k}"),
                f"dij.{k}": ((0.13 * x, 0, 0.95), (0.13 * x, 0, 0.5), "heup"),
                f"scheen.{k}": ((0.13 * x, 0, 0.5), (0.13 * x, 0, 0.05), f"dij.{k}")})


def doos(x0, x1, y, z0, z1):
    return (min(x0, x1), -y, z0), (max(x0, x1), y, z1)


DELEN = {"borst": doos(-0.28, 0.28, 0.15, 0.98, 1.62), "hoofd": doos(-0.17, 0.17, 0.17, 1.64, 2.02)}
for k, x in (("L", 1), ("R", -1)):
    DELEN.update({f"bovenarm.{k}": doos(0.30 * x, 0.61 * x, 0.08, 1.42, 1.58),
                  f"onderarm.{k}": doos(0.63 * x, 0.97 * x, 0.08, 1.42, 1.58),
                  f"dij.{k}": doos(0.03 * x, 0.24 * x, 0.1, 0.51, 0.96),
                  f"scheen.{k}": doos(0.03 * x, 0.24 * x, 0.1, 0.0, 0.49)})

echt = kern._heat


def nep(mislukt):
    """Heat weighting die de eerste zoveel keer niets oplevert, zoals bij 'Bone Heat Weighting: failed'."""
    tel = {"n": 0}

    def f(huid, arm, botten):
        tel["n"] += 1
        W = echt(huid, arm, botten)
        return np.zeros_like(W) if tel["n"] <= mislukt else W
    kern._heat = f
    return tel


# 1 en 2
for naam, mislukt in (("heat", 1), ("alles_mislukt", 99)):
    leeg()
    arm = rig(POP)
    o, nr = blokken("pop", list(DELEN.values()))
    tel = nep(mislukt)
    try:
        kern.bind([o], arm, delen="OFF")
        n = zonder(o)
        proef(naam, n == 0 and tel["n"] > 1, f"{n} van {len(nr)} punten zonder gewicht, {tel['n']} keer geprobeerd")
    except Exception as e:  # noqa: BLE001
        proef(naam, False, f"{type(e).__name__}: {e}")
    kern._heat = echt

# 3: rechtstreeks op bescherm(), met gewichten waarvan we weten wat eruit moet komen
leeg()
B = {"borst": ((0, 0, 1.1), (0, 0, 1.6), None), "schouder": ((0.05, 0, 1.5), (0.25, 0, 1.5), "borst"),
     "bovenarm": ((0.25, 0.3, 1.5), (0.6, 0.3, 1.5), "schouder"), "onderarm": ((0.6, 0, 1.5), (0.9, 0, 1.5), "bovenarm"),
     "hand": ((1.0, 0, 1.5), (1.2, 0, 1.5), "onderarm")}
arm = rig(B)
o, nr = blokken("jas", [((-0.3, -0.2, 1.0), (0.95, 0.2, 1.7)), ((0.97, -0.08, 1.42), (1.25, 0.08, 1.58))], n=10)
namen = list(B)
x = np.array([v.co.x for v in o.data.vertices])
W = np.zeros((len(x), len(namen)), dtype=np.float32)
mouw = (nr == 0) & (x > 0.3) & (x < 0.6)
W[mouw, namen.index("bovenarm")] = 1
W[(nr == 0) & (x <= 0.3), namen.index("borst")] = 1
W[(nr == 0) & (x >= 0.6), namen.index("onderarm")] = 1
W[nr == 1, namen.index("hand")] = 1
Ws, rap = delen.bescherm([o], arm, namen, [W], 0.7, auto=False)
over = float(Ws[0][mouw, namen.index("bovenarm")].mean())
proef("vrij_bot", over > 0.95, f"bovenarm houdt {over:.0%} van de mouw, indeling {rap['indeling']}")

# 4
leeg()
arm = rig(POP)
o, nr = blokken("pop", list(DELEN.values()))
r = kern.bind([o], arm)
eigen = {n: gewicht(o, n) + (gewicht(o, "heup") if n == "borst" else 0) for n in DELEN}  # het heupbot ligt in de romp
slecht = {n: round(float(eigen[n][nr == k].mean()), 2) for k, n in enumerate(DELEN) if eigen[n][nr == k].mean() < 0.75}
proef("losse_delen", r["delen"] == "on" and not slecht and zonder(o) == 0, f"delen {r['delen']}, te weinig eigen gewicht: {slecht}")

print(f"CB_HERSTEL {sum(uitslag)} van {len(uitslag)}", bpy.app.version_string, flush=True)
if not all(uitslag):
    raise SystemExit(1)
