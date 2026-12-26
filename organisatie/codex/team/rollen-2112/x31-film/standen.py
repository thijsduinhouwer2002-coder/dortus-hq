"""Maakt alle tussenstanden en getallen voor de film (X31, naar naspelen-x23.py). Zonder scherm:
  blender -b --factory-startup --python-exit-code 1 --python standen.py -- avatar.glb <uitmap> [voxel 0.5] [hoogte 300]
Uit: s1-import, s2-pose, s3-dicht, s4-mm, s5-dikte, s6-goed, s6-zonder, s7-schoon, bron (.blend) en getallen.json.
Elk getal dat in de film komt staat in getallen.json en is hier gemeten. Klopt een stand niet, dan stopt het script."""
import bpy, bmesh, json, math, os, random, sys, time
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree
import numpy as np
A = sys.argv[sys.argv.index("--") + 1:]; BRON, UIT = os.path.abspath(A[0]), os.path.abspath(A[1]); VOX = float(A[2]) if len(A) > 2 else .5; DOEL = float(A[3]) if len(A) > 3 else 300.
os.makedirs(UIT, exist_ok=True); O = bpy.ops.object; t0 = time.time()
G = dict(versie=bpy.app.version_string.split()[0], voxel=VOX, doel_mm=DOEL, punten={}, namen={})


def p(*a): print("[standen] %5.0f s" % (time.time() - t0), *a, flush=True)


def eis(goed, zin):
    p("goed:" if goed else "FOUT:", zin)
    if not goed: raise RuntimeError("stand klopt niet: " + zin)


def kies(os_):
    O.select_all(action="DESELECT")
    for o in os_: o.select_set(True)
    bpy.context.view_layer.objects.active = os_[0]


def meshes(): return [o for o in bpy.context.view_layer.objects if o.type == "MESH" and o.visible_get()]


def randen(o):
    bm = bmesh.new(); bm.from_mesh(o.data); r = (len(bm.faces), sum(e.is_boundary for e in bm.edges), sum(not e.is_manifold for e in bm.edges)); bm.free(); return r


def doos(os_):
    dg = bpy.context.evaluated_depsgraph_get(); bpy.context.view_layer.update(); lo, hi = np.full(3, 1e9), np.full(3, -1e9)
    for o in os_:
        e = o.evaluated_get(dg); me = e.to_mesh(); c = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get("co", c); M = np.array(e.matrix_world)
        c = c.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]; lo, hi = np.minimum(lo, c.min(0)), np.maximum(hi, c.max(0)); e.to_mesh_clear()
    return lo, hi


def punten(o): c = np.empty(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get("co", c); M = np.array(o.matrix_world); return c.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]


def groepen(o):
    """Nummer van het losse stuk per punt."""
    me = o.data; n = len(me.vertices); e = np.empty(len(me.edges) * 2, np.int32); me.edges.foreach_get("vertices", e); e = e.reshape(-1, 2); l = np.arange(n)
    while True:
        m = np.minimum(l[e[:, 0]], l[e[:, 1]]); k = l.copy(); np.minimum.at(k, e[:, 0], m); np.minimum.at(k, e[:, 1], m); k = k[k]
        if (k == l).all(): return l
        l = k


def bewaar(naam):
    bpy.ops.wm.save_as_mainfile(filepath=f"{UIT}/{naam}.blend", copy=True, compress=True); p("bewaard", naam)


def open_(naam): bpy.ops.wm.open_mainfile(filepath=f"{UIT}/{naam}.blend")


def belicht():
    """Zelfde als belicht() in opname.py: VRoid-materiaal zonder licht wordt gewoon belicht materiaal."""
    for m in bpy.data.materials:
        if not m.node_tree: continue
        for em in [n for n in m.node_tree.nodes if n.type == "EMISSION"]:
            q = m.node_tree.nodes.new("ShaderNodeBsdfPrincipled"); q.inputs["Roughness"].default_value = .85; q.inputs["Specular IOR Level"].default_value = .2
            c = em.inputs["Color"]; q.inputs["Base Color"].default_value = c.default_value
            if c.is_linked: m.node_tree.links.new(c.links[0].from_socket, q.inputs["Base Color"])
            for li in list(em.outputs[0].links): m.node_tree.links.new(q.outputs[0], li.to_socket)
            m.node_tree.nodes.remove(em)


