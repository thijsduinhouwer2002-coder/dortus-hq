"""Breedtetest zoals Codex (organisatie/codex/click-bind/breedtetest.md): eigen gewichten van het model tegen
Click Bind v0.1 tegen v0.2, in dezelfde pose.

Draaien (achtergrond, één model tegelijk):
  blender -b --factory-startup -P breedte.py -- <model.glb|.fbx> <uitmap> <map met click_bind_v01> [delen=AUTO|ON|OFF]
Pose zoals Codex: linker bovenarm 65 graden omhoog, rechter bovenbeen 40 graden naar voren, rechter knie 80 graden.
Meet per versie, t.o.v. de eigen gewichten in dezelfde pose (alles gedeeld door de hoogte van het model):
  afwijking: gemiddeld, 95e percentiel en grootste verplaatsing van een punt;
  rek: grootste verlenging van een rand (pose min rust), zoals Codex;
en rendert drie beelden (eigen, v0.1, v0.2) in <uitmap>/<naam>-{bron,v01,v02}.png. Uitslag in <naam>.json.
"""
import importlib
import json
import math
import os
import sys
import time

import bpy
import numpy as np
from mathutils import Matrix, Vector

HIER = os.path.dirname(os.path.abspath(__file__))
ARGS = sys.argv[sys.argv.index("--") + 1:]
MODEL, UIT, OUD = ARGS[0], ARGS[1], ARGS[2]
DELEN = next((a.split("=")[1] for a in ARGS[3:] if a.startswith("delen=")), "AUTO")
NAAM = os.path.splitext(os.path.basename(MODEL))[0]
sys.path.insert(0, os.path.dirname(HIER))
sys.path.insert(0, OUD)
nieuw = importlib.import_module("click_bind.kern")
oud = importlib.import_module("click_bind_v01.kern")
os.makedirs(UIT, exist_ok=True)


def leeg():
    for coll in (bpy.data.objects, bpy.data.meshes, bpy.data.armatures, bpy.data.materials, bpy.data.images,
                 bpy.data.actions):
        for x in list(coll):
            coll.remove(x)


def laden():
    leeg()
    if MODEL.lower().endswith(".fbx"):
        bpy.ops.import_scene.fbx(filepath=MODEL)
    else:
        bpy.ops.import_scene.gltf(filepath=MODEL, bone_heuristic="TEMPERANCE")
    arm = max((o for o in bpy.context.scene.objects if o.type == "ARMATURE"), key=lambda a: len(a.data.bones))
    if arm.animation_data:
        arm.animation_data_clear()
    for pb in arm.pose.bones:
        pb.matrix_basis = Matrix.Identity(4)
    meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"
              and (any(m.type == "ARMATURE" and m.object == arm for m in o.modifiers)
                   # CB_STIJF=1: ook stijve stukken die aan een bot hangen (Quaternius RobotExpressive)
                   or (os.environ.get("CB_STIJF") == "1" and o.parent == arm and o.parent_type == "BONE"))]
    for o in [o for o in bpy.context.scene.objects if o.type == "MESH" and o not in meshes]:
        bpy.data.objects.remove(o)
    for o in meshes:
        if o.data.shape_keys:
            o.shape_key_clear()
        if o.animation_data:
            o.animation_data_clear()
    bpy.context.view_layer.update()
    return arm, meshes


def kant_ketens(arm):
    """Linker arm, rechter been (bovenste twee botten), en de voorkant (van voet naar teen)."""
    kant, mid, _ = nieuw._kanten(arm, [b.name for b in arm.data.bones])
    k = dict(zip([b.name for b in arm.data.bones], kant))
    diep = lambda b: len(b.parent_recursive)  # noqa: E731
    arm_l = sorted([b for b in arm.data.bones if k[b.name] == 1 and b.use_deform and "arm" in b.name.lower()
                    and "hand" not in b.name.lower() and "ik" not in b.name.lower() and "sec" not in b.name.lower()
                    and "twist" not in b.name.lower()], key=diep)[:2]
    been_r = sorted([b for b in arm.data.bones if k[b.name] == -1 and b.use_deform
                     and any(x in b.name.lower() for x in ("leg", "thigh", "shin", "knee", "calf"))
                     and "ik" not in b.name.lower() and "sec" not in b.name.lower() and "foot" not in b.name.lower()],
                    key=diep)[:2]
    mw = arm.matrix_world
    voor = Vector((0, -1, 0))
    voet = next((b for b in arm.data.bones if any(x in b.name.lower() for x in ("toe", "teen"))
                 and k[b.name] != 0 and b.use_deform), None)
    if voet is not None:
        d = (mw @ voet.tail_local) - (mw @ voet.parent.head_local if voet.parent else mw @ voet.head_local)
        d.z = 0
        if d.length > 1e-6:
            voor = d.normalized()
    arm_r = sorted([b for b in arm.data.bones if k[b.name] == -1 and b.use_deform and "arm" in b.name.lower()
                    and "hand" not in b.name.lower() and "ik" not in b.name.lower() and "sec" not in b.name.lower()
                    and "twist" not in b.name.lower()], key=diep)[:2]
    hand_r = None
    if len(arm_r) > 1:
        kids = [c for c in arm.data.bones[arm_r[1].name].children if c.use_deform
                and not any(x in c.name.lower() for x in ("ik", "slot", "socket", "twist"))]
        hand_r = max(kids, key=lambda c: len(c.children_recursive)) if kids else None
    return arm_l, been_r, voor, arm_r, hand_r


