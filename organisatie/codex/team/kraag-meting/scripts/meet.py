"""Meting kraag/haar (17 dec): bron -> Make watertight (varianten) -> Pro-delen, zelfde camera. Geen productcode gewijzigd:
varianten zetten alleen module-constantes in de geïnstalleerde kopie."""
import bpy, bmesh, importlib, json, math, os, struct, sys, time
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

a = sys.argv[sys.argv.index("--") + 1:]
PRO, VRM, UIT, LET = a[0], a[1], a[2], a[3]
PRO_RUN = len(a) < 5 or a[4] != "geenpro"
os.makedirs(UIT, exist_ok=True)
R = {"avatar": LET, "varianten": {}}
def log(t): print(f"[kraag] {t}", flush=True)
def mod(n): return importlib.import_module(f"bl_ext.user_default.click_joints.{n}")
def kies(obs, act=None):
    for o in bpy.context.view_layer.objects: o.select_set(False)
    for o in obs: o.select_set(True)
    bpy.context.view_layer.objects.active = act or obs[0]

bpy.ops.extensions.package_install_files(filepath=PRO, repo="user_default", enable_on_install=True)
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
sc = bpy.context.scene
us = sc.unit_settings; us.system, us.scale_length, us.length_unit = "METRIC", 0.001, "MILLIMETERS"
bpy.ops.import_scene.gltf(filepath=VRM, bone_heuristic="TEMPERANCE")
for o in list(sc.objects):
    if o.name.startswith("Icosphere"): bpy.data.objects.remove(o)
rig = [o for o in sc.objects if o.type == "ARMATURE"][0]
meshes = [o for o in sc.objects if o.type == "MESH"]
body = bpy.data.objects.get("Body") or max(meshes, key=lambda o: len(o.data.polygons))
bpy.context.view_layer.update()
rig.scale = rig.scale * (300.0 / body.dimensions.z)
bpy.context.view_layer.update()
kies(list(sc.objects), rig); bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
kies(meshes, body); bpy.ops.object.join(); body = bpy.context.view_layer.objects.active
bpy.context.view_layer.update()

def bot(*sleutels):
    for b in rig.data.bones:
        if all(s.lower() in b.name.lower() for s in sleutels): return rig.matrix_world @ b.head_local
neck, head = bot("neck"), bot("c_head") or bot("head")
voet, teen = bot("l_foot") or bot("leftfoot"), bot("l_toe") or bot("lefttoe")
voor = 1.0 if (teen.y - voet.y) > 0 else -1.0
R["voor_y"] = voor; hz = head.z; R["nek_z"], R["hoofd_z"] = round(neck.z, 1), round(hz, 1)
doel = Vector((head.x, head.y + voor * 4, hz - 4))
log(f"nek {neck.z:.1f} hoofd {hz:.1f} voor {voor}")

# studio: Workbench, grijs, holtes zichtbaar
sc.render.engine = "BLENDER_WORKBENCH"
sh = sc.display.shading
sh.light, sh.color_type, sh.single_color = "STUDIO", "SINGLE", (0.72, 0.72, 0.72)
sh.show_cavity, sh.show_backface_culling = True, False
sc.render.resolution_x = sc.render.resolution_y = 800
sc.world = sc.world or bpy.data.worlds.new("w"); sc.world.color = (0.93, 0.93, 0.93)
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.lens, cam.data.clip_start, cam.data.clip_end = 85, 1, 5000

def render(obs, naam):
    for o in sc.objects:
        if o.type == "MESH": o.hide_render = o not in obs
    for kant, (yaw, pit) in {"voor": (28, 12), "achter": (200, 18)}.items():
        r = 300.0
        d = Vector((math.sin(math.radians(yaw)) * math.cos(math.radians(pit)), voor * math.cos(math.radians(yaw)) * math.cos(math.radians(pit)), math.sin(math.radians(pit))))
        cam.location = doel + d * r
        cam.rotation_euler = (doel - cam.location).to_track_quat("-Z", "Y").to_euler()
        sc.render.filepath = os.path.join(UIT, f"{LET}_{naam}_{kant}.png")
        bpy.ops.render.render(write_still=True)

