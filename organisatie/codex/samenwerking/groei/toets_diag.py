"""Blender -b --factory-startup --python-exit-code 1 -P toets_diag.py
Synthetisch tegenvoorbeeld. Geen uitspraak over de vorm van avatar D.
"""
import bmesh
from math import isclose
from mathutils import Vector


def meet(methode):
    bm = bmesh.new()
    try:
        v = [bm.verts.new(p) for p in [(0,0,-1), (0,0,1), (1,0,0),
                                       (-2,0,0), (0,1,0), (0,-1,0)]]
        vlakken = [bm.faces.new([v[i] for i in ids]) for ids in
                   [(0,2,1,3), (0,4,1,5), (2,0,5), (5,1,2), (4,0,3), (3,1,4)]]
        for vlak, keuze in zip(vlakken[:2], ("FIXED", methode)):
            bmesh.ops.triangulate(bm, faces=[vlak], quad_method=keuze)
        raak = sum(len(e.link_faces) > 2 for e in bm.edges)
        volume = bm.calc_volume(signed=True)
        if any(len(e.link_faces) < 2 for e in bm.edges):
            raise AssertionError("Open rand")
        if methode == "ALTERNATE":
            # Twee randen zonder gedeeld hoekpunt kruisen midden in beide.
            randen = [bm.edges.get((v[i], v[j])) for i,j in [(0,1), (4,5)]]
            if not all(randen) or not all(e.is_manifold for e in bm.edges):
                raise AssertionError("Andere triangulatie")
            midden = [sum((p.co for p in e.verts), Vector((0,0,0))) / 2 for e in randen]
            if (midden[0] - midden[1]).length > 1e-8:
                raise AssertionError("Kruising niet gereproduceerd")
            print("Kruising", tuple(midden[0]))
        print(methode, "raak", raak, "volume", volume)
        return raak, volume
    finally:
        bm.free()


voor, v0 = meet("FIXED")
na, v1 = meet("ALTERNATE")
if (voor, na) != (1, 0) or v0 <= 0 or not isclose(v0, v1):
    raise AssertionError("Tegenvoorbeeld niet gereproduceerd")
