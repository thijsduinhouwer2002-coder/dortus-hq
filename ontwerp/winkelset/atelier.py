"""De avondwerkplaats: een vast decor voor alle winkelbeelden van Click Joints Pro (stijlgids v2: rollen-2112/winkelset-stijlgids.md).
blender -b <figuur.blend> --factory-startup --python atelier.py -- <uitmap> <schaal%>
De blend bevat echte Pro-uitvoer (delen met cj_-gegevens). Werkt voor elk figuur dat Figure from rig sneed.
Omgeving: SHOTS=open,held  SAMPLES=64  RX RY  KLEUR=eigen|A|B|C|grijs. Voorkant van de figuur: VOOR=+y of -y. Goud = gewricht."""
import os, sys, math, random
import bpy
from mathutils import Vector, Matrix
ARG = sys.argv[sys.argv.index("--") + 1:]; UIT = ARG[0]; PROC = int(ARG[1]) if len(ARG) > 1 else 50
def log(t): print(f"[atelier] {t}", flush=True)
sc = bpy.context.scene; MM = 0.001
SNIJ0 = {o.name: [p.material_index for p in o.data.polygons] for o in sc.objects if o.type == "MESH" and o.get("cj_figuur") and o.visible_get()}
GEZICHT = []
if sc.get("vroid_kleur"):   # figuur van bouw_vroid.py: de echte textuur per vlakhoek, zie kleur_vroid.py
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import kleur_vroid
    SNIJ0.update(kleur_vroid.kleur(bpy, [o for o in sc.objects if o.name in SNIJ0], [o for o in sc.objects if o.name.startswith("ORIG_")], log))
elif any(o.name.startswith("ORIG_") for o in sc.objects):   # VRoid: eigen kleuren en gezicht van de avatar op de Pro-delen (verf zit niet in de STL)
    _r = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "commercie", "filmpjes", "recept", "figuur_kern.py")
    _s = open(_r, encoding="utf-8").read(); _n = {"__file__": _r, "__name__": "kern"}
    exec(_s[:_s.index("# ---------- wortel in meters")], _n); GEZICHT = _n["DECALS"]
    _n["M_PLASTIC"].node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.42
    next(q for q in _n["M_PLASTIC"].node_tree.nodes if q.type == "MIX").inputs[6].default_value = (0.78, 0.55, 0.45, 1)
SLEUTELS = ["left upper arm", "right upper arm", "left forearm", "right forearm", "left thigh", "right thigh", "left shin", "right shin", "head", "torso"]
P = {}
for o in sc.objects:
    if o.type == "MESH" and o.get("cj_figuur") and o.visible_get():
        k = next((s for s in SLEUTELS if o.name.lower().split(".")[0].endswith(s)), None)
        log(f"deel {o.name} -> {k} soort={o.get('cj_soort')} r={o.get('cj_kogel_r')} hoek={o.get('cj_hoek')} bereik={o.get('cj_bereik_graden')}")
        if k: P[k] = o
if "torso" not in P:
    rest = [o for o in sc.objects if o.type == "MESH" and o.get("cj_figuur") and o.visible_get() and o not in P.values()]
    if rest: P["torso"] = max(rest, key=lambda o: len(o.data.vertices))
for o in list(sc.objects):
    if o not in P.values() and o not in GEZICHT:
        if o.type in ("LIGHT", "CAMERA"): bpy.data.objects.remove(o)
        else: o.hide_render = True; o.hide_viewport = True
sc.unit_settings.scale_length = 1.0; sc.unit_settings.length_unit = "METERS"
for o in P.values():
    o.parent = None; o.delta_location = (0, 0, 0); o.delta_rotation_euler = (0, 0, 0)
    for m in list(o.modifiers): o.modifiers.remove(m)