def ruim_gezicht(o):
    """Wat de kijker doet: L op de neus en op beide ogen, dan Ctrl+I, X > Vertices. Wimpers, wenkbrauwen, ooglijnen en losse monddelen weg. De ogen blijven: zonder oogwit valt het gezicht weg, zonder iris verdwijnt de kleur in R1."""
    me = o.data; l = groepen(o); n = np.unique(l, return_counts=True); pt = punten(o); huid = pt[l == n[0][n[1].argmax()]]; neus = huid[huid[:, 1].argmax()]
    T = BVHTree.FromPolygons([v.co[:] for v in me.vertices], [q.vertices[:] for q in me.polygons]); oog = {i for i, m in enumerate(me.materials) if "EyeIris" in m.name}; hoek = [neus]; houd = {int(n[0][n[1].argmax()])}
    iv = pt[sorted({v for q in me.polygons if q.material_index in oog for v in q.vertices})]; eis(len(iv) > 0, "iris gevonden")
    for k in (-1, 1):                       # recht van voren op het midden van de iris: wat de muis raakt
        c = iv[iv[:, 0] * k > 0]; c = (c.min(0) + c.max(0)) / 2; r = T.ray_cast(Vector((c[0], c[1] + 200, c[2])), Vector((0, -1, 0))); hoek.append(r[0]); houd.add(int(l[me.polygons[r[2]].vertices[0]])); p("oog", k, me.materials[me.polygons[r[2]].material_index].name)
    G["punten"]["neus_mm"], *G["punten"]["ogen_mm"] = [[round(float(v), 2) for v in q] for q in hoek]
    bm = bmesh.new(); bm.from_mesh(me); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm, geom=[bm.verts[i] for i in np.flatnonzero(~np.isin(l, list(houd)))], context="VERTS"); bm.to_mesh(me); bm.free(); eis(len(houd) == 3, "gezicht en twee ogen blijven"); return len(n[0]) - 3


def remesh(alles, volume=False):
    kies(alles); O.convert(target="MESH"); kies(alles); O.join(); een = bpy.context.object
    een.data.remesh_mode = "VOXEL"; een.data.remesh_voxel_size = VOX; een.data.use_remesh_preserve_volume = volume; O.voxel_remesh(); return een


# ---------- s1: import ----------
O.select_all(action="SELECT"); O.delete()
bpy.ops.import_scene.gltf(filepath=BRON, bone_heuristic="TEMPERANCE")
for o in list(bpy.data.objects):
    if o.name.startswith("Icosphere"): bpy.data.objects.remove(o)
for c in list(bpy.data.collections):
    if c.name.startswith("glTF_not_exported"): bpy.data.collections.remove(c)
belicht()
rig = next(o for o in bpy.data.objects if o.type == "ARMATURE")
ms = [o for o in bpy.data.objects if o.type == "MESH" and any(m.type == "ARMATURE" for m in o.modifiers)]
eis(len(ms) == 3, f"3 meshes na de import: {[o.name for o in ms]}")
lijf = next(o for o in ms if o.name.startswith("Body")); haar = next(o for o in ms if "Hair" in o.name); gezicht = next(o for o in ms if o not in (lijf, haar))
ms = [gezicht, lijf, haar]
G["namen"] = dict(rig=rig.name, lijf=lijf.name, gezicht=gezicht.name, haar=haar.name)
lo, hi = doos(ms); H = float(hi[2] - lo[2]); G["hoogte"] = round(H, 3); G["factor"] = round(DOEL / H); p("hoogte", G["hoogte"], "factor", G["factor"])
eis(1.2 < H < 2.3, "de avatar is in meters geïmporteerd")
hp = punten(haar); kop = rig.matrix_world @ rig.pose.bones["J_Bip_C_Head"].head
G["punten"]["haar"] = [round(float(v), 4) for v in hp[hp[:, 2].argmin()]]; G["punten"]["hoofd"] = [round(v, 4) for v in kop]
for o in bpy.data.objects: o.select_set(False)
bpy.context.view_layer.objects.active = None; bewaar("s1-import")

# ---------- s2: pose ----------
kies([rig]); O.mode_set(mode="POSE")


def draai(bot, graden):
    """Om de as van voor naar achter (wereld Y), om het begin van het bot. Min = linkerarm omlaag."""
    pb = rig.pose.bones[bot]; as_ = rig.matrix_world.inverted().to_3x3() @ Vector((0, 1, 0)); k = pb.matrix.copy(); t = Matrix.Translation(k.to_translation())
    pb.matrix = t @ Matrix.Rotation(math.radians(graden), 4, as_) @ t.inverted() @ k; bpy.context.view_layer.update()


G["pose"] = {"J_Bip_L_UpperArm": -60, "J_Bip_R_UpperArm": 60, "J_Bip_L_LowerArm": 35}
for b, g in G["pose"].items(): draai(b, g)
O.mode_set(mode="OBJECT"); lo, hi = doos(ms); eis(abs(float(hi[2] - lo[2]) - H) < .002, f"hoogte na de pose nog {hi[2] - lo[2]:.4f}")
bewaar("s2-pose")

