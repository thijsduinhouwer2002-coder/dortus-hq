"""Toets beeldjes-modus (Make figurine, opschaalplan 7 dec).

(a) Rekentoets voet_maat: voet om de voetafdruk, minstens MIN_STRAAL, en groter als het zwaartepunt buiten valt.
(b) Echte VRoid-avatar AvatarSample_D (CC0), MET haar, 200 mm, linkerarm omhoog en rechterknie gebogen in pose.
    Make figurine eist: één gesloten mesh, voet onderaan (plat vlak), magneetgat van onderen (straal van onder raakt
    pas op gatdiepte de huid), STL geschreven, origineel verborgen maar heel, pose zit erin (hand boven het hoofd).
(c) Zonder rig: een gesculpt beeldje (twee bollen schuin) krijgt ook een voet.
(d) Lotte #1112: de STL zelf zoals een slicer hem leest (punten op dezelfde plek samen): elke rand precies 2 vlakken,
    één deel. En haar heel: minstens HAAR_BINNEN van de punten van het VRoid-haar ligt binnen 1 mm van het beeldje,
    geen punt verder dan HAAR_MAX (eerste versie met voxel 0,5 mm: 89,3% en 4,6 mm, gerafelde pony; GEZIEN 7 dec).
Gebruik: blender -b --factory-startup --python e2e/toetsen_beeldje.py -- <betaalde zip> <AvatarSample_D.vrm>
"""
import importlib
import math
import os
import sys

import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

FOUT = []
HAAR_BINNEN = 0.93
HAAR_MAX = 3.5


def log(t):
    print(f"[cj-beeldje] {t}", flush=True)


def check(ok, t):
    log(("OK   " if ok else "FOUT ") + t)
    if not ok:
        FOUT.append(t)


def mod(naam):
    return importlib.import_module(f"bl_ext.user_default.click_joints.{naam}")


def mm_scene():
    us = bpy.context.scene.unit_settings
    us.system, us.scale_length, us.length_unit = "METRIC", 0.001, "MILLIMETERS"


def reken():
    b = mod("betaald.beeldje")
    co = np.array([[0, 0, 0], [10, 0, 0], [5, 3, 0], [5, 0, 100]], dtype=float)
    m, r, _ = b.voet_maat(co, 1.0)
    check(abs(m[0] - 5) < 1e-6 and r >= b.MIN_STRAAL_MM, f"reken: midden op de voeten, straal {r:.1f} >= min")
    scheef = np.vstack([co, np.tile([60.0, 0, 50], (40, 1))])  # zwaar uitstekend deel: valt om zonder grotere voet
    m2, r2, z2 = b.voet_maat(scheef, 1.0)
    check(np.linalg.norm(z2 - m2) + b.MARGE_MM <= r2 + 1e-6, f"reken: zwaartepunt binnen de voet (straal {r2:.1f})")


def stl_zoals_slicer(pad):
    """(vlakken, foute randen, delen) van een binaire STL, los van Blender: punten op dezelfde plek zijn één punt."""
    d = np.fromfile(pad, dtype=np.uint8)[84:]
    rec = np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")])
    v = np.frombuffer(d.tobytes(), dtype=rec)["v"].reshape(-1, 3)
    uniek, terug = np.unique(v, axis=0, return_inverse=True)
    f = terug.reshape(-1, 3)
    f = f[(f[:, 0] != f[:, 1]) & (f[:, 1] != f[:, 2]) & (f[:, 0] != f[:, 2])]
    e = np.sort(np.vstack([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]), axis=1)
    ue, n = np.unique(e, axis=0, return_counts=True)
    ouder = np.arange(len(uniek))
    veranderd = True
    while veranderd:  # labels doorgeven langs randen tot ze stil staan (sneller dan een lus per rand in Python)
        a, b = ouder[ue[:, 0]], ouder[ue[:, 1]]
        m = np.minimum(a, b)
        nieuw = ouder.copy()
        np.minimum.at(nieuw, ue[:, 0], m)
        np.minimum.at(nieuw, ue[:, 1], m)
        nieuw = nieuw[nieuw]
        veranderd = not np.array_equal(nieuw, ouder)
        ouder = nieuw
    return len(f), int(np.sum(n != 2)), len(np.unique(ouder[np.unique(f)]))


