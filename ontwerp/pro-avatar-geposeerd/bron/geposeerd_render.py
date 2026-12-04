"""Avatar als geposeerde figuur (#876, Beeldmaker 4 dec 2026). Gebaseerd op ontwerp/pro-avatar-hoofdbeeld (#867).

Verschil met #867: het .blend komt uit Pro 1.2.14 (knie buigt naar achteren, elleboog naar voren op VRoid) en de
figuur staat in een pose (AV_SCHARNIER, AV_KOGEL; nooit verder dan cj_bereik_graden). De avatar staat ernaast,
haaks op de kijkrichting van de camera, zodat ze elkaar niet overlappen.

Neemt het .blend uit release pro-avatar-figuur-1: de CC0 VRoid-avatar AvatarSample_D door de echte knop Figure from
rig van Click Joints Pro (Temperance, 300 mm). Rendert twee dingen naast elkaar op een doorzichtige achtergrond:
links de avatar zoals hij binnenkomt (eigen texturen), rechts de figuur die Pro ervan maakte, geposeerd met de
Bend-schuif en de kogels van de add-on (nooit verder dan het bereik dat de add-on mat). De figuur krijgt per punt de
kleur van de avatar op die plek (dichtstbijzijnde punt, textuur uitgelezen): alleen kleur, de vorm is die van Pro.
De vlakken die de add-on aan een gewricht maakte worden goud. Render, geen foto van een print.

    python3 avatar_render.py -- <pro-zip> <figuur.blend> <uitmap> [samples] [schaal%]

Schrijft avatar.png en avatar.json (gewrichten, pose, overgeslagen, waar alles in beeld valt).
"""
import json
import math
import os
import sys

import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

argv = sys.argv[sys.argv.index("--") + 1:]
ZIP, BLEND, UIT = argv[0], argv[1], argv[2]
SAMPLES = argv[3] if len(argv) > 3 else "64"
SCHAAL = argv[4] if len(argv) > 4 else "100"
HIER = os.path.dirname(os.path.abspath(__file__))
os.makedirs(UIT, exist_ok=True)


def log(*a):
    print("[avatar]", *a, flush=True)


if "figuur_uit_rig" not in dir(bpy.ops.click_joints):
    bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
bpy.ops.wm.open_mainfile(filepath=BLEND)

# hulpfuncties van de eerdere Pro-beelden (pose met de schuif van de add-on, studio, camera)
PRO = os.path.abspath(os.path.join(HIER, "..", "..", "click-joints-pro-v2", "bron", "pro_beelden.py"))
os.environ.setdefault("STUDIO_DIR", os.path.abspath(os.path.join(HIER, "..", "..", "..", "commercie", "filmpjes",
                                                                 "studio")))
_oud = sys.argv
sys.argv = ["x", "--", ZIP, UIT, "b", "heel", SAMPLES, SCHAAL]
M = {"__name__": "pro_beelden", "__file__": PRO}
_bron = open(PRO, encoding="utf-8").read()
exec(compile(_bron.replace("\nmain()\n", "\n"), PRO, "exec"), M)   # noqa: S102 (eigen code uit de repo)
sys.argv = _oud
M["H"] = 300.0
meting = {"figuur": "AvatarSample_D (CC0, opengameart.org; VRoid-licentie: commercieel en bewerken toegestaan)",
          "pro": os.environ.get("AV_PRO", "Click Joints Pro zip 1.2.14 uit main, Figure from rig, glTF-import Bone Dir Temperance, 300 mm")}

naam = next(o.get("cj_figuur") for o in bpy.context.scene.objects if o.get("cj_figuur"))
bron = bpy.data.objects["Body"]   # de avatar met texturen (verborgen na Make watertight)
objs = [o for o in M["zichtbaar"](naam) if "too_thin" not in o.name]
meting["delen"] = len(objs)
meting["gewrichten"] = sorted({o.get("cj_naam") for o in objs if o.get("cj_naam")})
meting["overgeslagen"] = next((o.get("cj_rig_overgeslagen") for o in objs if o.get("cj_rig_overgeslagen")), None)
log("figuur", naam, len(objs), "delen", meting["gewrichten"])


# ------------------------------------------------------------------ kleur van de avatar naar de figuur
def beeld_van(mat):
    """VRoid komt binnen als MToon-achtig emissiemateriaal: de textuur hangt aan Emission Color (of Base Color)."""
    if mat is None or not mat.use_nodes:
        return None
    bsdf = next((n for n in mat.node_tree.nodes if n.type in ("BSDF_PRINCIPLED", "EMISSION")), None)
    if bsdf is None:
        return None
    inp = bsdf.inputs["Base Color" if bsdf.type == "BSDF_PRINCIPLED" else "Color"]
    fac = list(inp.default_value)
    stap = [l.from_node for l in inp.links]
    while stap:
        n = stap.pop()
        if n.type == "TEX_IMAGE" and n.image is not None:
            return n.image, fac
        for i in n.inputs:
            stap += [l.from_node for l in i.links]
    return None, fac


