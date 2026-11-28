"""Kijkt de gratis testblok-bestanden na voor Printables, Thingiverse en Cults3D (issue #395).

Gebruik: python3 controleer_testblok.py [map]   (standaard: de map van dit script). Nodig: pip install trimesh.
Per bestand (STL en 3MF): waterdicht, aantal losse delen, maat in mm, ligt op het bed (laagste punt z = 0 en
genoeg vlak contact), en hoeveel oppervlak overhangt (vlakken die meer dan 45 graden naar beneden wijzen en
niet op het bed liggen). STL en 3MF moeten dezelfde maat hebben.
"""
import sys
from pathlib import Path

import numpy as np
import trimesh

MAP = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent
VERWACHT = {"fit_test_block": 1, "fit_test_pins": 4}  # losse delen per bestand


def lees(pad):
    m = trimesh.load(pad, force="mesh")
    m.merge_vertices()
    return m


def overhang(m):
    """Oppervlak (mm2) dat meer dan 45 graden naar beneden wijst en niet op het bed ligt."""
    n = m.face_normals
    z = m.triangles_center[:, 2]
    naar_beneden = n[:, 2] < -np.cos(np.radians(45))
    los = z > 0.01
    return float(m.area_faces[naar_beneden & los].sum())


def bed(m):
    """Oppervlak (mm2) van vlakken die plat op z = 0 liggen."""
    n = m.face_normals
    z = m.triangles_center[:, 2]
    return float(m.area_faces[(n[:, 2] < -0.999) & (np.abs(z) < 0.01)].sum())


def main():
    fout = 0
    maten = {}
    for naam, delen in VERWACHT.items():
        for ext in ("stl", "3mf"):
            pad = MAP / f"{naam}.{ext}"
            if not pad.exists():
                print(f"FOUT {pad.name}: bestaat niet")
                fout += 1
                continue
            m = lees(pad)
            stukken = m.split(only_watertight=False)
            maat = m.extents.round(2).tolist()
            maten.setdefault(naam, []).append(maat)
            regels = [
                (m.is_watertight, f"waterdicht: {m.is_watertight}"),
                (all(s.is_watertight for s in stukken), "elk deel waterdicht"),
                (len(stukken) == delen, f"{len(stukken)} delen (verwacht {delen})"),
                (abs(m.bounds[0][2]) < 0.01, f"laagste punt z = {m.bounds[0][2]:.3f} mm"),
                (bed(m) > 20.0, f"op het bed: {bed(m):.0f} mm2 plat contact"),
                (overhang(m) < 1.0, f"overhang meer dan 45 graden: {overhang(m):.1f} mm2"),
                (m.volume > 0, f"volume {m.volume:.0f} mm3"),
            ]
            for ok, wat in regels:
                print(("GOED " if ok else "FOUT ") + f"{pad.name}: {wat}")
                fout += not ok
            print(f"     {pad.name}: maat {maat} mm, {len(m.faces)} driehoeken")
    for naam, lijst in maten.items():
        if len(lijst) == 2:
            ok = np.allclose(lijst[0], lijst[1], atol=0.01)
            print(("GOED " if ok else "FOUT ") + f"{naam}: STL en 3MF even groot")
            fout += not ok
    print("ALLES GOED" if not fout else f"{fout} FOUT")
    return 1 if fout else 0


if __name__ == "__main__":
    sys.exit(main())
