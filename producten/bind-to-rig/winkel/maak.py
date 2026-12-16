"""Winkelbeelden Click Bind (gratis): echte Blender-renders, daarna alleen tekst erbij.

Blender-stappen (5.3.0, achtergrond):
  blender -b --factory-startup -P maak.py -- binden <model.glb> <click_bind.zip> <werkmap> <naam>
      laadt het model met de glTF-import (bone_heuristic TEMPERANCE), haalt de eigen gewichten weg, maakt twee
      gelijke kopieën met dezelfde rig: links Ctrl+P > With Automatic Weights, rechts de echte extensie uit de zip
      (bpy.ops.object.click_bind). Telt de punten zonder gewicht en schrijft <werkmap>/<naam>.blend en -meting.json.
  blender -b <werkmap>/avatar.blend --factory-startup -P maak.py -- beelden <werkmap>
  blender -b <werkmap>/cesium.blend --factory-startup -P maak.py -- cesium <werkmap>
  blender -b <werkmap>/avatar.blend --factory-startup -P maak.py -- clip <werkmap>
Opmaak (gewone Python met Pillow, plus ffmpeg): python3 opmaak.py <werkmap> <uitmap>
"""
import json
import math
import os
import sys

import bpy
from mathutils import Matrix, Vector

ARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
AW, CB = "Automatic Weights", "Click Bind"


# ================================================================ Blender
def leeg():
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)


def alleen(actief, *ook):
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    for o in (actief, *ook):
        o.select_set(True)
    bpy.context.view_layer.objects.active = actief


def lege_punten(obj, botten):
    idx = {g.index for g in obj.vertex_groups if g.name in botten}
    return sum(1 for v in obj.data.vertices if sum(g.weight for g in v.groups if g.group in idx) <= 1e-6)


def binden(model, zip_, werk, naam):
    os.makedirs(werk, exist_ok=True)
    bpy.ops.extensions.package_install_files(filepath=zip_, repo="user_default", enable_on_install=True)
    leeg()
    bpy.ops.import_scene.gltf(filepath=model, bone_heuristic="TEMPERANCE")
    arm = max((o for o in bpy.context.scene.objects if o.type == "ARMATURE"), key=lambda a: len(a.data.bones))
    meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"
              and any(m.type == "ARMATURE" and m.object == arm for m in o.modifiers)]
    for o in [o for o in bpy.context.scene.objects if o.type == "MESH" and o not in meshes]:
        bpy.data.objects.remove(o)
    for a in [o for o in bpy.context.scene.objects if o.type == "ARMATURE"]:
        a.animation_data_clear()
    for o in meshes:  # eigen gewichten van de maker weg, zoals in proef/meet.py
        mw = o.matrix_world.copy()
        o.parent = None
        o.matrix_world = mw
        for m in [m for m in o.modifiers if m.type == "ARMATURE"]:
            o.modifiers.remove(m)
        o.vertex_groups.clear()
    arm.data.pose_position = "POSE"
    for pb in arm.pose.bones:
        pb.matrix_basis = Matrix()
    botten = {b.name for b in arm.data.bones if b.use_deform}
    hoogte = max((o.matrix_world @ Vector(c)).z for o in meshes for c in o.bound_box)
    dx = hoogte * 0.95
    # kopie voor Click Bind
    a2 = arm.copy()
    a2.data = arm.data.copy()
    bpy.context.scene.collection.objects.link(a2)
    m2 = []
    for o in meshes:
        n = o.copy()
        n.data = o.data.copy()
        bpy.context.scene.collection.objects.link(n)
        m2.append(n)
    S = 1 if voor_richting(arm) == -1 else -1  # Automatic Weights links in beeld
    for o in [arm] + meshes:
        o.location.x -= S * dx / 2
        o["kant"] = "aw"
    for o in [a2] + m2:
        o.location.x += S * dx / 2
        o["kant"] = "cb"
    bpy.context.view_layer.update()
    meting = {"blender": bpy.app.version_string, "model": os.path.basename(model), "import": "glTF, bone_heuristic=TEMPERANCE",
              "meshes": len(meshes), "punten": sum(len(o.data.vertices) for o in meshes),
              "botten_vervormend": len(botten)}
    alleen(arm, *meshes)
    try:
        r = bpy.ops.object.parent_set(type="ARMATURE_AUTO")
    except RuntimeError as e:
        r = str(e)
    print("CBW_CTRLP", r, flush=True)
    meting[AW] = {"operator": str(r), "lege_punten": sum(lege_punten(o, botten) for o in meshes)}
    alleen(a2, *m2)
    r = bpy.ops.object.click_bind()
    last = bpy.context.window_manager.get("click_bind_last")
    print("CBW_CLICKBIND", r, last, flush=True)
    meting[CB] = {"operator": str(r), "melding": str(last) if last is not None else None,
                  "lege_punten": sum(lege_punten(o, botten) for o in m2)}
    for t, ms in ((AW, meshes), (CB, m2)):
        gebruikt = {g.name for o in ms for g in o.vertex_groups if g.name in botten
                    and any(any(x.group == g.index and x.weight > 1e-4 for x in v.groups) for v in o.data.vertices)}
        meting[t]["botten_met_gewicht"] = len(gebruikt)
    print("CBW_METING " + json.dumps(meting), flush=True)
    with open(os.path.join(werk, f"{naam}-meting.json"), "w", encoding="utf-8") as f:
        json.dump(meting, f, indent=1)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(werk, f"{naam}.blend"))
    import shutil  # extensie weer weg uit de echte Blender van de gebruiker
    bpy.ops.preferences.addon_disable(module="bl_ext.user_default.click_bind")
    shutil.rmtree(os.path.join(bpy.utils.user_resource("EXTENSIONS", path="user_default"), "click_bind"), ignore_errors=True)