def pixels(img):
    w, h = img.size
    a = np.empty(w * h * 4, dtype=np.float32)
    img.pixels.foreach_get(a)
    return a.reshape(h, w, 4), w, h


dg = bpy.context.evaluated_depsgraph_get()
be = bron.evaluated_get(dg)
bm_mesh = be.to_mesh()
mw = bron.matrix_world
verts = [mw @ v.co for v in bm_mesh.vertices]
polys = [list(p.vertices) for p in bm_mesh.polygons]
bvh = BVHTree.FromPolygons(verts, polys)
uv = bm_mesh.uv_layers.active.data
mats = []
for m in bron.data.materials:
    r = beeld_van(m)
    if r is None or r[0] is None:
        mats.append((None, (r[1] if r else [0.7, 0.7, 0.7, 1])))
    else:
        px, w, h = pixels(r[0])
        mats.append(((px, w, h), r[1]))


rok_i = [i for i, m in enumerate(bron.data.materials) if m and "Bottoms" in m.name]
rok_p = [k for k, p in enumerate(polys) if bm_mesh.polygons[k].material_index in rok_i]
rok_bvh = BVHTree.FromPolygons(verts, [polys[k] for k in rok_p]) if rok_p else None
rok_z = (min(verts[i].z for k in rok_p for i in polys[k]), max(verts[i].z for k in rok_p for i in polys[k])) if rok_p else (0, 0)
ROK_D = float(os.environ.get("AV_ROK_D", "14"))


# ogen (#876, zelfde aanpak als de Regisseur in commercie/filmpjes/studio/figuur_vroid.py, #864): iris, oogwit, glans
# en lijn zijn losse lagen met doorzichtige stukken. Per laag het plaatje lezen; de bovenste laag die daar niet
# doorzichtig is, geeft de kleur. Anders pakte het dichtstbijzijnde vlak een doorzichtig stuk: witte, lege ogen.
OOG = ("EyeWhite", "EyeIris", "EyeHighlight", "Face_00_SKIN", "FaceEyeline", "FaceEyelash", "FaceBrow")
OOG_D, OOG_D_HUID = float(os.environ.get("AV_OOG_D", "0.8")), float(os.environ.get("AV_OOG_D_HUID", "0.35"))
_mnamen = [m.name if m else "" for m in bron.data.materials]
lagen = []
for stuk in OOG:
    mi = next((k for k, n in enumerate(_mnamen) if stuk in n), None)
    if mi is None:
        continue
    ks = [k for k, pp in enumerate(bm_mesh.polygons) if pp.material_index == mi]
    if ks:
        lagen.append((stuk, BVHTree.FromPolygons(verts, [polys[k] for k in ks]), ks))
laag_mi = {k for k, n in enumerate(_mnamen) if any(st in n for st in OOG + ("FaceMouth", "EyeExtra")) and "SKIN" not in n}
_zs = [v.z for v in verts]
HOOFD = min(_zs) + 0.8 * (max(_zs) - min(_zs))
huid_i = [k for k, pp in enumerate(bm_mesh.polygons) if "SKIN" in _mnamen[pp.material_index]]
huid_bvh = BVHTree.FromPolygons(verts, [polys[k] for k in huid_i]) if huid_i else None
log("ooglagen", [l[0] for l in lagen], "hoofd vanaf z", round(HOOFD, 1))


def kleur_op(p):
    if rok_bvh is not None and rok_z[0] - 1 < p.z < rok_z[1]:
        loc, _n, k, d = rok_bvh.find_nearest(p)
        if loc is not None and d < ROK_D:
            return kleur_vlak(rok_p[k], loc)[:3]
    if p.z > HOOFD and lagen:
        keus = None
        for stuk, boom, ks in lagen:
            loc, _n, k, _d = boom.find_nearest(p, OOG_D_HUID if stuk == "Face_00_SKIN" else OOG_D)
            if loc is None:
                continue
            c = kleur_vlak(ks[k], loc)
            if c[3] > 0.5:
                keus = c
        if keus is not None:
            return keus[:3]
    loc, _n, fi, _d = bvh.find_nearest(p)
    if fi is None:
        return (0.7, 0.7, 0.7)
    if bm_mesh.polygons[fi].material_index in laag_mi and huid_bvh is not None:
        loc, _n, k, _d = huid_bvh.find_nearest(p)
        if loc is not None:
            return kleur_vlak(huid_i[k], loc)[:3]
    return kleur_vlak(fi, loc)[:3]


