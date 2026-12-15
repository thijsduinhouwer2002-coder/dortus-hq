"""Testset Click Bind: per model Ctrl+P tegen het prototype (v0) tegen Click Bind (v0.1), zelfde rig, zelfde pose.

Draaien:  blender -b --factory-startup --python-exit-code 1 -P meet.py -- <model> <uitmap> [apose]
<model>: pad naar een .glb/.vrm-glb met eigen gewichten (die gaan er eerst af), of "rommelig-a" (eigen figuur in
A-pose: armen 1 cm van de jas, 3 cm van het lijf, benen tegen elkaar). Met "apose" worden de armen van een T-pose-model eerst
omlaag gezet en dat wordt de nieuwe rustvorm (met de eigen gewichten van het model, die daarna weg gaan).

Meet: punten zonder gewicht, botten met gewicht, lekken (gewicht op een ledemaat waar het model zelf 0 heeft),
tijd, piek-RAM. Schrijft <naam>-verslag.json en <naam>-voor-na.png (en bij handen <naam>-hand.png).
"""
import json
import math
import os
import re
import sys
import time

import bpy
import numpy as np
from mathutils import Matrix, Vector

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
sys.path.insert(0, os.path.dirname(HIER))
import bind_to_rig  # noqa: E402  prototype v0, ter vergelijking
import proef  # noqa: E402
from click_bind import kern  # noqa: E402

ARGS = sys.argv[sys.argv.index("--") + 1:]
MODEL, UIT = ARGS[0], ARGS[1]
APOSE = "apose" in ARGS[2:]
STRIKT = "strikt" in ARGS[2:]
NAAM = (os.path.splitext(os.path.basename(MODEL))[0] + ("-apose" if APOSE else "") + ("-strikt" if STRIKT else "")).lower()


# ---------------------------------------------------------------- laden
def laden():
    proef.leeg_maken()
    if MODEL == "rommelig-a":
        return rommelig_a()
    # TEMPERANCE: botten wijzen naar hun kind, zoals na import met de VRM-add-on of uit Mixamo.
    # Met de standaard (BLENDER) wijzen alle botten recht omhoog en faalt heat weighting overal.
    bpy.ops.import_scene.gltf(filepath=MODEL, bone_heuristic="TEMPERANCE")
    arm = max((o for o in bpy.context.scene.objects if o.type == "ARMATURE"), key=lambda a: len(a.data.bones))
    meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"
              and any(m.type == "ARMATURE" and m.object == arm for m in o.modifiers)]
    for o in [o for o in bpy.context.scene.objects if o.type == "MESH" and o not in meshes]:
        bpy.data.objects.remove(o)
    return arm, meshes


def rommelig_a():
    """Eigen rommelig figuur in A-pose: armen hangen 1 cm naast het lijf, benen raken elkaar."""
    delen = []
    d = delen.append
    d(proef._cil(0.17, (0, 0, 0.88), (0, 0, 1.48), 20, 10))
    d(proef._bol(0.12, (0, 0, 1.64)))
    d(proef._bol(0.12, (0, 0, 1.64)))                                    # dubbel hoofd
    for s in (1, -1):
        d(proef._cil(0.055, (s * 0.255, 0, 1.42), (s * 0.255, 0, 0.80), 12, 14))   # arm, 1 cm van de jas
        d(proef._cil(0.075, (s * 0.075, 0, 0.98), (s * 0.075, 0, 0.02), 14, 14))   # been, raakt het andere
        d(proef._cil(0.068, (s * 0.255, 0, 1.44), (s * 0.255, 0, 1.12), 12, 6, doppen=False))  # mouw, open
    d(proef._cil(0.19, (0, 0, 0.92), (0, 0, 1.46), 24, 10, doppen=False))  # jas, open
    allv, allf = [], []
    for vs, fs in delen:
        o = len(allv)
        allv += [tuple(v) for v in vs]
        allf += [tuple(i + o for i in f) for f in fs]
    me = bpy.data.meshes.new("rommelig")
    me.from_pydata(allv, [], allf)
    obj = bpy.data.objects.new("rommelig", me)
    bpy.context.scene.collection.objects.link(obj)
    botten = [("hips", (0, 0, 0.92), (0, 0, 1.18), None), ("chest", (0, 0, 1.18), (0, 0, 1.44), "hips"),
              ("head", (0, 0, 1.50), (0, 0, 1.80), "chest")]
    for s, k in ((1, "L"), (-1, "R")):
        botten += [(f"upper_arm.{k}", (s * 0.255, 0, 1.42), (s * 0.255, 0, 1.12), "chest"),
                   (f"forearm.{k}", (s * 0.255, 0, 1.12), (s * 0.255, 0, 0.82), f"upper_arm.{k}"),
                   (f"thigh.{k}", (s * 0.075, 0, 0.95), (s * 0.075, 0, 0.50), "hips"),
                   (f"shin.{k}", (s * 0.075, 0, 0.50), (s * 0.075, 0, 0.05), f"thigh.{k}")]
    ad = bpy.data.armatures.new("rig")
    arm = bpy.data.objects.new("rig", ad)
    bpy.context.scene.collection.objects.link(arm)
    kern._alleen(arm, arm)
    bpy.ops.object.mode_set(mode="EDIT")
    for n, k, s, p in botten:
        b = ad.edit_bones.new(n)
        b.head, b.tail = k, s
        if p:
            b.parent = ad.edit_bones[p]
    bpy.ops.object.mode_set(mode="OBJECT")
    return arm, [obj]


