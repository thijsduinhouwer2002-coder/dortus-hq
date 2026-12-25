import bpy, bmesh, math, os, sys, struct, shutil, time, traceback, random
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree
import numpy as np
W = os.path.dirname(os.path.abspath(__file__)); V = bpy.app.version_string.split()[0]
arg = sys.argv[sys.argv.index("--")+1:]; BRON, MODUS, VOX = arg[0], arg[1], float(arg[2])
sys.stdout.reconfigure(encoding='utf8')
t0 = time.time()
def p(*a): print("X23 %5.0fs" % (time.time()-t0), *a, flush=True)
O = bpy.ops.object
def kies(os_):
    O.select_all(action='DESELECT')
    for o in os_: o.select_set(True)
    bpy.context.view_layer.objects.active = os_[0]
def randen(o):
    bm = bmesh.new(); bm.from_mesh(o.data)
    r = (len(bm.faces), "open randen", sum(e.is_boundary for e in bm.edges), "niet-manifold", sum(not e.is_manifold for e in bm.edges)); bm.free(); return r
def maat(os_):
    c = [o.matrix_world @ Vector(b) for o in os_ for b in o.bound_box]
    return [round(max(v[i] for v in c)-min(v[i] for v in c), 4) for i in range(3)]
def stl(pad):
    d = np.fromfile(pad, dtype=np.uint8, offset=84).reshape(-1, 50)[:, 12:48].copy().view('<f4').reshape(-1, 3)
    return len(d)//3, (d.max(0)-d.min(0)).round(2).tolist(), "%.1f MB" % (os.path.getsize(pad)/1e6)
def stukken(o):
    me = o.data; n = len(me.vertices); e = np.empty(len(me.edges)*2, np.int32); me.edges.foreach_get("vertices", e); e = e.reshape(-1, 2)
    l = np.arange(n)
    while True:
        m = np.minimum(l[e[:, 0]], l[e[:, 1]]); k = l.copy(); np.minimum.at(k, e[:, 0], m); np.minimum.at(k, e[:, 1], m); k = k[k]
        if (k == l).all(): break
        l = k
    c = np.unique(l, return_counts=True)[1]; return len(c), sorted(c.tolist(), reverse=True)[:6]
def monsters(o, n=4000):
    random.seed(1); me = o.data; me.calc_loop_triangles(); M = o.matrix_world
    tr = [(t.area, [M @ me.vertices[i].co for i in t.vertices]) for t in me.loop_triangles]
    uit = []
    for _, (a, b, c) in random.choices(tr, [x[0] for x in tr], k=n):
        u, v = random.random(), random.random()
        if u+v > 1: u, v = 1-u, 1-v
        uit.append(a + (b-a)*u + (c-a)*v)
    return uit
