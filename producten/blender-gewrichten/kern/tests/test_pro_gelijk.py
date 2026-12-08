"""Gelijk aan Pro: de kern geeft dezelfde uitkomst als de Blender-code van Pro (click_joints, zelfde bron als 1.2.16)
op drie rigs: de VRoid-avatar AvatarSample_D (CC0) op 300 mm, de Rigify-metarig (Human) met buizen, en een
eenvoudige rig met benen (Limit Rotation op de linkerknie). Per gewricht: herkenning, eindstop uit de rig,
spiegelen, assenkruis (cursor_matrix, beide buigkanten), scheef bot, voorkant uit de voeten, buig_naar; maten van
het scharnier (stand 90, 115, 135) en van de kogel (Auto-diameter, drie hoekstanden) op de echte mesh, met de BVH
van Blender als `huid`.

Draait alleen met bpy (pip install bpy, Blender 5.3; of Blender zelf). Zonder bpy: overgeslagen.
    CJ_AVATAR_D=<pad naar AvatarSample_D.vrm> python3 -m pytest -v kern/tests
Zonder CJ_AVATAR_D vervalt alleen de avatar.
"""
import importlib
import math
import os
import subprocess
import types

import numpy as np
import pytest

bpy = pytest.importorskip("bpy")
from mathutils import Matrix, Vector  # noqa: E402
from mathutils.bvhtree import BVHTree  # noqa: E402

from kern import botten, kogel, scharnier  # noqa: E402

HIER = os.path.dirname(os.path.abspath(__file__))
PRODUCT = os.path.normpath(os.path.join(HIER, "..", ".."))
TOL = 2e-3   # mm; Blender rekent in float32, de kern in float64
REL = 2e-4


class BvhHuid:
    """De `huid` van de kern op een BVH-tree van Blender (zoals de add-on hem straks geeft)."""

    def __init__(self, bvh):
        self.bvh = bvh

    def ray_cast(self, o, d):
        hit = self.bvh.ray_cast(Vector(tuple(o)), Vector(tuple(d)))
        return None if hit[0] is None else hit[3]

    def buiten(self, q):
        q = Vector(tuple(q))
        loc, nor, _i, _d = self.bvh.find_nearest(q)
        return loc is not None and (q - loc).dot(nor) > 0.0


def mod(naam):
    return importlib.import_module(f"bl_ext.user_default.click_joints.{naam}")


def gelijk(a, b, wat):
    if a is None or b is None:
        assert a is None and b is None, f"{wat}: {a} tegen {b}"
        return
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    assert a.shape == b.shape, f"{wat}: vorm {a.shape} tegen {b.shape}"
    assert np.allclose(a, b, atol=TOL, rtol=REL), f"{wat}: kern {a} tegen Pro {b}"


def gelijk_dict(k, p, wat):
    assert set(k) == set(p), f"{wat}: sleutels {sorted(k)} tegen {sorted(p)}"
    for s in p:
        gelijk(k[s], p[s], f"{wat} {s}")


@pytest.fixture(scope="module")
def pro():
    zip_pad = subprocess.run(["bash", os.path.join(PRODUCT, "e2e", "maak_zip.sh"), "betaald"], check=True,
                             capture_output=True, text=True).stdout.strip().splitlines()[-1]
    bpy.ops.extensions.package_install_files(filepath=zip_pad, repo="user_default", enable_on_install=True)
    return {"rig": mod("betaald.rig"), "vorm": mod("betaald.scharnier_vorm"), "maat": mod("maat"),
            "passing": mod("passing")}


def leeg():
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    us = bpy.context.scene.unit_settings
    us.system, us.scale_length, us.length_unit = "METRIC", 0.001, "MILLIMETERS"


def remesh(bm, naam, voxel):
    me = bpy.data.meshes.new(naam + "_bron")
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(naam + "_bron", me)
    bpy.context.scene.collection.objects.link(ob)
    r = ob.modifiers.new("vox", "REMESH")
    r.mode, r.voxel_size = "VOXEL", voxel
    dg = bpy.context.evaluated_depsgraph_get()
    me2 = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    bpy.data.objects.remove(ob)
    uit = bpy.data.objects.new(naam, me2)
    bpy.context.scene.collection.objects.link(uit)
    return uit


