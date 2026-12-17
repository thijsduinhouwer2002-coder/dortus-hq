"""TEAM-BIND-SCHOEN: herhaalbare proef voor de schoen bij een diepe kniebuiging.

Draaien (achtergrond):
  blender -b --factory-startup -P schoen.py -- <model.glb> <uitmap> <map die click_bind bevat> <label>

Pose (vast): rechter bovenbeen 60 graden naar voren, rechter knie 85 graden naar achteren
(zelfde hoeken als winkelbeeld 5-grenzen.jpg). Vergelijkt de eigen gewichten van het model
met Click Bind uit <map>/click_bind, in dezelfde pose.

Schoen = punten die in de eigen gewichten voor minstens 50% aan de voet of tenen hangen.
Meet per versie:
  rek_max_pct / rek_p99_pct: grootste en 99e percentiel randverlenging van schoenranden, in % van de rustlengte;
  afw_max_pct / afw_p95_pct: verplaatsing van schoenpunten t.o.v. de eigen gewichten, in % van de modelhoogte;
  voet_gewicht_gem: gemiddeld Click Bind-gewicht van voet plus tenen op de schoenpunten (1,0 = stijf aan de voet).
Uitslag in <uitmap>/<model>-<label>.json, beelden <model>-eigen.png en <model>-<label>.png (uitsnede schoen).
"""
import importlib
import json
import math
import os
import sys

import bpy
import numpy as np
from mathutils import Matrix, Vector

ARGS = sys.argv[sys.argv.index("--") + 1:]
MODEL, UIT, CBMAP, LABEL = ARGS[0], os.path.abspath(ARGS[1]), ARGS[2], ARGS[3]
NAAM = os.path.splitext(os.path.basename(MODEL))[0]
DIJ, KNIE = 60.0, 85.0
sys.path.insert(0, CBMAP)
kern = importlib.import_module("click_bind.kern")
os.makedirs(UIT, exist_ok=True)


def laden():
    for coll in (bpy.data.objects, bpy.data.meshes, bpy.data.armatures, bpy.data.materials, bpy.data.images,
                 bpy.data.actions):
        for x in list(coll):
            coll.remove(x)
    bpy.ops.import_scene.gltf(filepath=MODEL, bone_heuristic="TEMPERANCE")
    arm = max((o for o in bpy.context.scene.objects if o.type == "ARMATURE"), key=lambda a: len(a.data.bones))
    if arm.animation_data:
        arm.animation_data_clear()
    meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"
              and any(m.type == "ARMATURE" and m.object == arm for m in o.modifiers)]
    for o in [o for o in bpy.context.scene.objects if o.type == "MESH" and o not in meshes]:
        bpy.data.objects.remove(o)
    for o in meshes:
        if o.data.shape_keys:
            o.shape_key_clear()
    rust(arm)
    return arm, meshes


def rust(arm):
    for pb in arm.pose.bones:
        pb.matrix_basis = Matrix.Identity(4)
    bpy.context.view_layer.update()


def been(arm):
    """Rechter dij, knie en voet-deelboom (namen met R/Right, anders de kant met x < 0)."""
    def is_dij(b):
        n = b.name.lower()
        return b.use_deform and any(x in n for x in ("upperleg", "upleg", "thigh")) and "ik" not in n
    dijen = [b for b in arm.data.bones if is_dij(b)]
    rechts = [b for b in dijen if any(t in b.name for t in ("_R_", ".R", "Right", "_R", "R_"))]
    dij = rechts[0] if rechts else min(dijen, key=lambda b: (arm.matrix_world @ b.head_local).x)
    knie = max((c for c in dij.children if c.use_deform), key=lambda c: len(c.children_recursive))
    voet = max((c for c in knie.children if c.use_deform), key=lambda c: len(c.children_recursive))
    voetboom = [voet.name] + [c.name for c in voet.children_recursive]
    teen = next((c for c in voet.children_recursive), None)
    voor = Vector((0, -1, 0))
    if teen is not None:
        d = arm.matrix_world @ teen.tail_local - arm.matrix_world @ voet.head_local
        d.z = 0
        if d.length > 1e-6:
            voor = d.normalized()
    return dij.name, knie.name, voetboom, voor


def draai_naar(arm, naam, doel, graden):
    pb = arm.pose.bones[naam]
    bpy.context.view_layer.update()
    mw = arm.matrix_world
    kop, staart = mw @ pb.head, mw @ pb.tail
    as_ = (staart - kop).normalized().cross(doel)
    if as_.length < 1e-6:
        return
    as_l = (mw.to_3x3().inverted() @ as_.normalized()).normalized()
    k = mw.inverted() @ kop
    pb.matrix = Matrix.Translation(k) @ Matrix.Rotation(math.radians(graden), 4, as_l) @ Matrix.Translation(-k) @ pb.matrix
    bpy.context.view_layer.update()


def pose(arm, b):
    dij, knie, _, voor = b
    rust(arm)
    draai_naar(arm, dij, voor, DIJ)
    draai_naar(arm, knie, -voor, KNIE)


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


def voetgewicht(meshes, voetboom):
    uit = []
    for o in meshes:
        idx = {g.index for g in o.vertex_groups if g.name in voetboom}
        w = np.zeros(len(o.data.vertices))
        for v in o.data.vertices:
            w[v.index] = sum(g.weight for g in v.groups if g.group in idx)
        uit.append(w)
    return uit