try:
    p("versie", V, "bron", os.path.basename(BRON), MODUS, "voxel", VOX)
    glb = os.path.join(W, "avatar-%s.glb" % V); shutil.copy(BRON, glb)
    O.select_all(action='SELECT'); O.delete()
    p("import", bpy.ops.import_scene.gltf(filepath=glb))
    p("voorwerpen", [(o.name, o.type, o.hide_get(), o.visible_get(), [c.name for c in o.users_collection]) for o in bpy.data.objects if o.type in ('MESH', 'ARMATURE')])
    arm = [o for o in bpy.data.objects if o.type == 'ARMATURE'][0]
    ms = [o for o in bpy.data.objects if o.type == 'MESH' and any(m.type == 'ARMATURE' for m in o.modifiers)]
    p("maat m", maat(ms), "dubbelgebruik", [o.data.users for o in ms], "shapekeys", [bool(o.data.shape_keys) for o in ms])
    # kortste weg
    H = maat(ms)[2]; kies(ms); f = os.path.join(W, "kort-%s.stl" % V)
    bpy.ops.wm.stl_export(filepath=f, export_selected_objects=True, global_scale=200); p("KORT schaal 200", stl(f))
    if MODUS == 'zonder':   # tabel: modifiers uit en alleen armatuur, scene unit
        for b in ("J_Bip_L_UpperArm",): arm.pose.bones[b].rotation_mode = 'XYZ'; arm.pose.bones[b].rotation_euler.x = 1.0
        for am in (True, False):
            bpy.ops.wm.stl_export(filepath=f, export_selected_objects=True, global_scale=200, apply_modifiers=am); p("arm gedraaid, modifiers", am, stl(f))
        kies([arm]);
        try: p("alleen armatuur", bpy.ops.wm.stl_export(filepath=f, export_selected_objects=True), os.path.getsize(f))
        except Exception as e: p("alleen armatuur", e)
    # stap 1
    kies([arm]); O.mode_set(mode='POSE')
    for b, s in (("J_Bip_L_UpperArm", 1), ("J_Bip_R_UpperArm", -1)):
        pb = arm.pose.bones[b]; as_ = arm.matrix_world.inverted().to_3x3() @ Vector((0, 1, 0))
        k = pb.matrix.copy(); q = Matrix.Translation(k.to_translation()) @ Matrix.Rotation(math.radians(-60*s), 4, as_) @ Matrix.Translation(-k.to_translation())
        pb.matrix = q @ k
    O.mode_set(mode='OBJECT'); bpy.context.view_layer.update()
    # stap 2
    gz = [o for o in ms if o.data.shape_keys]; kies(gz + [o for o in ms if o not in gz]); ms = gz + [o for o in ms if o not in gz]
    for am in (True, False):
        bpy.ops.wm.stl_export(filepath=f, export_selected_objects=True, global_scale=200, apply_modifiers=am); p('armen omlaag, modifiers', am, stl(f))
    try: bpy.ops.object.modifier_apply(modifier=ms[0].modifiers[0].name)
    except Exception as e: p("modifier toepassen op gezicht:", str(e).strip())
    p("STAP2 convert", O.convert(target='MESH'), "modifiers", [len(o.modifiers) for o in ms], "keys", [bool(o.data.shape_keys) for o in ms], "maat", maat(ms))
    arm.hide_set(True)
    for o in ms: p("  voor samenvoegen", o.name, randen(o))
    # stap 3
    kies(ms); O.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); p("STAP3", bpy.ops.mesh.remove_doubles()); O.mode_set(mode='OBJECT')
    for o in ms: p("  na samenvoegen", o.name, randen(o))
    # stap 4
    u = bpy.context.scene.unit_settings; u.scale_length = 0.001; u.length_unit = 'MILLIMETERS'
    kies(ms); p("draaipunt", bpy.context.scene.tool_settings.transform_pivot_point, "maat voor", maat(ms))
    bpy.ops.transform.resize(value=(300/H,)*3); p("STAP4 maat na S 200", maat(ms), "schaal", [round(o.scale.x) for o in ms])
    p("  schaal toepassen", O.transform_apply(location=False, rotation=False, scale=True), [round(o.scale.x, 3) for o in ms], maat(ms))
    # stap 5
    lijf = [o for o in ms if o.name.startswith('Body')][0]; haar = [o for o in ms if 'Hair' in o.name]
    kies([lijf]); O.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.separate(type='MATERIAL'); O.mode_set(mode='OBJECT')
    alles = [o for o in bpy.context.view_layer.objects if o.type == 'MESH' and o.visible_get()]
    haar += [o for o in alles if o.data.materials and 'HairBack' in o.data.materials[0].name]
    kleed = [o for o in alles if any(k in (o.data.materials[0].name if o.data.materials else '') for k in ('CLOTH',)) and 'Shoes' not in o.data.materials[0].name]
    p("STAP5 delen", [(o.name, o.data.materials[0].name if o.data.materials else None, randen(o)) for o in alles])
    proef = {('haar', o.name): monsters(o) for o in haar}; proef.update({('kleed', o.name): monsters(o) for o in kleed})
    if MODUS in ('met', 'goed'):
        for o in haar + kleed:
            kies([o]); O.modifier_add(type='SOLIDIFY'); m = o.modifiers[-1]
            if o is haar[0]: p("solidify standaard", m.solidify_mode, m.thickness, m.offset)
            m.solidify_mode = 'EXTRUDE' if (MODUS == 'goed' and o in haar) else 'NON_MANIFOLD'; m.thickness = 1.5
    kl = kleed[0]; z0 = min((kl.matrix_world@w.co).z for w in kl.data.vertices); zoom = [kl.matrix_world@w.co for w in kl.data.vertices if (kl.matrix_world@w.co).z < z0+3]; mid = sum(zoom, Vector())/len(zoom)
    def onder(o):
        T = BVHTree.FromPolygons([o.matrix_world@w.co for w in o.data.vertices], [q.vertices[:] for q in o.data.polygons]); h = []
        for w in zoom:
            x = mid.lerp(w, .75); r = T.ray_cast(Vector((x.x, x.y, z0-3)), Vector((0, 0, 1))); h.append(r[0].z-z0 if r[0] else 999)
        h.sort(); return "onderkant jurk: eerste vlak op mm boven de zoom, midden %.1f, kwart %.1f" % (h[len(h)//2], h[len(h)//4])
    p("  bron", onder(kl))
    # stap 6
    kies(alles); O.convert(target='MESH'); p("STAP6 convert", [(o.name, randen(o)) for o in alles if o in haar + kleed])
    kies(alles); O.join(); een = bpy.context.object
    een.data.remesh_mode = 'VOXEL'; een.data.remesh_voxel_size = VOX
    p("  remesh", O.voxel_remesh(), randen(een), [bpy.context.object.name], "maat", maat([een]))
    st = stukken(een); p("  STUKKEN", st)
    p('  ', onder(een))
    T = BVHTree.FromPolygons([v.co[:] for v in een.data.vertices], [q.vertices[:] for q in een.data.polygons])
    for k, pts in proef.items():
        d = sorted(T.find_nearest(x)[3] for x in pts)
        p("  BEHOUD", k, "binnen 1 mm %.1f%%" % (100*sum(x < 1.0 for x in d)/len(d)), "binnen 1,8 mm %.1f%%" % (100*sum(x < 1.8 for x in d)/len(d)), "verste %.2f" % d[-1])
    # stap 7
    kies([een]); f = os.path.join(W, "eind-%s-%s.stl" % (MODUS, V))
    bpy.ops.wm.stl_export(filepath=f, export_selected_objects=True); p("STAP7", stl(f))
    if MODUS != 'zonder':
        g = os.path.join(W, "unit.stl"); bpy.ops.wm.stl_export(filepath=g, export_selected_objects=True, use_scene_unit=True); p("  met Scene Unit aan", stl(g)); os.remove(g)
except Exception: traceback.print_exc()
p("KLAAR")
