"""Leverscript beeldje (#1188): VRoid-avatar (.vrm) in een vaste houding in, één dicht beeldje met voet en magneetgat uit.

Gebruik (via maak_beeldje.sh): blender -b --factory-startup --python maak_beeldje.py -- <pro.zip> <avatar.vrm> <hoogte_cm> <houding> <werkmap>
Of met pip bpy: python3 maak_beeldje.py -- <pro.zip> <avatar.vrm> <hoogte_cm> <houding> <werkmap>
Houding: "stand" (beide armen omlaag langs het lijf) of "wave" (rechterhand omhoog met geknikte elleboog, linkerarm omlaag).
Schrijft in <werkmap>: figurine.stl (mm), figurine.jpg (voor- en zijaanzicht, 1600 x 1000), README.txt en uitslag.json.
Werkwijze: glTF-import zoals maak_kit.py (Bone Dir "Temperance"), schalen op het lichaam, houding op de rig, dan
Make figurine van Pro (haar en kleren mee, voet en gat voor een schijfmagneet van 6 x 3 mm)."""
import importlib
import json
import math
import os
import sys
import time

import bpy
from mathutils import Vector

UITSLAG = {"houding": None, "maat_mm": None, "voet_mm": None, "gesloten": False, "fouten": []}
ARM_OMLAAG = 70  # graden vanuit de T-houding: arm hangt dan 20 graden van het lijf af
# Zwaaien: bovenarm 40 graden boven de T-houding, onderarm 90 graden omhoog geknikt. Eigen beeld 8 dec: met de hele
# arm recht omhoog (100 graden, zoals e2e/toetsen_beeldje.py) stak de korte mouw als een blok naast het hoofd uit.
# Onderarm 45 graden geknikt, en de hand moet buiten de elleboog blijven (anders salueert ze over het hoofd).
ARM_OMHOOG = 40
ELLEBOOG = 45  # onderarm dan bijna recht omhoog, hand naast het hoofd (met 90 graden ging de hand over het hoofd)


def log(t):
    print(f"[cj-beeldje] {t}", flush=True)


def mod(naam):
    return importlib.import_module(f"bl_ext.user_default.click_joints.{naam}")


def kies(obs, actief=None):
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    for o in obs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = actief or (obs[0] if obs else None)


def bot(pb, deel, kant):
    for b in pb:
        if deel in b.name and (f"_{kant}_" in b.name or b.name.endswith(f"_{kant}") or b.name.endswith(f".{kant}")):
            return b
    return None


def draai_arm(rig, arm, hand, schouder, hoek, omhoog, buiten=True):
    """Draai de bovenarm hoek graden om de as die de hand het hoogst (omhoog) of het laagst zet. Omlaag telt alleen
    een draai waarbij de hand buiten de schouder blijft (anders gaat de arm door het lijf). De as van de bot hangt af
    van de import, daarom proberen we alle drie in beide richtingen. buiten: de hand blijft buiten schouder (de bot
    die je meegeeft als referentie), met 0,5 mm speling."""
    arm.rotation_mode = "XYZ"
    sx = (rig.matrix_world @ schouder.head).x
    beste = None
    for as_ in range(3):
        for teken in (-1, 1):
            e = [0.0, 0.0, 0.0]
            e[as_] = math.radians(teken * hoek)
            arm.rotation_euler = e
            bpy.context.view_layer.update()
            p = rig.matrix_world @ hand.head
            if buiten and abs(p.x) < abs(sx) - 0.5:
                continue
            z = p.z if omhoog else -p.z
            if beste is None or z > beste[0]:
                beste = (z, tuple(e))
    if beste is None:
        raise RuntimeError(f"could not pose {arm.name}")
    arm.rotation_euler = beste[1]
    bpy.context.view_layer.update()
    return (rig.matrix_world @ hand.head).z


