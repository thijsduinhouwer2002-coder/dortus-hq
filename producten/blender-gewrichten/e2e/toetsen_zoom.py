"""Toets #1071: een jurk zonder dikte met een vrije zoom krijgt dikte vóór de remesh (betaald/naden.zomen_dik).

Op AvatarSample_E en F (300 mm) is de jurk één open kegel stof. holes_fill gaf de zoom een deksel en de voxel remesh
maakte er een zaagrand en kamtanden van (GEZIEN 7 dec, proeven/1071-zoom/). Nu krijgt een eiland met een vrij
hangende open rand eerst dikte.

Eisen (alles zonder VRM, een paar seconden):
(a) lijf (dichte cilinder) plus jurk (open kegel, boven tegen het lijf, zoom 25 mm van het lijf): zomen_dik geeft 1,
    na dicht_gaten geen open rand meer en geen deksel over de zoom (geen vlak binnen de zoomring);
(b) een open buis die met beide uiteinden tegen het lijf ligt (een mouw zonder vrije rand, een hals): zomen_dik
    geeft 0 en holes_fill dicht hem zoals altijd;
(c) een gesloten mesh blijft precies zoals hij was (0);
(d) een open zwaardkling met een scherpe punt krijgt dikte zonder spriet: geen punt verder van het blad dan de dikte
    (samoerai 31 dec: de punt schoot 42 mm weg).
Gebruik: blender -b --factory-startup --python e2e/toetsen_zoom.py -- <betaalde zip>
"""
import math
import sys

import bmesh
import bpy
from mathutils import Vector

FOUT = []


def eis(ok, tekst):
    print(("OK   " if ok else "FOUT ") + tekst)
    if not ok:
        FOUT.append(tekst)


def lijf(bm):
    bmesh.ops.create_cone(bm, cap_ends=True, segments=32, radius1=15, radius2=15, depth=120)


def kegel(bm, r_boven, r_onder, z_boven, z_onder, n=32, ringen=6):
    """Open kegel (geen deksels), van z_boven naar z_onder."""
    rijen = []
    for j in range(ringen + 1):
        t = j / ringen
        r, z = r_boven + (r_onder - r_boven) * t, z_boven + (z_onder - z_boven) * t
        rijen.append([bm.verts.new((r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n), z))
                      for i in range(n)])
    for a, b in zip(rijen, rijen[1:]):
        for i in range(n):
            bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))


def main():
    zip_pad = sys.argv[sys.argv.index("--") + 1]
    bpy.ops.extensions.package_install_files(filepath=zip_pad, repo="user_default", enable_on_install=True)
    naden = [m for k, m in sys.modules.items() if k.endswith(".betaald.naden")][0]

    # (a) jurk met vrije zoom
    bm = bmesh.new()
    lijf(bm)
    kegel(bm, 15.2, 40.0, 20.0, -30.0)
    n = naden.zomen_dik(bm)
    eis(n == 1, f"(a) jurk met vrije zoom krijgt dikte: {n} eiland(en)")
    naden.dicht_gaten(bm)
    open_ = sum(1 for e in bm.edges if e.is_boundary)
    eis(open_ == 0, f"(a) na dicht_gaten geen open rand: {open_}")
    deksel = sum(1 for f in bm.faces if abs(f.calc_center_median().z + 30.0) < 1.0
                 and f.calc_center_median().xy.length < 35.0)
    eis(deksel == 0, f"(a) geen deksel over de zoom: {deksel} vlakken binnen de zoom")
    bm.free()

    # (b) buis met beide uiteinden tegen het lijf
    bm = bmesh.new()
    lijf(bm)
    kegel(bm, 15.1, 15.1, 40.0, -40.0)
    n = naden.zomen_dik(bm)
    eis(n == 0, f"(b) buis tegen het lijf krijgt geen dikte: {n}")
    bm.free()

    # (c) gesloten
    bm = bmesh.new()
    lijf(bm)
    eis(naden.zomen_dik(bm) == 0, "(c) gesloten mesh blijft gelijk")
    bm.free()

    # (d) kling: twee platte kanten die in een snede samenkomen, open aan de rug, spits aan de punt
    from mathutils.bvhtree import BVHTree
    bm = bmesh.new()
    lijf(bm)
    rijen = []
    for j in range(12):
        b, z = 6.0 * (1 - j / 11) ** 0.5 + 0.02, 10.0 * j
        rijen.append([bm.verts.new((60 + x * b, y * b, z)) for x, y in ((0, 0.04), (1, 0), (0, -0.04))])
    kling = [bm.faces.new((a[i], a[i + 1], b[i + 1], b[i])) for a, b in zip(rijen, rijen[1:]) for i in (0, 1)]
    top = bm.verts.new((60.5, 0, 110.4))
    kling += [bm.faces.new((rijen[-1][i], rijen[-1][i + 1], top)) for i in (0, 1)]
    bm.normal_update()
    boom = BVHTree.FromBMesh(bm)
    co = [v.co for v in bm.verts]
    dikte = naden.ZOOM_DIK * max(max(c[i] for c in co) - min(c[i] for c in co) for i in range(3))
    n = naden.zomen_dik(bm)
    ver = max(boom.find_nearest(v.co)[3] for v in bm.verts)
    eis(n == 1 and ver <= dikte * 1.01, f"(d) kling met scherpe punt: {n} eiland, {ver:.2f} mm van het blad (dikte {dikte:.2f})")
    bm.free()

    print(f"[toetsen_zoom] KLAAR {len(FOUT)} FOUT")
    if FOUT:
        sys.exit(1)


main()