bpy.context.view_layer.update()
RUST = {d: o.matrix_world.copy() for d, o in P.items()}
for o in GEZICHT:
    m = o.matrix_world.copy(); o.parent = P["head"]; o.matrix_parent_inverse = P["head"].matrix_world.inverted(); o.matrix_world = m
OUDER = {"head": "torso"}
for z in ("left", "right"): OUDER |= {f"{z} upper arm": "torso", f"{z} forearm": f"{z} upper arm", f"{z} thigh": "torso", f"{z} shin": f"{z} thigh"}
VOLG = [d for d in ["torso", "head", "left upper arm", "right upper arm", "left forearm", "right forearm", "left thigh", "right thigh", "left shin", "right shin"] if d in P]
def midden(d): return sum((RUST[d] @ Vector(c) for c in P[d].bound_box), Vector()) / 8
J = {}
for d in VOLG:
    o = P[d]
    if d == "torso" or OUDER.get(d) not in P: continue
    if o.get("cj_soort") == "SCHARNIER" and "cj_scharnier_punt" in o:
        a, b = Vector(o["cj_as"]).normalized(), Vector(o["cj_buigkant"]).normalized()
        J[d] = dict(t="s", p=Vector(o["cj_scharnier_punt"]), ax=a.cross(b).normalized(), max=float(o.get("cj_bereik_graden", 0)), r=float(o.get("cj_knokkel_r", o.get("cj_kogel_r", 5))))
    elif "cj_centrum" in o:
        J[d] = dict(t="k", p=Vector(o["cj_centrum"]), a=Vector(o["cj_as"]).normalized(), max=float(o.get("cj_hoek", 20)), r=float(o.get("cj_kogel_r", 6)))
log(f"gewrichten {len(J)}: " + ", ".join(f"{d} {j['t']} {j['max']:.0f}" for d, j in J.items()))
pts = [RUST[d] @ Vector(c) for d in P for c in P[d].bound_box]; Z0, HOOG = min(p.z for p in pts), max(p.z for p in pts) - min(p.z for p in pts)
HEEL = len(P) < 3   # gratis versie: twee delen (romp en één lid). Dan telt het gemiddelde van de hoeken scheef en is de elleboog niet gesneden
MID = Vector(((min(p.x for p in pts) + max(p.x for p in pts)) / 2 if HEEL else sum(p.x for p in pts) / len(pts), midden("torso").y, 0)); S = 0.30 / HOOG
if sc.get("atelier_kader"): MID.x, MID.y, Z0, HOOG = sc["atelier_kader"]; S = 0.30 / HOOG   # bouw_bind.py: voor en na op precies dezelfde maat en plek
VOOR = 180 if os.environ.get("VOOR", "+y") == "-y" else 0
WORTEL = Matrix.Rotation(math.radians(VOOR), 4, "Z") @ Matrix.Scale(S, 4) @ Matrix.Translation((-MID.x, -MID.y, -Z0))
VOORR = Vector((0, -1 if VOOR else 1, 0))   # voorkant in figuurruimte

# ---------- goud: alleen vlakken van het gewricht zelf (kogel, kom, tong), niet het hele snijvlak ----------
GOUDVLAK, SNIJ = {}, {d: SNIJ0[o.name] for d, o in P.items()}
for d, o in P.items():
    me = o.data; mw = RUST[d]; hier = [(k, j) for k, j in J.items() if k == d or OUDER[k] == d]; uit = [False] * len(me.polygons)
    for i, p in enumerate(me.polygons):
        c = mw @ p.center
        if SNIJ[d][i] == 0 and not os.environ.get("GOUD_ALLES"):   # een kogel zonder snijkleur (nek): vlakken die precies op de bol liggen
            n = mw.to_3x3() @ p.normal
            uit[i] = any(j["t"] == "k" and abs((c - j["p"]).length - j["r"]) < j["r"] * 0.05 and abs(n.normalized().dot((c - j["p"]).normalized())) > 0.97 for k, j in hier); continue
        for k, j in hier:
            if j["t"] == "k": raak = (c - j["p"]).length < j["r"] * 1.22
            else: q = c - j["p"]; lang = q.dot(j["ax"]); raak = (q - j["ax"] * lang).length < j["r"] * 1.30 and abs(lang) < j["r"] * 2.2
            if raak: uit[i] = True; break
    GOUDVLAK[d] = uit; log(f"goud {d}: {sum(uit)} van {len(uit)} (snijvlak {sum(1 for p in me.polygons if p.material_index)})")