def avatar(vrm, hoogte_mm, houding):
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    us = bpy.context.scene.unit_settings
    us.system, us.scale_length, us.length_unit = "METRIC", 0.001, "MILLIMETERS"
    bpy.ops.import_scene.gltf(filepath=vrm, bone_heuristic="TEMPERANCE")
    for o in list(bpy.context.scene.objects):
        if o.name.startswith("Icosphere"):  # hulpbol van de VRM-import, geen deel van de avatar
            bpy.data.objects.remove(o)
    rigs = [o for o in bpy.context.scene.objects if o.type == "ARMATURE"]
    if not rigs:
        raise RuntimeError("no armature in this file")
    rig = rigs[0]
    meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"]
    body = bpy.data.objects.get("Body") or max(meshes, key=lambda o: len(o.data.polygons))
    bpy.context.view_layer.update()
    # Hoogte op het lichaam zonder haar, net als maak_kit.py: de koper kiest de maat van zijn figuur.
    rig.scale = rig.scale * (hoogte_mm / body.dimensions.z)
    bpy.context.view_layer.update()
    kies(list(bpy.context.scene.objects), rig)
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    pb = rig.pose.bones
    delen = {}
    for kant in ("L", "R"):
        delen[kant] = (bot(pb, "UpperArm", kant), bot(pb, "Hand", kant), bot(pb, "Shoulder", kant)
                       or bot(pb, "UpperArm", kant))
        if None in delen[kant]:
            raise RuntimeError(f"arm bones not found ({kant})")
    hoofd_z = max((rig.matrix_world @ b.head).z for b in pb if "Head" in b.name)
    for kant in ("L", "R"):
        arm, hand, schouder = delen[kant]
        omhoog = houding == "wave" and kant == "R"
        z = draai_arm(rig, arm, hand, schouder, ARM_OMHOOG if omhoog else ARM_OMLAAG, omhoog, buiten=not omhoog)
        if omhoog:
            onder = bot(pb, "LowerArm", kant)
            if onder is None:
                raise RuntimeError(f"lower arm bone not found ({kant})")
            z = draai_arm(rig, onder, hand, onder, ELLEBOOG, True)
        log(f"{arm.name}: hand op {z:.0f} mm (hoofd {hoofd_z:.0f} mm)")
    kies(meshes, body)
    bpy.ops.object.join()
    body = bpy.context.view_layer.objects.active
    if not any(m.type == "ARMATURE" for m in body.modifiers):
        body.modifiers.new("Armature", "ARMATURE").object = rig
    return body


def beeld(ob, pad):
    """Vooraanzicht en zijaanzicht naast elkaar (twee renders, samengevoegd), 1600 x 1000, jpg."""
    sc = bpy.context.scene
    for o in sc.objects:
        o.hide_render = o is not ob
    ob.color = (0.82, 0.78, 0.72, 1)
    lo = Vector([min((ob.matrix_world @ Vector(c))[i] for c in ob.bound_box) for i in range(3)])
    hi = Vector([max((ob.matrix_world @ Vector(c))[i] for c in ob.bound_box) for i in range(3)])
    sc.render.engine = "BLENDER_WORKBENCH"
    sc.display.shading.color_type = "OBJECT"
    sc.display.shading.light = "STUDIO"
    sc.display.shading.show_cavity = True
    sc.render.resolution_x, sc.render.resolution_y = 800, 1000
    sc.render.image_settings.file_format = "PNG"
    cam = bpy.data.objects.new("cj_beeld_cam", bpy.data.cameras.new("cj_beeld_cam"))
    sc.collection.objects.link(cam)
    sc.camera = cam
    cam.data.type, cam.data.clip_end = "ORTHO", 100000
    mid = (lo + hi) / 2
    grootte = max(hi.x - lo.x, hi.y - lo.y, (hi.z - lo.z) * 0.8)
    cam.data.ortho_scale = grootte * 1.3
    stukken = []
    for i, (richting, draai) in enumerate(((Vector((0, 1, 0)), 180), (Vector((1, 0, 0)), 90))):
        cam.location = mid + richting * (grootte * 5)  # VRoid kijkt na import naar +Y
        cam.rotation_euler = (math.radians(90), 0, math.radians(draai))
        p = pad + f".{i}.png"
        sc.render.filepath = p
        bpy.ops.render.render(write_still=True)
        stukken.append(p)
    a, b = (bpy.data.images.load(p) for p in stukken)
    w, h = a.size
    samen = bpy.data.images.new("cj_beeld", 2 * w, h)
    import numpy as np
    pa = np.array(a.pixels[:]).reshape(h, w, 4)
    pb = np.array(b.pixels[:]).reshape(h, w, 4)
    samen.pixels = np.concatenate([pa, pb], axis=1).ravel()
    samen.filepath_raw = pad
    samen.file_format = "JPEG"
    sc.render.image_settings.quality = 90
    samen.save()
    for p in stukken:
        os.remove(p)