def haar_heel(ob, haar):
    """(deel binnen 1 mm, verste afstand) van de haarpunten (wereld, mm) tot het beeldje."""
    bvh = bvh_van(ob)
    d = np.array([bvh.find_nearest(p)[3] for p in haar])
    return float(np.mean(d < 1.0)), float(d.max())


def zet_selectie(ob):
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob


def bvh_van(ob):
    dg = bpy.context.evaluated_depsgraph_get()
    return BVHTree.FromObject(ob, dg)


def keur_beeldje(ob, naam):
    ges = mod("gesloten")
    ok, slecht = ges.is_gesloten(ob)
    check(ok, f"{naam}: één gesloten mesh ({slecht} foute randen, {len(ob.data.polygons)} vlakken)")
    co = np.array([v.co for v in ob.data.vertices])
    zmin = co[:, 2].min()
    voet_d = ob["cj_voet_mm"]
    onder = co[co[:, 2] < zmin + 0.01]
    breed = onder[:, :2].max(axis=0) - onder[:, :2].min(axis=0)
    check(len(onder) > 20 and breed.min() > voet_d * 0.95,
          f"{naam}: platte voet onderaan, {breed[0]:.1f} x {breed[1]:.1f} mm (voet {voet_d} mm)")
    midden = (onder[:, :2].max(axis=0) + onder[:, :2].min(axis=0)) / 2
    bvh = bvh_van(ob)
    if ob["cj_magneet_mm"] > 0:
        raak = bvh.ray_cast(Vector((midden[0], midden[1], zmin - 1)), Vector((0, 0, 1)))[0]
        diep = (raak.z - zmin) if raak else None
        check(diep is not None and 3.0 < diep < 3.6, f"{naam}: magneetgat van onderen, {diep and round(diep, 2)} mm diep")
        uit = ob["cj_magneet_mm"] / 2 + 1.5
        rand = bvh.ray_cast(Vector((midden[0] + uit, midden[1], zmin - 1)), Vector((0, 0, 1)))[0]
        check(rand is not None and rand.z - zmin < 1.1, f"{naam}: buiten het gat ({uit} mm uit het midden) dicht")
    pad = ob.get("cj_stl")
    check(pad and os.path.isfile(pad) and os.path.getsize(pad) > 10000, f"{naam}: STL geschreven ({pad})")
    if pad and os.path.isfile(pad):
        vl, slecht, delen = stl_zoals_slicer(pad)
        check(slecht == 0 and delen == 1, f"{naam}: STL zoals een slicer hem leest: {vl} vlakken, {slecht} randen "
              f"zonder precies 2 vlakken, {delen} deel/delen (genus {ob.get('cj_genus')})")
    return co


