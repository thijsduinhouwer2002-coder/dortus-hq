"""Hoofdbeeld Click Joints Pro (17 dec 2026): drie echte Pro-figuren (CC0 VRoid AvatarSample D, F, G,
STL uit de gratis kits, gemaakt met Figure from rig van Pro) in een pose, delen iets uit elkaar,
filamentkleuren, op een snijmat voor een donkere vitrine. Alleen de stand van de delen verandert,
de vormen blijven de STL zoals de koper ze krijgt.

Gebruik:
  blender -b --factory-startup --python-exit-code 1 --python render_hoofd.py -- <stlmap met D F G> <assets> <uitmap> <wide|square|both> [schaal%] [samples]
"""
import bpy, bmesh, math, sys, os, glob, json
from itertools import combinations
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

argv = sys.argv[sys.argv.index('--') + 1:]
STL, ASSETS, OUT, WHICH = argv[:4]
PCT = int(argv[4]) if len(argv) > 4 else 100
SAMPLES = int(argv[5]) if len(argv) > 5 else 160
os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
MM = 0.001
GAP = 7 * MM          # hoe ver elk deel bij het gewricht naar buiten schuift

def srgb(h):
    h = h.lstrip('#'); return tuple((int(h[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4))

# ---------- materialen ----------
def pla(name, rgb, rough=0.42):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*rgb, 1)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Specular IOR Level'].default_value = 0.45
    b.inputs['Subsurface Weight'].default_value = 0.12
    b.inputs['Subsurface Radius'].default_value = (1, .6, .35)
    b.inputs['Subsurface Scale'].default_value = 0.0006
    # printlagen 0,16 mm als lichte bump in objectruimte (RECEPT.md)
    tc = nt.nodes.new('ShaderNodeTexCoord'); sep = nt.nodes.new('ShaderNodeSeparateXYZ')
    dv = nt.nodes.new('ShaderNodeMath'); dv.operation = 'DIVIDE'; dv.inputs[1].default_value = 0.16 * MM
    pp = nt.nodes.new('ShaderNodeMath'); pp.operation = 'PINGPONG'; pp.inputs[1].default_value = 0.5
    bu = nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = 0.18; bu.inputs['Distance'].default_value = 0.00003
    L = nt.links.new
    L(tc.outputs['Object'], sep.inputs[0]); L(sep.outputs['Z'], dv.inputs[0]); L(dv.outputs[0], pp.inputs[0])
    L(pp.outputs[0], bu.inputs['Height']); L(bu.outputs['Normal'], b.inputs['Normal'])
    return m

# ---------- figuren ----------
HINGE_EL, HINGE_LEG = 'Z', 'X'
PAIRS = [('torso', 'right_upper_arm'), ('torso', 'left_upper_arm'), ('right_upper_arm', 'right_forearm'),
         ('left_upper_arm', 'left_forearm'), ('torso', 'right_thigh'), ('torso', 'left_thigh'),
         ('right_thigh', 'right_shin'), ('left_thigh', 'left_shin'), ('torso', 'head')]

def bvh(o, mw=None):
    bm = bmesh.new(); bm.from_mesh(o.data); bm.transform(mw if mw is not None else o.matrix_world)
    t = BVHTree.FromBMesh(bm); bm.free(); return t

def load(fig):
    parts = {}
    for f in sorted(glob.glob(os.path.join(STL, fig, '*.stl'))):
        bpy.ops.wm.stl_import(filepath=os.path.abspath(f))
        o = bpy.context.object
        o.data.transform(Matrix.Scale(MM, 4))
        o.data.shade_smooth(); o.data.set_sharp_from_angle(angle=math.radians(35))
        n = os.path.basename(f)[:-4].split('Body_')[1]
        o.name = f'{fig}_{n}'; parts[n] = o
    # gewrichtsmiddens: gemiddelde van de punten van het kinddeel binnen 0,8 mm van het ouderdeel
    centers = {}
    for p, c in PAIRS:
        if p not in parts or c not in parts: continue
        tp = bvh(parts[p], Matrix.Identity(4))
        for lim in (0.8, 1.5, 3.0):
            pts = [v.co for v in parts[c].data.vertices
                   if (h := tp.find_nearest(v.co, lim * MM))[0] is not None]
            if len(pts) > 20: break
        centers[c] = sum(pts, Vector()) / len(pts)
        if c.endswith('upper_arm') or c == 'head':
            # kogel op het ouderdeel: bol passen door de punten van de ouder vlak bij het kind
            import numpy as np
            tc_ = bvh(parts[c], Matrix.Identity(4))
            q = np.array([v.co[:] for v in parts[p].data.vertices if tc_.find_nearest(v.co, 0.8 * MM)[0] is not None])
            if len(q) > 30:
                A = np.c_[2 * q, np.ones(len(q))]; f = (q ** 2).sum(1)
                sol = np.linalg.lstsq(A, f, rcond=None)[0]; cen = Vector(sol[:3]); rad = (sol[3] + cen.length_squared) ** .5
                print('KOGEL', fig, c, tuple(round(x / MM, 2) for x in cen), 'straal', round(rad / MM, 2), flush=True)
                if rad < 7 * MM and (cen - centers[c]).length < 6 * MM: centers[c] = cen
        print('GEWRICHT', fig, c, len(pts), tuple(round(x / MM, 2) for x in centers[c]), flush=True)
    return parts, centers

def R(c, ang, axis):
    t = Matrix.Translation(c)
    return t @ Matrix.Rotation(math.radians(ang), 4, axis) @ t.inverted()

def centroid(o, m):
    vs = o.data.vertices; step = max(1, len(vs) // 400)
    return sum((m @ vs[i].co for i in range(0, len(vs), step)), Vector()) / len(range(0, len(vs), step))

def pose(parts, C, P, explode=True):
    """P: el_r, el_l (0-135), tw_r, tw_l (draai schouderbol om de arm), sh_r, sh_l (+-20),
    hip_r, hip_l (0-56), kn_r, kn_l (0-135), neck (+-15)"""
    M = {'torso': Matrix.Identity(4)}
    for side, sg in (('right', 1), ('left', -1)):
        ua, fa = side + '_upper_arm', side + '_forearm'
        m = R(C[ua], P['sh_' + side[0]] * sg, 'Y') @ R(C[ua], P['tw_' + side[0]] * sg, 'X')
        M[ua] = m; M[fa] = m @ R(C[fa], P['el_' + side[0]] * sg, HINGE_EL)
        th, sh = side + '_thigh', side + '_shin'
        m = R(C[th], P['hip_' + side[0]], HINGE_LEG)
        M[th] = m; M[sh] = m @ R(C[sh], -P['kn_' + side[0]], HINGE_LEG)
    if 'head' in parts:
        M['head'] = R(C['head'], P.get('neck', 0), 'Z')
    rest = dict(M)
    if explode:
        off = {}
        for p, c in PAIRS:
            if c not in parts: continue
            jc = rest[c] @ C[c]
            if c == 'head': d = Vector((0, 0, 1))
            else:
                nxt = {'right_upper_arm': 'right_forearm', 'left_upper_arm': 'left_forearm',
                       'right_thigh': 'right_shin', 'left_thigh': 'left_shin'}.get(c)
                tgt = rest[nxt] @ C[nxt] if nxt else centroid(parts[c], rest[c])
                d = (tgt - jc).normalized()
            off[c] = off.get(p, Vector()) + d * GAP * (1.4 if c == 'head' else 1.0)
        for c, v in off.items():
            M[c] = Matrix.Translation(v) @ M[c]
    return M

def collisions(parts, M):
    t = {n: bvh(o, M[n]) for n, o in parts.items()}
    return [(a, b, len(ov)) for a, b in combinations(parts, 2) if (ov := t[a].overlap(t[b]))]

PAL = {k: srgb(v) for k, v in dict(mint='3fe0c5', pink='ff4f9a', lime='a8e61d', purple='8a52ff', yellow='ffc61a',
                                     sky='3aa0ff', orange='ff7a1f', coral='ff5e5e', teal='19b5a8', lilac='c48cff').items()}
COLORS = {
    'D': dict(torso='yellow', head='pink', right_upper_arm='sky', right_forearm='mint', left_upper_arm='purple',
              left_forearm='lime', right_thigh='pink', right_shin='sky', left_thigh='lime', left_shin='purple'),
    'F': dict(torso='mint', right_upper_arm='pink', right_forearm='yellow', left_upper_arm='lime',
              left_forearm='purple', right_thigh='orange', right_shin='lilac', left_thigh='sky', left_shin='pink'),
    'G': dict(torso='lilac', right_upper_arm='orange', right_forearm='mint', left_upper_arm='yellow',
              left_forearm='pink', right_thigh='mint', right_shin='yellow', left_thigh='coral', left_shin='sky'),
}
# poses binnen de gewrichtsgrenzen uit de kit-README's (schouder +-20, elleboog en knie 0-135, heup 0-56)
POSES = {
    # F: de gecontroleerde zwaai uit droombeelden/controle-f (stand 32), heup 29 knie 93
    'F': dict(el_r=86, el_l=85, tw_r=86 * .72, tw_l=85 * .72, sh_r=-7, sh_l=17, hip_r=29, hip_l=0, kn_r=93, kn_l=0),
    # D: kracht-pose, beide vuisten omhoog, linkerknie op
    'D': dict(el_r=105, el_l=100, tw_r=80, tw_l=-80 + 160, sh_r=10, sh_l=10, hip_r=0, hip_l=50, kn_r=0, kn_l=95, neck=8),
    # G: rennen, rechterbeen naar voren, linker afzet
    'G': dict(el_r=95, el_l=95, tw_r=-25, tw_l=-25, sh_r=18, sh_l=18, hip_r=40, hip_l=0, kn_r=60, kn_l=70),
}

mats = {k: pla(k, v) for k, v in PAL.items()}
grey = pla('grijs', srgb('b9b6b0'), 0.5)
info = {}
figs = {}
for fig in ('D', 'F', 'G'):
    parts, C = load(fig)
    P = dict(POSES[fig])
    base = {(a, b): n for a, b, n in collisions(parts, pose(parts, C, {k: 0 for k in P}, explode=False))}
    Mp = pose(parts, C, P, explode=False)
    hits = [(a, b, n - base.get((a, b), 0)) for a, b, n in collisions(parts, Mp) if n - base.get((a, b), 0) > 50]
    print('RUST', fig, base, flush=True)
    print('BOTSING', fig, hits, flush=True)
    M = pose(parts, C, P, explode=True)
    info[fig] = dict(pose=P, botsingen=[list(h) for h in hits], gewrichten={k: [round(x / MM, 2) for x in v] for k, v in C.items()})
    for n, o in parts.items():
        o.matrix_world = M[n]
        o.data.materials.clear(); o.data.materials.append(mats[COLORS[fig][n]])
    figs[fig] = (parts, M)

# op de mat zetten en plaatsen: laagste punt op z=0
def place(fig, loc, rotz):
    parts, M = figs[fig]
    zmin = min((M[n] @ v.co).z for n, o in parts.items() for v in list(o.data.vertices)[::7])
    T = Matrix.Translation((loc[0], loc[1], -zmin)) @ Matrix.Rotation(math.radians(rotz), 4, 'Z')
    for n, o in parts.items():
        o.matrix_world = T @ M[n]

# camera kijkt naar -Y: in beeld is rechts -X. F (de gecontroleerde zwaai) groot vooraan, D en G erachter
LAYOUT = {'wide': {'F': ((0.0, 0.15), 14), 'D': ((0.12, -0.17), 22), 'G': ((-0.15, -0.12), -24)},
          'square': {'F': ((0.0, 0.12), 6), 'D': ((0.15, -0.15), 20), 'G': ((-0.15, -0.15), -20)}}

# grijze figuren in de vitrine: dezelfde delen (gedeelde mesh) in de rustpose
def ghost(fig, loc, rotz, s=1.0):
    parts, _ = figs[fig]
    T = Matrix.Translation(loc) @ Matrix.Rotation(math.radians(rotz), 4, 'Z') @ Matrix.Scale(s, 4)
    zs = min(v.co.z for v in list(parts['left_shin'].data.vertices)[::9])
    for n, o in parts.items():
        g = bpy.data.objects.new(o.name + '_g', o.data); sc.collection.objects.link(g)
        g.matrix_world = Matrix.Translation((0, 0, -zs * s)) @ T
        g.material_slots[0].link = 'OBJECT'; g.material_slots[0].material = grey

# ---------- tafereel ----------
def plane(name, size, loc, mat, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc, rotation=rot)
    o = bpy.context.object; o.name = name; o.scale = (*size, 1); o.data.materials.append(mat); return o
def box(name, dims, loc, mat):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object
    o.name = name; o.scale = dims; o.data.materials.append(mat); return o

wood = bpy.data.materials.new('hout'); wood.use_nodes = True; nt = wood.node_tree; b = nt.nodes['Principled BSDF']
tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1.2, 1.2, 1.2)
nt.links.new(tc.outputs['Object'], mp.inputs[0])
def img(fn, noncolor=False):
    n = nt.nodes.new('ShaderNodeTexImage'); n.image = bpy.data.images.load(os.path.join(ASSETS, fn))
    if noncolor: n.image.colorspace_settings.name = 'Non-Color'
    nt.links.new(mp.outputs[0], n.inputs[0]); return n
d = img('wood_table_001_diff.jpg'); r = img('wood_table_001_rough.jpg', True); nm = img('wood_table_001_nor_gl.jpg', True)
hsv = nt.nodes.new('ShaderNodeHueSaturation'); hsv.inputs['Value'].default_value = 0.55
nt.links.new(d.outputs[0], hsv.inputs['Color']); nt.links.new(hsv.outputs[0], b.inputs['Base Color'])
nt.links.new(r.outputs[0], b.inputs['Roughness'])
nmn = nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(nm.outputs[0], nmn.inputs['Color']); nt.links.new(nmn.outputs[0], b.inputs['Normal'])
plane('bureau', (3, 2), (0.2, -0.3, 0), wood)

# snijmat: groen met cm-raster en dikkere lijn per 5 cm
mat = bpy.data.materials.new('snijmat'); mat.use_nodes = True; nt = mat.node_tree; b = nt.nodes['Principled BSDF']
b.inputs['Roughness'].default_value = 0.75
tc = nt.nodes.new('ShaderNodeTexCoord'); sep = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sep.inputs[0])
def lines(axis, per, width):
    m1 = nt.nodes.new('ShaderNodeMath'); m1.operation = 'MULTIPLY'; m1.inputs[1].default_value = per
    nt.links.new(sep.outputs[axis], m1.inputs[0])
    fr = nt.nodes.new('ShaderNodeMath'); fr.operation = 'PINGPONG'; fr.inputs[1].default_value = 0.5
    nt.links.new(m1.outputs[0], fr.inputs[0])
    lt = nt.nodes.new('ShaderNodeMath'); lt.operation = 'LESS_THAN'; lt.inputs[1].default_value = width
    nt.links.new(fr.outputs[0], lt.inputs[0]); return lt