def rig_benen():
    """Gewone rig met benen (zelfde als e2e/toetsen_rig.py): thigh/shin, Limit Rotation 0 tot 120 op shin.L."""
    import bmesh
    leeg()
    bm = bmesh.new()
    for x in (-9.0, 9.0):
        bmesh.ops.create_cone(bm, cap_ends=True, segments=32, radius1=7, radius2=7, depth=60,
                              matrix=Matrix.Translation((x, 0, 30)))
        bmesh.ops.create_cube(bm, size=1, matrix=Matrix.Translation((x, -4, 2)) @ Matrix.Diagonal((11, 16, 4, 1)))
    bmesh.ops.create_cube(bm, size=1, matrix=Matrix.Translation((0, 0, 75)) @ Matrix.Diagonal((34, 16, 34, 1)))
    mesh = remesh(bm, "pop", 0.5)
    data = bpy.data.armatures.new("rig")
    arm = bpy.data.objects.new("rig", data)
    bpy.context.scene.collection.objects.link(arm)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode="EDIT")
    for kant, x in (("L", -9.0), ("R", 9.0)):
        dij = data.edit_bones.new(f"thigh.{kant}")
        dij.head, dij.tail = (x + 0.031, 0.137, 58.07), (x + 0.031, 0.137, 30.071)
        scheen = data.edit_bones.new(f"shin.{kant}")
        scheen.head, scheen.tail = (x + 0.031, 0.137, 30.071), (x + 0.031, 0.137, 6.0)
        scheen.parent = dij
    bpy.ops.object.mode_set(mode="OBJECT")
    c = arm.pose.bones["shin.L"].constraints.new("LIMIT_ROTATION")
    c.use_limit_x, c.min_x, c.max_x, c.owner_space = True, 0.0, math.radians(120), "LOCAL"
    return arm, mesh


def rig_rigify():
    """Rigify-metarig (Human) 100 keer geschaald, buizen om de hoofdbotten (zoals e2e/proef_rigify.py)."""
    import addon_utils
    import bmesh
    leeg()
    addon_utils.enable("rigify", default_set=True)
    bpy.ops.object.armature_human_metarig_add()
    arm = bpy.context.active_object
    arm.scale = (100, 100, 100)
    bpy.ops.object.transform_apply(scale=True)
    dik = {"thigh": 7, "shin": 6, "upper_arm": 6.5, "forearm": 6, "spine": 16, "spine.001": 16, "spine.002": 17,
           "spine.003": 17, "spine.004": 5, "spine.005": 5, "spine.006": 10, "foot": 5, "hand": 4, "shoulder": 7}
    bm = bmesh.new()
    for b in arm.data.bones:
        k = b.name.split(".L")[0].split(".R")[0]
        r = dik.get(k) or dik.get(b.name)
        if not r:
            continue
        h, t = arm.matrix_world @ b.head_local, arm.matrix_world @ b.tail_local
        d = t - h
        rot = d.to_track_quat("Z", "Y").to_matrix().to_4x4()
        bmesh.ops.create_cone(bm, cap_ends=True, segments=24, radius1=r, radius2=r, depth=d.length + r,
                              matrix=Matrix.Translation((h + t) / 2) @ rot)
        bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=8, radius=r, matrix=Matrix.Translation(t))
    mesh = remesh(bm, "held", 0.8)
    bpy.context.view_layer.objects.active = arm
    return arm, mesh


def rig_avatar(pad, botrichting="TEMPERANCE"):
    """AvatarSample_D zoals een klant hem binnenhaalt (glTF, Bone Dir Temperance), zonder haar, op 300 mm. Met
    botrichting "BLENDER" wijst elk bot omhoog (het gewone importeren): dan staan de armbotten scheef (1.2.13)."""
    import bmesh
    leeg()
    bpy.ops.import_scene.gltf(filepath=pad, bone_heuristic=botrichting)
    for o in list(bpy.context.scene.objects):
        if o.name.startswith(("Icosphere", "Hair")):
            bpy.data.objects.remove(o)
    arm = next(o for o in bpy.context.scene.objects if o.type == "ARMATURE")
    body = bpy.data.objects["Body"]
    arm.scale = arm.scale * (300.0 / body.dimensions.z)
    bpy.context.view_layer.update()
    for o in bpy.context.scene.objects:
        o.select_set(True)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    # Eén mesh in wereldcoördinaten, zonder de armature-vervorming (rustpose = pose bij import).
    bm = bmesh.new()
    dg = bpy.context.evaluated_depsgraph_get()
    for o in bpy.context.scene.objects:
        if o.type == "MESH":
            me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
            me.transform(o.matrix_world)
            bm.from_mesh(me)
            bpy.data.meshes.remove(me)
    mesh = remesh(bm, "avatar", 0.6)
    return arm, mesh