def lin3(h):
    h = h.lstrip("#"); f = lambda v: v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    return tuple(f(int(h[i:i+2], 16) / 255) for i in (0, 2, 4))
def mat(naam, h, ruw=0.48, metaal=0.0, gloed=0.0, sss=0.0):
    m = bpy.data.materials.new(naam); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; c = (*lin3(h), 1)
    b.inputs["Base Color"].default_value = c; b.inputs["Roughness"].default_value = ruw; b.inputs["Metallic"].default_value = metaal
    if gloed: b.inputs["Emission Color"].default_value = c; b.inputs["Emission Strength"].default_value = gloed
    if sss: b.inputs["Subsurface Weight"].default_value = sss; b.inputs["Subsurface Radius"].default_value = (0.004, 0.003, 0.002)
    return m
GOUD = mat("goud", "#FFB020", 0.22, 0.35, 0.15)
PAL = {"A": dict(head="#F4E6D2", torso="#2BBFB0", arm="#3F7BFF", fore="#FF7A9C", thigh="#7A5CF0", shin="#56C271"),
       "B": dict(head="#E8506A", torso="#E8506A", arm="#F4E6D2", fore="#3F7BFF", thigh="#F4E6D2", shin="#3F7BFF"),
       "C": dict(head="#7A5CF0", torso="#7A5CF0", arm="#2BBFB0", fore="#FF7A9C", thigh="#2BBFB0", shin="#FF7A9C"),
       "grijs": {k: "#AEB4BD" for k in ("head", "torso", "arm", "fore", "thigh", "shin")}}
def soort(d): return "arm" if "upper arm" in d else "fore" if "forearm" in d else "thigh" if "thigh" in d else "shin" if "shin" in d else d
from mathutils.kdtree import KDTree
def hulpkleur(m):
    n = (m.name if m else "").lower()
    return m is None or any(w in n for w in ("click_joints", "click joints", "cj_", "passing", "fit", "joint", "gewricht", "naad", "seam"))
# kleur van het ongesneden figuur (ORIGINEEL of de verborgen bron), zodat hulpkleuren van de add-on nergens doorschemeren
from mathutils.bvhtree import BVHTree
BRON = next((o for o in sc.objects if o.type == "MESH" and o.name.startswith("ORIGINEEL")), None) or next((o for o in sc.objects if o.type == "MESH" and o not in P.values() and len(o.data.polygons) > 20000 and any(m and not hulpkleur(m) for m in o.data.materials)), None)
log(f"kleurbron {BRON.name if BRON else None}")
BVH = BVHTree.FromPolygons([BRON.matrix_world @ q.co for q in BRON.data.vertices], [list(q.vertices) for q in BRON.data.polygons]) if BRON else None
# Pro kleurt ook een ring van de buitenhuid rond elk gewricht ("Good fit"). Bij een figuur met één eigen kleur hoort die ring
# gewoon bij het deel: alleen vlakken die niet op de huid van het ongesneden figuur liggen, zijn echt snijvlak.
SNEE = dict(SNIJ)
if BVH and sum(bool(m and not hulpkleur(m)) for m in BRON.data.materials) <= 1:
    for d, o in P.items():
        mw = RUST[d]; draai3 = mw.to_3x3(); nieuw = list(SNIJ[d])
        for i, p in enumerate(o.data.polygons):
            if not nieuw[i]: continue
            pl, nm, _, ver = BVH.find_nearest(mw @ p.center)
            if pl is not None and ver < 0.9 * HOOG / 220 and abs(nm.dot((draai3 @ p.normal).normalized())) > 0.6: nieuw[i] = 0
        SNEE[d] = nieuw; log(f"huid {d}: {sum(map(bool, SNIJ[d])) - sum(map(bool, nieuw))} vlakken terug naar de kleur van het deel, {sum(map(bool, nieuw))} snijvlak")