def mx(a, c):
    m = nt.nodes.new('ShaderNodeMath'); m.operation = 'MAXIMUM'; nt.links.new(a.outputs[0], m.inputs[0]); nt.links.new(c.outputs[0], m.inputs[1]); return m
# object is 1 x 1 geschaald naar 0,9 x 0,6 m: per eenheid 90 resp. 60 cm
g1 = mx(lines('X', 90, 0.022), lines('Y', 60, 0.022)); g5 = mx(lines('X', 18, 0.02), lines('Y', 12, 0.02))
gl = mx(g1, g5)
mix = nt.nodes.new('ShaderNodeMix'); mix.data_type = 'RGBA'
mix.inputs['A'].default_value = (*srgb('0d5a3c'), 1); mix.inputs['B'].default_value = (*srgb('5d9f7c'), 1)
nt.links.new(gl.outputs[0], mix.inputs['Factor']); nt.links.new(mix.outputs['Result'], b.inputs['Base Color'])
plane('snijmat', (0.9, 0.6), (0.2, -0.05, 0.0015), mat)

# vitrine: donkere kast met twee glazen planken, warme ledstrip, grijze figuren
dark = pla('kast', srgb('1a1714'), 0.6)
box('kast_achter', (2.6, 0.02, 1.2), (0.25, -0.95, 0.6), dark)
for z in (0.0, 0.42):
    box(f'plank_{z}', (2.4, 0.30, 0.012), (0.25, -0.80, 0.12 + z), dark)
    led = bpy.data.materials.new('led'); led.use_nodes = True
    e = led.node_tree.nodes['Principled BSDF']; e.inputs['Emission Color'].default_value = (1, .62, .32, 1)
    e.inputs['Emission Strength'].default_value = 6
    box(f'led_{z}', (2.4, 0.006, 0.004), (0.25, -0.66, 0.112 + z), led)