def leesmij(pad, vrm, hoogte_cm, houding, ob):
    b, d, h = ob["cj_maat_mm"]
    regels = [
        "Your figurine",
        "",
        f"Made from: {os.path.basename(vrm)}",
        f"Pose: {'standing, arms down' if houding == 'stand' else 'waving, right hand up'}",
        f"Size: {b:.0f} x {d:.0f} x {h:.0f} mm (width x depth x height), body {hoogte_cm:g} cm tall without the base",
        f"Base: round, {ob['cj_voet_mm']:.0f} mm wide, with a hole underneath for a 6 x 3 mm disc magnet",
        "",
        "Files",
        "- figurine.stl: one closed part, in millimetres. Load it in your slicer as it is.",
        "- figurine.jpg: front and side view.",
        "",
        "Printing",
        "- Print standing on the base. Arms, hair and the skirt hang over: use supports (tree supports work well).",
        "- Resin printers show the small details of the face and hair best.",
        "- The magnet is optional: glue or press a 6 x 3 mm disc magnet into the hole, so the figurine sticks to a",
        "  metal shelf or a steel plate.",
        "",
        "Hair and clothes are part of the statue. Very thin bits (thinner than about 0.5 mm) are thickened or left out,",
        "so the print holds together.",
    ]
    with open(pad, "w", encoding="utf-8") as f:
        f.write("\n".join(regels) + "\n")


def main():
    argv = sys.argv[sys.argv.index("--") + 1:]
    zip_pad, vrm, hoogte_cm, houding, werk = argv[0], argv[1], float(argv[2]), argv[3], argv[4]
    if houding not in ("stand", "wave"):
        raise SystemExit("houding: stand of wave")
    begin = time.time()
    os.makedirs(werk, exist_ok=True)
    UITSLAG["houding"] = houding
    bpy.ops.extensions.package_install_files(filepath=zip_pad, repo="user_default", enable_on_install=True)
    body = avatar(vrm, hoogte_cm * 10.0, houding)
    beeldje = mod("betaald.beeldje")
    kies([body])
    ob, melding, mee, buiten = beeldje.maak(bpy.context, body)
    if ob is None:
        UITSLAG["fouten"].append(melding)
        log(f"MISLUKT {melding}")
    else:
        for o in mee:
            o.hide_set(True)
        kies([ob])
        bpy.ops.wm.stl_export(filepath=os.path.join(werk, "figurine.stl"), export_selected_objects=True,
                              global_scale=1.0, use_scene_unit=False, ascii_format=False, apply_modifiers=True)
        beeld(ob, os.path.join(werk, "figurine.jpg"))
        leesmij(os.path.join(werk, "README.txt"), vrm, hoogte_cm, houding, ob)
        ok, slecht = mod("gesloten").is_gesloten(ob.data)
        UITSLAG.update({"maat_mm": list(ob["cj_maat_mm"]), "voet_mm": ob["cj_voet_mm"], "gesloten": bool(ok),
                        "genus": ob.get("cj_genus"), "vlakken": len(ob.data.polygons),
                        "delen_mee": [o.name for o in mee], "buiten": [o.name for o in buiten]})
    UITSLAG.update({"seconden": round(time.time() - begin), "blender": bpy.app.version_string})
    with open(os.path.join(werk, "uitslag.json"), "w", encoding="utf-8") as f:
        json.dump(UITSLAG, f, indent=1, ensure_ascii=False)
    if ob is not None and UITSLAG["gesloten"]:
        log(f"KLAAR {UITSLAG['maat_mm']} mm, voet {UITSLAG['voet_mm']} mm, {UITSLAG['vlakken']} vlakken, "
            f"{UITSLAG['seconden']} s")
    elif ob is not None:
        log("MISLUKT beeldje niet gesloten")


main()