# ---------------------------------------------------------------- scène
def kanten():
    arms = {o["kant"]: o for o in bpy.data.objects if o.type == "ARMATURE" and "kant" in o}
    meshes = {k: [o for o in bpy.data.objects if o.type == "MESH" and o.get("kant") == k] for k in arms}
    return arms, meshes


def voor_richting(arm):
    """-1: gezicht naar -Y, +1: naar +Y (VRoid uit glTF kijkt naar +Y)."""
    oog = next((b for b in arm.data.bones if "eye" in b.name.lower()), None)
    hoofd = next((b for b in arm.data.bones if "head" in b.name.lower()), None)
    if oog and hoofd:
        return -1 if (arm.matrix_world @ oog.head_local).y < (arm.matrix_world @ hoofd.head_local).y else 1
    return -1


def plaatje(naam, kleur):
    im = bpy.data.images.get(naam) or bpy.data.images.new(naam, 8, 8)
    im.generated_color = kleur
    m = bpy.data.materials.new(naam)
    m.use_nodes = True
    n = m.node_tree.nodes.new("ShaderNodeTexImage")
    n.image = im
    nt = m.node_tree
    for x in [x for x in nt.nodes if x.type == "BSDF_PRINCIPLED"]:
        nt.nodes.remove(x)
    em = nt.nodes.new("ShaderNodeEmission")  # vlak oranje, zoals de onbelichte VRoid-stof
    nt.links.new(n.outputs["Color"], em.inputs["Color"])
    nt.links.new(em.outputs["Emission"], next(x for x in nt.nodes if x.type == "OUTPUT_MATERIAL").inputs["Surface"])
    nt.nodes.active = n
    m.diffuse_color = kleur
    return m


def wit_als_leeg():
    """Meshes zonder beeldtextuur krijgen een egale kleur, anders tekent Workbench ze roze."""
    im = bpy.data.images.get("egaal") or bpy.data.images.new("egaal", 8, 8)
    im.generated_color = (0.78, 0.74, 0.70, 1)
    for m in bpy.data.materials:
        if m.use_nodes and not any(n.type == "TEX_IMAGE" and n.image for n in m.node_tree.nodes):
            n = m.node_tree.nodes.new("ShaderNodeTexImage")
            n.image = im
            m.node_tree.nodes.active = n


def staafjes(arm, namen, mat, dikte):
    """Dunne staafjes van kop naar staart van de echte posebotten (wereldruimte, na het poseren), zodat je
    ziet waar de rig staat. Opnieuw aanroepen werkt het object bij."""
    naam = "staaf_" + arm.name
    if naam in bpy.data.objects:
        bpy.data.objects.remove(bpy.data.objects[naam])
    bpy.context.view_layer.update()
    mw, seg, vs, fs = arm.matrix_world, 12, [], []
    pbs = [arm.pose.bones[n] for n in namen]
    punten = [mw @ pb.head for pb in pbs] + [mw @ pbs[-1].tail]   # van gewricht naar gewricht
    for k, t in zip(punten, punten[1:]):
        as_ = (t - k).normalized()
        u = as_.cross(Vector((0, 0, 1)) if abs(as_.z) < 0.9 else Vector((1, 0, 0))).normalized()
        w = as_.cross(u)
        o = len(vs)
        for p in (k, t):
            vs += [p + (u * math.cos(2 * math.pi * i / seg) + w * math.sin(2 * math.pi * i / seg)) * dikte for i in range(seg)]
        fs += [(o + i, o + (i + 1) % seg, o + seg + (i + 1) % seg, o + seg + i) for i in range(seg)]
        fs += [tuple(o + i for i in range(seg))[::-1], tuple(o + seg + i for i in range(seg))]
    me = bpy.data.meshes.new(naam)
    me.from_pydata(vs, [], fs)
    me.materials.append(mat)
    ob = bpy.data.objects.new(naam, me)
    bpy.context.scene.collection.objects.link(ob)
    ob.show_in_front = True
    return ob