# ---------- s3: vast en dicht ----------
kies(ms); O.convert(target="MESH"); eis(not any(o.modifiers for o in ms), "geen modifiers meer na Convert"); rig.hide_set(True)
G["haar_open_voor"] = randen(haar)[1]; n0 = sum(len(o.data.vertices) for o in ms)
kies(ms); O.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.mesh.remove_doubles(); O.mode_set(mode="OBJECT")
G["haar_open_na"] = randen(haar)[1]; G["punten_weg"] = n0 - sum(len(o.data.vertices) for o in ms); eis(G["haar_open_na"] < G["haar_open_voor"] / 5, f"open randen haar {G['haar_open_voor']} naar {G['haar_open_na']}")
bewaar("s3-dicht")

# ---------- s4: millimeters ----------
u = bpy.context.scene.unit_settings; u.scale_length = .001; u.length_unit = "MILLIMETERS"; kies(ms)
bpy.ops.transform.resize(value=(G["factor"],) * 3); O.transform_apply(location=False, rotation=False, scale=True)
lo, hi = doos(ms); G["hoogte_mm"] = round(float(hi[2] - lo[2]), 1); eis(abs(G["hoogte_mm"] - DOEL) < 3 and all(abs(o.scale.x - 1) < 1e-5 for o in ms), f"hoogte {G['hoogte_mm']} mm, schaal 1")
bewaar("s4-mm")

# ---------- s5: losse delen en dikte ----------
kies([lijf]); O.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.mesh.separate(type="MATERIAL"); O.mode_set(mode="OBJECT")
alles = meshes(); mat = lambda o: o.data.materials[0].name if o.data.materials and o.data.materials[0] else ""
achter = [o for o in alles if "HairBack" in mat(o) and o is not haar]; kleed = [o for o in alles if "CLOTH" in mat(o) and "Shoes" not in mat(o)]
eis(kleed, f"kleding gevonden: {[(o.name, mat(o)) for o in alles]}"); jurk = max(kleed, key=lambda o: len(o.data.polygons))
G["namen"].update(jurk=jurk.name, kleding=[o.name for o in kleed], achterhaar=[o.name for o in achter], delen=[o.name for o in alles])
z = punten(jurk); rand = z[z[:, 2] < z[:, 2].min() + 15]; G["punten"]["zoom_mm"] = [round(float(v), 2) for v in (rand.min(0) + rand.max(0)) / 2]   # de zoom golft: midden van de doos, niet het gemiddelde van de laagste punten
G["punten"]["zoom"] = [round(v / G["factor"], 4) for v in G["punten"]["zoom_mm"]]
# hoe dik is het haar? Van het oppervlak recht naar binnen tot de overkant
me = haar.data; me.calc_loop_triangles(); T = BVHTree.FromPolygons([v.co[:] for v in me.vertices], [t.vertices[:] for t in me.loop_triangles]); random.seed(1); tr = list(me.loop_triangles); d = []
for t in random.choices(tr, [t.area for t in tr], k=6000):
    n = t.normal; c = Vector(t.center); r = T.ray_cast(c - n * .01, -n, 60)
    if r[0]: d.append(r[3] + .01)
d = np.array(d); G["haar_dunner_1mm_pct"] = round(100 * float((d < 1).mean())); G["haar_midden_mm"] = round(float(np.median(d)), 2); p("haar", G["haar_dunner_1mm_pct"], "% dunner dan 1 mm, midden", G["haar_midden_mm"], "mm")
V, vl = [], []                              # de avatar zelf, om pieken te herkennen
for o in alles: vl += [[i + len(V) for i in q.vertices] for q in o.data.polygons]; V += punten(o).tolist()
BRONVORM = BVHTree.FromPolygons(V, vl); bewaar("bron")   # bron houdt de wimpers en ogen: renders.py haalt er de kleur uit
G["gezicht_los"] = ruim_gezicht(gezicht); eis(G["gezicht_los"] > 5, f"{G['gezicht_los']} losse gezichtsdelen weg")
for o in kleed + [haar] + achter:
    kies([o]); O.modifier_add(type="SOLIDIFY"); m = o.modifiers[-1]; m.solidify_mode = "EXTRUDE"; m.thickness, m.offset = (1.5, -1) if o in kleed else (1., 1)   # haar naar buiten: naar binnen steekt 1,5 mm dwars door de lok (X38)
    #   # Simple: Complex geeft hier pieken bij de oksels (X30, nagemeten 25 dec)
