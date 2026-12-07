"""De snede van het kogelgewricht zonder Blender: boolean met manifold3d, zelfde vormen als Pro 1.2.16
(click_joints/gewricht.py `snij` en `snij_kogel`, click_joints/vormen.py). Uitkomst gelijk binnen 0,05 mm
(kern/tests/test_snede_pro.py, Blender 5.3 met de Manifold-solver).

Een mesh is hier een paar (punten n x 3, driehoeken m x 3). Het frame is een 4x4-matrix met de oorsprong op
het gewrichtspunt en Z langs de as (zoals vormen.frame_voor). De maten komen uit kern.kogel.maten (en
kern.kogel.zet_naad voor de bolnaad).

Nog niet hier: het omhulsel per lid (een_lid.py, alleen het lid wordt gesneden) en de pen.
"""
import math

import numpy as np

SEGMENTEN = 64  # zelfde als vormen.SEGMENTEN

# Zelfde draaiingen als vormen.py: polen van de bol dwars op de as, cilinder een halve stap gedraaid.
_DWARS = np.array([[1, 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, 0], [0, 0, 0, 1]], dtype=float)


def _draai_z(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, -s, 0, 0], [s, c, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]], dtype=float)


def _schuif(z):
    m = np.eye(4)
    m[2, 3] = z
    return m


_HALF = _draai_z(math.pi / SEGMENTEN)


def _m3d():
    import manifold3d  # pas hier, zodat de rest van de kern zonder manifold3d werkt
    return manifold3d


def naar_manifold(punten, vlakken):
    m3d = _m3d()
    mesh = m3d.Mesh(vert_properties=np.asarray(punten, dtype=np.float32),
                    tri_verts=np.asarray(vlakken, dtype=np.uint32))
    mesh.merge()
    uit = m3d.Manifold(mesh)
    if uit.status() != m3d.Error.NoError:
        raise ValueError(f"mesh is not closed: {uit.status()}")
    return uit


def uit_manifold(m):
    mesh = m.to_mesh()
    return np.asarray(mesh.vert_properties)[:, :3].astype(float), np.asarray(mesh.tri_verts).astype(np.int64)


def _plaats(punten, matrix):
    p = np.c_[punten, np.ones(len(punten))] @ matrix.T
    return p[:, :3]


def _vorm(punten, vlakken, matrix):
    return naar_manifold(_plaats(punten, matrix), vlakken)


