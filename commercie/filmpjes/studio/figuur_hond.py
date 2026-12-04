"""Hond voor de filmpjes van Click Joints Pro (Regisseur 65, vr 4 dec 2026): na acht Shorts met een mensfiguur een
viervoeter, met dezelfde knop Figure from rig.

Helemaal door ons gemaakt met dit script (geen download, geen AI-model, geen merk, geen bekend figuur): een gestileerde
hond van ovale vormen (romp, borst, nek, hoofd met snuit en flaporen, staart, vier poten met peddelvoetjes), met de
vormen van de tekenpop (`figuur_tekenpop.lid` en `ei`). Rig met gewone namen: voorpoten upper_arm/forearm/hand, achterpoten
thigh/shin/foot, plus spine, neck, head. Zo leest de add-on schouder en elleboog (voor), heup en knie (achter) en nek.

Kijkt naar -y (kop voorop), links is +x, poten op z=0, maten in mm (bij 150 mm hoog tot de oortoppen).
Voorpoot: elleboog buigt naar voren (onderpoot zwaait naar -y), achterknie buigt naar achteren (+y), zoals bij een hond.

    import figuur_hond as H
    arm, fig, punten = H.laad_hond()
"""
import math
import os

import bpy
import bmesh
from mathutils import Matrix, Vector

import figuur_laden as FL
import figuur_tekenpop as T

POOT_R = 7.0    # straal van een poot bij elleboog en knie (mm)


def punten():
    p = {
        "hips": (0, 46, 110), "spine": (0, 20, 112), "chest": (0, -22, 114), "neck": (0, -55, 136),
        "head": (0, -64, 152), "head-2": (0, -100, 160),
    }
    for k, s in (("l", 1), ("r", -1)):
        p.update({
            f"{k}-shoulder": (15 * s, -36, 104), f"{k}-elbow": (16 * s, -34, 54), f"{k}-wrist": (16 * s, -38, 16),
            f"{k}-paw": (16 * s, -46, 4),
            f"{k}-hip": (15 * s, 46, 104), f"{k}-knee": (16 * s, 36, 54), f"{k}-hock": (16 * s, 52, 18),
            f"{k}-hpaw": (16 * s, 44, 4),
        })
    return {n: Vector(c) for n, c in p.items()}


def bouw_vormen(p):
    bm = bmesh.new()
    ei, lid = T.ei, T.lid
    # romp: borst, buik, achterhand als één gladde vorm
    ei(bm, (0, -26, 112), (21, 26, 23), macht=2.2)
    ei(bm, (0, 8, 111), (18, 34, 18), macht=2.3)
    ei(bm, (0, 42, 111), (19, 22, 20), macht=2.2)
    # nek, hoofd, snuit, neus, oren
    lid(bm, (0, -38, 122), (0, -60, 150), 12.5, 12.0, 10.0, tm=0.4, op=Vector((0, 0, 1)))
    ei(bm, (0, -66, 159), (14, 16, 13.5))
    ei(bm, (0, -86, 153), (8.5, 14, 8.0), macht=2.3)
    ei(bm, (0, -99.5, 155), (4.2, 3.2, 3.4))
    for s in (1, -1):
        ei(bm, (11 * s, -60, 161), (3.0, 7.5, 12.0),
           draai=Matrix.Rotation(math.radians(-25 * s), 3, "Y") @ Matrix.Rotation(math.radians(10), 3, "X"))
    # staart omhoog gebogen
    lid(bm, (0, 60, 118), (0, 78, 138), 5.5, 5.0, 4.0, tm=0.3, op=Vector((0, 0, 1)))
    lid(bm, (0, 78, 138), (0, 84, 156), 4.0, 3.8, 2.6, tm=0.3, op=Vector((0, 0, 1)))
    for k in "lr":
        sh, el, wr, pw = p[f"{k}-shoulder"], p[f"{k}-elbow"], p[f"{k}-wrist"], p[f"{k}-paw"]
        lid(bm, sh, el, 9.5, 9.0, POOT_R, tm=0.25)
        lid(bm, el, wr, POOT_R, 6.6, 5.2, tm=0.3)
        ei(bm, (wr.x, wr.y - 6, 5.5), (7.2, 10.5, 5.5), plat_onder=-5.5, macht=2.2)
        hp, kn, hk = p[f"{k}-hip"], p[f"{k}-knee"], p[f"{k}-hock"]
        lid(bm, hp, kn, 10.5, 10.5, POOT_R, tm=0.25)
        lid(bm, kn, hk, POOT_R, 6.6, 5.2, tm=0.3)
        lid(bm, hk, (hk.x, hk.y - 4, 7), 5.2, 5.2, 5.2, tm=0.5)
        ei(bm, (hk.x, hk.y - 10, 5.5), (7.2, 10.5, 5.5), plat_onder=-5.5, macht=2.2)
    return bm


