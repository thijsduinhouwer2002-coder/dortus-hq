"""voor/na: gratis Click Joints op eigen vormen en modellen. args: zip uit.json plekken-map model..."""
import json, math, os, sys, time, traceback
import bpy
import bmesh
import numpy as np
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree
import random
a = sys.argv[1:]
ZIP, UIT, PM, MOD = os.path.abspath(a[0]), a[1], a[2], a[3:]
MM = float(os.environ.get("MM", "150")); N = int(os.environ.get("N", "5"))

def stukken(ob, ev=True):
    me = ob.data
    bm = bmesh.new(); bm.from_mesh(me)
    if ob.matrix_world.determinant() < 0: s = -1
    else: s = 1
    d = abs(ob.matrix_world.determinant())
    open_ = sum(len(e.link_faces) != 2 for e in bm.edges)
    gezien = set(); v = []
    for f0 in bm.faces:
        if f0.index in gezien: continue
        st = [f0]; gezien.add(f0.index); q = 0.0
        while st:
            f = st.pop()
            c = [l.vert.co for l in f.loops]
            for i in range(1, len(c) - 1): q += c[0].dot(c[i].cross(c[i + 1])) / 6
            for e in f.edges:
                for g in e.link_faces:
                    if g.index not in gezien: gezien.add(g.index); st.append(g)
        v.append(round(q * d, 2))
    bm.free()
    v.sort(key=abs, reverse=True)
    return {"open": open_, "n": len(v), "vol": round(sum(v), 1), "st": v[:6], "klein": sum(abs(x) < 2 for x in v)}

def kies(*obs):
    for o in bpy.context.view_layer.objects:
        if o: o.select_set(False)
    for o in obs:
        o.hide_set(False); o.select_set(True)
    bpy.context.view_layer.objects.active = obs[0]

def nieuw(naam, bm):
    me = bpy.data.meshes.new(naam); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(naam, me); bpy.context.scene.collection.objects.link(ob); return ob

def cil(bm, r, lang, m):
    g = bmesh.ops.create_cone(bm, cap_ends=True, segments=48, radius1=r, radius2=r, depth=lang)
    bmesh.ops.transform(bm, verts=g["verts"], matrix=m)
def bol(bm, r, p):
    g = bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=24, radius=r)
    bmesh.ops.translate(bm, verts=g["verts"], vec=p)
X = Matrix.Rotation(math.pi / 2, 4, "Y")