def draai_naar(arm, pb_naam, doel, graden):
    """Draai een posebot om zijn kop, zo dat zijn richting `graden` naar wereldrichting `doel` gaat."""
    pb = arm.pose.bones[pb_naam]
    bpy.context.view_layer.update()
    mw = arm.matrix_world
    kop, staart = mw @ pb.head, mw @ pb.tail
    d = (staart - kop).normalized()
    as_ = d.cross(doel)
    if as_.length < 1e-6:
        return
    as_l = (mw.to_3x3().inverted() @ as_.normalized()).normalized()
    k = mw.inverted() @ kop
    pb.matrix = Matrix.Translation(k) @ Matrix.Rotation(math.radians(graden), 4, as_l) @ Matrix.Translation(-k) @ pb.matrix
    bpy.context.view_layer.update()


def pose(arm, k):
    arm_l, been_r, voor, arm_r, hand_r = k
    for pb in arm.pose.bones:
        pb.matrix_basis = Matrix.Identity(4)
    if arm_l:
        draai_naar(arm, arm_l[0].name, Vector((0, 0, 1)), 65)
    if been_r:
        draai_naar(arm, been_r[0].name, voor, 40)
        if len(been_r) > 1:
            draai_naar(arm, been_r[1].name, -voor, 80)
    if os.environ.get("CB_POSE") == "pe" and len(arm_r) > 1:
        # pols en elleboog (16 dec): rechter elleboog 90 graden naar voren, rechter pols 50 graden naar voren
        draai_naar(arm, arm_r[1].name, voor, 90)
        if hand_r is not None:
            draai_naar(arm, hand_r.name, voor, 50)


def rust(arm):
    for pb in arm.pose.bones:
        pb.matrix_basis = Matrix.Identity(4)
    bpy.context.view_layer.update()


def punten(meshes):
    dg = bpy.context.evaluated_depsgraph_get()
    uit = []
    for o in meshes:
        ev = o.evaluated_get(dg)
        me = ev.to_mesh()
        co = np.zeros(len(me.vertices) * 3)
        me.vertices.foreach_get("co", co)
        mw = np.array(o.matrix_world)
        uit.append(co.reshape(-1, 3) @ mw[:3, :3].T + mw[:3, 3])
        ev.to_mesh_clear()
    return uit


def randen(meshes):
    uit = []
    for o in meshes:
        e = np.zeros(len(o.data.edges) * 2, dtype=np.int64)
        o.data.edges.foreach_get("vertices", e)
        uit.append(e.reshape(-1, 2))
    return uit


def strip(meshes):
    for o in meshes:
        mw = o.matrix_world.copy()
        o.parent = None
        o.matrix_world = mw
        for m in [m for m in o.modifiers if m.type == "ARMATURE"]:
            o.modifiers.remove(m)
        o.vertex_groups.clear()


def gewichten(meshes):
    return [{g.name: [0.0] for g in o.vertex_groups} for o in meshes]


def render(arm, meshes, pad, k):
    sc = bpy.context.scene
    sc.render.engine = "BLENDER_WORKBENCH"
    sc.display.shading.light = "STUDIO"
    sc.display.shading.color_type = "OBJECT"
    sc.render.resolution_x, sc.render.resolution_y = 600, 760
    sc.render.film_transparent = False
    if sc.world is None:
        sc.world = bpy.data.worlds.new("w")
    sc.world.color = (0.05, 0.05, 0.06)
    kleuren = [(0.85, 0.72, 0.6, 1), (0.55, 0.75, 0.8, 1), (0.8, 0.8, 0.85, 1), (0.6, 0.8, 0.6, 1)]
    for i, o in enumerate(meshes):
        o.color = kleuren[i % len(kleuren)]
    alle = np.concatenate(punten(meshes))
    lo, hi = alle.min(axis=0), alle.max(axis=0)
    c = Vector(((lo + hi) / 2).tolist())
    h = max(hi[2] - lo[2], (hi[0] - lo[0]) * 760 / 600, (hi[1] - lo[1]) * 760 / 600) * 1.08
    cam = bpy.data.objects.get("cam") or bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    if cam.name not in sc.collection.objects:
        sc.collection.objects.link(cam)
    cam.data.type, cam.data.ortho_scale = "ORTHO", h
    voor = k[2]
    hoek = math.atan2(voor.x, -voor.y) + math.radians(25)
    richting = Vector((math.sin(hoek), -math.cos(hoek), 0))
    cam.location = c + richting * (h * 3)
    cam.rotation_euler = (-richting).to_track_quat("-Z", "Y").to_euler()
    sc.camera = cam
    sc.render.filepath = pad
    arm.hide_render = True
    bpy.ops.render.render(write_still=True)