def arm_keten(arm, kant_x, S):
    """[bovenarm, onderarm, hand] aan de kant die in beeld rechts staat (S*x groot)."""
    mw = arm.matrix_world
    mid = mw.translation.x
    def zoek(sleutel):
        kand = [b for b in arm.data.bones if sleutel in b.name.lower() and "twist" not in b.name.lower()
                and not b.name.lower().endswith("_end")]
        kand = [b for b in kand if ((mw @ b.head_local).x - mid) * S * kant_x > 0.05]
        return min(kand, key=lambda b: len(b.parent_recursive)) if kand else None
    hand = zoek("hand")
    if hand:
        return [hand.parent.parent, hand.parent, hand]
    kand = [b for b in arm.data.bones if "arm" in b.name.lower() and ((mw @ b.head_local).x - mid) * S * kant_x > 0.05]
    return sorted(kand, key=lambda b: len(b.parent_recursive))[:3]  # zonder handbot (CesiumMan): de armketen


def draai_wereld(arm, naam, as_, graden, omhoog=True):
    pb = arm.pose.bones[naam]
    bpy.context.view_layer.update()
    mw = arm.matrix_world
    kop = pb.head.copy()
    s0 = (mw @ pb.tail).z
    as_l = (mw.to_3x3().inverted() @ Vector(as_)).normalized()
    oud = pb.matrix.copy()
    for g in (graden, -graden):
        pb.matrix = Matrix.Translation(kop) @ Matrix.Rotation(math.radians(g), 4, as_l) @ Matrix.Translation(-kop) @ oud
        bpy.context.view_layer.update()
        if ((mw @ pb.tail).z > s0) == omhoog:
            return
    pb.matrix = oud


def arm_op(arm, keten, f=1.0):
    for pb in arm.pose.bones:
        pb.matrix_basis = Matrix()
    bpy.context.view_layer.update()
    draai_wereld(arm, keten[0].name, (0, 1, 0), 60 * f)
    if len(keten) > 1:
        draai_wereld(arm, keten[1].name, (0, 1, 0), 20 * f)


def instellen(res, engine="BLENDER_EEVEE", samples=16):
    sc = bpy.context.scene
    sc.render.engine = engine
    if engine == "BLENDER_EEVEE":
        sc.eevee.taa_render_samples = samples
    sc.display.shading.light = "STUDIO"
    sc.display.shading.color_type = "TEXTURE"
    sc.display.shading.show_cavity = False
    sc.display.shading.show_shadows = False
    sc.display.render_aa = "16"
    sc.view_settings.view_transform = "Standard"
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.resolution_percentage = 100
    sc.render.film_transparent = False
    sc.world = sc.world or bpy.data.worlds.new("w")
    sc.world.color = (0.80, 0.82, 0.85)
    sc.world.use_nodes = True
    bg = sc.world.node_tree.nodes.get("Background")
    bg.inputs[0].default_value, bg.inputs[1].default_value = (0.80, 0.82, 0.85, 1), 1.0
    sc.render.image_settings.file_format = "PNG"


def camera(midden, ortho, S, hoek_z=0.0, hoek_x=0.0):
    sc = bpy.context.scene
    cam = sc.camera or bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    if cam.name not in sc.collection.objects:
        sc.collection.objects.link(cam)
    cam.data.type, cam.data.ortho_scale = "ORTHO", ortho
    cam.data.clip_end = 100
    rz = (0 if S == 1 else math.pi) + math.radians(hoek_z)
    rx = math.radians(90 - hoek_x)
    rot = Matrix.Rotation(rz, 3, "Z") @ Matrix.Rotation(rx, 3, "X")
    cam.rotation_euler = rot.to_euler()
    cam.location = Vector(midden) - rot @ Vector((0, 0, -1)) * 20
    sc.camera = cam
    return cam