def zone(co):
    """kraag: band rond de halsbasis; haar: alles boven de kin, verder dan 20 mm van de hoofdas (pony, lokken, achterhaar)."""
    rxy = np.hypot(co[:, 0] - head.x, co[:, 1] - head.y)
    kraag = (co[:, 2] > neck.z - 22) & (co[:, 2] < hz + 2) & (rxy < 45)
    haar = (co[:, 2] > hz + 8) & (rxy > 20)
    return kraag, haar

def wand(ob):
    """Wanddikte in mm per hoekpunt: straal vanaf de huid naar binnen tot het volgende oppervlak."""
    me = ob.data; n = len(me.vertices)
    co = np.empty(n * 3, np.float32); me.vertices.foreach_get("co", co); co = co.reshape(-1, 3)
    no = np.empty(n * 3, np.float32); me.vertices.foreach_get("normal", no); no = no.reshape(-1, 3)
    mw = np.array(ob.matrix_world); co = co @ mw[:3, :3].T + mw[:3, 3]
    bvh = BVHTree.FromObject(ob, bpy.context.evaluated_depsgraph_get())
    uit = {}
    for zn, m in zip(("kraag", "haar"), zone(co)):
        idx = np.nonzero(m)[0]
        if len(idx) > 4000: idx = np.random.default_rng(1).choice(idx, 4000, replace=False)
        dd = []
        for i in idx:
            p, nn = Vector(co[i]), Vector(no[i])
            h = bvh.ray_cast(p - nn * 0.02, -nn, 30.0)
            dd.append(h[3] + 0.02 if h[0] is not None else 30.0)
        dd = np.array(dd)
        uit[zn] = {"punten": int(len(dd)), "mediaan_mm": round(float(np.median(dd)), 2) if len(dd) else None,
                   "p10_mm": round(float(np.percentile(dd, 10)), 2) if len(dd) else None,
                   "onder_0,8mm_pct": round(100 * float(np.mean(dd < 0.8)), 1) if len(dd) else None,
                   "onder_1,2mm_pct": round(100 * float(np.mean(dd < 1.2)), 1) if len(dd) else None}
    return uit