EIGEN = {}
for d, o in P.items():
    ms, ix = [m for m in o.data.materials], [p.material_index for p in o.data.polygons]
    log(f"materialen {d}: " + ", ".join(f"{m.name if m else None}{'*' if hulpkleur(m) else ''}:{ix.count(i)}" for i, m in enumerate(ms)))
    fout = {i for i, m in enumerate(ms) if hulpkleur(m)}; echt = [q for q, i in enumerate(ix) if i not in fout]
    if fout and echt:
        kd = KDTree(len(echt)); [kd.insert(o.data.polygons[q].center, q) for q in echt]; kd.balance()
        rest = {q: ix[kd.find(o.data.polygons[q].center)[1]] for q, i in enumerate(ix) if i in fout}
        if BVH:
            bm = [m for m in BRON.data.materials]; nr = {}
            for q in rest:
                raak = BVH.find_nearest(RUST[d] @ o.data.polygons[q].center)
                if raak[2] is not None and raak[3] < 1.2 * HOOG / 220:
                    m = bm[BRON.data.polygons[raak[2]].material_index]
                    if m and not hulpkleur(m):
                        if m.name not in nr: nr[m.name] = ms.index(m) if m in ms else (ms.append(m) or len(ms) - 1)
                        rest[q] = nr[m.name]
        ix = [rest.get(q, i) for q, i in enumerate(ix)]
    EIGEN[d] = (ms, ix)
def kleur(k):
    for o in GEZICHT: o.hide_render = k != "eigen"
    for d, o in P.items():
        me = o.data; me.materials.clear()
        if k == "eigen":
            ms, ix = EIGEN[d]
            for m in ms: me.materials.append(m)
            g = len(me.materials); me.materials.append(GOUD); me.polygons.foreach_set("material_index", [g if gv else i for i, gv in zip(ix, GOUDVLAK[d])])
        else:
            h = PAL[k][soort(d)]; c = [int(h[i:i+2], 16) for i in (1, 3, 5)]; donker = "#" + "".join(f"{int(v*0.62):02X}" for v in c)
            me.materials.append(mat(f"{k}_{d}", h, 0.42, 0, 0, 0.05)); me.materials.append(mat(f"{k}_{d}_snij", donker, 0.5)); me.materials.append(GOUD if k != "grijs" else me.materials[0])
            me.polygons.foreach_set("material_index", [2 if gv else (1 if i else 0) for i, gv in zip(SNEE[d], GOUDVLAK[d])])
        me.update()
for regel in [x for x in os.environ.get("OMKLEUR", "").split(",") if x]:   # bv. toy_oranje=#E8506A
    n, h = regel.split("="); m = bpy.data.materials.get(n)
    if m: m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*lin3(h), 1); [l and m.node_tree.links.remove(l) for l in list(m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].links)]
for o in P.values(): o.data.polygons.foreach_set("use_smooth", [True] * len(o.data.polygons)); o.data.set_sharp_from_angle(angle=math.radians(38))
if os.environ.get("KLEUR", "eigen") == "eigen":
    for d in P:
        for m in EIGEN[d][0]:
            if m and not m.name.startswith("vroid_") and m.use_nodes and "Principled BSDF" in m.node_tree.nodes: m.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.36

