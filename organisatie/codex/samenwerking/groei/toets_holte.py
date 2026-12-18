"""Tegenproef voor twee geneste prisma's. Alleen testcode, geen wijziging van de add-on.
blender -b --factory-startup --python-exit-code 1 -P toets_holte.py -- pad/naar/rig.py
Voert ook toets_randnormaal.py uit. Alleen voor een vertrouwde checkout.
"""
import math
import runpy
from pathlib import Path

import bpy
from mathutils import Vector

vorig = runpy.run_path(str(Path(__file__).with_name("toets_randnormaal.py")))
basis = vorig["laad"](vorig["bron"])
apart = vorig["laad"](vorig["bron"])
apart.__globals__["BVHTree"] = vorig["TweeSchillen"]


def winding(punt, punten, vlakken):
    # https://libigl.github.io/tutorial/#generalized-winding-number
    # Alleen referentie voor kleine gesloten, georiënteerde, convexe vlakken.
    hoeken = []
    for vlak in vlakken:
        a, *rest = [(Vector(punten[i]) - punt).normalized() for i in vlak]
        for b, c in zip(rest, rest[1:]):
            hoeken.append(2 * math.atan2(a.dot(b.cross(c)),
                                         1 + a.dot(b) + b.dot(c) + c.dot(a)))
    return math.fsum(hoeken) / (4 * math.pi)


def proef(hol):
    # Binnenste prisma ligt volledig in het buitenste. Alleen de winding wijzigt.
    punten = [(x, y, z) for z in (-1, 1) for x, y in [(0, 0), (2, 0), (2, 1)]]
    vlakken = [(0, 2, 1), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)]
    punten += [(1 + x / 4, .125 + y / 4, z / 2) for x, y, z in punten]
    vlakken += [tuple(i + 6 for i in (v[::-1] if hol else v)) for v in vlakken]
    # Kern, vlak buiten binnenste prisma, buiten beide maar binnen de omhullende doos.
    monsters = [((1.4, .2, 0), not hol), ((1.4, .11, 0), True), ((.5, .8, 0), False)]
    fout = [0, 0, 0]
    for j in range(len(vlakken)):
        reeks = vlakken[j:] + vlakken[:j]
        mesh = bpy.data.meshes.new("genest")
        mesh.from_pydata(punten, [], reeks)
        ob = bpy.data.objects.new("test", mesh)
        bpy.context.collection.objects.link(ob)
        try:
            for xyz, verwacht in monsters:
                p = Vector(xyz)
                uit = [kies(bpy.context, [ob], p) is ob for kies in (basis, apart)]
                uit.append(winding(p, punten, reeks) > .5)
                for i, waarde in enumerate(uit):
                    fout[i] += waarde != verwacht
        finally:
            bpy.data.objects.remove(ob, do_unlink=True)
            bpy.data.meshes.remove(mesh)
    print("hol" if hol else "gevuld", "fouten per 30 (basis, apart, winding)", fout)
    if fout[2]:
        raise AssertionError("Referentie wijkt af van de bekende geometrie")


proef(False)
proef(True)