def kleur_vlak(fi, loc):
    poly = bm_mesh.polygons[fi]
    # zwaartepunt-gewichten in de driehoek van het vlak dat het dichtst ligt
    vs = [verts[i] for i in poly.vertices]
    lis = list(poly.loop_indices)
    best = None
    for k in range(1, len(vs) - 1):
        a, b, c = vs[0], vs[k], vs[k + 1]
        v0, v1, v2 = b - a, c - a, loc - a
        d00, d01, d11 = v0.dot(v0), v0.dot(v1), v1.dot(v1)
        d20, d21 = v2.dot(v0), v2.dot(v1)
        den = d00 * d11 - d01 * d01 or 1e-12
        v = (d11 * d20 - d01 * d21) / den
        w = (d00 * d21 - d01 * d20) / den
        u = 1 - v - w
        fout = max(0, -u) + max(0, -v) + max(0, -w)
        if best is None or fout < best[0]:
            best = (fout, (u, v, w), (lis[0], lis[k], lis[k + 1]))
    _f, (u, v, w), (l0, l1, l2) = best
    t = uv[l0].uv * u + uv[l1].uv * v + uv[l2].uv * w
    beeld, fac = mats[poly.material_index] if poly.material_index < len(mats) else (None, [0.7] * 4)
    if beeld is None:
        return (*fac[:3], 1.0)
    px, W, H = beeld
    x = int((t.x % 1.0) * (W - 1))
    y = int((t.y % 1.0) * (H - 1))
    c = px[y, x]
    if LIN:
        # keuring #888: de figuur was bleek. img.pixels geeft de sRGB-waarde van de textuur, de kleurlaag rekent
        # lineair: zonder omzetten wordt elke kleur lichter (donkerblauw vest werd grijs). Zelfde kleur als de avatar.
        c = [lin(c[0]), lin(c[1]), lin(c[2]), c[3]]
    return (c[0] * fac[0], c[1] * fac[1], c[2] * fac[2], c[3])


LIN = os.environ.get("AV_LIN", "1") == "1"


def lin(s):
    return s / 12.92 if s <= 0.04045 else ((s + 0.055) / 1.055) ** 2.4


