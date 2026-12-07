"""Gelijk aan Pro: de kogelsnede van de kern (kern/snede.py, manifold3d) tegen gewricht.snij van Pro (Blender,
Manifold-solver), op een staaf en op AvatarSample_D (CC0) op 300 mm (knie en elleboog). Per gewricht vlakke snede
en bolnaad. Beide delen gesloten, en elk punt op het oppervlak van de kern ligt binnen TOL_MM van het Pro-deel
en andersom (20.000 punten per kant).

Draait alleen met bpy en manifold3d (pip install bpy manifold3d trimesh rtree):
    CJ_AVATAR_D=<pad naar AvatarSample_D.vrm> python3 -m pytest -v -s kern/tests/test_snede_pro.py
Zonder CJ_AVATAR_D alleen de staaf.
"""
import os

import numpy as np
import pytest

bpy = pytest.importorskip("bpy")
pytest.importorskip("manifold3d")
trimesh = pytest.importorskip("trimesh")
from mathutils import Matrix, Vector  # noqa: E402

from kern import kogel, snede  # noqa: E402
from test_pro_gelijk import leeg, mod, pro, rig_avatar  # noqa: E402,F401

TOL_MM = 0.05
PUNTEN = 20000


def naar_np(ob):
    me = ob.data
    me.calc_loop_triangles()
    p = np.array([v.co[:] for v in me.vertices], dtype=float)
    t = np.array([lt.vertices[:] for lt in me.loop_triangles], dtype=np.int64)
    return p, t


def afstand(a, b):
    """Grootste afstand van PUNTEN punten op a tot het oppervlak van b."""
    q, _ = trimesh.sample.sample_surface(a, PUNTEN, seed=1)
    _, d, _ = trimesh.proximity.closest_point(b, q)
    return float(d.max())


def staaf():
    import bmesh
    leeg()
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=48, radius1=6, radius2=6, depth=60,
                          matrix=Matrix.Translation((0, 0, 30)))
    me = bpy.data.meshes.new("staaf")
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new("staaf", me)
    bpy.context.scene.collection.objects.link(ob)
    return ob, Vector((0.013, -0.021, 30.0)), Vector((0.05, 0.1, 1.0)), 6.0


def vergelijk(pro, werk, punt, as_r, straal, kogel_mm, naam):
    gw, vormen = mod("gewricht"), mod("vormen")
    frame = vormen.frame_voor(punt, as_r)
    p, t = naar_np(werk)
    werk_np = (np.array([werk.matrix_world @ Vector(v) for v in p]), t)
    uit = []
    for bolnaad in (False, True):
        maat = kogel.maten(kogel_mm, 0.2)
        if bolnaad:
            maat = kogel.zet_naad(maat, straal)
        hulp = bpy.data.collections.new("cj_hulp")
        bpy.context.scene.collection.children.link(hulp)
        pa, pb = gw.snij(hulp, werk, frame, dict(maat), "KOGEL", "MANIFOLD")
        ka, kb = snede.snij(werk_np, np.array(frame), maat)
        for deel, (pro_ob, kern_m) in (("A", (pa, ka)), ("B", (pb, kb))):
            tp = trimesh.Trimesh(*naar_np(pro_ob), process=True)
            tk = trimesh.Trimesh(*snede.uit_manifold(kern_m), process=True)
            assert tk.is_watertight, f"{naam} {deel}: kern niet gesloten"
            d1, d2 = afstand(tk, tp), afstand(tp, tk)
            regel = (f"[cj-snede] {naam} {'bolnaad' if bolnaad else 'vlak'} deel {deel}: kern->Pro {d1:.4f} mm, "
                     f"Pro->kern {d2:.4f} mm, volume kern {tk.volume:.1f} Pro {tp.volume:.1f} mm3, "
                     f"Pro gesloten {tp.is_watertight}")
            print(regel)
            uit.append(regel)
            assert d1 < TOL_MM and d2 < TOL_MM, regel
        gw.ruim_op(hulp)
    return uit


def test_staaf(pro):
    ob, punt, as_r, straal = staaf()
    vergelijk(pro, ob, punt, as_r, straal, 7.0, "staaf")


@pytest.mark.skipif(not os.path.exists(os.environ.get("CJ_AVATAR_D", "-")), reason="CJ_AVATAR_D ontbreekt")
def test_avatar_d(pro):
    arm, mesh = rig_avatar(os.environ["CJ_AVATAR_D"])
    mw = arm.matrix_world
    for bot, kogel_mm, straal in (("J_Bip_L_LowerLeg", 9.0, 12.0), ("J_Bip_R_LowerArm", 6.0, 8.0)):
        pb = arm.pose.bones[bot]
        punt = mw @ pb.head
        as_r = (mw @ pb.tail) - punt
        vergelijk(pro, mesh, punt, as_r, straal, kogel_mm, f"avatar_d {bot}")