def avatar(vrm):
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    mm_scene()
    bpy.ops.import_scene.gltf(filepath=vrm, bone_heuristic="TEMPERANCE")
    for o in list(bpy.context.scene.objects):
        if o.name.startswith("Icosphere"):
            bpy.data.objects.remove(o)
    rig = next(o for o in bpy.context.scene.objects if o.type == "ARMATURE")
    body = bpy.data.objects["Body"]
    rig.scale = rig.scale * (200.0 / body.dimensions.z)
    bpy.context.view_layer.update()
    for o in bpy.context.scene.objects:
        o.select_set(True)
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    # Pose: linkerarm omhoog, rechterknie gebogen (zoals een koper zijn avatar neerzet)
    pb = rig.pose.bones
    arm = next(b for b in pb if "UpperArm" in b.name and ("_L_" in b.name or b.name.endswith("_L")))
    knie = next(b for b in pb if "LowerLeg" in b.name and ("_R_" in b.name or b.name.endswith("_R")))
    arm.rotation_mode = knie.rotation_mode = "XYZ"
    hoofd_z = max((rig.matrix_world @ b.head).z for b in pb if "Head" in b.name)
    hand = next(b for b in pb if "Hand" in b.name and ("_L_" in b.name or b.name.endswith("_L")))
    beste = None
    for as_ in range(3):  # de as van de bot hangt af van de import: kies de draai die de hand het hoogst zet
        for hoek in (-100, 100):
            e = [0.0, 0.0, 0.0]
            e[as_] = math.radians(hoek)
            arm.rotation_euler = e
            bpy.context.view_layer.update()
            z = (rig.matrix_world @ hand.head).z
            if beste is None or z > beste[0]:
                beste = (z, tuple(e))
    arm.rotation_euler = beste[1]
    knie.rotation_euler = (math.radians(40), 0, 0)
    bpy.context.view_layer.update()
    hand_z = (rig.matrix_world @ hand.head).z
    log(f"avatar: arm {arm.name}, hand op {hand_z:.0f} mm, hoofd op {hoofd_z:.0f} mm")
    zet_selectie(body)
    return body, hand_z


def main():
    argv = sys.argv[sys.argv.index("--") + 1:]
    zip_pad, vrm = argv[0], argv[1]
    bpy.ops.extensions.package_install_files(filepath=zip_pad, repo="user_default", enable_on_install=True)
    reken()
    body, hand_z = avatar(vrm)
    delen_voor = sum(1 for o in bpy.context.scene.objects if o.type == "MESH")
    dg = bpy.context.evaluated_depsgraph_get()
    haar = []
    for o in bpy.context.scene.objects:
        if o.type == "MESH" and o.name.startswith("Hair"):
            me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
            me.transform(o.matrix_world)
            haar += [v.co.copy() for v in me.vertices]
            bpy.data.meshes.remove(me)
    r = bpy.ops.click_joints.maak_beeldje()
    ob = bpy.context.view_layer.objects.active
    check(r == {"FINISHED"} and ob.get("cj_beeldje"), f"avatar: Make figurine {r} -> {ob.name}")
    if ob.get("cj_beeldje"):
        co = keur_beeldje(ob, "avatar")
        log(f"avatar: {list(ob['cj_maat_mm'])} mm, voet {ob['cj_voet_mm']} mm, voxel {ob.get('cj_voxel'):.2f}")
        check(co[:, 2].max() > hand_z - 2, f"avatar: pose zit erin, top {co[:, 2].max():.0f} mm bij hand {hand_z:.0f}")
        check(not body.visible_get() and len(body.data.polygons) > 1000, "avatar: origineel verborgen en heel")
        check(any(n.startswith("Hair") for n in ob.get("cj_delen", [])) or delen_voor < 2,
              f"avatar: haar mee ({list(ob.get('cj_delen', []))[:4]})")
        check(not any(m.type == "ARMATURE" for m in ob.modifiers), "avatar: beeldje staat los van de rig")
        binnen, verst = haar_heel(ob, haar)
        check(len(haar) > 1000 and binnen >= HAAR_BINNEN and verst <= HAAR_MAX,
              f"avatar: haar heel, {binnen * 100:.1f}% van {len(haar)} haarpunten binnen 1 mm, verste {verst:.1f} mm")
    # (c) zonder rig
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=20, location=(0, 0, 20))
    a = bpy.context.active_object
    bpy.ops.mesh.primitive_uv_sphere_add(radius=12, location=(15, 0, 48))
    b = bpy.context.active_object
    a.select_set(True)
    bpy.context.view_layer.objects.active = a
    bpy.ops.object.join()
    r = bpy.ops.click_joints.maak_beeldje(magneet_mm=10.0)
    ob = bpy.context.view_layer.objects.active
    check(r == {"FINISHED"} and ob.get("cj_beeldje"), f"sculpt: Make figurine {r}")
    if ob.get("cj_beeldje"):
        keur_beeldje(ob, "sculpt")
    log(f"KLAAR {len(FOUT)} FOUT")


main()