lo2, hi2 = doos([haar]); lo1, hi1 = np.array(punten(haar)).min(0), np.array(punten(haar)).max(0); eis(float(max(hi2 - hi1)) < 5 and float(max(lo1 - lo2)) < 5, "geen pieken in het haar"); kies([lijf]); bewaar("s5-dikte")

# ---------- s6: een dicht stuk ----------
een = remesh(meshes()); G["namen"]["een"] = een.name; kies([een]); bewaar("s6-goed"); l = groepen(een); n = np.unique(l, return_counts=True); G["stukken_goed"] = len(n[0]); G["kruimels"] = len(n[0]) - 1; f, open_r, nm = randen(een); G["vlakken"] = f
eis(open_r == 0, f"0 open randen na remesh ({f} vlakken, {G['stukken_goed']} stukken)")
T = BVHTree.FromPolygons([v.co[:] for v in een.data.vertices], [q.vertices[:] for q in een.data.polygons]); mid = Vector(G["punten"]["zoom_mm"]); h = []
for w in rand:                              # onder de jurk recht omhoog, op 60% van het midden naar de rand: het eerste vlak moet een stuk hoger liggen
    x = mid.lerp(Vector(w), .6); r = T.ray_cast(Vector((x.x, x.y, z[:, 2].min() - 5)), Vector((0, 0, 1))); h.append(r[0].z - z[:, 2].min() if r[0] else 999)
G["jurk_onder_open_mm"] = round(float(np.median(h)), 1); eis(G["jurk_onder_open_mm"] > 8, f"jurk van onderen open, eerste vlak {G['jurk_onder_open_mm']} mm boven de zoom")
c = punten(een)[::3]; ver = max(BRONVORM.find_nearest(Vector(q))[3] for q in c); G["verste_van_bron_mm"] = round(ver, 1); eis(ver < 2.5, f"geen pieken: verste punt {ver:.1f} mm van de avatar")
klein = [i for i, k in zip(*n) if k != n[1].max()]
if klein:                                   # liefst een kruimel die je van voren echt ziet; veel kruimels zitten binnenin
    pt = punten(een); hoek = [een.data.polygons[i].vertices[0] for i in range(len(een.data.polygons))]; zie = []; info = []
    for i in klein:
        m = Vector(pt[l == i].mean(0)); r = T.ray_cast(m + Vector((0, 400, 0)), Vector((0, -1, 0))); k = int((l == i).sum()); info.append([k, [round(v, 1) for v in m]]); r[0] and l[hoek[r[2]]] == i and zie.append((k, m))
    k, m = max(zie or [(q[0], Vector(q[1])) for q in info], key=lambda q: q[0]); G["kruimel_te_zien"] = len(zie); G["punten"]["kruimel_mm"] = [round(v, 2) for v in m]; p("kruimels van voren te zien:", len(zie), "van", len(klein), info)
bm = bmesh.new(); bm.from_mesh(een.data); bm.verts.ensure_lookup_table(); groot = n[0][n[1].argmax()]; bmesh.ops.delete(bm, geom=[bm.verts[i] for i in np.flatnonzero(l != groot)], context="VERTS"); bm.to_mesh(een.data); bm.free()
m = een.modifiers.new("Smooth", "SMOOTH"); m.iterations = 10; G["niet_manifold_eind"] = randen(een)[2]; p("niet manifold na opschonen", G["niet_manifold_eind"]); kies([een]); bewaar("s7-schoon")
f = f"{UIT}/avatar.stl"; bpy.ops.wm.stl_export(filepath=f, export_selected_objects=True); q = np.fromfile(f, dtype=np.uint8, offset=84).reshape(-1, 50)[:, 12:48].copy().view("<f4").reshape(-1, 3)
G["stl_mb"] = round(os.path.getsize(f) / 1e6); G["stl_hoogte_mm"] = round(float(q[:, 2].max() - q[:, 2].min()), 1); eis(abs(G["stl_hoogte_mm"] - DOEL) < 4, f"STL {G['stl_hoogte_mm']} mm hoog, {G['stl_mb']} MB"); os.remove(f)

# ---------- s6 zonder dikte ----------
open_("bron"); een = remesh(meshes(), True); G["stukken_zonder"] = len(np.unique(groepen(een))); p("zonder dikte", G["stukken_zonder"], "stukken"); eis(G["stukken_zonder"] > 20 * G["stukken_goed"], "zonder dikte valt het duidelijk uit elkaar")
kies([een]); bewaar("s6-zonder")
json.dump(G, open(f"{UIT}/getallen.json", "w", encoding="utf-8"), indent=1); p("KLAAR", json.dumps(G))
