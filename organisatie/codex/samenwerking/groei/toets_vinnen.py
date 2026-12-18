"""Regressieproef voor vinnen_weg op een gesloten kubus met een extra punt.
blender -b --factory-startup --python-exit-code 1 -P toets_vinnen.py -- pad/naar/herstel.py
Alleen op een vertrouwde lokale kopie van de te keuren tak.
"""
from collections import Counter
import runpy
import sys
import tempfile
from pathlib import Path

import bmesh
import bpy
import numpy as np

controle = runpy.run_path(str(Path(__file__).resolve().parents[1] / "stlcontrole.py"))["controle"]
corrigeer = runpy.run_path(sys.argv[sys.argv.index("--") + 1])["vinnen_weg"]


def meet(obj, pad):
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    volume = bm.calc_volume(signed=True)
    bm.free()
    bpy.ops.wm.stl_export(filepath=str(pad), export_selected_objects=True)
    _, n, open_, raak, herhaald, dubbel, *_ = controle(pad)
    xyz = np.ndarray((n, 3, 3), "<f4", pad.read_bytes(), 96, (50, 12, 4))
    print(pad.name, "volume", volume, "driehoeken", n, "open/raak/herhaald/dubbel",
          open_, raak, herhaald, dubbel, "min Y", xyz[:, :, 1].min())
    if any((open_, raak, herhaald, dubbel)):
        raise ValueError("Controlemodel niet schoon in deze Blender-versie")
    # STL mag de volgorde van vlakken en het startpunt per vlak wijzigen.
    # Een omgekeerde winding of andere diagonaal moet wel opvallen.
    vlakken = Counter()
    for driehoek in xyz:
        a, b, c = map(tuple, driehoek)
        vlakken[min((a,b,c), (b,c,a), (c,a,b))] += 1
    return set(map(tuple, xyz.reshape(-1, 3))), vlakken


def proef(mapnaam):
    mesh = bpy.data.meshes.new("rand")
    mesh.from_pydata([(0,0,0), (1,0,0), (1,1,0), (0,1,0),
                      (0,0,1), (1,0,1), (1,1,1), (0,1,1), (.5,-.125,.25)], [],
                     [(0,3,2,1,8), (4,5,6,7), (0,8,1,5,4),
                      (1,2,6,5), (2,3,7,6), (3,0,4,7)])
    obj = bpy.data.objects.new("proef", mesh)
    bpy.context.collection.objects.link(obj)
    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    voor, oud = meet(obj, mapnaam / "voor.stl")
    if len(voor) != 9 or (.5,-.125,.25) not in voor:
        raise ValueError("Onverwachte invoer")
    print("verwijderd", corrigeer(obj))
    na, nieuw = meet(obj, mapnaam / "na.stl")
    if oud != nieuw:
        print("Vervallen", sum((oud - nieuw).values()), "nieuw", sum((nieuw - oud).values()))
    if voor != na:
        raise AssertionError("Punten gewijzigd bij schone STL")
    if oud != nieuw:
        raise AssertionError("Driehoeken gewijzigd bij gelijke punten")


with tempfile.TemporaryDirectory() as tmp:
    proef(Path(tmp))
