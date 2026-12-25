"""Click Together 0.1.4 echt draaien op AvatarSample_G en D (CC0). blender -b --factory-startup --python houdingen.py -- <zip> <uitmap> <eerste.glb> <tweede.glb> <pose:variatie> ..."""
import bpy, json, os, sys, time, importlib
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
Z, UIT, G1, G2, *TAKEN = sys.argv[sys.argv.index('--') + 1:]
T0 = time.time()
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.extensions.package_install_files(filepath=os.path.abspath(Z), repo='user_default', enable_on_install=True)
mod = next(n for n in sys.modules if n.endswith('.click_together')); poses = importlib.import_module(mod + '.poses')
import addon_utils; print('ADDON', mod, sys.modules[mod].__file__, flush=True)
INFO = {}; echt = poses.solve
def solve(*a, **k):
    r = yield from echt(*a, **k); INFO.clear(); INFO.update(r); return r
poses.solve = solve                      # alleen meelezen, niets veranderd
R = []
for naam, f, x in (('Eerste', G1, -.6), ('Tweede', G2, .6)):
    oud = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.path.abspath(f))
    nieuw = [o for o in bpy.data.objects if o not in oud]; r = next(o for o in nieuw if o.type == 'ARMATURE'); r.location.x = x; r.name = naam; R.append(r)
    bpy.context.view_layer.update()
    print('FIGUUR', naam, os.path.basename(f), 'hoogte', round(max((o.matrix_world @ Vector(c)).z for o in nieuw if o.type == 'MESH' and o.find_armature() for c in o.bound_box), 3), 'vlakken', sum(len(o.data.polygons) for o in nieuw if o.type == 'MESH' and o.find_armature()), 'botten', len(r.data.bones), 'modifiers', flush=True)
RUST = [{pb.name: pb.matrix_basis.copy() for pb in r.pose.bones} for r in R]; PLEK = [r.matrix_world.copy() for r in R]


def net(arm):
    """Alle punten en vlakken zoals ze er nu staan, met per vlak of het bij een hand hoort."""
    dg = bpy.context.evaluated_depsgraph_get(); P, F, H = [], [], []; n = 0
    for o in bpy.context.view_layer.objects:
        if o.type != 'MESH' or o.find_armature() != arm: continue
        ids = {g.index: ('L' if '_L_' in g.name else 'R') for g in o.vertex_groups if any(w in g.name for w in ('Hand', 'Index', 'Middle', 'Ring', 'Little', 'Thumb')) and 'J_Bip' in g.name}
        e = o.evaluated_get(dg); me = e.to_mesh(); me.calc_loop_triangles()
        c = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', c); w = np.array(e.matrix_world); P.append(c.reshape(-1, 3) @ w[:3, :3].T + w[:3, 3])
        t = np.empty(len(me.loop_triangles) * 3, int); me.loop_triangles.foreach_get('vertices', t); F.append(t.reshape(-1, 3) + n)
        h = np.zeros(len(me.vertices), 'U1')
        for v in o.data.vertices:
            for g in v.groups:
                if g.group in ids and g.weight > .5: h[v.index] = ids[g.group]
        H.append(h); n += len(me.vertices); e.to_mesh_clear()
    return np.vstack(P), np.vstack(F), np.concatenate(H)


def meet():
    N = [net(r) for r in R]; T = [BVHTree.FromPolygons(p.tolist(), f.tolist()) for p, f, _ in N]; d = {}
    d['hoogte'] = [round(float(p[:, 2].max() - p[:, 2].min()), 3) for p, _, _ in N]
    par = T[0].overlap(T[1]); a = N[0][2][N[0][1][:, 0]]; b = N[1][2][N[1][1][:, 0]]
    d['snijdt_totaal'] = len(par); d['snijdt_hand_hand'] = sum(1 for i, j in par if a[i] and b[j]); d['snijdt_lijf_lijf'] = sum(1 for i, j in par if not a[i] and not b[j]); d['snijdt_hand_lijf'] = d['snijdt_totaal'] - d['snijdt_hand_hand'] - d['snijdt_lijf_lijf']
    d['afstand_mm'] = {}
    for s0 in 'LR':
        for s1 in 'LR':
            p = N[0][0][N[0][2] == s0]; f = N[1][1][(N[1][2][N[1][1]] == s1).all(1)]
            if len(p) and len(f): t = BVHTree.FromPolygons(N[1][0].tolist(), f.tolist()); d['afstand_mm'][s0 + s1] = round(1000 * min(t.find_nearest(Vector(q))[3] for q in p.tolist()), 2)
    return d


bpy.ops.object.select_all(action='DESELECT')
for r in R: r.select_set(True)
bpy.context.view_layer.objects.active = R[0]; print('USE SELECTED', bpy.ops.click_together.use_selected(), flush=True)
s = bpy.context.scene.click_together; print('EERSTE', s.first.name, 'TWEEDE', s.second.name)
print('START', round(time.time() - T0), 's', flush=True); LOG = os.path.join(UIT, 'uitslag.jsonl')
for taak in TAKEN:
    if time.time() - T0 > 480: print('STOP, tijd op voor', taak, flush=True); break
    pose, var = taak.split(':')
    for r, b, m in zip(R, RUST, PLEK):
        r.matrix_world = m
        for pb in r.pose.bones: pb.matrix_basis = b[pb.name]
    bpy.context.view_layer.update(); s.pose = pose; s.variation = int(var); INFO.clear(); t = time.time()
    try: uit = str(bpy.ops.click_together.touch())
    except RuntimeError as e: uit = 'FOUT ' + str(e)
    dt = time.time() - t; bpy.context.view_layer.update()
    u = dict(paar=f'{os.path.basename(G1)}+{os.path.basename(G2)}', pose=pose, variatie=int(var), uit=uit, goed=bool(s.good), melding=s.result, seconden=round(dt, 1), info={k: (round(v, 4) if isinstance(v, float) else v) for k, v in INFO.items()}, **meet())
    print('UITSLAG', json.dumps(u), flush=True); open(LOG, 'a').write(json.dumps(u) + '\n')
    json.dump({**u, 'botten': [{pb.name: [round(x, 6) for rij in pb.matrix_basis for x in rij] for pb in r.pose.bones if any(abs(pb.matrix_basis[i][j] - (i == j)) > 1e-6 for i in range(4) for j in range(4))} for r in R], 'plek': [[round(x, 6) for rij in r.matrix_world for x in rij] for r in R]}, open(f"{UIT}/{os.path.basename(G1)[:-4]}_{os.path.basename(G2)[:-4]}_{pose}_{var}.json", 'w'))
    bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(f"{UIT}/{os.path.basename(G1)[:-4]}_{os.path.basename(G2)[:-4]}_{pose}_{var}.blend"), copy=True, compress=True)
print('KLAAR', round(time.time() - T0), 's', flush=True)
