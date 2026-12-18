"""Controleer deel_met met twee gesloten prisma's in één object, zonder productwijziging.

blender -b --factory-startup --python-exit-code 1 -P organisatie/codex/samenwerking/groei/toets_deel_met.py
Gebruik alleen een vertrouwde checkout. Voor een losse kopie volgt na -- het pad naar rig.py.
"""
import ast
import sys
from pathlib import Path

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree


def laad(pad):
    # Alleen de drie productfuncties, zonder registratie van de add-on.
    omgeving = {"Vector": Vector, "BVHTree": BVHTree}
    for f in ast.parse(pad.read_text(encoding="utf-8")).body:
        if isinstance(f, ast.FunctionDef) and f.name in ("binnen", "_in_kader", "deel_met"):
            exec(ast.unparse(f), omgeving)
    return omgeving["deel_met"]


def meet(kies, punten, vlakken):
    mesh = bpy.data.meshes.new("prisma")
    mesh.from_pydata(punten, [], vlakken)
    ob = bpy.data.objects.new("proef", mesh)
    bpy.context.collection.objects.link(ob)
    try:
        return tuple(kies(bpy.context, [ob], Vector(p)) is not None
                     for p in [(-.125, .125, 0), (1, .25, 0), (1, .75, 0)])
    finally:
        bpy.data.objects.remove(ob, do_unlink=True)
        bpy.data.meshes.remove(mesh)


def proef(kies):
    # Het eerste prisma beslaat 0 <= x <= 2 en 0 <= y <= x/2.
    # Het tweede ligt op -5 <= x <= -3 en verruimt alleen het gezamenlijke kader.
    # Punt 1 ligt buiten beide. De dichtstbijzijnde rand is x=y=0.
    punten = [(x, y, z) for z in (-1, 1) for x, y in [(0, 0), (2, 0), (2, 1)]]
    vlakken = [(0, 2, 1), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)]
    punten += [(x-5, y, z) for x, y, z in punten]
    vlakken += [tuple(i+6 for i in v) for v in vlakken]
    # Alleen de lijst omkeren. De winding van elk afzonderlijk vlak blijft intact.
    uit = [meet(kies, punten, reeks) for reeks in (vlakken, vlakken[::-1])]
    print("Blender", bpy.app.version_string, "binnen per volgorde", uit, flush=True)
    if any(r != (False, True, False) for r in uit):
        raise AssertionError("Verwacht in beide volgordes buiten, binnen, buiten")


if __name__ == "__main__":
    bron = Path(__file__).resolve().parents[4] / "producten/blender-gewrichten/click_joints/betaald/rig.py"
    if "--" in sys.argv:
        bron = Path(sys.argv[sys.argv.index("--") + 1])
    proef(laad(bron))