def _bol_mesh(r, u=SEGMENTEN, v=SEGMENTEN // 2):
    """UV-bol als bmesh.ops.create_uvsphere: polen op +-Z, ringen op theta = pi i / v, lengte phi = 2 pi j / u."""
    pts = [(0.0, 0.0, r)]
    for i in range(1, v):
        t = math.pi * i / v
        for j in range(u):
            f = 2 * math.pi * j / u
            pts.append((r * math.sin(t) * math.cos(f), r * math.sin(t) * math.sin(f), r * math.cos(t)))
    pts.append((0.0, 0.0, -r))
    zuid = len(pts) - 1
    tris = []
    for j in range(u):
        tris.append((0, 1 + j, 1 + (j + 1) % u))
    for i in range(v - 2):
        a0, b0 = 1 + i * u, 1 + (i + 1) * u
        for j in range(u):
            j1 = (j + 1) % u
            tris.append((a0 + j, b0 + j, b0 + j1))
            tris.append((a0 + j, b0 + j1, a0 + j1))
    laatste = 1 + (v - 2) * u
    for j in range(u):
        tris.append((laatste + j, zuid, laatste + (j + 1) % u))
    return np.array(pts), np.array(tris)


def _kegel_mesh(r0, r1, hoogte, n=SEGMENTEN):
    """Afgeknotte kegel als bmesh.ops.create_cone met cap_ends: straal r0 onder (-h/2), r1 boven (+h/2)."""
    pts = []
    for j in range(n):
        f = 2 * math.pi * j / n
        pts.append((r0 * math.cos(f), r0 * math.sin(f), -hoogte / 2))
    for j in range(n):
        f = 2 * math.pi * j / n
        pts.append((r1 * math.cos(f), r1 * math.sin(f), hoogte / 2))
    pts += [(0.0, 0.0, -hoogte / 2), (0.0, 0.0, hoogte / 2)]
    mo, mb = 2 * n, 2 * n + 1
    tris = []
    for j in range(n):
        j1 = (j + 1) % n
        tris.append((j, j1, n + j1))
        tris.append((j, n + j1, n + j))
        tris.append((mo, j1, j))
        tris.append((mb, n + j, n + j1))
    return np.array(pts), np.array(tris)


def bol(r, z, frame):
    p, t = _bol_mesh(r)
    return _vorm(p, t, frame @ _schuif(z) @ _DWARS)


def kegel(r0, r1, z0, z1, frame):
    p, t = _kegel_mesh(r0, r1, z1 - z0)
    return _vorm(p, t, frame @ _schuif((z0 + z1) / 2) @ _HALF)


def cilinder(r, z0, z1, frame):
    return kegel(r, r, z0, z1, frame)


def doos(half, z0, z1, frame):
    p = np.array([(x, y, z) for x in (-half, half) for y in (-half, half) for z in (z0, z1)])
    m3d = _m3d()
    return m3d.Manifold.hull_points(_plaats(p, frame).astype(np.float32))


def frame_voor(punt, as_richting):
    """Frame met oorsprong op het punt en Z langs de as. De draaiing om de as kan afwijken van Blender
    (to_track_quat); voor gelijke uitkomst met Pro geef je Pro's frame mee."""
    z = np.asarray(as_richting, dtype=float)
    z = z / np.linalg.norm(z)
    hulp = np.array([0.0, 1.0, 0.0]) if abs(z[1]) < 0.9 else np.array([1.0, 0.0, 0.0])
    x = np.cross(hulp, z)
    x /= np.linalg.norm(x)
    y = np.cross(z, x)
    m = np.eye(4)
    m[:3, 0], m[:3, 1], m[:3, 2], m[:3, 3] = x, y, z, punt
    return m


def snij(werk, frame, maat, groot=None):
    """Deel A (onder het snijvlak, met kogel en nek) en deel B (erboven, zonder kom en klikopening) als
    manifold3d.Manifold. werk is een Manifold of een paar (punten, driehoeken). Met "naad_r" in maat de bolnaad
    (vorm v0.3, snij_kogel), anders de vlakke snede."""
    if not hasattr(werk, "to_mesh"):
        werk = naar_manifold(*werk)
    if groot is None:
        lo, hi = werk.bounding_box()[:3], werk.bounding_box()[3:]
        groot = max(np.subtract(hi, lo)) * 2 + 20 * maat["r"]
    s, r = maat["s"], maat["r"]
    if "naad_r" in maat:
        mz = maat["midden_z"]
        vlak = mz + maat["schuif"]
        boven = doos(groot, vlak, groot, frame)
        onder = doos(groot, -groot, vlak, frame)
        bol_a = bol(maat["naad_r"] + s / 2, mz, frame)
        bol_b = bol(maat["naad_r"] - s / 2, mz, frame)
        kogel = bol(r, mz, frame)
        nek = cilinder(maat["nek_r"], maat["onder_z"], mz, frame)
        kom = bol(r + s, mz, frame)
        tan = math.tan(math.radians(maat["trechter_graden"]))
        z_lip = mz - maat["lip_d"]
        z_top = z_lip + 0.25 * r
        z_bodem = mz - maat["naad_r"] - s - 0.5 * r
        trechter = kegel(maat["open_r"] + (z_lip - z_bodem) * tan, maat["open_r"] - 0.25 * r * tan,
                         z_bodem, z_top, frame)
        deel_a = werk - boven - bol_a + kogel + nek
        deel_b = werk - (onder - bol_b) - (kom + trechter)
        return deel_a, deel_b
    boven = doos(groot, maat["schuif"], groot, frame)
    onder = doos(groot, -groot, maat["schuif"], frame)
    kogel = bol(r, maat["midden_z"], frame)
    nek = cilinder(maat["nek_r"], maat["onder_z"], maat["midden_z"], frame)
    kom = bol(r + s, maat["midden_z"], frame)
    gat = cilinder(maat["open_r"], maat["onder_z"], maat["midden_z"], frame)
    deel_a = werk - boven + kogel + nek
    deel_b = werk - onder - (kom + gat)
    return deel_a, deel_b


def dicht(punten, vlakken):
    """Maakt een bijna gesloten mesh gesloten voor manifold3d: dubbele punten samen, gaten dicht (trimesh),
    normalen naar buiten. Lukt het niet, dan ValueError. Geen voxel-remesh zoals Make watertight in Pro:
    dunne stof zonder dikte (een rok) blijft hier open en geeft dus een fout."""
    import trimesh
    tm = trimesh.Trimesh(np.asarray(punten, dtype=float), np.asarray(vlakken), process=True)
    tm.merge_vertices()
    tm.update_faces(tm.nondegenerate_faces())
    tm.remove_unreferenced_vertices()
    if not tm.is_watertight:
        trimesh.repair.fill_holes(tm)
    trimesh.repair.fix_normals(tm)
    if not tm.is_watertight:
        raise ValueError("mesh could not be closed")
    return naar_manifold(tm.vertices, tm.faces)
