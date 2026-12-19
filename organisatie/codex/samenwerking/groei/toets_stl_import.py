"""Vergelijk reparatie vóór en na de gewone Blender-import, uitsluitend in geheugen.
blender -b --factory-startup --python-exit-code 1 -P toets_stl_import.py -- herstel.py parts
Gebruik een vertrouwde herstelmodule. Brondelen blijven ongewijzigd.
"""
from collections import Counter
from pathlib import Path
import runpy
import sys
import tempfile

import bpy
import numpy as np

bron, mapnaam = map(Path, sys.argv[sys.argv.index("--") + 1:])
herstel = runpy.run_path(str(bron))["vinnen_weg"]
controle = runpy.run_path(str(Path(__file__).resolve().parents[1] / "stlcontrole.py"))["controle"]


def lees(pad):
    data = pad.read_bytes()
    n = int.from_bytes(data[80:84], "little")
    if not n or len(data) != 84 + 50 * n:
        raise ValueError(f"Onvolledige binaire STL: {pad.name}")
    xyz = np.ndarray((n, 3, 3), "<f4", data, 96, (50, 12, 4)).copy()
    if not np.isfinite(xyz).all():
        raise ValueError("Ongeldige coördinaten")
    xyz[xyz == 0] = 0  # +0 en -0 zijn hetzelfde punt.
    return xyz


def vlakken(xyz):
    # Vergelijk alle coördinaten en winding, ongeacht volgorde of eerste hoek.
    return Counter(min(a+b+c, b+c+a, c+a+b) for a, b, c in
                   xyz.view("V12").reshape(-1, 3).tolist())


def zonder_paren(bron):
    over = bron.copy()
    for vlak, aantal in bron.items():
        omgekeerd = vlak[:12] + vlak[24:] + vlak[12:24]
        if vlak != omgekeerd and aantal == bron[omgekeerd] == 1:
            over.pop(vlak, None)
            over.pop(omgekeerd, None)
    return over


def direct(pad):
    # Behoud beide windingen, zoals team/pro-raakranden/kit_vinnen.py.
    xyz = lees(pad)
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
        verwacht = zonder_paren(vlakken(lees(pad)))
        if metingen[0][0] - sum(verwacht.values()) != 2 * metingen[0][1]:
            raise AssertionError(f"Afwijkend aantal verwijderde paren: {pad.name}")
        for bestand in ("False.stl", "terug.stl"):
            if vlakken(lees(Path(tmp) / bestand)) != verwacht:
                raise AssertionError(f"Vorm of winding gewijzigd: {pad.name}, {bestand}")
        print("BEHOUDEN", pad.name, sum(verwacht.values()), flush=True)