# ---------------------------------------------------------------- botten zoeken en poseren
def _diepte(b):
    return len(b.parent_recursive)


def ketens(arm):
    """{'arm': {+1: [boven, onder], -1: [...]}, 'been': ..., 'hoofd': bot}"""
    kant, mid, marge = kern._kanten(arm, [b.name for b in arm.data.bones])
    k = dict(zip([b.name for b in arm.data.bones], kant))
    uit = {"arm": {1: [], -1: []}, "been": {1: [], -1: []}}
    for b in arm.data.bones:
        n = b.name.lower()
        if not k[b.name]:
            continue
        if "hand" in n or "palm" in n:
            continue
        if re.search(r"arm", n) and not re.search(r"forearm.*twist|sec", n):
            uit["arm"][int(k[b.name])].append(b)
        elif re.search(r"leg|thigh|shin", n) and "foot" not in n:
            uit["been"][int(k[b.name])].append(b)
    for d in ("arm", "been"):
        for s in (1, -1):
            uit[d][s] = sorted(uit[d][s], key=_diepte)[:2]
    hoofden = [b for b in arm.data.bones if "head" in b.name.lower()]
    uit["hoofd"] = min(hoofden, key=_diepte) if hoofden else None
    return uit


def draai(arm, naam, as_, graden, regel):
    """Draai een posebot om een wereldas door zijn kop; regel kiest de richting: 'op', 'neer', 'uit', 'voor'."""
    pb = arm.pose.bones[naam]
    bpy.context.view_layer.update()
    mw = arm.matrix_world
    kop = pb.head.copy()

    def staart():
        bpy.context.view_layer.update()
        return mw @ pb.tail
    s0 = staart()
    as_l = (mw.to_3x3().inverted() @ Vector(as_)).normalized()
    oud = pb.matrix.copy()
    for g in (graden, -graden):
        r = Matrix.Translation(kop) @ Matrix.Rotation(math.radians(g), 4, as_l) @ Matrix.Translation(-kop)
        pb.matrix = r @ oud
        s1 = staart()
        goed = {"op": s1.z > s0.z, "neer": s1.z < s0.z, "uit": abs(s1.x - MIDX) > abs(s0.x - MIDX),
                "voor": (s1.y - s0.y) * VOOR > 0, "achter": (s1.y - s0.y) * VOOR < 0,
                "opuit": (s1.z - s0.z) + 2 * (abs(s1.x - MIDX) - abs(s0.x - MIDX)) > 0}[regel]
        if goed:
            return
    pb.matrix = oud


MIDX, VOOR = 0.0, -1