goud = bpy.data.materials.new("av_goud")
goud.use_nodes = True
gb = next(n for n in goud.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
gb.inputs["Base Color"].default_value = (1.0, 0.62, 0.12, 1)
gb.inputs["Roughness"].default_value = 0.3
gb.inputs["Metallic"].default_value = 0.6
huid = bpy.data.materials.new("av_kleur")
huid.use_nodes = True
nt = huid.node_tree
hb = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
at = nt.nodes.new("ShaderNodeAttribute")
at.attribute_name = "av_kleur"
nt.links.new(at.outputs["Color"], hb.inputs["Base Color"])
hb.inputs["Roughness"].default_value = 0.55

KLAAR = float(os.environ.get("AV_GOUD_R", "1.25"))
zones = []
for o in objs:
    if o.get("cj_soort") == "KOGEL" and "cj_centrum" in o:
        zones.append((Vector(o["cj_centrum"]), float(o["cj_kogel_r"]) * KLAAR))
    elif o.get("cj_soort") == "SCHARNIER" and "cj_scharnier_punt" in o:
        zones.append((Vector(o["cj_scharnier_punt"]),
                      max(float(o.get("cj_breedte", 8)) * 0.8, float(o.get("cj_knokkel_r", 2)) * 4.0)))
goud_n = 0
for o in objs:
    me = o.data
    oud = list(me.materials)
    # Make watertight gaf alles materiaal 0; wat de add-on bij een gewricht toevoegde staat achter de 17 van de avatar
    gewricht = {i for i, m in enumerate(oud) if m is None or m.name.startswith("Click Joints")
                or i >= len(bron.data.materials)}
    idx = [p.material_index for p in me.polygons]   # vóór clear: clear zet alle indexen op 0
    me.materials.clear()
    me.materials.append(huid)
    me.materials.append(goud)
    om = o.matrix_world
    if "av_kleur" in me.color_attributes:
        me.color_attributes.remove(me.color_attributes["av_kleur"])
    ca = me.color_attributes.new("av_kleur", "FLOAT_COLOR", "POINT")
    kol = [kleur_op(om @ v.co) for v in me.vertices]
    flat = [x for c in kol for x in (*c, 1.0)]
    ca.data.foreach_set("color", flat)
    # vlakken die de add-on bij een gewricht maakte (eigen materiaal): goud
    nieuw = [1 if i in gewricht else 0 for i in idx]
    me.polygons.foreach_set("material_index", nieuw)
    goud_n += sum(nieuw)
meting["goud_vlakken"] = goud_n
log("kleur overgezet, goud vlakken", goud_n, "materialen voor", sorted({m.name for o in objs for m in []}))

# ------------------------------------------------------------------ pose met de schuif en kogels van de add-on
inst = bpy.context.scene.click_joints
try:
    bpy.context.window_manager.cj_scharnier_boog = False
    inst.toon_bereik = False
except Exception:  # noqa: BLE001
    pass
inst.uit_elkaar = False
M["U"]().zet_alle(bpy.context.scene)
SCH = json.loads(os.environ.get("AV_SCHARNIER", '{"Left elbow": 100, "Right elbow": 45, "Left knee": 75, "Right knee": 10}'))
KOG = json.loads(os.environ.get("AV_KOGEL", '{"Left shoulder": [20, [0, 0, -1]], "Right shoulder": [20, [0, 0, -1]], "Neck": [10, [1, 0, 0]]}'))
meting["pose"] = {n: M["buig"](n, g) for n, g in SCH.items()}
meting["kogels"] = M["pose_kogels"](objs, {n: (g, Vector(r)) for n, (g, r) in KOG.items()})
meting["ouders"] = M["pose_en_uiteen"](objs, float(os.environ.get("AV_KEER", "0")))
objs = [o for o in M["zichtbaar"](naam) if "too_thin" not in o.name]
log("pose", meting["pose"], meting["kogels"])

# ------------------------------------------------------------------ avatar links ernaast
bron.hide_set(False)
bron.hide_viewport = False
bron.hide_render = False
for o in bpy.context.scene.objects:
    if o.type == "MESH" and o not in objs and o is not bron:
        o.hide_render = True
lo_f = M["laagste"](objs)
lo_b = M["laagste"]([bron])
fc = sum((o.matrix_world @ Vector(c) for o in objs for c in o.bound_box), Vector()) / (8 * len(objs))
AFST = float(os.environ.get("AV_AFSTAND", "300"))
_a = math.radians(float(os.environ.get("AV_HOEK", "200")))
_zij = Vector((-math.cos(_a), -math.sin(_a), 0)) * AFST   # links in beeld, haaks op de kijkrichting
_bc = sum((bron.matrix_world @ Vector(c) for c in bron.bound_box), Vector()) / 8
bron.location += Vector((fc.x + _zij.x - _bc.x, fc.y + _zij.y - _bc.y, lo_f - lo_b))
bpy.context.view_layer.update()
for i, m in enumerate(bron.data.materials):
    # MToon komt als onbelicht emissiemateriaal binnen; voor de render zelfde textuur op een gewoon materiaal,
    # zodat het licht van de studio er net zo op valt als op de figuur
    r = beeld_van(m)
    img = None
    if m and m.use_nodes:
        img = next((n.image for n in m.node_tree.nodes if n.type == "TEX_IMAGE" and n.image), None)
    nm = bpy.data.materials.new("av_" + (m.name if m else str(i)))
    nm.use_nodes = True
    t = nm.node_tree
    pb = next(n for n in t.nodes if n.type == "BSDF_PRINCIPLED")
    pb.inputs["Roughness"].default_value = 0.6
    if img is not None:
        tx = t.nodes.new("ShaderNodeTexImage")
        tx.image = img
        t.links.new(tx.outputs["Color"], pb.inputs["Base Color"])
        t.links.new(tx.outputs["Alpha"], pb.inputs["Alpha"])
    elif r is not None:
        pb.inputs["Base Color"].default_value = r[1]
    bron.data.materials[i] = nm

M["studio"](M["laagste"](objs))
for o in bpy.context.scene.objects:
    if o.name.startswith("studio_wand"):
        o.visible_camera = False
M["render_instellingen"](int(os.environ.get("AV_BX", "1500")), int(os.environ.get("AV_BY", "1100")))
bpy.context.scene.render.film_transparent = True
alle = objs + [bron]
M["kader"](alle, float(os.environ.get("AV_HOEK", "200")), float(os.environ.get("AV_HV", "6")), (0.04, 0.96), 0.44,
           lens=70, ymid=0.5)

from bpy_extras.object_utils import world_to_camera_view  # noqa: E402
sc = bpy.context.scene


def vak(lijst):
    pts = [world_to_camera_view(sc, sc.camera, o.matrix_world @ Vector(c)) for o in lijst for c in o.bound_box]
    return [round(min(p.x for p in pts), 4), round(1 - max(p.y for p in pts), 4),
            round(max(p.x for p in pts), 4), round(1 - min(p.y for p in pts), 4)]


meting["vak_avatar"] = vak([bron])
meting["vak_figuur"] = vak(objs)
sc.render.filepath = os.path.join(UIT, "avatar.png")
bpy.ops.render.render(write_still=True)
json.dump(meting, open(os.path.join(UIT, "avatar.json"), "w"), indent=1, ensure_ascii=False, default=str)
log("KLAAR", sc.render.filepath)