# HDRI en licht
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; nt = w.node_tree
env = nt.nodes.new('ShaderNodeTexEnvironment'); env.image = bpy.data.images.load(os.path.join(ASSETS, 'artist_workshop.hdr'))
mpw = nt.nodes.new('ShaderNodeMapping'); tcw = nt.nodes.new('ShaderNodeTexCoord')
mpw.inputs['Rotation'].default_value[2] = math.radians(220)
nt.links.new(tcw.outputs['Generated'], mpw.inputs[0]); nt.links.new(mpw.outputs[0], env.inputs[0])
nt.links.new(env.outputs[0], nt.nodes['Background'].inputs[0]); nt.nodes['Background'].inputs[1].default_value = 0.25

def area(name, loc, size, energy, col, target):
    dl = bpy.data.lights.new(name, 'AREA'); dl.size = size; dl.energy = energy; dl.color = col
    o = bpy.data.objects.new(name, dl); sc.collection.objects.link(o); o.location = loc
    c = o.constraints.new('TRACK_TO'); c.target = target; return o
aim = bpy.data.objects.new('aim', None); sc.collection.objects.link(aim); aim.location = (0.25, 0, 0.15)
area('key', (-0.6, 0.8, 0.75), 0.9, 75, (1, .93, .84), aim)
area('fill', (1.1, 0.9, 0.35), 0.8, 18, (.85, .9, 1), aim)
area('rim_l', (-0.3, -0.5, 0.55), 0.3, 22, (1, .8, .6), aim)
area('rim_r', (0.8, -0.5, 0.55), 0.3, 22, (1, .8, .6), aim)

