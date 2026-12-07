# Eigen model van Dortus (CC0): schaaktoren van 360 mm hoog, met code gemaakt.
import manifold3d as m, numpy as np, trimesh
prof = [(0,0),(78,0),(80,6),(80,14),(70,20),(66,26),(70,32),(58,40),(50,60),(46,120),(44,200),(46,250),(54,262),
        (66,270),(70,278),(70,360),(0,360)]
body = m.Manifold.revolve(m.CrossSection([prof]), 128)
# binnenkant van de kroon uithollen
body = body - m.Manifold.cylinder(60, 54, 54, 96).translate([0,0,305])
# kantelen: 6 inkepingen
for i in range(6):
    a = i*60
    notch = m.Manifold.cube([40, 26, 40], center=True).translate([60,0,350]).rotate([0,0,a])
    body = body - notch
# raam (spleet) in de toren
slit = m.Manifold.cube([30, 12, 50], center=True).translate([46,0,175])
body = body - slit
mesh = body.to_mesh()
t = trimesh.Trimesh(mesh.vert_properties[:, :3], mesh.tri_verts)
print('waterdicht', t.is_watertight, 'maat', t.extents.round(1), 'driehoeken', len(t.faces))
t.export('toren-360mm.stl')