def in_beeld(p):
    """Wereldpunt naar pixel (x, y van linksboven) in de huidige camera."""
    from bpy_extras.object_utils import world_to_camera_view
    sc = bpy.context.scene
    bpy.context.view_layer.update()
    v = world_to_camera_view(sc, sc.camera, p)
    return [round(v.x * sc.render.resolution_x), round((1 - v.y) * sc.render.resolution_y)]


def toppen(arms, ketens):
    a = arms["aw"]
    return {"rig_top": in_beeld(a.matrix_world @ a.pose.bones[ketens["aw"][-1].name].tail),
            "schouder": in_beeld(a.matrix_world @ a.pose.bones[ketens["aw"][0].name].head)}


def render(pad):
    bpy.context.scene.render.filepath = pad
    bpy.ops.render.render(write_still=True)
    print("CBW_RENDER", pad, flush=True)


def scene_klaar():
    arms, meshes = kanten()
    VOOR = voor_richting(arms["cb"])
    S = 1 if VOOR == -1 else -1          # S*x = naar rechts in beeld
    if S * (arms["aw"].location.x - arms["cb"].location.x) > 0:
        raise SystemExit("Automatic Weights staat niet links in beeld")
    wit_als_leeg()
    oranje = plaatje("rig", (1.0, 0.45, 0.05, 1))
    ketens = {k: arm_keten(a, 1, S) for k, a in arms.items()}
    zs = [(o.matrix_world @ Vector(c)).z for ms in meshes.values() for o in ms for c in o.bound_box]
    return arms, meshes, ketens, S, min(zs), max(zs), oranje


def rig_tonen(arms, ketens, mat):
    """Alleen links (Automatic Weights): daar staat de mesh stil en zie je anders niet dat het bot omhoog ging."""
    staafjes(arms["aw"], [b.name for b in ketens["aw"]], mat, 0.012)


def beelden(werk):
    arms, meshes, ketens, S, z0, z1, oranje = scene_klaar()
    h = z1 - z0
    for k, a in arms.items():
        arm_op(a, ketens[k])
    rig_tonen(arms, ketens, oranje)
    xm = sum(a.location.x for a in arms.values()) / 2
    instellen((1920, 1080))
    camera((xm, 0, z0 + h * 0.655), h * 2.4, S)
    pos = {"hoofd": toppen(arms, ketens)}
    render(os.path.join(werk, "hoofd.png"))
    instellen((1200, 1200))
    camera((xm, 0, z0 + h * 0.625), h * 1.45, S)   # buitenste handen vallen buiten beeld, figuren groter
    pos["vierkant"] = toppen(arms, ketens)
    render(os.path.join(werk, "vierkant.png"))
    # donkere stijl (2:1 Superhive, 16:9 extensions.blender.org, vierkant Gumroad): figuren op een doorzichtige
    # achtergrond, opmaak.py zet er de achtergrond en tekst bij. Onderkant net onder de voeten.
    for naam, res, ortho in (("breed", (1800, 1200), 2.3), ("zestien", (1500, 1080), 2.1), ("vierkant-d", (1200, 960), 1.8)):
        instellen(res)
        bpy.context.scene.render.film_transparent = True
        camera((xm, 0, z0 - h * 0.03 + h * ortho * res[1] / res[0] / 2), h * ortho, S)
        pos[naam] = toppen(arms, ketens)
        pos[naam]["koppen"] = [in_beeld(arms[k].matrix_world @ next(b for b in arms[k].pose.bones if "head" in b.name.lower()).tail) for k in ("aw", "cb")]
        pos[naam]["hand_cb"] = in_beeld(arms["cb"].matrix_world @ arms["cb"].pose.bones[ketens["cb"][-1].name].tail)
        render(os.path.join(werk, naam + ".png"))
    with open(os.path.join(werk, "posities.json"), "w") as f:
        json.dump(pos, f)
    # meetbeeld: zelfde pose, links; de tekstplaat komt rechts
    instellen((1200, 1080))
    camera((xm, 0, z0 + h * 0.75), h * 2.05, S)
    render(os.path.join(werk, "meet.png"))
    # handen: alleen Click Bind, vingers gebogen, beide handen
    a = arms["cb"]
    for pb in a.pose.bones:
        pb.matrix_basis = Matrix()
    for o in [o for o in bpy.data.objects if o.name.startswith("staaf_")]:
        o.hide_render = True
    import importlib.util
    spec = importlib.util.spec_from_file_location("botten", os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "click_bind", "botten.py"))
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
    for i, hb in enumerate(handen[:1]):
        pb = a.pose.bones[hb.name]
        pts = [a.matrix_world @ pb.head] + [a.matrix_world @ a.pose.bones[c.name].tail for c in hb.children_recursive]
        c = sum(pts, Vector()) / len(pts)
        r = max((p - c).length for p in pts)
        zij = 1 if ((c.x - a.location.x) * S) > 0 else -1
        instellen((1920, 1080))   # schuin van voren en iets van onder: je kijkt in de gebogen vingers
        camera(c + Vector((0, 0, r * 0.13)), r * 2.6, S, hoek_z=-40 * zij, hoek_x=-20)
        render(os.path.join(werk, "hand.png"))
    # grens: gebogen knie bij Click Bind
    for pb in a.pose.bones:
        pb.matrix_basis = Matrix()
    bpy.context.view_layer.update()
    mw = a.matrix_world
    dij = [b for b in a.data.bones if "upperleg" in b.name.lower() or "thigh" in b.name.lower()]
    dij = max(dij, key=lambda b: ((mw @ b.head_local).x - a.location.x) * S)
    knie = max(dij.children, key=lambda b: len(b.children_recursive))
    VOOR = -S
    for naam, g, richting in ((dij.name, 60, 1), (knie.name, 85, -1)):
        pbk = a.pose.bones[naam]   # dij naar voren (tail zo ver mogelijk naar het gezicht), knie terug (zo ver mogelijk weg)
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
    for o in meshes["aw"] + [arms["aw"]]:
        o.hide_render = True
    instellen((960, 1080))
    cam = camera((a.location.x, 0, z0 + h * 0.56), h * 1.3, S, hoek_z=-65, hoek_x=8)
    cam.location += cam.rotation_euler.to_matrix() @ Vector((h * 0.3, 0, 0))   # figuur links in het vak, ruimte voor de uitsnede
    render(os.path.join(werk, "knie.png"))
    voet = a.pose.bones[max(knie.children, key=lambda b: len(b.children_recursive)).name]
    c = mw @ voet.head
    instellen((960, 1080))
    camera((c.x, c.y, c.z - h * 0.02), h * 0.30, S, hoek_z=-65, hoek_x=8)
    render(os.path.join(werk, "knie-zoom.png"))


