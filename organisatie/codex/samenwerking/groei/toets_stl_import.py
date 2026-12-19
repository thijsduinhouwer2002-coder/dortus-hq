"""Vergelijk reparatie vóór en na de gewone Blender-import, uitsluitend in geheugen.
blender -b --factory-startup --python-exit-code 1 -P toets_stl_import.py -- herstel.py parts
Gebruik een vertrouwde herstelmodule. Brondelen blijven ongewijzigd.
"""
from pathlib import Path
import runpy
import sys
import tempfile

import bpy
import numpy as np

bron, mapnaam = map(Path, sys.argv[sys.argv.index("--") + 1:])
herstel = runpy.run_path(str(bron))["vinnen_weg"]
controle = runpy.run_path(str(Path(__file__).resolve().parents[1] / "stlcontrole.py"))["controle"]


def direct(pad):
    # Behoud beide windingen, zoals team/pro-raakranden/kit_vinnen.py.
    data = pad.read_bytes()
    n = int.from_bytes(data[80:84], "little")
    xyz = np.ndarray((n, 3, 3), "<f4", data, 96, (50, 12, 4))
    punten, indices = np.unique(xyz.reshape(-1, 3), axis=0, return_inverse=True)
    me = bpy.data.meshes.new("bron")
    me.from_pydata(punten.tolist(), [], indices.reshape(-1, 3).tolist())
    ob = bpy.data.objects.new("proef", me)
    bpy.context.collection.objects.link(ob)
    return ob


def meet(pad, via_import, uit, repareer=True):
    bpy.ops.object.select_all(action="DESELECT")
    if via_import:
        if bpy.ops.wm.stl_import(filepath=str(pad)) != {"FINISHED"}:
            raise RuntimeError("Import mislukt")
        ob = bpy.context.active_object
    else:
        ob = direct(pad)
    me = ob.data
    try:
        ob.select_set(True)
        bpy.context.view_layer.objects.active = ob
        voor = len(me.polygons)
        weg = herstel(ob) if repareer else 0
        if bpy.ops.wm.stl_export(filepath=str(uit), export_selected_objects=True,
                                 ascii_format=False) != {"FINISHED"}:
            raise RuntimeError("Export mislukt")
        return (voor, weg, *controle(uit)[1:6])
    finally:
        bpy.data.objects.remove(ob, do_unlink=True)
        bpy.data.meshes.remove(me)


delen = sorted(mapnaam.resolve().glob("*.stl"))
if not delen:
    raise ValueError("Geen delen")
with tempfile.TemporaryDirectory() as tmp:
    print("per route: invoervlakken, paren weg, driehoeken, open, raak, herhaald, dubbel")
    for pad in delen:
        metingen = [meet(pad, route, Path(tmp) / f"{route}.stl") for route in (False, True)]
        terug = meet(Path(tmp) / "False.stl", True, Path(tmp) / "terug.stl", False)
        print("PROEF", pad.name, "direct", metingen[0], "import", metingen[1],
              "herimport na herstel", terug, flush=True)
        if any(metingen[0][3:]) or terug[2:] != metingen[0][2:]:
            raise AssertionError(f"Controleer herstelde export van {pad.name}")