def rigs():
    uit = [("benen", rig_benen), ("rigify", rig_rigify)]
    pad = os.environ.get("CJ_AVATAR_D")
    if pad and os.path.exists(pad):
        uit.insert(0, ("avatar_d_omhoog", lambda: rig_avatar(pad, "BLENDER")))
        uit.insert(0, ("avatar_d", lambda: rig_avatar(pad)))
    return uit


def bot_gegevens(arm, pb):
    mw = arm.matrix_world
    return np.array(mw @ pb.matrix), [np.array(mw @ k.head) for k in pb.children]


def vergelijk_rig(pro, arm, mesh, naam):
    rig, vorm, maat, passing = pro["rig"], pro["vorm"], pro["maat"], pro["passing"]
    regels = []
    for meer in (False, True):
        k, p = botten.gewrichten([b.name for b in arm.data.bones], meer), rig.gewrichten(arm, meer)
        assert k == p, f"{naam}: gewrichten {k} tegen {p}"
    lijst = rig.gewrichten(arm, True)
    assert lijst, f"{naam}: geen gewrichten herkend"
    # voorkant uit de voeten
    voet_r = []
    for botnaam, sleutel, _n in lijst:
        pb = arm.pose.bones[botnaam]
        if sleutel == "KNEE":
            for voet in pb.children:
                m, kk = bot_gegevens(arm, voet)
                voet_r.append(botten.naar_kind(m[:3, 3], kk))
    gelijk(botten.figuur_voor(voet_r), rig.figuur_voor(arm, lijst), f"{naam} figuur_voor")
    assert botten.heeft_voeten(voet_r) == rig.heeft_voeten(arm, lijst)
    voor = rig.figuur_voor(arm, lijst)
    stops = {}
    me = mesh.data
    bvh = BVHTree.FromPolygons([v.co.copy() for v in me.vertices], [p.vertices[:] for p in me.polygons])
    huid = BvhHuid(bvh)
    for botnaam, sleutel, gnaam in lijst:
        pb = arm.pose.bones[botnaam]
        m, kk = bot_gegevens(arm, pb)
        gelijk(botten.naar_kind(m[:3, 3], kk), rig.naar_kind(arm, pb), f"{naam} {gnaam} naar_kind")
        assert botten.is_scheef(m, kk) == rig.is_scheef(arm, pb), f"{naam} {gnaam} is_scheef"
        grens = rig.grens_x(pb)
        stops[gnaam] = botten.eindstop(grens)
        assert stops[gnaam] == rig.eindstop(grens)
        lengte = pb.length
        for kant in (1, -1):
            km, pm = botten.cursor_matrix(m, kk, kant), rig.cursor_matrix(arm, pb, kant)
            gelijk(km, np.array(pm), f"{naam} {gnaam} cursor_matrix {kant}")
            km, pm = botten.cursor_matrix(m, kk, kant, True), rig.cursor_matrix(arm, pb, kant, omgekeerd=True)
            gelijk(km, np.array(pm), f"{naam} {gnaam} cursor_matrix {kant} kogel")
            km, pm = botten.cursor_matrix(m, kk, kant, True, True), rig.cursor_matrix(arm, pb, kant, True, True)
            gelijk(km, np.array(pm), f"{naam} {gnaam} cursor_matrix {kant} kogel precies")
            gelijk(botten.buig_naar(km, np.array(voor)), np.array(rig.buig_naar(pm, voor)), f"{naam} {gnaam} buig_naar")
        frame0 = rig.cursor_matrix(arm, pb, 1)
        lid = frame0.col[2].to_3d()
        n_sch = n_kog = 0
        for f in (0.0, 0.1, 0.2, 0.3):
            frame = frame0.copy()
            frame.col[3][:3] = frame0.to_translation() + lid * (f * lengte)
            fk = np.array(frame)
            for stand in vorm.STANDEN:
                km_, kr = scharnier.maten(huid, fk, 0.2, stand, 1.0)
                pm_, pr = vorm.maten(bvh, frame, 0.2, stand, 1.0)
                assert kr == pr, f"{naam} {gnaam} f{f} stand {stand}: reden {kr!r} tegen {pr!r}"
                if pm_ is None:
                    continue
                gelijk_dict(km_, pm_, f"{naam} {gnaam} f{f} scharnier {stand}")
                n_sch += 1
                pm_["lip"], km_["lip"] = pm_["r_lip"], km_["r_lip"]
                gelijk(scharnier.reik(km_), vorm.reik(pm_), "reik")
                gelijk(scharnier.snede_reik(km_), vorm.snede_reik(pm_), "snede_reik")
                for z in "AB":
                    gelijk(scharnier.snede_reik_kant(km_, z), vorm.snede_reik_kant(pm_, z), f"snede_reik_kant {z}")
                gelijk(scharnier.stop_graden(km_["alfa"], km_["theta_s"]),
                       vorm.stop_graden(pm_["alfa"], pm_["theta_s"]), "stop_graden")
                g = 3 * pm_["wy"]
                gelijk(scharnier.onder_b(km_, g), vorm.onder_b(pm_, g), "onder_b")
                gelijk(scharnier.boven_a(km_, g), vorm.boven_a(pm_, g), "boven_a")
                gelijk(scharnier.afschuin(km_, g), vorm.afschuin(pm_, g), "afschuin")
                if stand == 115:
                    regels.append(f"{gnaam} f{f}: scharnier 115 stop {scharnier.stop_graden(km_['alfa'], km_['theta_s']):.2f}"
                                  f" (Pro {vorm.stop_graden(pm_['alfa'], pm_['theta_s']):.2f}), reik"
                                  f" {scharnier.snede_reik(km_):.2f} mm (Pro {vorm.snede_reik(pm_):.2f})")
            breedte = passing.smalste_breedte(bvh, frame)
            if breedte is None:
                continue
            d = kogel.auto_diameter(breedte)
            assert d == passing.auto_diameter(breedte)
            for hoek in kogel.HOEKEN:
                inst = types.SimpleNamespace(kogel_mm=d, speling_mm=0.2, soort="KOGEL")
                pk, kk_ = maat.maten(inst, 1.0, hoek=hoek), kogel.maten(d, 0.2, 1.0, "KOGEL", hoek)
                gelijk_dict(kk_, pk, f"{naam} {gnaam} f{f} kogel {hoek}")
                gelijk(kogel.bodem(kk_), passing.bodem(pk), "bodem")
                tan_a = math.tan(math.radians(pk["trechter_graden"]))
                gelijk(kogel.trechter_eind(pk["open_r"], pk["lip_d"], tan_a, 3 * pk["r"]),
                       passing.trechter_eind(pk["open_r"], pk["lip_d"], tan_a, 3 * pk["r"]), "trechter_eind")
                n_kog += 1
            if f == 0.1:
                regels.append(f"{gnaam} f{f}: kogel Auto {d} mm, nek {kk_['nek_r']:.3f} (Pro {pk['nek_r']:.3f}),"
                              f" grens {kk_['grens_graden']:.2f} graden")
        regels.append(f"{gnaam}: {n_sch} scharniermaten en {n_kog} kogelmaten gelijk, eindstop {stops[gnaam]}"
                      f"{', scheef bot' if botten.is_scheef(m, kk) else ''}")
    k_sp = botten.spiegel_stops(stops)
    assert k_sp == rig.spiegel_stops(stops)
    return regels


@pytest.mark.parametrize("naam,maak", rigs(), ids=[r[0] for r in rigs()])
def test_gelijk_aan_pro(pro, naam, maak):
    arm, mesh = maak()
    regels = vergelijk_rig(pro, arm, mesh, naam)
    print(f"\n[{naam}] {len(regels)} regels")
    for r in regels:
        print(f"  {r}")
