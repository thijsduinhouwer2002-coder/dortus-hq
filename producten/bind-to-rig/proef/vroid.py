"""Proef 2: VRoid AvatarSample_D (CC0, VRoid Hub) zonder zijn eigen gewichten opnieuw binden.

Draaien:  blender -b --factory-startup --python-exit-code 1 -P vroid.py -- <avatar_d.glb> <uitmap>
Links: Blender Automatic Weights (Ctrl+P). Rechts: Bind to rig. Zelfde rig, zelfde pose.
"""
import json
import math
import os
import sys
import time

import bpy
from mathutils import Matrix, Vector

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
sys.path.insert(0, os.path.dirname(HIER))
import bind_to_rig  # noqa: E402
import proef  # noqa: E402

ARGS = sys.argv[sys.argv.index("--") + 1:]
GLB, UIT = ARGS[0], ARGS[1]
DX = 0.75


def importeer():
    proef.leeg_maken()
    bpy.ops.import_scene.gltf(filepath=GLB)
    arm = next(o for o in bpy.context.scene.objects if o.type == "ARMATURE")
    # alleen meshes die in het bestand aan de rig hangen (een losse Icosphere in het bestand doet niet mee)
    meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"
              and any(m.type == "ARMATURE" for m in o.modifiers)]
    for o in [o for o in bpy.context.scene.objects if o.type == "MESH" and o not in meshes]:
        bpy.data.objects.remove(o)
    for o in meshes:  # eigen gewichten van VRoid weg: we willen zien wat Blender er zelf van maakt
        mw = o.matrix_world.copy()
        o.parent = None
        o.matrix_world = mw
        for m in [m for m in o.modifiers if m.type == "ARMATURE"]:
            o.modifiers.remove(m)
        o.vertex_groups.clear()
    return arm, meshes


def kopie(arm, meshes, dx):
    a2 = arm.copy()
    a2.data = arm.data.copy()
    bpy.context.scene.collection.objects.link(a2)
    a2.location.x += dx
    m2 = []
    for o in meshes:
        n = o.copy()
        n.data = o.data.copy()
        bpy.context.scene.collection.objects.link(n)
        n.location.x += dx
        m2.append(n)
    return a2, m2


def draai_wereld(arm, naam, as_, graden):
    """Draai een posebot om een wereldas door zijn kop."""
    pb = arm.pose.bones[naam]
    bpy.context.view_layer.update()
    kop = pb.head.copy()
    as_lokaal = (arm.matrix_world.to_3x3().inverted() @ Vector(as_)).normalized()
    r = Matrix.Translation(kop) @ Matrix.Rotation(math.radians(graden), 4, as_lokaal) @ Matrix.Translation(-kop)
    pb.matrix = r @ pb.matrix
    bpy.context.view_layer.update()


def pose(arm):
    bpy.context.view_layer.objects.active = arm
    for o in bpy.context.view_layer.objects:
        o.select_set(o == arm)
    bpy.ops.object.mode_set(mode="POSE")
    # arm 60 graden omhoog (om de as naar voren), richting zo dat de hand omhoog gaat
    for kant, graden in (("L", 60), ("R", -40)):
        naam = f"J_Bip_{kant}_UpperArm"
        pb = arm.pose.bones[naam]
        bpy.context.view_layer.update()
        z0 = (arm.matrix_world @ pb.tail).z
        draai_wereld(arm, naam, (0, 1, 0), graden)
        if ((arm.matrix_world @ pb.tail).z < z0) == (graden > 0):
            draai_wereld(arm, naam, (0, 1, 0), -2 * graden)
    # rechterbeen gebogen: dij naar voren, scheen terug (as opzij)
    draai_wereld(arm, "J_Bip_R_UpperLeg", (1, 0, 0), -55 * VOOR)
    draai_wereld(arm, "J_Bip_R_LowerLeg", (1, 0, 0), 80 * VOOR)
    # bovenlijf opzij en hoofd schuin: zo zie je of gezicht en haar meegaan
    draai_wereld(arm, "J_Bip_C_Spine", (0, 1, 0), 12)
    draai_wereld(arm, "J_Bip_C_Neck", (0, 1, 0), 20)
    bpy.ops.object.mode_set(mode="OBJECT")


