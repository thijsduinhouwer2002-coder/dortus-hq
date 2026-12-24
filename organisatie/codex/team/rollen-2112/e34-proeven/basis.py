"""E34: gedeeld deel van de vijf proeven. Zelf niet draaien. Een proef draait zo (geen venster, ongeveer 10 s, verandert geen bestand van ons):
  <blender> -b --factory-startup --python-exit-code 1 -P p1_oude_gewichten.py -- [map met click_bind]
Zonder map neemt hij producten/bind-to-rig/concept-030. Laatste regel: E34 <proef> OK, FOUT of NIET GETEST. Bij FOUT of NIET GETEST is de eindcode 1."""
import os
import sys

import bpy
import numpy as np

sys.dont_write_bytecode = True
HIER = os.path.dirname(os.path.abspath(__file__))
REST = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
CB = os.path.abspath(REST[0]) if REST else os.path.abspath(os.path.join(HIER, *[".."] * 5, "producten", "bind-to-rig", "concept-030"))
sys.path.insert(0, CB)
import click_bind  # noqa: E402

click_bind.register()


def leeg():
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)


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


def mesh(naam, delen, dx=0.0):
    """Een mesh uit losse buizen."""
    P, T, n = [], [], 0
    for d in delen:
        p, t = koker(*d)
        P.append(p + [dx, 0, 0])
        T.append(t + n)
        n += len(p)
    me = bpy.data.meshes.new(naam)
    me.from_pydata(np.concatenate(P).tolist(), [], np.concatenate(T).tolist())
    me.update()
    o = bpy.data.objects.new(naam, me)
    bpy.context.scene.collection.objects.link(o)
    return o


def rig(naam, botten, dx=0.0):
    """botten: [(naam, ouder of None, kop, staart)]"""
    arm = bpy.data.objects.new(naam, bpy.data.armatures.new(naam))
    bpy.context.scene.collection.objects.link(arm)
    kies(arm)
    bpy.ops.object.mode_set(mode="EDIT")
    for n, ouder, k, s in botten:
        b = arm.data.edit_bones.new(n)
        b.head, b.tail = (k[0] + dx, k[1], k[2]), (s[0] + dx, s[1], s[2])
        if ouder:
            b.parent = arm.data.edit_bones[ouder]
    bpy.ops.object.mode_set(mode="OBJECT")
    return arm


LIJF = [((0, 0, .95), (0, 0, 1.9), .14)] + [d for x in (1, -1) for d in (((x * .15, 0, 1.5), (x * 1., 0, 1.5), .05), ((x * .12, 0, 1.0), (x * .12, 0, 0), .07))]
MENS = [("Heup", None, (0, 0, 1), (0, 0, 1.2)), ("Borst", "Heup", (0, 0, 1.2), (0, 0, 1.6)), ("Hoofd", "Borst", (0, 0, 1.6), (0, 0, 1.9))]
for _s, _x in (("L", 1), ("R", -1)):
    MENS += [("Arm." + _s, "Borst", (_x * .2, 0, 1.5), (_x * .5, 0, 1.5)), ("Onderarm." + _s, "Arm." + _s, (_x * .5, 0, 1.5), (_x * .8, 0, 1.5)),
             ("Hand." + _s, "Onderarm." + _s, (_x * .8, 0, 1.5), (_x * .95, 0, 1.5)), ("Been." + _s, "Heup", (_x * .12, 0, .95), (_x * .12, -.02, .5)),
             ("Scheen." + _s, "Been." + _s, (_x * .12, -.02, .5), (_x * .12, 0, .1)), ("Voet." + _s, "Scheen." + _s, (_x * .12, 0, .1), (_x * .12, -.2, .03))]


def kies(actief, *ook):
    bpy.context.view_layer.update()
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    for o in (actief, *ook):
        o.select_set(True)
    bpy.context.view_layer.objects.active = actief


def knop():
    """De knop zelf. Geeft (gelukt, tekst)."""
    try:
        r = bpy.ops.object.click_bind()
    except RuntimeError as e:  # een geweigerde knop komt in een script als fout terug
        return False, str(e).strip()
    return "FINISHED" in r, str(bpy.context.window_manager.get("click_bind_last", ""))


def groep(o, naam):
    """{punt: gewicht} van een vertexgroep, of None als hij er niet is."""
    g = o.vertex_groups.get(naam)
    return None if g is None else {v.index: round(x.weight, 3) for v in o.data.vertices for x in v.groups if x.group == g.index and x.weight > 0}


def draai(naam, proef):
    try:
        goed, tekst = proef()
        kop = "OK" if goed else "FOUT"
    except Exception as e:  # noqa: BLE001
        import traceback
        traceback.print_exc()
        kop, tekst = "NIET GETEST", f"{type(e).__name__}: {e}"
    print("E34", bpy.app.version_string, naam, kop + ":", tekst, flush=True)
    if kop != "OK":
        raise SystemExit(1)