# ---------- houding ----------
def rond(p, R): return Matrix.Translation(p) @ R.to_4x4() @ Matrix.Translation(-p)
def beweeg(d, hoek=6):   # welke kant gaat het deel op bij een kleine positieve hoek
    j = J[d]; m = midden(d); return ((rond(j["p"], Matrix.Rotation(math.radians(hoek), 3, j["ax"])) @ m) - m).normalized()
def lokaal(d, pose):
    j, v = J[d], pose.get(d)
    if v is None: return Matrix.Identity(4)
    if j["t"] == "s":
        g = max(0.0, min(float(v[0] if isinstance(v, tuple) else v), j["max"] - 1)); return rond(j["p"], Matrix.Rotation(math.radians(g), 3, j["ax"]))
    if not isinstance(v, tuple): v = (0, 0, float(v))
    tw, op, voor = v; op = max(op, 0.0) if HEEL else op; a = j["a"]; zij = a.cross(Vector((0, 0, 1)))
    k1, k2 = (zij.normalized(), a.cross(VOORR).normalized()) if zij.length > 0.35 else (Vector((0, 1, 0)), Vector((1, 0, 0)) * (1 if a.z < 0 else -1) * (1 if VOORR.y > 0 else -1))
    tot, lim = math.hypot(op, voor), j["max"] - 1
    if tot > lim: op, voor = op * lim / tot, voor * lim / tot
    return rond(j["p"], Matrix.Rotation(math.radians(op), 3, k1) @ Matrix.Rotation(math.radians(voor), 3, k2) @ Matrix.Rotation(math.radians(tw), 3, a))
def twist(z, doel):   # draai de bovenarm zo dat de elleboog naar doel buigt
    s, e = f"{z} upper arm", f"{z} forearm"
    if s not in J or e not in J or J[s]["t"] != "k" or J[e]["t"] != "s": return 0
    b = beweeg(e); return max(range(-180, 181, 5), key=lambda tw: (Matrix.Rotation(math.radians(tw), 3, J[s]["a"]) @ b).dot(doel))
OP, NEER = Vector((0, 0, 1)), Vector((0, 0, -1))
TW = {(z, n): twist(z, (r + VOORR * 0.45).normalized()) for z in ("left", "right") for n, r in (("op", OP), ("neer", NEER))}
def houding(armL, armR, benL=(0, 0), benR=(0, 0), hoofd=(0, 6, 4)):
    p = {"head": hoofd}
    for z, (kant, op, voor, el) in (("left", armL), ("right", armR)): p[f"{z} upper arm"] = (TW[(z, kant)], op, voor); p[f"{z} forearm"] = el
    for z, (dij, knie) in (("left", benL), ("right", benR)): p[f"{z} thigh"] = dij; p[f"{z} shin"] = knie
    return p
HELD = houding(("op", 24, 10, 105), ("neer", 14, 12, 70), (0, 0), (19, 62), (0, 9, 5))
STAP = houding(("neer", 12, 14, 80), ("op", 22, 10, 112), (19, 58), (0, 0), (0, -9, 4))
WACHT = houding(("neer", 2, 4, 20), ("neer", 2, 4, 28), (0, 0), (4, 6), (0, 0, 2))
RUSTIG = houding(("neer", -22, 6, 30), ("neer", -22, 6, 45), (0, 0), (6, 12), (0, 6, 4))
JUICH = houding(("op", 26, 0, 40), ("op", 26, 0, 55), (0, 0), (20, 45), (0, -6, 4))
def zet(pose, uit=0.0, draai=0.0):
    W = {}
    for d in VOLG:
        W0 = W[OUDER[d]] if d in J else (W["torso"] if d != "torso" else Matrix.Identity(4)); L = lokaal(d, pose) if d in J else Matrix.Identity(4)
        if uit and d in J:
            v = (midden(d) - J[d]["p"]); v = v.normalized() if v.length else OP
            stap = {"head": 0.10, "arm": 0.085, "fore": 0.10, "thigh": 0.085, "shin": 0.115}[soort(d)] * HOOG * uit
            L = Matrix.Translation(L.to_3x3() @ v * stap) @ L
        W[d] = W0 @ L
    for d in VOLG: P[d].matrix_world = WORTEL @ W[d] @ RUST[d]
    bpy.context.view_layer.update()
    laag = min((o.matrix_world @ Vector(c)).z for o in P.values() for c in o.bound_box)
    R = Matrix.Rotation(math.radians(draai), 4, "Z") @ Matrix.Translation((0, 0, -laag))
    for d in VOLG: P[d].matrix_world = R @ P[d].matrix_world
    bpy.context.view_layer.update()
    q = [o.matrix_world @ Vector(c) for o in P.values() for c in o.bound_box]; return max(p.z for p in q), min(p.x for p in q), max(p.x for p in q)