def lege_tellen(meshes):
    return sum(bind_to_rig.lege_punten(o) for o in meshes)


def main():
    global VOOR, DX
    os.makedirs(UIT, exist_ok=True)
    arm, meshes = importeer()
    # kijkrichting: de ogen liggen voor het hoofd
    oog = arm.pose.bones.get("J_Adj_L_FaceEye") or arm.pose.bones["J_Bip_C_Head"]
    hoofd = arm.pose.bones["J_Bip_C_Head"]
    VOOR = 1 if (oog.head.y - hoofd.head.y) < 0 else -1  # Blender: voorkant naar -Y is gewoon
    DX = DX * VOOR  # gewone methode links in beeld, Bind to rig rechts
    verslag = {"blender": bpy.app.version_string, "bron": "VRoid AvatarSample_D (CC0)",
               "meshes": {o.name: len(o.data.vertices) for o in meshes}, "botten": len(arm.data.bones),
               "voor_min_y": VOOR == 1}
    verslag["punten"] = sum(verslag["meshes"].values())
    b_arm, b_meshes = kopie(arm, meshes, DX)
    arm.location.x -= DX
    for o in meshes:
        o.location.x -= DX

    ram0 = proef.piek_ram_mb()
    bind_to_rig._alleen(arm, *meshes)
    t0 = time.perf_counter()
    print("BTR_GEWOON_START", flush=True)
    bpy.ops.object.parent_set(type="ARMATURE_AUTO")
    print("BTR_GEWOON_EIND", flush=True)
    verslag["gewoon"] = {"tijd_s": round(time.perf_counter() - t0, 2), "lege_punten": lege_tellen(meshes),
                         "per_mesh": {o.name: bind_to_rig.lege_punten(o) for o in meshes},
                         "piek_ram_mb_na": proef.piek_ram_mb()}
    t0 = time.perf_counter()
    verslag["bind"] = bind_to_rig.bind(b_meshes, b_arm)
    verslag["bind"]["per_mesh"] = {o.name: bind_to_rig.lege_punten(o) for o in b_meshes}
    verslag["bind"]["tijd_s"] = round(time.perf_counter() - t0, 2)
    verslag["bind"]["lege_punten"] = lege_tellen(b_meshes)
    verslag["bind"]["piek_ram_mb_na"] = proef.piek_ram_mb()
    verslag["piek_ram_mb_voor"] = ram0
    print("BTR_VERSLAG " + json.dumps(verslag), flush=True)

    for a in (arm, b_arm):
        pose(a)
        a.hide_render = True
    if VOOR == -1:  # model kijkt naar +Y: camera van de andere kant
        proef.KIJKHOEK = 180 + 30
    z = 1.85
    proef.tekst("Automatic Weights (Ctrl+P)", (-DX, 0, z), 0.075)
    proef.tekst(f"{verslag['gewoon']['lege_punten']} of {verslag['punten']} vertices without weight", (-DX, 0, z - 0.09), 0.05)
    proef.tekst("Bind to rig (prototype)", (DX, 0, z), 0.075)
    proef.tekst(f"{verslag['bind']['lege_punten']} of {verslag['punten']} vertices without weight", (DX, 0, z + -0.09), 0.05)
    proef.tekst("VRoid AvatarSample_D (CC0), same rig, same pose", (0, 0, -0.08), 0.045)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(UIT, "vroid.blend"))
    proef.render(os.path.join(UIT, "vroid-voor-na.png"), ortho=3.6, midden=(0, 0, 0.95))
    with open(os.path.join(UIT, "vroid-verslag.json"), "w", encoding="utf-8") as f:
        json.dump(verslag, f, indent=1)


VOOR = 1
main()