def eigen():
    """naam -> (object, [(plek, as)])"""
    u = {}
    bm = bmesh.new(); cil(bm, 10, 80, X); u["staaf"] = (nieuw("staaf", bm), [((0, 0, 0), (1, 0, 0)), ((20, 0, 0), (1, 0, 0))])
    # twee armen naast elkaar, zelfde maat (spiegel): losse delen die elkaar niet raken
    bm = bmesh.new(); cil(bm, 8, 80, Matrix.Translation((0, 15, 0)) @ X); cil(bm, 8, 80, Matrix.Translation((0, -15, 0)) @ X)
    u["twee_gelijk"] = (nieuw("twee_gelijk", bm), [((0, 15, 0), (1, 0, 0)), ((0, -15, 0), (1, 0, 0))])
    # arm met losse knopen erop (zwevend) en ringen
    bm = bmesh.new(); cil(bm, 10, 80, X)
    for x in (-30, -15, 15, 30): bol(bm, 2, (x, 0, 13))
    u["knopen_los"] = (nieuw("knopen_los", bm), [((0, 0, 0), (1, 0, 0))])
    bm = bmesh.new(); cil(bm, 10, 80, X)
    for x in (-30, -15, 0, 15, 30): bol(bm, 3, (x, 0, 10))
    u["knopen_erin"] = (nieuw("knopen_erin", bm), [((5, 0, 0), (1, 0, 0)), ((0, 0, 0), (1, 0, 0))])
    # hol: binnenschil
    bm = bmesh.new(); cil(bm, 14, 80, X); n = len(bm.faces); cil(bm, 11, 74, X); bm.faces.ensure_lookup_table()
    bmesh.ops.reverse_faces(bm, faces=bm.faces[n:]); u["hol"] = (nieuw("hol", bm), [((0, 0, 0), (1, 0, 0))])
    bm = bmesh.new(); cil(bm, 14, 80, X); cil(bm, 2, 20, Matrix.Translation((-20, 0, 0)) @ X)
    u["kern_binnenin"] = (nieuw("kern_binnenin", bm), [((10, 0, 0), (1, 0, 0))])
    # armband die los om de arm ligt
    bm = bmesh.new(); cil(bm, 8, 80, X); u2 = 48; v2 = 16; pts = []
    for i in range(u2):
        for j in range(v2):
            A, B = 2 * math.pi * i / u2, 2 * math.pi * j / v2
            pts.append(bm.verts.new((25 + 1.5 * math.sin(B), (11 + 1.5 * math.cos(B)) * math.cos(A), (11 + 1.5 * math.cos(B)) * math.sin(A))))
    for i in range(u2):
        for j in range(v2):
            k = lambda i, j: pts[(i % u2) * v2 + j % v2]
            bm.faces.new((k(i, j), k(i, j + 1), k(i + 1, j + 1), k(i + 1, j)))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); u["armband"] = (nieuw("armband", bm), [((0, 0, 0), (1, 0, 0)), ((25, 0, 0), (1, 0, 0))])
    bm = bmesh.new(); cil(bm, 10, 80, X); bmesh.ops.reverse_faces(bm, faces=bm.faces); u["binnenstebuiten"] = (nieuw("binnenstebuiten", bm), [((0, 0, 0), (1, 0, 0))])
    bm = bmesh.new(); cil(bm, 10, 80, X); ob = nieuw("gespiegeld", bm); ob.scale = (-1, 1, 1); u["gespiegeld"] = (ob, [((0, 0, 0), (1, 0, 0))])
    bm = bmesh.new(); cil(bm, 10, 80, X); ob = nieuw("ver_weg", bm); ob.location = (20000, 5000, 0); u["ver_weg"] = (ob, [((20000, 5000, 0), (1, 0, 0))])
    bm = bmesh.new(); cil(bm, 10, 40, X); ob = nieuw("array", bm); md = ob.modifiers.new("a", "MIRROR"); md.use_axis = (True, False, False); md.use_clip = True
    for v in ob.data.vertices: v.co.x += 20
    u["spiegel_mod"] = (ob, [((20, 0, 0), (1, 0, 0))])
    bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=20, y_segments=20, size=40); u["vlak"] = (nieuw("vlak", bm), [])
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bm.transform(Matrix.Diagonal((80, 18, 18, 1))); bmesh.ops.delete(bm, geom=[bm.faces[0] if 0 else list(bm.faces)[0]], context="FACES_ONLY")
    u["open_doos"] = (nieuw("open_doos", bm), [((0, 0, 0), (1, 0, 0))])
    bm = bmesh.new(); cil(bm, 10, 40, Matrix.Translation((-20, 0, 0)) @ X); cil(bm, 10, 40, Matrix.Translation((20, 0, 0)) @ X)
    u["raken_precies"] = (nieuw("raken_precies", bm), [((10, 0, 0), (1, 0, 0)), ((0, 0, 0), (1, 0, 0))])
    return u

def plekken(naam, ob):
    p = os.path.join(PM, naam + ".json")
    if os.path.exists(p): return json.load(open(p))
    me = ob.data; mw = ob.matrix_world
    co = np.empty(len(me.vertices) * 3); me.vertices.foreach_get("co", co); co = co.reshape(-1, 3) @ np.array(mw)[:3, :3].T + np.array(mw)[:3, 3]
    bvh = BVHTree.FromObject(ob, bpy.context.evaluated_depsgraph_get()); inv = mw.inverted()
    rnd = random.Random(7); uit = []; k = 0
    while len(uit) < N and k < 400:
        k += 1
        f = me.polygons[rnd.randrange(len(me.polygons))]
        c = f.center; n = f.normal
        h = bvh.ray_cast(c - n * 1e-3 * MM, -n)
        if h[0] is None or not 8 < h[3] < 45: continue
        m = mw @ ((c + h[0]) / 2)
        d = np.linalg.norm(co - np.array(m), axis=1); s = co[d < 1.6 * h[3]]
        if len(s) < 20 or any((Vector(q[0]) - m).length < 15 for q in uit): continue
        w, v = np.linalg.eigh(np.cov(s.T)); as_ = v[:, 2]
        if w[2] < 1.4 * w[1]: continue
        uit.append((list(m), [float(x) for x in as_]))
    json.dump(uit, open(p, "w")); return uit

def laad(pad):
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    with bpy.data.libraries.load(pad) as (s, d): d.objects = s.objects
    ms = []
    for o in d.objects:
        if o: bpy.context.scene.collection.objects.link(o)
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get()
    bm = bmesh.new()
    for o in d.objects:
        if o is None or o.type != "MESH" or o.hide_render: continue
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), depsgraph=dg); me.transform(o.matrix_world); bm.from_mesh(me)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context="VERTS")
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    lo = Vector([min(v.co[i] for v in bm.verts) for i in range(3)]); hi = Vector([max(v.co[i] for v in bm.verts) for i in range(3)])
    s = MM / max(hi - lo); bm.transform(Matrix.Scale(s, 4) @ Matrix.Translation(-(lo + hi) / 2))
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    return nieuw(os.path.basename(pad)[:-6], bm)

