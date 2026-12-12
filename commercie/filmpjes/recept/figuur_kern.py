"""Kern van de figuur: delen, kleuren per vlak (vaste filamenttinten), geverfde ogen, gewrichten en poses.
Overgenomen uit dortus-uitgaven/werk-droomvideo/scene_hero.py (droomvideo, 12 dec 2026), zonder het blok met de VRoid-textuur:
een geprinte figuur heeft vaste kleuren per filament, geen anime-textuur. Wordt met exec() geladen door proef.py."""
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
                tint = np.array(next(i for i in n.inputs if i.name == "B" and i.type == "RGBA").default_value[:3])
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
ALLE = {}
BV = [bouw_bvh(True), bouw_bvh(False), bouw_bvh(None, "Bottoms")]
ROK_Z = (min(v.co.z for v in BV[2][1].verts), max(v.co.z for v in BV[2][1].verts)) if BV[2][1].verts else (0.0, 0.0)   # geen VRoid-rok: leeg
log(f"rok z {ROK_Z}")
ROK = np.array(srgb("#2B2E40"))
# Rokband (droomvideo) kleurt dijen en heup als rok. Pro laat de VRoid-rok weg bij Make watertight (#979), dus die band
# toont kleding die niet in de delen zit. Recept: standaard UIT (CJ_ROKBAND=1 alleen voor vergelijken).
MET_ROK = bool(os.environ.get("CJ_ROKBAND"))
ROK_Z = (ROK_Z[0], min(ROK_Z[1], 178.0))
MAT_NAAM = [""]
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
    MAT_NAAM[0] = naam
    return np.clip(m + (c - m) * 1.2, 0, 1)
for naam, o in P.items():
    me = o.data
    attr = me.color_attributes.get("kleur") or me.color_attributes.new("kleur", "FLOAT_COLOR", "CORNER")
    mw = o.matrix_world
    kl = []; nm = {}
    for poly in me.polygons:
        c = mw @ poly.center
        if MET_ROK and naam in ("torso", "left thigh", "right thigh") and ROK_Z[0] - 1 <= c.z <= ROK_Z[1]:
            kl.append(ROK); continue
        if poly.material_index != 0:
            kl.append(None); continue
        r_h = BV[0][0].find_nearest(c); r_o = BV[1][0].find_nearest(c)
        kand = []
        if MET_ROK and naam in ("torso", "left thigh", "right thigh") and ROK_Z[0] - 1 <= c.z <= ROK_Z[1]:
            kl.append(ROK); continue
        marge = 4.0 if (r_o[2] is not None and 'Bottoms' in BV[1][3][BV[1][1].faces[r_o[2]].material_index][0]) else 1.2
        if r_o[2] is not None and (r_h[2] is None or r_o[3] <= r_h[3] + marge):
            kand.append((1, r_o)); kand.append((0, r_h))
        else:
            kand.append((0, r_h)); kand.append((1, r_o))
        k = None
        MAT_NAAM[0] = ""
        for kk, rr in kand:
            if rr[2] is not None:
                k = monster(kk, rr[0], rr[2])
                if k is not None: break
        kl.append(k if k is not None else np.array([0.8, 0.7, 0.65]))
        nm[len(kl) - 1] = MAT_NAAM[0] if k is not None else ""
    ALLE[naam] = (kl, nm)
# vlakke speelgoedkleuren: per materiaal de gemonsterde kleuren naar een paar vaste tinten (k-means)
def kmeans(X, k, n=25):
    rng = np.random.default_rng(1)
    C = X[rng.choice(len(X), size=min(k, len(X)), replace=False)]
    for _ in range(n):
        lab = np.argmin(((X[:, None, :] - C[None]) ** 2).sum(-1), 1)
        C = np.array([X[lab == i].mean(0) if (lab == i).any() else C[i] for i in range(len(C))])
    return C, lab
AANTAL = {"Tops": 2, "Bottoms": 1, "Shoes": 1, "HAIR": 1, "SKIN": 1, "Accessory": 1}   # recept: zo min mogelijk tinten, zoals filament
groep = {}
for naam, (kl, nm) in ALLE.items():
    for i, k in enumerate(kl):
        n = nm.get(i, "")
        if k is None or k is ROK or not n:
            continue
        groep.setdefault(n, []).append((naam, i))
for n, lijst in groep.items():
    kk = next((v for key, v in AANTAL.items() if key in n), 3)
    X = np.array([ALLE[a][0][i] for a, i in lijst])
    C, lab = kmeans(X, kk)
    for (a, i), l in zip(lijst, lab):
        ALLE[a][0][i] = C[l]
    log(f"tinten {n}: {[tuple(round(float(x), 2) for x in c) for c in C]}")
for naam, o in P.items():
    me = o.data
    attr = me.color_attributes.get("kleur")
    kl = ALLE[naam][0]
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
    inv = nt.nodes.new("ShaderNodeMath"); inv.operation = "SUBTRACT"; inv.inputs[0].default_value = 1.0
    nt.links.new(ca.outputs["Alpha"], inv.inputs[1])
    gl = nt.nodes.new("ShaderNodeValue"); gl.name = "gloed"; gl.outputs[0].default_value = 0.0
    mu = nt.nodes.new("ShaderNodeMath"); mu.operation = "MULTIPLY"
    nt.links.new(inv.outputs[0], mu.inputs[0]); nt.links.new(gl.outputs[0], mu.inputs[1])
    b.inputs["Emission Color"].default_value = (*gewricht_kleur, 1)
    nt.links.new(mu.outputs[0], b.inputs["Emission Strength"])
    b.inputs["Roughness"].default_value = 0.55
    b.inputs["Specular IOR Level"].default_value = 0.22
    try:
        b.inputs["Subsurface Weight"].default_value = 0.08
        b.inputs["Subsurface Radius"].default_value = (0.002, 0.0015, 0.001)
    except KeyError:
        pass
    return m
M_PLASTIC = plastic("plastic", srgb("#FFB627"))   # gewrichtsvlakken: warm geel, zodat de gewrichten opvallen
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
fo = bpy.data.objects.get("ORIG_Face")   # alleen VRoid heeft een los gezicht; anders geen opgeplakte ogen
VOLGORDE = {"EyeWhite": 0.05, "EyeIris": 0.10, "EyeExtra": 0.12, "EyeHighlight": 0.16, "FaceBrow": 0.14,
            "FaceEyeline": 0.20, "FaceEyelash": 0.22}
me_f = fo.evaluated_get(dg).to_mesh().copy() if fo else None
for mi, mat in enumerate(fo.data.materials if fo else []):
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

