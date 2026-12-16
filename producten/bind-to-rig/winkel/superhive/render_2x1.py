"""Superhive-galerij Click Bind (2:1): extra Blender-renders op een doorzichtige achtergrond, zodat opmaak_2x1.py ze
in de donkere stijl van het 2:1-hoofdbeeld kan zetten. Zelfde scène, pose en camerahoeken als ../maak.py (die
functies worden hier gewoon gebruikt), alleen andere beeldmaat en film_transparent aan.

  blender -b <werkmap>/avatar.blend --factory-startup -P render_2x1.py -- avatar <uitwerkmap>
  blender -b <werkmap>/cesium.blend --factory-startup -P render_2x1.py -- cesium <uitwerkmap>
"""
import importlib.util
import json
import math
import os
import sys

import bpy
from mathutils import Matrix, Vector

ARGS = sys.argv[sys.argv.index("--") + 1:]
_argv, sys.argv = sys.argv, ["maak"]          # maak.py zonder opdracht laden: alleen de functies
spec = importlib.util.spec_from_file_location("maak", os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "maak.py"))
maak = importlib.util.module_from_spec(spec)
spec.loader.exec_module(maak)
sys.argv = _argv


def instellen(res, engine="BLENDER_EEVEE"):
    maak.instellen(res, engine)
    bpy.context.scene.render.film_transparent = True


def avatar(uit):
    os.makedirs(uit, exist_ok=True)
    arms, meshes, ketens, S, z0, z1, oranje = maak.scene_klaar()
    h = z1 - z0
    pos = {}
    # handen: zelfde pose en hoek als maak.beelden, hand groter in een 1500x1200-vak
    a = arms["cb"]
    spec = importlib.util.spec_from_file_location("botten", os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "click_bind", "botten.py"))
    botten = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(botten)
    handen = botten.handen(a)
    for hb in handen:
        for c in hb.children_recursive:
            if c.use_deform:
                pb = a.pose.bones[c.name]
                pb.rotation_mode = "XYZ"
                pb.rotation_euler = (math.radians(0 if "thumb" in c.name.lower() else -60), 0, 0)
    bpy.context.view_layer.update()
    for o in meshes["aw"] + [arms["aw"]]:
        o.hide_render = True
    hb = handen[0]
    pb = a.pose.bones[hb.name]
    pts = [a.matrix_world @ pb.head] + [a.matrix_world @ a.pose.bones[c.name].tail for c in hb.children_recursive]
    c = sum(pts, Vector()) / len(pts)
    r = max((p - c).length for p in pts)
    zij = 1 if ((c.x - a.location.x) * S) > 0 else -1
    instellen((1500, 1200))
    maak.camera(c + Vector((0, 0, r * 0.05)), r * 2.15, S, hoek_z=-40 * zij, hoek_x=-20)
    maak.render(os.path.join(uit, "hand.png"))
    # knie: zelfde buiging en hoek als maak.beelden
    for pb in a.pose.bones:
        pb.matrix_basis = Matrix()
    bpy.context.view_layer.update()
    mw = a.matrix_world
    dij = [b for b in a.data.bones if "upperleg" in b.name.lower() or "thigh" in b.name.lower()]
    dij = max(dij, key=lambda b: ((mw @ b.head_local).x - a.location.x) * S)
    knie = max(dij.children, key=lambda b: len(b.children_recursive))
    VOOR = -S
    for naam, g, richting in ((dij.name, 60, 1), (knie.name, 85, -1)):
        pbk = a.pose.bones[naam]
        bpy.context.view_layer.update()
        kop = pbk.head.copy()
        oud = pbk.matrix.copy()
        beste = None
        for gg in (g, -g):
            pbk.matrix = Matrix.Translation(kop) @ Matrix.Rotation(math.radians(gg), 4, Vector((1, 0, 0))) @ Matrix.Translation(-kop) @ oud
            bpy.context.view_layer.update()
            score = (mw @ pbk.tail).y * VOOR * richting
            if beste is None or score > beste[0]:
                beste = (score, pbk.matrix.copy())
        pbk.matrix = beste[1]
    bpy.context.view_layer.update()
    instellen((700, 1000))
    maak.camera((a.location.x, 0, z0 + h * 0.5), h * 1.08, S, hoek_z=-65, hoek_x=8)
    maak.render(os.path.join(uit, "knie.png"))
    voet = a.pose.bones[max(knie.children, key=lambda b: len(b.children_recursive)).name]
    c = mw @ voet.head
    instellen((560, 630))
    maak.camera((c.x, c.y, c.z - h * 0.02), h * 0.30, S, hoek_z=-65, hoek_x=8)
    maak.render(os.path.join(uit, "knie-zoom.png"))


def schouder(uit):
    """Meetbeeld: beide figuren apart, bovenlijf schuin van voren, arm omhoog (zelfde pose en staafje als maak.beelden)."""
    os.makedirs(uit, exist_ok=True)
    arms, meshes, ketens, S, z0, z1, oranje = maak.scene_klaar()
    h = z1 - z0
    for k, a in arms.items():
        maak.arm_op(a, ketens[k])
    maak.rig_tonen(arms, ketens, oranje)
    pos = {}
    for k in ("aw", "cb"):
        for kk in ("aw", "cb"):
            for o in meshes[kk] + [arms[kk]]:
                o.hide_render = kk != k
        for o in bpy.data.objects:
            if o.name.startswith("staaf_"):
                o.hide_render = k != "aw"
        a = arms[k]
        instellen((760, 1000))
        maak.camera((a.location.x, 0, z0 + h * 0.75), h * 0.68, S, hoek_z=-25, hoek_x=5)
        pos[k] = maak.toppen(arms, ketens) if k == "aw" else {}
        maak.render(os.path.join(uit, f"schouder-{k}.png"))
    with open(os.path.join(uit, "schouder-pos.json"), "w") as f:
        json.dump(pos, f)


def cesium(uit):
    os.makedirs(uit, exist_ok=True)
    arms, meshes, ketens, S, z0, z1, oranje = maak.scene_klaar()
    h = z1 - z0
    for k, a in arms.items():
        maak.arm_op(a, ketens[k], 0.8)
    xm = sum(a.location.x for a in arms.values()) / 2
    instellen((1100, 1000), "BLENDER_WORKBENCH")
    maak.camera((xm, 0, z0 - h * 0.04 + h * 1.95 * 1000 / 1100 / 2), h * 1.95, S)
    koppen = [maak.in_beeld(arms[k].matrix_world @ max((b.tail for b in arms[k].pose.bones), key=lambda t: (arms[k].matrix_world @ t).z)) for k in ("aw", "cb")]
    with open(os.path.join(uit, "cesium-pos.json"), "w") as f:
        json.dump({"koppen": koppen}, f)
    maak.render(os.path.join(uit, "cesium.png"))


{"avatar": avatar, "cesium": cesium, "schouder": schouder}[ARGS[0]](ARGS[1])