def maak_rig(p, stop_elleboog=None, stop_knie=None):
    """Armature met gewone namen. Lokale X = zijas (buigas), lokale Z wijst naar de buigkant; Limit Rotation 0..stop
    om X geeft de add-on de stop uit de rig (kant +1)."""
    stop_elleboog = stop_elleboog or float(os.environ.get("CJ_STOP_ELLEBOOG", 120))
    stop_knie = stop_knie or float(os.environ.get("CJ_STOP_KNIE", 120))
    ad = bpy.data.armatures.new("HondRig")
    arm = bpy.data.objects.new("HondRig", ad)
    bpy.context.scene.collection.objects.link(arm)
    FL.actief(arm)
    bpy.ops.object.mode_set(mode="EDIT")
    eb = ad.edit_bones

    def bot(naam, a, b, ouder=None, buig=None):
        e = eb.new(naam)
        e.head, e.tail = Vector(a), Vector(b)
        if buig is not None:
            e.align_roll(Vector(buig))
        if ouder is not None:
            e.parent = eb[ouder]
            e.use_connect = (e.parent.tail - e.head).length < 1e-3
        return e

    bot("hips", p["hips"], p["spine"])
    bot("spine", p["spine"], p["chest"], "hips")
    bot("chest", p["chest"], p["neck"], "spine")
    bot("neck", p["neck"], p["head"], "chest", buig=(0, -1, 0))
    bot("head", p["head"], p["head-2"], "neck")
    for k, z in (("l", "L"), ("r", "R")):
        bot(f"upper_arm.{z}", p[f"{k}-shoulder"], p[f"{k}-elbow"], "chest", buig=(0, -1, 0))
        bot(f"forearm.{z}", p[f"{k}-elbow"], p[f"{k}-wrist"], f"upper_arm.{z}", buig=(0, -1, 0))
        bot(f"hand.{z}", p[f"{k}-wrist"], p[f"{k}-paw"], f"forearm.{z}", buig=(0, -1, 0))
        bot(f"thigh.{z}", p[f"{k}-hip"], p[f"{k}-knee"], "hips", buig=(0, 1, 0))
        bot(f"shin.{z}", p[f"{k}-knee"], p[f"{k}-hock"], f"thigh.{z}", buig=(0, 1, 0))
        bot(f"foot.{z}", p[f"{k}-hock"], p[f"{k}-hpaw"], f"shin.{z}", buig=(0, 1, 0))
    bpy.ops.object.mode_set(mode="OBJECT")
    for z in "LR":
        for naam, stop in ((f"forearm.{z}", stop_elleboog), (f"shin.{z}", stop_knie)):
            c = arm.pose.bones[naam].constraints.new("LIMIT_ROTATION")
            c.use_limit_x, c.min_x, c.max_x, c.owner_space = True, 0.0, math.radians(stop), "LOCAL"
    ad.display_type = "STICK"
    return arm


KLEUR = "C9874A"   # warm bruin (vacht), sRGB


def laad_hond(voxel_mm=0.5):
    voxel_mm = float(os.environ.get("CJ_VOXEL", voxel_mm))
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    us = bpy.context.scene.unit_settings
    us.system, us.scale_length, us.length_unit = "METRIC", 0.001, "MILLIMETERS"
    p = punten()
    bm = bouw_vormen(p)
    me = bpy.data.meshes.new("Figuur")
    bm.to_mesh(me)
    bm.free()
    fig = bpy.data.objects.new("Figuur", me)
    bpy.context.scene.collection.objects.link(fig)
    bpy.context.scene.click_joints.voxel_mm = voxel_mm
    FL.actief(fig)
    bpy.ops.click_joints.maak_gesloten()
    nieuw = bpy.context.view_layer.objects.active
    if nieuw is not fig:
        bpy.data.objects.remove(fig)
        fig = nieuw
    fig.name = fig.data.name = "Figuur"
    mat = bpy.data.materials.new("cj_hond")
    c = tuple(int(KLEUR[i:i + 2], 16) / 255 for i in (0, 2, 4))
    mat.diffuse_color = (*[x ** 2.2 for x in c], 1.0)
    fig.data.materials.clear()
    fig.data.materials.append(mat)
    for pl in fig.data.polygons:
        pl.use_smooth = True
    FL.log(f"hond na voxel {voxel_mm}: {len(fig.data.vertices)} punten, {FL.mesh_staat(fig)}, maat "
           f"{tuple(round(d, 1) for d in fig.dimensions)}")
    arm = maak_rig(p)
    fig.modifiers.new("Armature", "ARMATURE").object = arm
    return arm, fig, p