def randen(o):
    e = np.zeros(len(o.data.edges) * 2, dtype=np.int64)
    o.data.edges.foreach_get("vertices", e)
    return e.reshape(-1, 2)


def strip(meshes):
    for o in meshes:
        mw = o.matrix_world.copy()
        o.parent = None
        o.matrix_world = mw
        for m in [m for m in o.modifiers if m.type == "ARMATURE"]:
            o.modifiers.remove(m)
        o.vertex_groups.clear()


def meet(R, P, Peigen, schoen, E, hoogte, wcb):
    rek, afw, wv = [], [], []
    for r, p, q, s, e, w in zip(R, P, Peigen, schoen, E, wcb):
        if not s.any():
            continue
        es = e[s[e[:, 0]] & s[e[:, 1]]]
        l0 = np.linalg.norm(r[es[:, 0]] - r[es[:, 1]], axis=1)
        l1 = np.linalg.norm(p[es[:, 0]] - p[es[:, 1]], axis=1)
        ok = l0 > 1e-6
        rek.append((l1[ok] / l0[ok] - 1) * 100)
        afw.append(np.linalg.norm(p[s] - q[s], axis=1) / hoogte * 100)
        wv.append(w[s])
    rek, afw, wv = np.concatenate(rek), np.concatenate(afw), np.concatenate(wv)
    return {"schoenpunten": int(len(afw)), "schoenranden": int(len(rek)),
            "rek_max_pct": round(float(rek.max()), 1), "rek_p99_pct": round(float(np.percentile(rek, 99)), 1),
            "afw_max_pct": round(float(afw.max()), 2), "afw_p95_pct": round(float(np.percentile(afw, 95)), 2),
            "voet_gewicht_gem": round(float(wv.mean()), 3)}


def render(arm, meshes, schoen, pad, voor):
    sc = bpy.context.scene
    sc.render.engine = "BLENDER_WORKBENCH"
    sc.display.shading.light = "STUDIO"
    sc.display.shading.color_type = "OBJECT"
    sc.render.resolution_x = sc.render.resolution_y = 700
    if sc.world is None:
        sc.world = bpy.data.worlds.new("w")
    sc.world.color = (0.05, 0.05, 0.06)
    for i, o in enumerate(meshes):
        o.color = [(0.85, 0.72, 0.6, 1), (0.55, 0.75, 0.8, 1), (0.8, 0.8, 0.85, 1), (0.6, 0.8, 0.6, 1)][i % 4]
    P = punten(meshes)
    sp = np.concatenate([p[s] for p, s in zip(P, schoen)])
    lo, hi = sp.min(axis=0), sp.max(axis=0)
    c = Vector(((lo + hi) / 2).tolist())
    h = float(max(hi - lo)) * 2.2
    cam = bpy.data.objects.get("cam") or bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    if cam.name not in sc.collection.objects:
        sc.collection.objects.link(cam)
    cam.data.type, cam.data.ortho_scale = "ORTHO", h
    zij = Vector((voor.y, -voor.x, 0)).normalized()  # van opzij, iets van voren
    richting = (zij + voor * 0.4).normalized()
    cam.location = c + richting * 5
    cam.rotation_euler = (-richting).to_track_quat("-Z", "Y").to_euler()
    cam.data.clip_end = 50
    sc.camera = cam
    sc.render.filepath = pad
    arm.hide_render = True
    bpy.ops.render.render(write_still=True)


def main():
    arm, meshes = laden()
    b = been(arm)
    R = punten(meshes)
    E = [randen(o) for o in meshes]
    alle = np.concatenate(R)
    hoogte = float(alle[:, 2].max() - alle[:, 2].min())
    weigen = voetgewicht(meshes, b[2])
    schoen = [w >= 0.5 for w in weigen]
    pose(arm, b)
    Peigen = punten(meshes)
    uit = {"model": NAAM, "label": LABEL, "blender": bpy.app.version_string, "dij": b[0], "knie": b[1],
           "voet": b[2], "dij_graden": DIJ, "knie_graden": KNIE,
           "eigen": meet(R, Peigen, Peigen, schoen, E, hoogte, weigen)}
    if LABEL == "eigen" or not os.path.exists(os.path.join(UIT, f"{NAAM}-eigen.png")):
        render(arm, meshes, schoen, os.path.join(UIT, f"{NAAM}-eigen.png"), b[3])
    rust(arm)
    strip(meshes)
    r = kern.bind(meshes, arm)
    wcb = voetgewicht(meshes, b[2])
    pose(arm, b)
    P = punten(meshes)
    uit["clickbind"] = meet(R, P, Peigen, schoen, E, hoogte, wcb)
    uit["clickbind"]["lege_punten"] = r.get("lege_punten")
    uit["clickbind"]["pose_waarschuwingen"] = r.get("pose_waarschuwingen")
    render(arm, meshes, schoen, os.path.join(UIT, f"{NAAM}-{LABEL}.png"), b[3])
    with open(os.path.join(UIT, f"{NAAM}-{LABEL}.json"), "w", encoding="utf-8") as f:
        json.dump(uit, f, indent=1, default=str)
    print("CB_SCHOEN", json.dumps(uit, default=str), flush=True)


main()
