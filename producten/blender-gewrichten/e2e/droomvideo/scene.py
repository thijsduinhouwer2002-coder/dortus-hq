"""Droomvideo Click Joints Pro: warm bureautafereel, echte delen uit figuur.blend (Figure from rig, 9 gewrichten).
blender -b figuur.blend --python scene.py -- <uitmap> [eerste] [laatste] [stap] [schaal%]
Poses blijven binnen de gemeten gewrichten: scharnieren 0 tot hun bereik (ellebogen en knieen 135, heupen 60, alleen naar
voren), kogels (schouders, nek) hooguit 20 graden kantelen; draaien om de eigen as van een kogel."""
import math, os, sys, random
import bpy, bmesh
import numpy as np
from mathutils import Vector, Matrix, Euler
from mathutils.bvhtree import BVHTree

argv = sys.argv[sys.argv.index("--") + 1:]
UIT = argv[0]
EERSTE = int(argv[1]) if len(argv) > 1 else 0
LAATSTE = int(argv[2]) if len(argv) > 2 else 479
STAP = int(argv[3]) if len(argv) > 3 else 1
PROC = int(argv[4]) if len(argv) > 4 else 100
SAMPLES = int(os.environ.get("SAMPLES", "64"))
os.makedirs(UIT, exist_ok=True)
FPS = 30
sc = bpy.context.scene
MM = 0.001

def log(t): print(f"[scene] {t}", flush=True)

# ---------- delen ----------
P = {o.name.replace("Body ", ""): o for o in sc.objects if o.type == "MESH" and o.get("cj_figuur") and o.visible_get()}
log(f"delen {sorted(P)}")
assert len(P) == 10, P.keys()
ORIG = [o for o in sc.objects if o.name.startswith("ORIG_")]
for o in sc.objects:
    if o.type == "MESH" and o not in P.values() and o not in ORIG:
        o.hide_render = True; o.hide_viewport = True
    if o.type == "ARMATURE":
        o.hide_render = True

# ---------- kleur per vlak uit het dichtstbijzijnde materiaal van de avatar ----------
def gem_kleur(mat):
    """Gemiddelde kleur van de basistextuur van een VRoid-materiaal (lineair)."""
    if mat is None or not mat.use_nodes:
        return None
    for n in mat.node_tree.nodes:
        if n.type == "TEX_IMAGE" and n.image and n.image.size[0] > 0:
            px = np.array(n.image.pixels[:]).reshape(-1, 4)
            a = px[:, 3] > 0.5
            if a.sum() == 0:
                continue
            c = px[a, :3].mean(axis=0)
            return Vector(c)
    for n in mat.node_tree.nodes:
        if n.type == "BSDF_PRINCIPLED":
            return Vector(n.inputs["Base Color"].default_value[:3])
    return None