def pose(arm, k, handen):
    kern._alleen(arm)
    bpy.ops.object.mode_set(mode="POSE")
    for s in (1, -1):
        a = k["arm"][s]
        if a:
            r = arm.matrix_world.to_3x3() @ (a[0].tail_local - a[0].head_local)
            regel = "op" if abs(r.z) < 0.5 * r.length else "uit"  # T-pose omhoog, A-pose opzij
            draai(arm, a[0].name, (0, 1, 0), 60, regel)
            if len(a) > 1:
                draai(arm, a[1].name, (0, 1, 0), 30, regel)
    b = k["been"]
    if b[1]:
        draai(arm, b[1][0].name, (0, 1, 0), 25, "uit")
    if b[-1]:
        draai(arm, b[-1][0].name, (1, 0, 0), 50, "voor")
        if len(b[-1]) > 1:
            draai(arm, b[-1][1].name, (1, 0, 0), 70, "achter")
    if k["hoofd"]:
        draai(arm, k["hoofd"].name, (0, 1, 0), 20, "uit")
    for h in handen:
        for c in h.children_recursive:
            if c.use_deform:
                pb = arm.pose.bones[c.name]
                pb.rotation_mode = "XYZ"
                pb.rotation_euler = (math.radians(45), 0, 0)  # buigen om de eigen X-as
    bpy.ops.object.mode_set(mode="OBJECT")


def apose_maken(arm, meshes, k):
    """T-pose naar A-pose: armen 55 graden omlaag met de eigen gewichten, dan wordt dat de rustvorm."""
    kern._alleen(arm)
    bpy.ops.object.mode_set(mode="POSE")
    for s in (1, -1):
        if k["arm"][s]:
            draai(arm, k["arm"][s][0].name, (0, 1, 0), 62, "neer")
    bpy.ops.object.mode_set(mode="OBJECT")
    for o in meshes:
        if o.data.shape_keys:
            o.shape_key_clear()
        kern._alleen(o)
        m = next(m for m in o.modifiers if m.type == "ARMATURE")
        bpy.ops.object.modifier_apply(modifier=m.name)
        o.modifiers.new("Armature", "ARMATURE").object = arm
    kern._alleen(arm)
    bpy.ops.object.mode_set(mode="POSE")
    bpy.ops.pose.armature_apply(selected=False)
    bpy.ops.object.mode_set(mode="OBJECT")


# ---------------------------------------------------------------- meten
def matrix(obj, botten):
    idx = {obj.vertex_groups[n].index: j for j, n in enumerate(botten) if n in obj.vertex_groups}
    W = np.zeros((len(obj.data.vertices), len(botten)), dtype=np.float32)
    for vt in obj.data.vertices:
        for g in vt.groups:
            j = idx.get(g.group)
            if j is not None:
                W[vt.index, j] = g.weight
    return W


def ledematen(arm, botten):
    """Per bot een ledemaat: arm of been met kant (het bovenste voorouder-bot aan dezelfde kant, als die
    keten een arm of been is), anders 'midden' (romp, hoofd, haar, rok, borst)."""
    kant, _, _ = kern._kanten(arm, [b.name for b in arm.data.bones])
    k = dict(zip([b.name for b in arm.data.bones], kant))
    uit = []
    for n in botten:
        b = arm.data.bones[n]
        if not k[n]:
            uit.append("midden")
            continue
        top = b
        for p in b.parent_recursive:
            if k[p.name] == k[n]:
                top = p
        ketting = [top] + list(top.children_recursive)
        ledemaat = any(re.search(r"arm|leg|thigh|shin|shoulder", x.name.lower()) and "sec" not in x.name.lower()
                       for x in ketting)
        uit.append(top.name if ledemaat else "midden")
    return uit


def lekken(W, GT, led):
    """Punten met > 0,1 gewicht op een arm of been waar het model zelf < 0,01 heeft."""
    namen = sorted(set(led) - {"midden"})
    L = np.array([[1.0 if l == n else 0.0 for n in namen] for l in led], dtype=np.float32)
    w, g = W @ L, GT @ L
    return int(((w > 0.1) & (g < 0.01)).any(axis=1).sum())


