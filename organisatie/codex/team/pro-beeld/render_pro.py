"""Pro-omslag TEAM-PRO-BEELD: Blender-render van CC0 AvatarSample_F (STL uit de openbare kit).
Gebruik: blender -b --factory-startup --python-exit-code 1 --python render_pro.py -- <map met Body_*.stl> <uitmap>
Maakt drie PNG's met alfa: pose.png (gecontroleerde eindstand uit controle-f/standen.py, stand 32),
delen.png (zelfde delen uit elkaar) en kogel.png (uitsnede rechterschouder: kogel en kom).
De pose-functie en gewrichtscentra zijn letterlijk overgenomen uit controle-f/standen.py."""
import bpy, math, sys, os, glob
from math import cos, pi
from mathutils import Matrix, Vector

argv = sys.argv[sys.argv.index('--') + 1:]
SRC, OUT = argv[0], argv[1]
os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

parts = {}
for f in sorted(glob.glob(os.path.join(SRC, 'Body_*.stl'))):
    bpy.ops.wm.stl_import(filepath=os.path.abspath(f))
    o = bpy.context.object
    parts[os.path.basename(f)[5:-4]] = o
    o.data.shade_smooth(); o.data.set_sharp_from_angle(angle=math.radians(35))
assert len(parts) == 9, parts.keys()

# kleuren alleen ter illustratie
def mat(name, rgb, rough=0.42):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*rgb, 1); b.inputs['Roughness'].default_value = rough
    return m
cols = {'torso': (0.86, 0.70, 0.62), 'upper_arm': (0.10, 0.62, 0.62), 'forearm': (0.98, 0.55, 0.22),
        'thigh': (0.10, 0.62, 0.62), 'shin': (0.98, 0.55, 0.22)}
mats = {k: mat(k, v) for k, v in cols.items()}
for n, o in parts.items():
    key = 'torso' if n == 'torso' else n.split('_', 1)[1]
    o.data.materials.clear(); o.data.materials.append(mats[key])

# --- pose, letterlijk uit controle-f/standen.py ---
def R(c, angle, axis):
    t = Matrix.Translation(c)
    return t @ Matrix.Rotation(math.radians(angle), 4, axis) @ t.inverted()
def pose(e1, e2, s1, s2, h, k):
    for name, c, e, s, p, sign in [('right', (26.3078, .5711, 236.746), e1, s1, (58.6647, -3.3223, 239.46), 1),
                                   ('left', (-26.1542, .5722, 236.7278), e2, s2, (-58.5105, -3.3221, 239.46), -1)]:
        m = R(c, s * sign, 'Y') @ R(c, (e * .72 if sign == 1 else -e * .72), 'X')
        parts[name + '_upper_arm'].matrix_world = m
        parts[name + '_forearm'].matrix_world = m @ R(p, e * sign, 'Z')
    m = R((13.77, -3.0846, 148.673), h, 'X')
    parts['right_thigh'].matrix_world = m
    parts['right_shin'].matrix_world = m @ R((10.05, -1.0056, 102.1345), -k, 'X')
    bpy.context.view_layer.update()
def angles(t):
    def ease(x):
        x = max(0, min(1, x)); return (1 - cos(pi * x)) / 2
    a, b, c = ease(t * 1.35), ease((t - .18) * 1.24), ease((t - .08) * 1.2)
    return (8 + 78 * a, 10 + 75 * c, 17 - 24 * a, 8 + 9 * c, 29 * b, 93 * c)

# --- render-instellingen ---
try:
    sc.render.engine = 'BLENDER_EEVEE'
except TypeError:
    sc.render.engine = 'BLENDER_EEVEE_NEXT'
try:
    sc.eevee.taa_render_samples = 64
except Exception:
    pass
sc.render.film_transparent = True
sc.render.image_settings.file_format = 'PNG'
sc.render.image_settings.color_mode = 'RGBA'
sc.view_settings.view_transform = 'Standard'
sc.view_settings.exposure = -0.8
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (0.35, 0.38, 0.45, 1)
w.node_tree.nodes['Background'].inputs[1].default_value = 0.6

def light(name, kind, loc, energy, size=200):
    d = bpy.data.lights.new(name, kind); d.energy = energy
    if kind == 'AREA': d.size = size
    o = bpy.data.objects.new(name, d); sc.collection.objects.link(o); o.location = loc
    tc = o.constraints.new('TRACK_TO'); tc.target = target
    return o
target = bpy.data.objects.new('doel', None); sc.collection.objects.link(target)
light('key', 'AREA', (350, 500, 500), 6.0e6, 400)
light('fill', 'AREA', (-450, 350, 250), 2.0e6, 400)
light('rim', 'AREA', (0, -500, 450), 3.0e6, 300)

cam_d = bpy.data.cameras.new('cam'); cam_d.clip_start = 1; cam_d.clip_end = 10000
cam = bpy.data.objects.new('cam', cam_d); sc.collection.objects.link(cam); sc.camera = cam
ct = cam.constraints.new('TRACK_TO'); ct.target = target

def shoot(fn, res, cam_dir, look, lens, dist):
    sc.render.resolution_x, sc.render.resolution_y = res
    cam.location = Vector(look) + Vector(cam_dir).normalized() * dist; target.location = look; cam_d.lens = lens
    bpy.context.view_layer.update()
    sc.render.filepath = os.path.join(OUT, fn)
    bpy.ops.render.render(write_still=True)
    print('RENDER', fn, flush=True)

# 1. gecontroleerde pose (stand 32 = t 1.0)
E = angles(1.0)
print('POSE', [round(x, 4) for x in E], flush=True)
pose(*E)
shoot('pose.png', (1000, 1400), (330, 820, 110), (0, 0, 160), 50, 560)

# 2. dezelfde delen uit elkaar (rustpose, delen langs het gewricht naar buiten geschoven)
for o in parts.values():
    o.matrix_world = Matrix.Identity(4)
off = {'right_upper_arm': (20, 0, 0), 'right_forearm': (40, 0, 0), 'left_upper_arm': (-20, 0, 0),
       'left_forearm': (-40, 0, 0), 'right_thigh': (10, 0, -20), 'right_shin': (14, 0, -44),
       'left_thigh': (-10, 0, -20), 'left_shin': (-14, 0, -44)}
for n, v in off.items():
    parts[n].matrix_world = Matrix.Translation(v)
bpy.context.view_layer.update()
shoot('delen.png', (1400, 1200), (160, 900, 120), (0, 0, 140), 50, 760)

# 3. uitsnede rechterschouder: arm 22 mm van de romp, kogel en kom in beeld
for o in parts.values():
    o.matrix_world = Matrix.Identity(4)
c = Vector((26.3078, .5711, 236.746))
# arm 55 graden om Z gedraaid en naar buiten en voren geschoven, zodat de kom naar de camera kijkt
m = Matrix.Translation((24, 12, 0)) @ R(c, -55, 'Z')
for n in ('right_upper_arm', 'right_forearm'):
    parts[n].matrix_world = m
bpy.context.view_layer.update()
shoot('kogel.png', (1000, 760), (0.35, 1.0, 0.30), tuple(c + Vector((14, 8, -2))), 60, 100)