def topo(ob):
    """Stukken, genus (tunnels = gaten door een dichte wand) en open randen; los van de productcode."""
    me = ob.data
    bm = bmesh.new(); bm.from_mesh(me)
    open_r = sum(1 for e in bm.edges if len(e.link_faces) == 1)
    raar = sum(1 for e in bm.edges if len(e.link_faces) > 2)
    bm.verts.ensure_lookup_table()
    gezien = set(); stukken = []
    for v0 in bm.verts:
        if v0.index in gezien: continue
        st = [v0]; gezien.add(v0.index); vs = set([v0.index])
        while st:
            v = st.pop()
            for e in v.link_edges:
                w = e.other_vert(v)
                if w.index not in gezien: gezien.add(w.index); vs.add(w.index); st.append(w)
        es = set(); fs = set()
        for i in vs:
            for e in bm.verts[i].link_edges: es.add(e.index)
            for f in bm.verts[i].link_faces: fs.add(f.index)
        stukken.append((len(vs), len(es), len(fs)))
    bm.free()
    groot = max(stukken, key=lambda s: s[2])
    chi = groot[0] - groot[1] + groot[2]
    return {"vlakken": len(me.polygons), "open_randen": open_r, "randen_3plus": raar, "stukken": len(stukken),
            "stukjes_onder_200_vlakken": sum(1 for s in stukken if s[2] < 200), "genus_hoofdstuk": (2 - chi) // 2}

def bron_meting(ob):
    me = ob.data; bm = bmesh.new(); bm.from_mesh(me); bm.transform(ob.matrix_world)
    co = np.array([e.verts[0].co[:] for e in bm.edges if len(e.link_faces) == 1], np.float32).reshape(-1, 3)
    bm.free()
    k, h = zone(co) if len(co) else (np.zeros(0, bool),) * 2
    return {"vlakken": len(me.polygons), "open_randen": int(len(co)), "open_randen_kraagzone": int(k.sum()), "open_randen_haarzone": int(h.sum())}

R["bron"] = bron_meting(body); log(f"bron {R['bron']}")
render([body], "0bron")

ges = mod("gesloten"); inst = sc.click_joints
VAR = [("A_zonder_schil_v05", 0.0, 0.5, 600), ("C_schil3_v05", 3.0, 0.5, 600), ("D_schil2_v03", 2.0, 0.3, 2000), ("F_schil1.0mm_v03", 3.334, 0.3, 2000), ("G_schil1.5mm_v03", 5.0, 0.3, 2000), ("B_nu_schil2_v05", 2.0, 0.5, 600)]
kopie = None
for naam, schil, vox, mx in VAR:
    ges.SCHIL_VOXELS, ges.MAX_VOXELS, inst.voxel_mm = schil, mx, vox
    body.hide_set(False); kies([body]); t = time.time()
    bpy.ops.click_joints.maak_gesloten()
    kopie = bpy.context.view_layer.objects.active
    m = {"schil_voxels": schil, "voxel_gevraagd": vox, "voxel_echt": round(float(kopie.get("cj_voxel", 0)), 4), "sec": round(time.time() - t, 1)}
    m.update(topo(kopie)); m["wand"] = wand(kopie)
    R["varianten"][naam] = m; log(f"{naam} {m}")
    render([kopie], "1wt_" + naam)
    if not naam.startswith("B_"):
        bpy.data.objects.remove(kopie)
ges.SCHIL_VOXELS, ges.MAX_VOXELS, inst.voxel_mm = 2.0, 600, 0.5
json.dump(R, open(os.path.join(UIT, f"{LET}_meting.json"), "w"), indent=1)

if PRO_RUN:
    body = kopie
    if not any(x.type == "ARMATURE" for x in body.modifiers): body.modifiers.new("Armature", "ARMATURE").object = rig
    inst.speling_mm, inst.as_bron, inst.uit_elkaar, inst.kogel_auto = 0.2, "CURSOR", False, True
    kies([body]); t = time.time()
    try: r = bpy.ops.click_joints.figuur_uit_rig()
    except RuntimeError as e: r = f"fout {str(e)[:200]}"
    delen = [o for o in sc.objects if o.get("cj_figuur") == body.name and o.visible_get() and o.type == "MESH"]
    R["pro"] = {"uitslag": str(r), "delen": len(delen), "sec": round(time.time() - t), "snippers_weg": max([int(o.get("cj_snippers_weg", 0)) for o in bpy.data.objects] or [0]), "per_deel": {}}
    sd = os.path.join(UIT, f"{LET}_stl"); os.makedirs(sd, exist_ok=True)
    with mod("uit_elkaar").echte_plek(delen):
        for o in delen:
            bpy.context.view_layer.update(); kies([o])
            p = os.path.join(sd, bpy.path.clean_name(o.name) + ".stl")
            bpy.ops.wm.stl_export(filepath=p, export_selected_objects=True, global_scale=1.0, use_scene_unit=False, ascii_format=False, apply_modifiers=True)
            raw = open(p, "rb").read(); n = struct.unpack("<I", raw[80:84])[0]
            tri = np.frombuffer(raw[84:84 + n * 50], dtype=np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")]))["v"].reshape(-1, 3)
            _, inv = np.unique(tri, axis=0, return_inverse=True); f = inv.reshape(-1, 3)
            e = np.sort(np.concatenate([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]), axis=1)
            _, c = np.unique(e, axis=0, return_counts=True)
            R["pro"]["per_deel"][o.name] = {"driehoeken": int(n), "open_randen_stl": int((c == 1).sum()), "raakranden_stl": int((c > 2).sum())}
    log(f"pro {R['pro']}")
    nh = [o for o in delen if any(k in o.name.lower() for k in ("head", "torso", "neck", "chest", "hips", "spine"))] or delen
    render(delen, "2pro")
    R["pro"]["wand_hoofd_romp"] = {o.name: wand(o) for o in nh}
json.dump(R, open(os.path.join(UIT, f"{LET}_meting.json"), "w"), indent=1, ensure_ascii=False)
log("KLAAR")
