"""Interne spiegelproef op een gesloten prisma uit toets_deel_met.py.
blender -b --factory-startup --python-exit-code 1 -P toets_spiegelschaal.py -- pad/naar/rig.py
Gebruik een vertrouwde checkout. Zie Blender 4.3.2 help(Mesh.transform)
en https://docs.blender.org/api/current/mathutils.html#mathutils.Matrix.is_negative
"""
import runpy
import sys
from itertools import product
from pathlib import Path

import bpy
from mathutils import Vector

laad = runpy.run_path(str(Path(__file__).with_name("toets_deel_met.py")))["laad"]
bron = Path(sys.argv[sys.argv.index("--") + 1])
basis = laad(bron)
variant = laad(bron)
binnen = variant.__globals__["binnen"]


def gecorrigeerd(ob, punt, dg):
    ok, afstand = binnen(ob, punt, dg)
    # Alleen voor deze proef met bekende buitenwaartse vlakken en punten
    # op afstand van het oppervlak. Geen aanname over geïmporteerde meshes.
    if ob.matrix_world.is_negative and afstand:
        ok = not ok
    return ok, afstand


variant.__globals__["binnen"] = gecorrigeerd
punten = [(x, y, z) for z in (-1, 1) for x, y in [(0, 0), (2, 0), (2, 1)]]
vlakken = [(0, 2, 1), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)]
mesh = bpy.data.meshes.new("prisma")
mesh.from_pydata(punten, [], vlakken)
ob = bpy.data.objects.new("spiegelproef", mesh)
bpy.context.collection.objects.link(ob)
try:
    fouten = {False: [0, 0], True: [0, 0]}
    for schaal in product((1, -1), repeat=3):
        ob.scale = schaal
        bpy.context.view_layer.update()
        mw = ob.matrix_world.copy()
        # Beide punten binnen het kader, aan weerszijden van y = x/2.
        for xyz, verwacht in [((1, .25, 0), True), ((1, .75, 0), False)]:
            for i, kies in enumerate((basis, variant)):
                gekozen = kies(bpy.context, [ob], mw @ Vector(xyz))
                fouten[mw.is_negative][i] += (gekozen is ob) != verwacht
    print("Negatieve determinant -> fouten per 8 (basis, variant)", fouten)
    if any(r[1] for r in fouten.values()) or fouten[False][0]:
        raise AssertionError("Variant of positieve controle wijkt af")
finally:
    bpy.data.objects.remove(ob, do_unlink=True)
    bpy.data.meshes.remove(mesh)