def srgb(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return Vector([((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c])

# Speelgoedpalet per soort materiaal (VRoid-naam bevat SKIN, HAIR, Tops, Bottoms, Shoes, EYE ...)
PALET = {
    "SKIN": srgb("#F7D9C4"), "HAIR": srgb("#E59A52"), "Tops": srgb("#F4F1EA"), "Bottoms": srgb("#3D5A80"),
    "Accessory": srgb("#E85D75"), "Shoes": srgb("#7A4E3A"), "EyeIris": srgb("#4B3B6B"), "EyeWhite": srgb("#FBFAF7"),
    "Eyeline": srgb("#3A2A2A"), "Eyelash": srgb("#3A2A2A"), "Brow": srgb("#9B5A2E"), "Mouth": srgb("#E8A598"),
    "EyeHighlight": srgb("#FFFFFF"), "EyeExtra": srgb("#4B3B6B"),
}
def palet(naam, gem):
    if gem is not None and not any(w in naam for w in ("EyeHighlight", "EyeWhite")):
        # textuurkleur, iets voller gemaakt (speelgoedplastic)
        m = sum(gem) / 3
        return Vector([max(0.0, min(1.0, m + (x - m) * 1.25)) for x in gem])
    for k in ("EyeHighlight", "EyeIris", "EyeWhite", "EyeExtra", "Eyeline", "Eyelash", "Brow", "Mouth", "Tops",
              "Bottoms", "Accessory", "Shoes", "HAIR", "SKIN"):
        if k in naam:
            return PALET[k]
    return gem or srgb("#CCCCCC")

from mathutils.interpolate import poly_3d_calc
def lin(x): return np.where(x > 0.04045, ((x + 0.055) / 1.055) ** 2.4, x / 12.92)
def tex_info(mat):
    """(pixels HxWx4 lineair, tint) van een VRoid-materiaal (emissie = textuur x tint)."""
    img, tint = None, np.ones(3)
    if mat and mat.use_nodes:
        for n in mat.node_tree.nodes:
            if n.type == "TEX_IMAGE" and n.image and n.image.size[0] > 0 and img is None:
                w, h = n.image.size
                px = np.array(n.image.pixels[:], dtype=np.float32).reshape(h, w, 4)
                px[..., :3] = lin(px[..., :3])
                img = px
            if n.type == "MIX" and getattr(n, "blend_type", "") == "MULTIPLY":
                tint = np.array(n.inputs["B"].default_value[:3])
    return img, tint
dg = bpy.context.evaluated_depsgraph_get()
def bouw_bvh(huid, alleen=None):
    bm = bmesh.new(); info = []
    for o in ORIG:
        oe = o.evaluated_get(dg); me = oe.to_mesh()
        tmp = bmesh.new(); tmp.from_mesh(me); tmp.transform(o.matrix_world)
        mn = lambda f: (o.data.materials[f.material_index].name if o.data.materials[f.material_index] else "")
        if alleen:
            weg = [f for f in tmp.faces if alleen not in mn(f)]
        else:
            weg = [f for f in tmp.faces if ("SKIN" in mn(f)) != huid]
        bmesh.ops.delete(tmp, geom=weg, context="FACES")
        bmesh.ops.triangulate(tmp, faces=tmp.faces[:])
        base = len(info)
        for m in o.data.materials:
            info.append((m.name if m else "",) + tex_info(m))
        for f in tmp.faces: f.material_index += base
        me2 = bpy.data.meshes.new("tmp"); tmp.to_mesh(me2); tmp.free(); bm.from_mesh(me2); oe.to_mesh_clear()
    bm.faces.ensure_lookup_table()
    uv = bm.loops.layers.uv.active
    return BVHTree.FromBMesh(bm), bm, uv, info
BV = [bouw_bvh(True), bouw_bvh(False), bouw_bvh(None, "Bottoms")]
ROK_Z = (min(v.co.z for v in BV[2][1].verts), max(v.co.z for v in BV[2][1].verts))
log(f"rok z {ROK_Z}")
ROK = np.array(srgb("#2B2E40"))
ROK_Z = (ROK_Z[0], min(ROK_Z[1], 178.0))
def monster(k, loc, idx):
    bvh, bm, uv, info = BV[k]
    f = bm.faces[idx]
    w = poly_3d_calc([l.vert.co for l in f.loops], loc)
    u = sum((l[uv].uv * wi for l, wi in zip(f.loops, w)), Vector((0, 0)))
    naam, img, tint = info[f.material_index]
    if img is None:
        return None
    h, wd = img.shape[:2]
    x = int((u.x % 1.0) * (wd - 1)); y = int((u.y % 1.0) * (h - 1))
    p = img[y, x]
    if p[3] < 0.5:
        return None
    c = p[:3] * tint
    m = c.mean()
    return np.clip(m + (c - m) * 1.2, 0, 1)
for naam, o in P.items():
    me = o.data
    attr = me.color_attributes.get("kleur") or me.color_attributes.new("kleur", "FLOAT_COLOR", "CORNER")
    mw = o.matrix_world
    kl = []
    for poly in me.polygons:
        c = mw @ poly.center
        if naam in ("torso", "left thigh", "right thigh") and ROK_Z[0] - 1 <= c.z <= ROK_Z[1]:
            kl.append(ROK); continue
        if poly.material_index != 0:
            kl.append(None); continue
        r_h = BV[0][0].find_nearest(c); r_o = BV[1][0].find_nearest(c)
        kand = []
        if naam in ("torso", "left thigh", "right thigh") and ROK_Z[0] - 1 <= c.z <= ROK_Z[1]:
            kl.append(ROK); continue
        marge = 4.0 if (r_o[2] is not None and 'Bottoms' in BV[1][3][BV[1][1].faces[r_o[2]].material_index][0]) else 1.2
        if r_o[2] is not None and (r_h[2] is None or r_o[3] <= r_h[3] + marge):
            kand.append((1, r_o)); kand.append((0, r_h))
        else:
            kand.append((0, r_h)); kand.append((1, r_o))
        k = None
        for kk, rr in kand:
            if rr[2] is not None:
                k = monster(kk, rr[0], rr[2])
                if k is not None: break
        kl.append(k if k is not None else np.array([0.8, 0.7, 0.65]))
    data = np.zeros((len(me.loops), 4), dtype=np.float32)
    for poly, k in zip(me.polygons, kl):
        for li in poly.loop_indices:
            if k is None: data[li] = (0, 0, 0, 0)
            else: data[li, :3] = k; data[li, 3] = 1
    attr.data.foreach_set("color", data.ravel())
    me.color_attributes.active_color = attr
    log(f"kleur {naam}")
log("kleuren gezet")

def plastic(naam, gewricht_kleur):
    m = bpy.data.materials.new(naam); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    ca = nt.nodes.new("ShaderNodeVertexColor"); ca.layer_name = "kleur"
    mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = "RGBA"
    nt.links.new(ca.outputs["Alpha"], mix.inputs["Factor"])
    mix.inputs[6].default_value = (*gewricht_kleur, 1)
    nt.links.new(ca.outputs["Color"], mix.inputs[7])
    nt.links.new(mix.outputs[2], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.38
    b.inputs["Specular IOR Level"].default_value = 0.5
    try:
        b.inputs["Subsurface Weight"].default_value = 0.08
        b.inputs["Subsurface Radius"].default_value = (0.002, 0.0015, 0.001)
    except KeyError:
        pass
    return m
M_PLASTIC = plastic("plastic", srgb("#F2B33D"))   # gewrichtsvlakken: warm geel, zodat de gewrichten opvallen
for o in P.values():
    o.data.materials.clear()
    o.data.materials.append(M_PLASTIC)
    for poly in o.data.polygons:
        pass
    o.data.polygons.foreach_set("material_index", [0] * len(o.data.polygons))
    for poly in o.data.polygons:
        poly.use_smooth = True
    o.data.update()
# let op: de vlakken van het gewricht hebben alpha 0 gekregen; die gaan via de mix naar geel.

# ---------- ogen als opgeplakte laag (zoals geverfde ogen op een figuur) op de kop ----------
DECALS = []
fo = bpy.data.objects["ORIG_Face"]
VOLGORDE = {"EyeWhite": 0.05, "EyeIris": 0.10, "EyeExtra": 0.12, "EyeHighlight": 0.16, "FaceBrow": 0.14,
            "FaceEyeline": 0.20, "FaceEyelash": 0.22}
me_f = fo.evaluated_get(dg).to_mesh().copy()
for mi, mat in enumerate(fo.data.materials):
    sleutel = next((k for k in VOLGORDE if mat and k in mat.name), None)
    if not sleutel:
        continue
    bm = bmesh.new(); bm.from_mesh(me_f)
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.material_index != mi], context="FACES")
    if not bm.faces:
        bm.free(); continue
    me = bpy.data.meshes.new("oog_" + sleutel); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.material_index = 0
    ob = bpy.data.objects.new("oog_" + sleutel, me); sc.collection.objects.link(ob)
    ob.matrix_world = fo.matrix_world.copy()
    img, tint = tex_info(mat)
    m = bpy.data.materials.new("oog_" + sleutel); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    tx = nt.nodes.new("ShaderNodeTexImage"); tx.image = next(n.image for n in mat.node_tree.nodes if n.type == "TEX_IMAGE")
    mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "MULTIPLY"; mx.inputs["Factor"].default_value = 1
    nt.links.new(tx.outputs["Color"], mx.inputs[6]); mx.inputs[7].default_value = (*tint, 1)
    nt.links.new(mx.outputs[2], b.inputs["Base Color"]); nt.links.new(tx.outputs["Alpha"], b.inputs["Alpha"])
    b.inputs["Roughness"].default_value = 0.3
    me.materials.append(m)
    sw = ob.modifiers.new("plak", "SHRINKWRAP"); sw.target = P["head"]; sw.wrap_method = "NEAREST_SURFACEPOINT"
    sw.wrap_mode = "OUTSIDE_SURFACE"; sw.offset = VOLGORDE[sleutel]
    bpy.context.view_layer.update()
    vast = ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh().copy()
    ob.modifiers.clear(); ob.data = vast; vast.materials.clear(); vast.materials.append(m)
    ob.matrix_world = Matrix.Identity(4) if fo.matrix_world == Matrix.Identity(4) else fo.matrix_world.copy()
    DECALS.append(ob)
    log(f"oog {sleutel}: {len(vast.polygons)} vlakken")
DECAL_RUST = {o.name: o.matrix_world.copy() for o in DECALS}

# ---------- wortel in meters ----------
wortel = bpy.data.objects.new("wortel", None); sc.collection.objects.link(wortel)
pts = [o.matrix_world @ Vector(c) for o in P.values() for c in o.bound_box]
zmin = min(p.z for p in pts)
WORTEL = Matrix.Translation((0, 0, -zmin * MM)) @ Matrix.Scale(MM, 4)
RUST = {n: o.matrix_world.copy() for n, o in P.items()}
for o in ORIG:
    o.hide_render = False; o.hide_viewport = False
    o.parent = None
    for m in o.modifiers:
        m.show_render = m.show_viewport = True
ORIG_RUST = {o.name: o.matrix_world.copy() for o in ORIG}
arm = next(o for o in sc.objects if o.type == "ARMATURE")
arm.matrix_world = WORTEL @ arm.matrix_world  # ORIG-meshes volgen hun armature-modifier; zet het rig mee
for o in ORIG:
    o.matrix_world = WORTEL @ ORIG_RUST[o.name]

# ---------- gewrichten ----------
def V(o, k): return Vector(o[k])
def scharnier(deel):
    o = P[deel]
    p, a, b = V(o, "cj_scharnier_punt"), V(o, "cj_as").normalized(), V(o, "cj_buigkant").normalized()
    return {"p": p, "ax": a.cross(b).normalized(), "max": float(o.get("cj_bereik_graden", 0))}
J = {}
for kant in ("left", "right"):
    J[f"{kant} elbow"] = scharnier(f"{kant} forearm")
    J[f"{kant} knee"] = scharnier(f"{kant} shin")
    J[f"{kant} hip"] = scharnier(f"{kant} thigh")
    ua = P[f"{kant} upper arm"]
    J[f"{kant} shoulder"] = {"p": V(ua, "cj_centrum"), "as": V(ua, "cj_as").normalized(), "max": float(ua["cj_hoek"])}
J["neck"] = {"p": V(P["head"], "cj_centrum"), "as": V(P["head"], "cj_as").normalized(), "max": float(P["head"]["cj_hoek"])}
for k, j in J.items():
    log(f"gewricht {k} max {j['max']:.1f}")
# boom: deel -> (ouder, gewricht)
BOOM = {"torso": (None, None), "head": ("torso", "neck")}
for kant in ("left", "right"):
    BOOM[f"{kant} upper arm"] = ("torso", f"{kant} shoulder")
    BOOM[f"{kant} forearm"] = (f"{kant} upper arm", f"{kant} elbow")
    BOOM[f"{kant} thigh"] = ("torso", f"{kant} hip")
    BOOM[f"{kant} shin"] = (f"{kant} thigh", f"{kant} knee")
VOLG = ["torso", "head", "left upper arm", "right upper arm", "left forearm", "right forearm",
        "left thigh", "right thigh", "left shin", "right shin"]

def rond(p, R):
    return Matrix.Translation(p) @ R.to_4x4() @ Matrix.Translation(-p)

def lokaal(gew, pose):
    j = J[gew]
    if "ax" in j:  # scharnier: alleen 0 .. max
        g = max(0.0, min(pose.get(gew, 0.0), j["max"] - 1.0))
        return rond(j["p"], Matrix.Rotation(math.radians(g), 3, j["ax"]))
    # kogel: (twist om eigen as, kantel om as x Z (omhoog), kantel om as x Y (naar voren)); kanteling samen <= max
    tw, op, voor = pose.get(gew, (0.0, 0.0, 0.0))
    a = j["as"]
    up = a.cross(Vector((0, 0, 1)))
    if up.length < 0.1:  # nek: as wijst omhoog; kantel opzij om Y, voorover om X
        k1, k2 = Vector((0, 1, 0)), Vector((1, 0, 0))
    else:
        k1, k2 = up.normalized(), a.cross(Vector((0, 1, 0))).normalized()
    tot = math.hypot(op, voor)
    lim = j["max"] - 1.0
    if tot > lim:
        op, voor = op * lim / tot, voor * lim / tot
    R = (Matrix.Rotation(math.radians(op), 3, k1) @ Matrix.Rotation(math.radians(voor), 3, k2)
         @ Matrix.Rotation(math.radians(tw), 3, a))
    return rond(j["p"], R)

def zet_pose(pose, uit=0.0, tijd=0.0):
    W = {}
    for d in VOLG:
        ouder, gew = BOOM[d]
        L = lokaal(gew, pose) if gew else Matrix.Identity(4)
        W[d] = (W[ouder] if ouder else Matrix.Identity(4)) @ L
    for d in VOLG:
        M = W[d]
        if uit > 0:
            e = UIT_RICHT[d]
            M = Matrix.Translation(e["t"] * uit) @ rond(e["mid"], Euler([x * uit for x in e["rot"]]).to_matrix()) @ M
            # zacht zweven
            M = Matrix.Translation(Vector((0, 0, math.sin(tijd * 2.2 + e["fase"]) * 1.5 * uit))) @ M
        P[d].matrix_world = WORTEL @ M @ RUST[d]
        if d == "head":
            for o in DECALS:
                o.matrix_world = WORTEL @ M @ DECAL_RUST[o.name]

def midden(o):
    return sum((RUST_N[o] @ Vector(c) for c in P[o].bound_box), Vector()) / 8
RUST_N = RUST
random.seed(7)
tm = midden("torso")
UIT_RICHT = {}
for d in VOLG:
    m = midden(d)
    v = m - tm
    t = Vector((v.x * 0.55, v.y * 0.3 + 6, v.z * 0.32))
    if d == "torso":
        t = Vector((0, 0, 4))
    if d == "head":
        t = Vector((0, 0, 34))
    rot = [math.radians(random.uniform(-14, 14)) for _ in range(3)] if d != "torso" else [0, 0, math.radians(-8)]
    UIT_RICHT[d] = {"t": t, "mid": m, "rot": rot, "fase": random.uniform(0, 6.28)}

# ---------- poses (graden) ----------
def kant(s, kogel_omlaag=True):
    pass
# Twist zodat de elleboog omhoog of omlaag buigt (rust: elleboog buigt naar voren, +Y).
def twist_naar(gew_sch, gew_el, doel):
    j, e = J[gew_sch], J[gew_el]
    best, bw = 0, -9
    for tw in range(-180, 181, 5):
        R = Matrix.Rotation(math.radians(tw), 3, j["as"])
        buig = e["ax"].cross(j["as"])  # buigrichting bij positieve hoek ~ ax x as? controleer met proef
        b = R @ buigrichting(gew_el)
        w = b.dot(doel)
        if w > bw:
            best, bw = tw, w
    return best
def buigrichting(gew_el):
    """Richting waarin het verre deel beweegt bij een kleine positieve hoek, gemeten aan het midden."""
    d = {"left elbow": "left forearm", "right elbow": "right forearm"}[gew_el]
    j = J[gew_el]; m = midden(d)
    m2 = rond(j["p"], Matrix.Rotation(math.radians(5), 3, j["ax"])) @ m
    return (m2 - m).normalized()
UP, DOWN = Vector((0, 0, 1)), Vector((0, 0, -1))
TW_L_UP, TW_L_DN = twist_naar("left shoulder", "left elbow", UP), twist_naar("left shoulder", "left elbow", DOWN)
TW_R_UP, TW_R_DN = twist_naar("right shoulder", "right elbow", UP), twist_naar("right shoulder", "right elbow", DOWN)
log(f"twist L op {TW_L_UP} neer {TW_L_DN}  R op {TW_R_UP} neer {TW_R_DN}")
def knie_richting(gew):
    d = gew.replace("knee", "shin").replace("hip", "thigh")
    j = J[gew]; m = midden(d)
    return ((rond(j["p"], Matrix.Rotation(math.radians(5), 3, j["ax"])) @ m) - m).normalized()
log(f"knie buigt naar {tuple(round(x,2) for x in knie_richting('left knee'))}, heup naar {tuple(round(x,2) for x in knie_richting('left hip'))}")

RUSTPOSE = {}
# 1 arm omhoog: rechterarm zwaait (elleboog 95 omhoog, schouder 18 omhoog), linkerarm hangt (elleboog 80 omlaag)
ZWAAI = {"right shoulder": (TW_R_UP, 18, 0), "right elbow": 95, "left shoulder": (TW_L_DN, -18, 0), "left elbow": 80,
         "neck": (0, -8, 4)}
# 2 een stap: linkerdij 32 naar voren, linkerknie 40, armen hangen en zwaaien een beetje
STAP_P = {"left hip": 50, "left knee": 70, "left shoulder": (TW_L_DN, -16, -12), "left elbow": 55,
          "right shoulder": (TW_R_DN, -16, 12), "right elbow": 70, "neck": (0, 0, 6)}
# 3 hoofd scheef: hoofd 18 opzij, beide handen op de heupen-achtig (ellebogen 115 omlaag), rechterknie licht
SCHEEF = {"neck": (0, 18, 0), "left shoulder": (TW_L_DN, -10, 8), "left elbow": 115,
          "right shoulder": (TW_R_DN, -10, 8), "right elbow": 115, "right hip": 12, "right knee": 22}

def meng(a, b, t):
    out = {}
    for k in set(a) | set(b):
        va, vb = a.get(k), b.get(k)
        if isinstance(va, tuple) or isinstance(vb, tuple):
            va = va if va is not None else (0, 0, 0); vb = vb if vb is not None else (0, 0, 0)
            out[k] = tuple(x + (y - x) * t for x, y in zip(va, vb))
        else:
            va = va or 0.0; vb = vb or 0.0
            out[k] = va + (vb - va) * t
    return out

def zacht(t): t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)
def uit_ease(t): t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3
def in_ease(t): t = max(0.0, min(1.0, t)); return t ** 3

# ---------- tijdlijn (seconden) ----------
T_HAAK = 1.6      # tot hier de avatar met textuur
T_UIT0, T_UIT1 = 2.9, 3.7
T_TERUG0, T_TERUG1 = 5.5, 6.05
POSES = [(6.4, 7.0, ZWAAI), (8.3, 8.9, STAP_P), (10.2, 10.8, SCHEEF)]
T_EIND = 12.4

def pose_op(t):
    p = RUSTPOSE
    for i, (a, b, q) in enumerate(POSES):
        vorige = POSES[i - 1][2] if i else RUSTPOSE
        if t >= b:
            p = q
        elif t >= a:
            p = meng(vorige, q, zacht((t - a) / (b - a)))
            break
        else:
            break
    return p

def uit_op(t):
    if t < T_UIT0: return 0.0
    if t < T_UIT1: return uit_ease((t - T_UIT0) / (T_UIT1 - T_UIT0))
    if t < T_TERUG0: return 1.0
    if t < T_TERUG1: return 1.0 - in_ease((t - T_TERUG0) / (T_TERUG1 - T_TERUG0))
    return 0.0

# ---------- tafereel ----------
for o in [o for o in sc.objects if o.type in ("LIGHT", "CAMERA")]:
    bpy.data.objects.remove(o)
sc.unit_settings.scale_length = 1.0; sc.unit_settings.length_unit = "METERS"

def mat_hout(a="#8A5A36", b_="#C48A58", sch=(2.0, 18.0, 2.0)):
    m = bpy.data.materials.new("hout"); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = sch
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 3.0; nz.inputs["Detail"].default_value = 8
    wv = nt.nodes.new("ShaderNodeTexWave"); wv.wave_type = "BANDS"; wv.bands_direction = "X"
    wv.inputs["Scale"].default_value = 1.6; wv.inputs["Distortion"].default_value = 6.0; wv.inputs["Detail"].default_value = 3
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"]); nt.links.new(mp.outputs["Vector"], wv.inputs["Vector"])
    nt.links.new(mp.outputs["Vector"], nz.inputs["Vector"])
    cr = nt.nodes.new("ShaderNodeValToRGB")
    cr.color_ramp.elements[0].color = (*srgb(a), 1); cr.color_ramp.elements[1].color = (*srgb(b_), 1)
    nt.links.new(wv.outputs["Fac"], cr.inputs["Fac"]); nt.links.new(cr.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.55
    return m

def mat_mat():
    """Groene snijmat met lichte lijnen om de 10 mm en duidelijkere om de 50 mm."""
    m = bpy.data.materials.new("snijmat"); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(tc.outputs["Object"], sep.inputs[0])
    def lijn(stap, dikte):
        uit = None
        for as_ in ("X", "Y"):
            md = nt.nodes.new("ShaderNodeMath"); md.operation = "PINGPONG"; md.inputs[1].default_value = stap / 2
            nt.links.new(sep.outputs[as_], md.inputs[0])
            lt = nt.nodes.new("ShaderNodeMath"); lt.operation = "LESS_THAN"; lt.inputs[1].default_value = dikte
            nt.links.new(md.outputs[0], lt.inputs[0])
            if uit is None:
                uit = lt
            else:
                mx = nt.nodes.new("ShaderNodeMath"); mx.operation = "MAXIMUM"
                nt.links.new(uit.outputs[0], mx.inputs[0]); nt.links.new(lt.outputs[0], mx.inputs[1]); uit = mx
        return uit
    fijn, grof = lijn(0.01, 0.00035), lijn(0.05, 0.0007)
    mx = nt.nodes.new("ShaderNodeMath"); mx.operation = "MULTIPLY_ADD"
    nt.links.new(fijn.outputs[0], mx.inputs[0]); mx.inputs[1].default_value = 0.45; nt.links.new(grof.outputs[0], mx.inputs[2])
    mi = nt.nodes.new("ShaderNodeMix"); mi.data_type = "RGBA"; mi.clamp_factor = True
    nt.links.new(mx.outputs[0], mi.inputs["Factor"])
    mi.inputs[6].default_value = (*srgb("#2F6B57"), 1); mi.inputs[7].default_value = (*srgb("#CFE3D6"), 1)
    nt.links.new(mi.outputs[2], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.8
    return m

def mat_muur():
    m = bpy.data.materials.new("muur"); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1, 1, 1)
    br = nt.nodes.new("ShaderNodeTexBrick")
    br.inputs["Scale"].default_value = 1.0; br.inputs["Mortar Size"].default_value = 0.004
    br.inputs["Brick Width"].default_value = 2.5; br.inputs["Row Height"].default_value = 0.11
    br.inputs["Color1"].default_value = (*srgb("#D9B48A"), 1); br.inputs["Color2"].default_value = (*srgb("#CFA67A"), 1)
    br.inputs["Mortar"].default_value = (*srgb("#9C7350"), 1)
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    sx = nt.nodes.new("ShaderNodeSeparateXYZ"); cx = nt.nodes.new("ShaderNodeCombineXYZ")
    nt.links.new(mp.outputs["Vector"], sx.inputs[0])
    nt.links.new(sx.outputs["X"], cx.inputs["X"]); nt.links.new(sx.outputs["Z"], cx.inputs["Y"])
    nt.links.new(cx.outputs[0], br.inputs["Vector"])
    nt.links.new(br.outputs["Color"], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.7
    return m

def vlak(naam, size, loc, rot, mat):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc, rotation=rot)
    o = bpy.context.active_object; o.name = naam; o.scale = (*size, 1)
    o.data.materials.append(mat); return o

blad = vlak("blad", (3, 3), (0, 0, -0.0005), (0, 0, 0), mat_hout())
snij = vlak("snijmat", (0.46, 0.34), (0.02, 0.03, 0.0), (0, 0, math.radians(4)), mat_mat())
bpy.ops.object.modifier_add(type="SOLIDIFY"); snij.modifiers[-1].thickness = 0.002; snij.modifiers[-1].offset = 1
muur = vlak("muur", (6, 3), (0, -0.32, 1.4), (math.radians(90), 0, 0), mat_hout("#D9B994", "#E6C9A6", (0.3, 0.3, 0.3)))
plint = vlak("plint", (3, 0.05), (0, -0.318, 0.025), (math.radians(90), 0, 0), mat_hout("#5A3A24", "#7A5034", (6.0, 1.0, 6.0)))
# een rol filament en een potlood als rekwisiet op de achtergrond (onscherp)
def rol(loc, kleur):
    bpy.ops.mesh.primitive_cylinder_add(radius=0.1, depth=0.065, location=loc, rotation=(math.radians(90), 0, math.radians(30)))
    c = bpy.context.active_object
    mm = bpy.data.materials.new("rol"); mm.use_nodes = True; bb = mm.node_tree.nodes["Principled BSDF"]
    bb.inputs["Base Color"].default_value = (*kleur, 1); bb.inputs["Roughness"].default_value = 0.35
    c.data.materials.append(mm)
    bpy.ops.object.shade_smooth()


zon = bpy.data.lights.new("sleutel", "AREA"); zon.size = 1.0; zon.energy = 22; zon.color = (1.0, 0.82, 0.62)
o = bpy.data.objects.new("sleutel", zon); sc.collection.objects.link(o)
o.location = (0.55, 0.45, 0.65); o.rotation_euler = (Vector((0, 0, 0.15)) - o.location).to_track_quat("-Z", "Y").to_euler()
vul = bpy.data.lights.new("vul", "AREA"); vul.size = 0.8; vul.energy = 5; vul.color = (0.85, 0.9, 1.0)
o = bpy.data.objects.new("vul", vul); sc.collection.objects.link(o)
o.location = (-0.6, 0.5, 0.3); o.rotation_euler = (Vector((0, 0, 0.15)) - o.location).to_track_quat("-Z", "Y").to_euler()
rand = bpy.data.lights.new("rand", "AREA"); rand.size = 0.25; rand.energy = 12; rand.color = (1.0, 0.75, 0.5)
o = bpy.data.objects.new("rand", rand); sc.collection.objects.link(o)
o.location = (-0.25, -0.25, 0.45); o.rotation_euler = (Vector((0, 0, 0.2)) - o.location).to_track_quat("-Z", "Y").to_euler()
if sc.world is None:
    sc.world = bpy.data.worlds.new("w")
sc.world.use_nodes = True
sc.world.node_tree.nodes["Background"].inputs[0].default_value = (*srgb("#3A2A1E"), 1)
sc.world.node_tree.nodes["Background"].inputs[1].default_value = 0.15

camd = bpy.data.cameras.new("cam"); cam = bpy.data.objects.new("cam", camd); sc.collection.objects.link(cam); sc.camera = cam
camd.lens = 50; camd.sensor_fit = "VERTICAL"; camd.sensor_height = 36
camd.dof.use_dof = True; camd.dof.aperture_fstop = 5.6
camd.clip_start = 0.01; camd.clip_end = 20

def camera_op(t):
    # laag, schuin van voren rechts; draait langzaam en komt in de haak iets dichterbij
    az = math.radians(28 + 14 * (t / 16) + 18 * (1 - uit_ease(t / T_HAAK)))
    d = 0.58 - 0.10 * (1 - uit_ease(t / T_HAAK)) + 0.12 * (uit_op(t) * (1 if t < T_TERUG1 else 0))
    if t > T_EIND:
        d += 0.06 * zacht((t - T_EIND) / 1.2)
    h = 0.085
    doel = Vector((0, 0, 0.19 + 0.012 * uit_op(t)))
    if t > T_EIND:
        doel.z += 0.03 * zacht((t - T_EIND) / 1.2)
    cam.location = Vector((math.sin(az) * d, math.cos(az) * d, h))
    cam.rotation_euler = (doel - cam.location).to_track_quat("-Z", "Y").to_euler()
    camd.dof.focus_distance = (doel - cam.location).length

# ---------- render ----------
r = sc.render
r.engine = "CYCLES"
sc.cycles.device = "GPU"
pref = bpy.context.preferences.addons["cycles"].preferences
for typ in ("OPTIX", "CUDA"):
    try:
        pref.compute_device_type = typ; pref.get_devices()
        if any(d.type == typ for d in pref.devices):
            for d in pref.devices: d.use = d.type == typ
            log(f"GPU {typ}: {[d.name for d in pref.devices if d.use]}"); break
    except TypeError:
        continue
sc.cycles.samples = SAMPLES; sc.cycles.use_denoising = True
try:
    sc.cycles.denoiser = "OPTIX"
except TypeError:
    pass
sc.cycles.max_bounces = 6
r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, PROC
r.image_settings.file_format = "PNG"
sc.view_settings.view_transform = "AgX"
try:
    sc.view_settings.look = "AgX - Medium High Contrast"
except TypeError:
    pass

for f in range(EERSTE, LAATSTE + 1, STAP):
    t = f / FPS
    haak = t < T_HAAK
    for o in ORIG: o.hide_render = not haak
    for o in DECALS: o.hide_render = haak
    for o in P.values(): o.hide_render = haak
    zet_pose(pose_op(t), uit_op(t), t)
    camera_op(t)
    r.filepath = os.path.join(UIT, f"f{f:04d}.png")
    bpy.ops.render.render(write_still=True)
    log(f"beeld {f}")
log("KLAAR")