# ---------- decor ----------
WAND, STAAL, PLANK, TAFEL, SOKKEL = mat("wand", "#111924", 0.75), mat("staal", "#1B232E", 0.55, 0.2), mat("plank", "#1B232E", 0.6), mat("tafel", "#0B0F16", 0.62), mat("sokkel", "#222C3A", 0.42, 0.25)
MINT, WARM, GRIJS = mat("mint", "#49EDCF", 0.4, 0, 1.4), mat("strip", "#FFD9B0", 0.4, 0, 2.0), mat("beeldje", "#3A414B", 0.65)
def doos(x, y, z, l, w, h, m, r=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, z)); o = bpy.context.object; o.scale = (l, w, h)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); o.data.materials.append(m)
    if r: b = o.modifiers.new("r", "BEVEL"); b.width = r; b.segments = 3
    return o
def schijf(x, y, z, r, h, m, b=0.001):
    bpy.ops.mesh.primitive_cylinder_add(vertices=192, radius=r, depth=h, location=(x, y, z)); o = bpy.context.object; o.data.materials.append(m)
    v = o.modifiers.new("r", "BEVEL"); v.width = b; v.segments = 3; bpy.ops.object.shade_smooth_by_angle(angle=math.radians(40)); return o
TAFEL.node_tree.nodes["Principled BSDF"].inputs["Specular IOR Level"].default_value = 0.18
KY = -0.80
TAFELBLAD = doos(0, 0.1, -0.042, 4.2, 2.4, 0.04, TAFEL); doos(0, KY - 0.09, 0.55, 4.2, 0.03, 1.6, WAND)
for x in (-1.47, -1.05, -0.63, -0.21, 0.21, 0.63, 1.05, 1.47): doos(x, KY - 0.01, 0.45, 0.013, 0.15, 1.3, STAAL, 0.002)
PLANKEN = (0.055, 0.245, 0.435, 0.625)
for z in PLANKEN: doos(0, KY, z, 3.2, 0.16, 0.012, PLANK, 0.002); doos(0, KY + 0.03, z - 0.0085, 3.1, 0.005, 0.003, WARM)
schijf(0, 0, -0.0185, 0.120, 0.007, SOKKEL); schijf(0, 0, -0.0142, 0.1185, 0.0016, MINT, 0.0004); schijf(0, 0, -0.007, 0.121, 0.012, SOKKEL, 0.002)
licht = {}
for d, o in P.items():
    c = o.copy(); c.data = o.data.copy(); sc.collection.objects.link(c); q = c.modifiers.new("d", "DECIMATE"); q.ratio = min(1.0, 8000 / max(1, len(c.data.polygons)))
    me = bpy.data.meshes.new_from_object(c.evaluated_get(bpy.context.evaluated_depsgraph_get())); me.materials.clear(); me.materials.append(GRIJS)
    me.polygons.foreach_set("material_index", [0] * len(me.polygons)); licht[d] = me; bpy.data.objects.remove(c)
