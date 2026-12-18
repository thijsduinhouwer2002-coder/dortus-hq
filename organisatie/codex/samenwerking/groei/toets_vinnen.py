"""Regressieproef voor vinnen_weg op een schone kubus en een tetraëder met een dubbel paar.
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


def meet(obj, pad, paar=0):
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    volume = bm.calc_volume(signed=True)
    bm.free()
    bpy.ops.wm.stl_export(filepath=str(pad), export_selected_objects=True)
    _, n, open_, raak, herhaald, dubbel, _, _, paren, *_ = controle(pad)
    xyz = np.ndarray((n, 3, 3), "<f4", pad.read_bytes(), 96, (50, 12, 4))
    print(pad.name, "volume", volume, "driehoeken", n, "open/raak/herhaald/dubbel",
          open_, raak, herhaald, dubbel, "min Y", xyz[:, :, 1].min())
    if paar:
        if (n, open_, raak, herhaald, dubbel, paren) != (paar, 0, 1, 0, 1, 1):
            raise ValueError("De invoer moet één tegengesteld paar bevatten")
    elif any((open_, raak, herhaald, dubbel)):
        raise ValueError("STL bevat open of meervoudige randen of ongeldige driehoeken")
    # STL mag de volgorde van vlakken en het startpunt per vlak wijzigen.
    # Een omgekeerde winding of andere diagonaal moet wel opvallen.
    vlakken = Counter()
    for driehoek in xyz:
        a, b, c = map(tuple, driehoek)
        vlakken[min((a,b,c), (b,c,a), (c,a,b))] += 1
    return set(map(tuple, xyz.reshape(-1, 3))), vlakken


def kubus(punt):
    return ([(0,0,0), (1,0,0), (1,1,0), (0,1,0),
             (0,0,1), (1,0,1), (1,1,1), (0,1,1), punt],
            [(0,3,2,1,8), (4,5,6,7), (0,8,1,5,4),
             (1,2,6,5), (2,3,7,6), (3,0,4,7)])


def proef(mapnaam, punt):
    mesh = bpy.data.meshes.new("rand")
    punten, vlakken = kubus(punt)
    mesh.from_pydata(punten, [], vlakken)
    obj = bpy.data.objects.new("proef", mesh)
    bpy.context.collection.objects.link(obj)
    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    voor, oud = meet(obj, mapnaam / "voor.stl")
    if len(voor) != 9 or punt not in voor:
        raise ValueError("Onverwachte invoer")
    print("verwijderd", corrigeer(obj))
    na, nieuw = meet(obj, mapnaam / "na.stl")
    if oud != nieuw:
        print("Vervallen", sum((oud - nieuw).values()), "nieuw", sum((nieuw - oud).values()))
    if voor != na:
        raise AssertionError("Punten gewijzigd bij schone STL")
    if oud != nieuw:
        raise AssertionError("Driehoeken gewijzigd bij gelijke punten")
    return oud


def paarproef(mapnaam, schoon=None, grens=False):
    # Twee vierhoeken delen een knik. De STL moet exact de vier
    # buitenvlakken van de oorspronkelijke tetraëder overhouden.
    basis = [(0,0,0), (1,0,0), (0,1,0), (0,0,1)]
    mesh = bpy.data.meshes.new("paar")
    punten = basis + [(.5,-2e-7,-2e-7)]
    vlakken = [(1,4,0,2), (0,4,1,3), (1,2,3), (2,0,3)]
    if schoon is not None:
        # Eén mesh met twee losse delen. Alleen de tetraëder behoeft herstel.
        extra, zijden = kubus((.5,-.125,.25))
        punten.extend((x+3,y,z) for x,y,z in extra)
        vlakken.extend(tuple(i+5 for i in vlak) for vlak in zijden)
    mesh.from_pydata(punten, [], vlakken)
    obj = bpy.data.objects.new("paar", mesh)
    bpy.context.collection.objects.link(obj)
    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    verwacht = Counter(tuple(basis[i] for i in vlak)
                       for vlak in [(0,2,1), (0,1,3), (3,1,2), (0,3,2)])
    # De vergelijking begint bij het lexicografisch kleinste hoekpunt.
    if schoon is not None:
        verwacht.update({tuple((x+3,y,z) for x,y,z in vlak): aantal
                         for vlak, aantal in schoon.items()})
    _, oud = meet(obj, mapnaam / "paar.stl", paar=sum(verwacht.values()) + 2)
    if verwacht - oud:
        raise ValueError("Referentievlakken ontbreken in de invoer")
    if grens:
        # Synthetische schaal. Uitsteeksel 2e-7 / 1e-6 = 0,2 mm > 0,05 mm.
        # Dezelfde invoer als de positieve proef, alleen de eenheid verandert.
        aantal = corrigeer(obj, u=1e-6)
        print("Buiten vormgrens, verwijderde paren", aantal)
        if aantal or len(obj.data.vertices) != len(punten):
            raise AssertionError("Punt buiten vormgrens verwijderd")
        _, na = meet(obj, mapnaam / "geweigerd.stl", paar=6)
        if na != oud:
            raise AssertionError("Geweigerde correctie wijzigt de STL")
        return
    corrigeer(obj)
    _, nieuw = meet(obj, mapnaam / "hersteld.stl")
    if nieuw != verwacht:
        raise AssertionError("Herstel wijzigt de buitenvlakken")


with tempfile.TemporaryDirectory() as tmp:
    paarproef(Path(tmp))
    proef(Path(tmp), (.5,0,0))
    schoon = proef(Path(tmp), (.5,-.125,.25))
    paarproef(Path(tmp), schoon)
    paarproef(Path(tmp), grens=True)