def cesium(werk):
    arms, meshes, ketens, S, z0, z1, oranje = scene_klaar()
    h = z1 - z0
    for k, a in arms.items():
        arm_op(a, ketens[k], 0.8)
    xm = sum(a.location.x for a in arms.values()) / 2
    instellen((960, 1080), "BLENDER_WORKBENCH")   # Eevee maakt de CesiumMan-textuur doorzichtig
    camera((xm, 0, z0 + h * 0.6), h * 2.3, S)
    render(os.path.join(werk, "cesium.png"))


def clip(werk):
    arms, meshes, ketens, S, z0, z1, oranje = scene_klaar()
    h = z1 - z0
    sc = bpy.context.scene
    fps, start, op, eind = 30, 15, 150, 195           # 6,5 s: stil, 4,5 s omhoog, 1,5 s stil
    sc.render.fps, sc.frame_start, sc.frame_end = fps, 1, eind
    for k, a in arms.items():
        for f, frac in ((1, 0), (start, 0), (op, 1), (eind, 1)):
            arm_op(a, ketens[k], frac if frac else 1e-4)
            for b in ketens[k][:2]:
                pb = a.pose.bones[b.name]
                pb.rotation_mode = "QUATERNION"
                pb.keyframe_insert("rotation_quaternion", frame=f)
                pb.keyframe_insert("location", frame=f)
    xm = sum(a.location.x for a in arms.values()) / 2
    instellen((1500, 1080))   # zelfde kader als het 16:9-hoofdbeeld ("zestien"), doorzichtig
    sc.render.film_transparent = True
    camera((xm, 0, z0 - h * 0.03 + h * 2.1 * 1080 / 1500 / 2), h * 2.1, S)
    os.makedirs(os.path.join(werk, "clip"), exist_ok=True)
    for f in range(1, eind + 1):  # per beeld: pose uit de sleutels, staafjes bijwerken, renderen
        sc.frame_set(f)
        rig_tonen(arms, ketens, oranje)
        sc.render.filepath = os.path.join(werk, "clip", f"f{f:04d}.png")
        bpy.ops.render.render(write_still=True)


if ARGS:
    {"binden": lambda: binden(*ARGS[1:5]), "beelden": lambda: beelden(ARGS[1]),
     "cesium": lambda: cesium(ARGS[1]), "clip": lambda: clip(ARGS[1])}[ARGS[0]]()