def op(f, **k):
    t = time.time()
    try: r = sorted(f(**k))[0]
    except RuntimeError as e: r = "ERR " + str(e).strip()[-260:]
    except Exception as e: r = "CRASH " + traceback.format_exc()[-500:]
    return r, round(time.time() - t, 2)

bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
us = bpy.context.scene.unit_settings; us.system, us.scale_length, us.length_unit = "METRIC", 0.001, "MILLIMETERS"
inst = bpy.context.scene.click_joints; inst.as_bron = "CURSOR"; inst.voxel_mm = float(os.environ.get("VOX", "0.8"))
cur = bpy.context.scene.cursor; cur.rotation_mode = "QUATERNION"
res = {}
def proef(naam, bron, pl, eerst):
    R = res[naam] = {"bron": stukken(bron)}
    print("MARK", naam, flush=True)
    kies(bron); R["check"] = op(bpy.ops.click_joints.controleer); R["gesloten"] = bron.get("cj_gesloten"); R["elkaar"] = bron.get("cj_in_elkaar"); R["stukken"] = bron.get("cj_stukken")
    if eerst:
        voor = set(bpy.data.objects); R["dicht"] = op(bpy.ops.click_joints.maak_gesloten)
        n = list(set(bpy.data.objects) - voor)
        if len(n) != 1: R["dicht_fout"] = [o.name for o in n]; return
        bron = n[0]; R["dichtmaat"] = stukken(bron)
        kies(bron); R["check2"] = op(bpy.ops.click_joints.controleer); R["elkaar2"] = bron.get("cj_in_elkaar"); R["stukken2"] = bron.get("cj_stukken")
    if pl is None: pl = plekken(naam, bron)
    basis = stukken(bron)
    R["g"] = []
    for i, (p, d) in enumerate(pl):
        for soort in ("KOGEL", "PEN"):
            print("MARK", naam, i, soort, flush=True)
            inst.soort = soort; inst.kogel_auto = True
            cur.location = p; cur.rotation_quaternion = Vector(d).to_track_quat("Z", "Y")
            kies(bron); voor = set(bpy.data.objects)
            r, t = op(bpy.ops.click_joints.plaats)
            na = [o for o in set(bpy.data.objects) - voor]
            g = {"i": i, "s": soort, "r": r, "t": t}
            try: g["bronweg"] = bron.name not in bpy.data.objects
            except ReferenceError: g["bronweg"] = True
            dl = sorted((o for o in na if o.get("cj_deel")), key=lambda o: o["cj_deel"]); g["rest"] = [o.name for o in na if not o.get("cj_deel")]
            g["verb"] = bron.hide_get() if not g["bronweg"] else None
            if len(dl) == 2:
                m = [stukken(o) for o in dl]; g["m"] = m; g["pas"] = dl[0].get("cj_passing"); g["r_mm"] = dl[0].get("cj_kogel_r"); g["buig"] = min(dl[0].get("cj_buig_graden") or dl[1].get("cj_buig_graden") or [-1]); g["w"] = basis["vol"] - m[0]["vol"] - m[1]["vol"]; g["namen"] = [o.name for o in dl]
                b = dl[1] if soort == "KOGEL" else dl[0]
            R["g"].append(g)
            for o in na: bpy.data.objects.remove(o)
            if g["bronweg"]: return
            json.dump(res, open(UIT, "w"))
if not MOD or MOD == ["eigen"]:
    e = eigen()
    bpy.context.view_layer.update()
    for naam, (ob, pl) in e.items():
        try: proef(naam, ob, pl, False)
        except Exception: res[naam]["fout"] = traceback.format_exc()[-600:]
    for naam in ("vlak", "open_doos", "knopen_erin", "raken_precies", "armband", "twee_gelijk", "binnenstebuiten"):
        try: proef(naam + "+dicht", bpy.data.objects[naam], e[naam][1], True); res[naam + "+dicht"] = res[naam + "+dicht"]
        except Exception: res[naam + "+dicht"]["fout"] = traceback.format_exc()[-600:]
else:
    for m in MOD:
        naam = os.path.basename(m)[:-6]
        try: proef(naam, laad(m), None, True)
        except Exception: res.setdefault(naam, {})["fout"] = traceback.format_exc()[-600:]
json.dump(res, open(UIT, "w")); print("KLAAR", flush=True); sys.stdout.flush(); os._exit(0)