def meet(P, Pbron, R, E, hoogte):
    d = np.concatenate([np.linalg.norm(p - q, axis=1) for p, q in zip(P, Pbron)]) / hoogte
    rek = max(float(((np.linalg.norm(p[e[:, 0]] - p[e[:, 1]], axis=1)
                      - np.linalg.norm(r[e[:, 0]] - r[e[:, 1]], axis=1)).max(initial=0)) / hoogte)
              for p, r, e in zip(P, R, E))
    return {"afwijking_gem": round(float(d.mean()), 4), "afwijking_p95": round(float(np.percentile(d, 95)), 4),
            "afwijking_max": round(float(d.max()), 4), "rek_max": round(rek, 4)}


def slechtst(meshes, P, Pbron, hoogte):
    """Het punt dat het verst van de eigen pose staat: object, afwijking, zijn drie zwaarste botten."""
    beste = (0, None, None)
    for o, p, q in zip(meshes, P, Pbron):
        d = np.linalg.norm(p - q, axis=1)
        i = int(d.argmax())
        if d[i] > beste[0]:
            beste = (float(d[i]), o, i)
    d, o, i = beste
    if o is None:
        return None
    g = sorted(((o.vertex_groups[x.group].name, round(x.weight, 2)) for x in o.data.vertices[i].groups), key=lambda t: -t[1])[:3]
    return {"object": o.name, "punt": i, "afwijking": round(d / hoogte, 3), "botten": g}


def main():
    arm, meshes = laden()
    k = kant_ketens(arm)
    uitslag = {"model": NAAM, "blender": bpy.app.version_string, "arm_l": [b.name for b in k[0]],
               "been_r": [b.name for b in k[1]], "arm_r": [b.name for b in k[3]],
               "hand_r": k[4].name if k[4] else None, "pose": os.environ.get("CB_POSE", "codex"), "voor": [round(x, 2) for x in k[2]],
               "meshes": len(meshes), "punten": sum(len(o.data.vertices) for o in meshes), "delen_optie": DELEN}
    R = punten(meshes)
    E = randen(meshes)
    alle = np.concatenate(R)
    hoogte = float(alle[:, 2].max() - alle[:, 2].min())
    pose(arm, k)
    Pbron = punten(meshes)
    uitslag["bron"] = meet(Pbron, Pbron, R, E, hoogte)
    render(arm, meshes, os.path.join(UIT, f"{NAAM}-bron.png"), k)
    rust(arm)
    strip(meshes)
    for tag, mod, opties in (("v01", oud, {}), ("v02", nieuw, {"delen": DELEN})):
        strip(meshes)
        rust(arm)
        t0 = time.perf_counter()
        try:
            r = mod.bind(meshes, arm, **opties)
        except Exception as e:  # noqa: BLE001
            uitslag[tag] = {"fout": str(e)}
            continue
        sec = round(time.perf_counter() - t0, 2)
        pose(arm, k)
        P = punten(meshes)
        m = meet(P, Pbron, R, E, hoogte)
        m["slechtst"] = slechtst(meshes, P, Pbron, hoogte)
        m.update({"tijd_s": sec, "lege_punten": r.get("lege_punten"), "delen": r.get("delen"),
                  "delen_info": r.get("delen_info"), "pose_waarschuwingen": r.get("pose_waarschuwingen"),
                  "pose_rek": r.get("pose_rek"), "pose_fout": r.get("pose_fout"), "hulpbotten": r.get("hulpbotten")})
        uitslag[tag] = m
        render(arm, meshes, os.path.join(UIT, f"{NAAM}-{tag}.png"), k)
        rust(arm)
    with open(os.path.join(UIT, f"{NAAM}.json"), "w", encoding="utf-8") as f:
        json.dump(uitslag, f, indent=1)
    print("CB_BREEDTE", json.dumps(uitslag), flush=True)


main()
