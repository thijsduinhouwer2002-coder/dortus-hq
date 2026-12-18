"""Interne proef op synthetische prisma's, geen wijziging van de add-on.
blender -b --factory-startup --python-exit-code 1 -P toets_randnormaal.py -- pad/naar/rig.py
Gebruik een vertrouwde checkout. Zie Blender help(BVHTree.find_nearest_range).
"""
import runpy
import sys
from pathlib import Path

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

hier = Path(__file__).resolve().parent
laad = runpy.run_path(str(hier / "toets_deel_met.py"))["laad"]
bron = Path(sys.argv[sys.argv.index("--") + 1])


class Rand:
    # Alleen het teken bij een gedeelde dichtstbijzijnde rand onderzoeken.
    @classmethod
    def FromPolygons(cls, punten, vlakken):
        obj = cls()
        obj.boom = BVHTree.FromPolygons(punten, vlakken)
        return obj

    def find_nearest(self, p):
        q, normaal, i, afstand = self.boom.find_nearest(p)
        if q is not None:
            eps = 1e-6
            buren = self.boom.find_nearest_range(p, afstand + eps)
            richtingen = {tuple(n) for plek, n, _, d in buren
                           if abs(d - afstand) <= eps and (plek - q).length <= eps}
            if len(richtingen) == 2:
                som = sum(map(Vector, sorted(richtingen)), Vector((0, 0, 0)))
                if som.length > eps:
                    normaal = som.normalized()
        return q, normaal, i, afstand


class TweeSchillen:
    # Controle met bekende indeling en twee gevulde prisma's. Geen algemene
    # oplossing voor holtes, verbonden kleding of willekeurige meshes.
    @classmethod
    def FromPolygons(cls, punten, vlakken):
        obj = cls()
        obj.bomen = [Rand.FromPolygons(punten, [v for v in vlakken if v[0] // 6 == groep])
                     for groep in (0, 1)]
        return obj

    def find_nearest(self, p):
        hits = [boom.find_nearest(p) for boom in self.bomen]
        return max(hits, key=lambda h: ((p - h[0]).dot(h[1]) < 0, h[3]))


def meet(kies, schuif, monsters):
    punten = [(x, y, z) for z in (-1, 1) for x, y in [(0, 0), (2, 0), (2, 1)]]
    vlakken = [(0, 2, 1), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)]
    punten += [(x + schuif, y, z) for x, y, z in punten]
    vlakken += [tuple(i + 6 for i in vlak) for vlak in vlakken]
    fout = [0] * len(monsters)
    for j in range(len(vlakken)):
        mesh = bpy.data.meshes.new("rand")
        mesh.from_pydata(punten, [], vlakken[j:] + vlakken[:j])
        ob = bpy.data.objects.new("prisma", mesh)
        bpy.context.collection.objects.link(ob)
        try:
            for i, (x, y) in enumerate(monsters):
                verwacht = any(0 < x - dx < 2 and 0 < y < (x - dx) / 2 for dx in (0, schuif))
                binnen = kies(bpy.context, [ob], Vector((x, y, 0))) is ob
                fout[i] += binnen != verwacht
        finally:
            bpy.data.objects.remove(ob, do_unlink=True)
            bpy.data.meshes.remove(mesh)
    return fout


for variant in ("basis", "rand", "aparte schillen"):
    kies = laad(bron)
    if variant == "rand":
        kies.__globals__["BVHTree"] = Rand
    elif variant == "aparte schillen":
        kies.__globals__["BVHTree"] = TweeSchillen
    los = meet(kies, -5, [(-.125, .125), (1, .25), (1, .75)])
    # Het eerste punt ligt in beide schillen. Het tweede in de eerste,
    # vlak buiten de schuine zijde van de tweede. Gewenst is de vereniging.
    overlap = meet(kies, .5, [(1, .125), (1, .26)])
    print("Fouten per tien vlakvolgordes", variant, los, overlap, flush=True)
    if variant == "rand" and any(los):
        raise AssertionError("Afzonderlijke prisma's fout")
    if variant == "aparte schillen" and any(los + overlap):
        raise AssertionError("Controle met bekende schillen fout")