def lekken_rommelig(obj, W, botten):
    """Eigen figuur: lijfpunten onder de oksel met armgewicht, en beenpunten met gewicht van het andere been."""
    co = np.array([v.co[:] for v in obj.data.vertices], dtype=np.float32)
    lijf = (np.abs(co[:, 0]) < 0.18) & (np.hypot(co[:, 0], co[:, 1]) > 0.165) & (np.hypot(co[:, 0], co[:, 1]) < 0.175) \
        & (co[:, 2] > 0.95) & (co[:, 2] < 1.25)
    arm = [j for j, n in enumerate(botten) if "arm" in n]
    a = int((lijf & (W[:, arm].sum(axis=1) > 0.1)).sum())
    been = 0
    for s, k in ((1, "R"), (-1, "L")):
        mijn = (co[:, 0] * s > 0.02) & (co[:, 2] < 0.85) & (np.abs(co[:, 0] - s * 0.075) < 0.08)
        ander = [j for j, n in enumerate(botten) if n.endswith("." + k) and ("thigh" in n or "shin" in n)]
        been += int((mijn & (W[:, ander].sum(axis=1) > 0.1)).sum())
    return {"lijf_met_armgewicht": a, "been_met_ander_been": been}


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
        for m in n.modifiers:
            if m.type == "ARMATURE":
                m.object = a2
        m2.append(n)
    return a2, m2


def strip(meshes):
    for o in meshes:
        mw = o.matrix_world.copy()
        o.parent = None
        o.matrix_world = mw
        for m in [m for m in o.modifiers if m.type == "ARMATURE"]:
            o.modifiers.remove(m)
        o.vertex_groups.clear()


def hand_render(pad, ortho, c):
    """Vierkante close-up, camera kijkt onder KIJKHOEK precies naar punt c."""
    sc = bpy.context.scene
    sc.render.resolution_x = sc.render.resolution_y = 700
    cam = bpy.data.objects.new("cam_hand", bpy.data.cameras.new("cam_hand"))
    sc.collection.objects.link(cam)
    cam.data.type, cam.data.ortho_scale = "ORTHO", ortho
    h = math.radians(proef.KIJKHOEK)
    cam.location = (c.x + 6 * math.sin(h), c.y - 6 * math.cos(h), c.z)
    cam.rotation_euler = (math.radians(90), 0, h)
    sc.camera = cam
    sc.render.filepath = pad
    bpy.ops.render.render(write_still=True)


