"""Meet een gedownloade STL na, los van de tests in src/check.

pip install trimesh numpy scipy python-fcl rtree networkx manifold3d
python3 stl.py [--ruimte 0.25] [--los N] bestand.stl ...
--los: hoeveel losse delen er horen te zijn.
"""
import argparse
import sys

import fcl
import manifold3d
import numpy as np
import trimesh


def lees(pad):
    ruw = trimesh.load(pad, process=False)
    mesh = trimesh.Trimesh(ruw.vertices, ruw.faces, process=False)
    mesh.merge_vertices(digits_vertex=5)
    return mesh


def botser(mesh):
    model = fcl.BVHModel()
    model.beginModel(len(mesh.vertices), len(mesh.faces))
    model.addSubModel(mesh.vertices, mesh.faces)
    model.endModel()
    return fcl.CollisionObject(model, fcl.Transform())


def afstand(a, b):
    if fcl.collide(a, b, fcl.CollisionRequest(), fcl.CollisionResult()):
        return 0.0
    return fcl.distance(a, b, fcl.DistanceRequest(), fcl.DistanceResult())


def keur(pad, ruimte, los):
    fouten = []
    mesh = lees(pad)
    delen = list(mesh.split(only_watertight=False))
    if not np.isfinite(mesh.vertices).all():
        fouten.append("onbruikbare getallen")
    plat = int((mesh.area_faces < 1e-9).sum())
    if plat:
        fouten.append(f"{plat} driehoeken zonder oppervlak")
    for i, d in enumerate(delen):
        if not d.is_watertight:
            fouten.append(f"deel {i} is niet dicht")
        elif not d.is_winding_consistent:
            fouten.append(f"deel {i} heeft driehoeken die verkeerd om staan")
        elif d.volume <= 0:
            fouten.append(f"deel {i} staat binnenstebuiten of is een holte")
        else:
            m = manifold3d.Manifold(manifold3d.Mesh(d.vertices.astype("f4"), d.faces.astype("u4")))
            if m.status() != manifold3d.Error.NoError:
                fouten.append(f"deel {i}: {m.status()}")
        if d.bounds[0][2] > 0.05:
            fouten.append(f"deel {i} zweeft {d.bounds[0][2]:.2f} mm boven het bed bij {np.round(d.centroid, 1)}")
    if los is not None and los != len(delen):
        fouten.append(f"{len(delen)} losse delen, verwacht {los}")

    objecten = [botser(d) for d in delen]
    kleinst, waar, raak = np.inf, None, []
    for i in range(len(delen)):
        for j in range(i + 1, len(delen)):
            gat = np.maximum(delen[i].bounds[0] - delen[j].bounds[1], delen[j].bounds[0] - delen[i].bounds[1])
            if gat.max() > 2:
                continue
            d = afstand(objecten[i], objecten[j])
            if d > 0:
                for x, y in ((i, j), (j, i)):
                    if delen[y].is_watertight and delen[y].contains(delen[x].vertices[:1])[0]:
                        d = 0.0
            if d < ruimte - 0.001:
                raak.append((i, j, d))
            if d < kleinst:
                kleinst, waar = d, (i, j)
    if raak:
        slecht = min(raak, key=lambda r: r[2])
        midden = np.round((delen[slecht[0]].centroid + delen[slecht[1]].centroid) / 2, 1)
        fouten.append(f"{len(raak)} paren met minder dan {ruimte} mm ruimte, kleinste {slecht[2]:.3f} mm bij {midden}")

    maat = " x ".join(f"{v:.1f}" for v in mesh.extents)
    print(f"{'FOUT' if fouten else 'goed'}  {pad}: {len(delen)} delen, {len(mesh.faces)} driehoeken, {maat} mm, "
          f"onderkant {mesh.bounds[0][2]:.2f}, kleinste ruimte {kleinst:.3f} mm {waar}")
    for f in fouten[:12]:
        print("      -", f)
    if len(fouten) > 12:
        print(f"      - en nog {len(fouten) - 12}")
    return not fouten


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("bestanden", nargs="+")
    p.add_argument("--ruimte", type=float, default=0.25)
    p.add_argument("--los", type=int)
    a = p.parse_args()
    sys.exit(0 if all([keur(b, a.ruimte, a.los) for b in a.bestanden]) else 1)
