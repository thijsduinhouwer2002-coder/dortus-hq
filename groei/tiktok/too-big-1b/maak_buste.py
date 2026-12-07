# Buste van 35 cm uit het vrije VRoid-voorbeeldmeisje AvatarSample_D (CC0, VRoid/pixiv, via opengameart).
# Delen komen uit release printkit-d-30cm (hoofd en romp), samengevoegd, schouders recht afgesneden, gedraaid met het gezicht naar voren, 2,2 keer groot.
import sys, trimesh, manifold3d as m3, numpy as np, fast_simplification as fs
d = sys.argv[1] if len(sys.argv) > 1 else '.'
ps = []
for f in ['head', 'torso']:
    m = trimesh.load(f'{d}/AvatarSample_D_Body_{f}.stl'); m.merge_vertices()
    ps.append(m3.Manifold(m3.Mesh(vert_properties=np.asarray(m.vertices, np.float32), tri_verts=np.asarray(m.faces, np.uint32))))
u = m3.Manifold.batch_boolean(ps, m3.OpType.Add)
u = (u ^ m3.Manifold.cube([46, 200, 400], True).translate([0, 0, 200])).rotate([0, 0, 180]).scale([2.2] * 3)
me = u.to_mesh(); v = np.asarray(me.vert_properties)[:, :3]; t = np.asarray(me.tri_verts)
v2, t2 = fs.simplify(v.astype(np.float32), t.astype(np.int32), target_reduction=0.55)
o = trimesh.Trimesh(v2, t2); o.apply_translation([-o.bounds.mean(0)[0], -o.bounds.mean(0)[1], -o.bounds[0][2]])
print(len(t2), o.extents.round(1)); o.export('buste-350mm.stl')