# grijze figuren in de vitrine (onscherp)
figs_g = ['G', 'D', 'F']
for row, z in enumerate((0.126, 0.546)):
    for i in range(9):
        x = -0.7 + i * 0.2 + (0.1 if row else 0)
        ghost(figs_g[(i + row) % 3], (x, -0.80 + 0.04 * (i % 2), z), 25 * ((i * 7) % 5 - 2), 0.85)

# ---------- camera en render ----------
cd = bpy.data.cameras.new('cam'); cam = bpy.data.objects.new('cam', cd); sc.collection.objects.link(cam); sc.camera = cam
cd.clip_start = 0.01; cd.dof.use_dof = True; cd.dof.aperture_fstop = 2.8; cd.dof.aperture_blades = 7
look = bpy.data.objects.new('look', None); sc.collection.objects.link(look)
tt = cam.constraints.new('TRACK_TO'); tt.target = look

sc.render.engine = 'CYCLES'
prefs = bpy.context.preferences.addons['cycles'].preferences
try:
    prefs.compute_device_type = 'OPTIX'; prefs.refresh_devices()
    for dv in prefs.devices: dv.use = True
    sc.cycles.device = 'GPU'
except Exception as ex:
    print('GEEN OPTIX', ex)
sc.cycles.samples = SAMPLES; sc.cycles.use_denoising = True
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Punchy'
sc.render.image_settings.file_format = 'PNG'

def shoot(kind, fn, res, campos, lookat, lens, focus):
    for fig, (loc, rz) in LAYOUT[kind].items(): place(fig, loc, rz)
    sc.render.resolution_x, sc.render.resolution_y = res; sc.render.resolution_percentage = PCT
    cam.location = campos; look.location = lookat; cd.lens = lens
    cd.dof.focus_distance = (Vector(campos) - Vector(focus)).length
    bpy.context.view_layer.update()
    sc.render.filepath = os.path.join(OUT, fn); bpy.ops.render.render(write_still=True)
    print('RENDER', fn, flush=True)

if WHICH in ('wide', 'both'):
    shoot('wide', 'wide.png', (1920, 1080), (0.13, 1.12, 0.20), (0.13, 0, 0.162), 50, (0.0, 0.15, 0.2))
if WHICH in ('square', 'both'):
    shoot('square', 'square.png', (1240, 1240), (0.0, 0.97, 0.20), (0.0, 0, 0.27), 50, (0.0, 0.12, 0.2))
json.dump(info, open(os.path.join(OUT, 'pose.json'), 'w'), indent=1)
print('KLAAR', flush=True)