def main():
    global MIDX, VOOR
    os.makedirs(UIT, exist_ok=True)
    arm, meshes = laden()
    k = ketens(arm)
    if APOSE:
        apose_maken(arm, meshes, k)
    botten = kern._vervormend(arm)
    eigen = any(len(o.vertex_groups) for o in meshes)
    GT = [matrix(o, botten) for o in meshes] if eigen else None
    strip(meshes)
    hoogte = max((o.matrix_world @ Vector(c)).z for o in meshes for c in o.bound_box) - \
        min((o.matrix_world @ Vector(c)).z for o in meshes for c in o.bound_box)
    breed = max(max(o.dimensions.x for o in meshes), hoogte * 0.45)
    DX = max(breed * 1.5, hoogte * 0.85)
    # kijkrichting: hoofd of borst ligt achter de neus... we nemen aan -Y is voor (glTF-import), tenzij VRoid
    VOOR = -1
    oog = next((b for b in arm.data.bones if "eye" in b.name.lower()), None)
    if oog and k["hoofd"]:
        VOOR = -1 if (arm.matrix_world @ oog.head_local).y < (arm.matrix_world @ k["hoofd"].head_local).y else 1

    if VOOR == 1:  # camera van de andere kant: dan staat Ctrl+P toch links in beeld
        DX = -DX
    a0, m0 = arm, meshes                # Ctrl+P links, op het origineel
    a1, m1 = kopie(arm, meshes, 0)      # midden: prototype
    a2, m2 = kopie(arm, meshes, DX)     # Click Bind rechts
    for o in m0:
        o.location.x -= DX
    arm.location.x -= DX
    verslag = {"blender": bpy.app.version_string, "model": NAAM, "botten_vervormend": len(botten),
               "punten": sum(len(o.data.vertices) for o in meshes), "meshes": len(meshes)}
    rij = []
    ram0 = proef.piek_ram_mb()

    kern._alleen(a0, *m0)
    t0 = time.perf_counter()
    bpy.ops.object.parent_set(type="ARMATURE_AUTO")
    rij.append(("Automatic Weights (Ctrl+P)", a0, m0, {"tijd_s": round(time.perf_counter() - t0, 2)}))
    r = bind_to_rig.bind(m1, a1)
    rij.append(("Bind to rig prototype (v0)", a1, m1, {"tijd_s": r["tijd_totaal_s"]}))
    ram1 = proef.piek_ram_mb()
    r = kern.bind(m2, a2, strikt=STRIKT)
    rij.append(("Click Bind v0.1", a2, m2, {"tijd_s": r["tijd_totaal_s"], "rapport": r}))
    verslag["piek_ram_mb"] = {"voor": ram0, "na_v0": ram1, "na_v01": proef.piek_ram_mb()}

    for titel, a, ms, d in rij:
        Ws = [matrix(o, botten) for o in ms]
        d["lege_punten"] = int(sum((W.sum(axis=1) <= 1e-6).sum() for W in Ws))
        d["botten_met_gewicht"] = int(np.any([W.max(axis=0) > 1e-4 for W in Ws], axis=0).sum())
        if GT is not None:
            led = ledematen(a, botten)
            d["lekken"] = sum(lekken(W, G, led) for W, G in zip(Ws, GT))
        elif MODEL == "rommelig-a":
            d["lekken"] = lekken_rommelig(ms[0], Ws[0], botten)
        verslag[titel] = d
    print("CB_VERSLAG " + json.dumps(verslag), flush=True)

    handen = kern.handen(arm)
    MIDX = 0.0
    for titel, a, ms, d in rij:
        MIDX = a.matrix_world.translation.x
        pose(a, ketens(a), [a.data.bones[h.name] for h in handen])
        a.hide_render = True
    huid = proef.materiaal("huid", (0.85, 0.62, 0.48, 1))
    for _, _, ms, _ in rij:
        for o in ms:
            if not o.data.materials:
                o.data.materials.append(huid)
    proef.KIJKHOEK = 20 if VOOR == -1 else 200
    zmax = max((o.matrix_world @ Vector(c)).z for o in m1 for c in o.bound_box)
    zmin = zmax - hoogte
    g = hoogte * 0.045
    for (titel, a, ms, d), x in zip(rij, (-DX, 0, DX)):
        top = zmax + hoogte * 0.27
        proef.tekst(titel, (x, 0, top), g)
        regel = f"{d['lege_punten']} of {verslag['punten']} vertices without weight"
        proef.tekst(regel, (x, 0, top - g * 1.3), g * 0.7)
        lk = d.get("lekken")
        if isinstance(lk, dict):
            lk = sum(lk.values())
        if lk is not None:
            proef.tekst(f"{lk} vertices leaking to another limb", (x, 0, top - g * 2.4), g * 0.7)
    proef.render(os.path.join(UIT, f"{NAAM}-voor-na.png"), ortho=max(3 * abs(DX) + breed, hoogte * 2.1),
                 midden=(0, 0, zmin + hoogte * 0.7))
    delen = []
    for hi, h in enumerate(handen[:2]):  # inzoomen op elke hand van elk figuur, zelfde camera
        _, rad = kern._hand_bol(a2, a2.data.bones[h.name])
        bpy.context.view_layer.update()
        for i, (titel, a, ms, d) in enumerate(rij):
            pb = a.pose.bones[h.name]
            kids = [a.pose.bones[c.name] for c in a.data.bones[h.name].children_recursive]
            pts = [a.matrix_world @ pb.head] + [a.matrix_world @ c.tail for c in kids]
            c = sum(pts, Vector()) / len(pts)
            pad = os.path.join(UIT, f"{NAAM}-hand{hi}-{i}.png")
            hand_render(pad, rad * 3.2, c)
            delen.append(pad)
    verslag["hand_beelden"] = delen
    bpy.context.scene.render.resolution_x, bpy.context.scene.render.resolution_y = 1600, 1000
    with open(os.path.join(UIT, f"{NAAM}-verslag.json"), "w", encoding="utf-8") as f:
        json.dump(verslag, f, indent=1)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(UIT, f"{NAAM}.blend"))


main()