random.seed(4)
for n, (x, z, ps) in enumerate([(-0.84, 0.245, HELD), (-0.42, 0.055, RUSTIG), (0.86, 0.245, JUICH), (0.44, 0.055, HELD), (-0.86, 0.435, RUSTIG)]):
    zet(ps, 0.0, random.uniform(-25, 25)); M = Matrix.Translation((x, KY, z + 0.006)) @ Matrix.Scale(0.40, 4)
    for d, o in P.items(): k = bpy.data.objects.new(f"plank_{n}_{d}", licht[d]); sc.collection.objects.link(k); k.matrix_world = M @ o.matrix_world
def lamp(naam, loc, doel, lx, ly, e, k):
    L = bpy.data.lights.new(naam, "AREA"); L.shape = "RECTANGLE"; L.size, L.size_y, L.energy, L.color = lx, ly, e, k
    o = bpy.data.objects.new(naam, L); sc.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(doel) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); return o
F = float(os.environ.get("LICHT", "1"))
lamp("hoofd", (-0.42, 0.52, 0.55), (0, 0, 0.15), 0.30, 0.30, 15 * F, (1, 0.93, 0.85)); lamp("vul", (0.55, 0.45, 0.30), (0, 0, 0.15), 0.40, 0.40, 3.5 * F, (0.60, 0.80, 1))
lamp("randL", (-0.36, -0.24, 0.44), (0, 0, 0.17), 0.10, 0.45, 16 * F, (0.62, 0.77, 1)); lamp("randR", (0.36, -0.24, 0.44), (0, 0, 0.17), 0.10, 0.45, 16 * F, (0.62, 0.77, 1))
for z in PLANKEN[1:]: lamp(f"plank{z}", (0, KY + 0.16, z - 0.02), (0, KY - 0.09, z - 0.11), 2.8, 0.03, 2.0 * F, (1, 0.74, 0.48))
# hoofd- en vullicht raken de tafel niet: geen lichtvlek achter de kop
zonder = bpy.data.collections.new("niet_tafel"); zonder.objects.link(TAFELBLAD)
for q in zonder.collection_objects: q.light_linking.link_state = "EXCLUDE"
for n in ("hoofd", "vul"): sc.objects[n].light_linking.receiver_collection = zonder
lamp("tafelgloed", (0.25, 0.10, 0.75), (0, 0, 0), 0.5, 0.5, 1.6 * F, (0.70, 0.82, 1))
w = bpy.data.worlds.new("atelier"); sc.world = w; w.use_nodes = True; bg = next(n for n in w.node_tree.nodes if n.type == "BACKGROUND"); bg.inputs["Color"].default_value = (0.06, 0.08, 0.105, 1); bg.inputs["Strength"].default_value = 0.30
cd = bpy.data.cameras.new("cam"); cam = bpy.data.objects.new("cam", cd); sc.collection.objects.link(cam); sc.camera = cam
cd.sensor_fit, cd.sensor_height, cd.clip_start, cd.clip_end = "VERTICAL", 36, 0.01, 20; cd.dof.use_dof = True; cd.dof.aperture_blades = 7
def meng(a, b, t):
    f = lambda x: x if isinstance(x, tuple) else (0, 0, float(x or 0))
    uit = {}
    for k in set(a) | set(b):
        va, vb = a.get(k, 0), b.get(k, 0)
        uit[k] = tuple(x + (y - x) * t for x, y in zip(f(va), f(vb))) if isinstance(va, tuple) or isinstance(vb, tuple) else va + (vb - va) * t
    return uit
def zacht(t): t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)
def snel(t): t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3
# naam: houding, uit elkaar, draai, afstand, camerahoogte, doelhoogte, lens, diafragma, midden-x (deel van 1920), kleur
SHOTS = {"open": (HELD, 0.8, -20, 1.10, 0.24, 0.186, 98, 5.6, 0.70, "eigen"), "held": (HELD, 0.0, -20, 0.93, 0.22, 0.150, 98, 5.6, 0.70, "eigen"),
         "juich": (JUICH, 0.0, 14, 0.99, 0.20, 0.160, 98, 5.6, 0.68, "eigen")}
exec(os.environ.get("EXTRA_SHOTS", ""))
r = sc.render; r.engine = "CYCLES"; sc.cycles.device = "GPU"; pref = bpy.context.preferences.addons["cycles"].preferences
for typ in ("OPTIX", "CUDA"):
    try:
        pref.compute_device_type = typ; pref.get_devices()
        if any(x.type == typ for x in pref.devices):
            for x in pref.devices: x.use = x.type == typ
            log(f"GPU {typ}"); break
    except TypeError: continue
sc.cycles.samples = int(os.environ.get("SAMPLES", "64")); sc.cycles.use_denoising = True; sc.cycles.denoiser = "OPTIX"; sc.cycles.max_bounces = 6
RX, RY = int(os.environ.get("RX", "1920")), int(os.environ.get("RY", "1080")); r.resolution_x, r.resolution_y, r.resolution_percentage = RX, RY, PROC
r.image_settings.file_format = "PNG"; sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Punchy"; sc.view_settings.exposure = float(os.environ.get("EXPO", "0.5"))
if os.environ.get("BEWAAR"): bpy.ops.wm.save_as_mainfile(filepath=os.environ["BEWAAR"], compress=True)
def camera(afst, zc, zd, lens, fs, mx):
    cam.location = (0, afst, zc); cam.rotation_euler = (Vector((0, 0, zd)) - cam.location).to_track_quat("-Z", "Y").to_euler()
    cd.lens, cd.dof.aperture_fstop, cd.dof.focus_distance = lens, fs, afst - 0.03; cd.shift_x = -(mx - 0.5) * RX / RY if RX > RY else 0.0
def schiet(naam): r.filepath = os.path.join(UIT, naam + ".png"); bpy.ops.render.render(write_still=True)
for naam in [s for s in os.environ.get("SHOTS", "open").split(",") if s]:
    pose, uit, draai, afst, zc, zd, lens, fs, mx, k = SHOTS[naam]
    kleur(os.environ.get("KLEUR", k)); h, x0, x1 = zet(pose, uit, draai); log(f"{naam}: hoog {h*1000:.0f} mm, x {x0*1000:.0f}..{x1*1000:.0f}")
    camera(afst, zc, zd, lens, fs, mx); schiet(naam); log("beeld " + naam)
# lus van een drietal: 28 beeldjes per figuur, 20 per seconde (stijlgids deel 5). LUS=naam LUS_A=HELD LUS_B=STAP
if os.environ.get("LUS"):
    a, b = globals()[os.environ.get("LUS_A", "HELD")], globals()[os.environ.get("LUS_B", "STAP")]; K = os.environ.get("KLEUR", "eigen"); open_ = float(os.environ.get("LUS_OPEN", "0.62")); nu = None
    camera(float(os.environ.get("LUS_AFST", "1.12")), 0.24, float(os.environ.get("LUS_DOEL", "0.178")), 98, 5.6, 0.5)
    lijst = [int(x) for x in os.environ["LUS_BEELDEN"].split(",")] if os.environ.get("LUS_BEELDEN") else range(28)
    for f in lijst:
        wil = "grijs" if f < 2 else K
        if wil != nu: kleur(wil); nu = wil
        uit = 0.0 if f < 2 else open_ * snel((f - 1) / 7) if f < 19 else open_ * (1 - zacht((f - 18) / 7))
        zet(a if f < 12 else meng(a, b, zacht((f - 11) / 12)), uit, -20 + 8 * zacht(f / 27) * (1 if os.environ.get("LUS_KANT", "r") == "r" else -1)); schiet(f"{os.environ['LUS']}-{f:02d}")
    log("lus klaar")
log("KLAAR")
