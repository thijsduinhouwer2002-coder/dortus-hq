"""Beelden voor de informatieve pilot "Why printed ball joints fuse" (15 dec 2026).

Blender 5.3, Workbench (de solid-weergave van Blender zelf, zoals in de uitleg-Shorts van Blender-makers).
Alles in millimeters (1 eenheid = 1 mm). Een doorsnede van kogel en kom, en per shot één ding dat beweegt.
Elk beeld is een render: de montage zet het label Render erop.

blender -b --factory-startup --python beelden.py -- <tijdlijn.json> <uitmap> [van tot]
tijdlijn.json komt uit monteer.py --tijdlijn (shots met begin en eind in seconden)."""
import bpy, bmesh, json, math, os, sys
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
TIJD = json.load(open(argv[0], encoding="utf8"))
UIT = os.path.abspath(argv[1])
VAN = int(argv[2]) if len(argv) > 2 else 0
TOT = int(argv[3]) if len(argv) > 3 else 10 ** 6
FPS = 30
R = 5.0          # kogel: 10 mm doorsnede
HALS = 2.3       # hals van de kogel
OPEN = 4.0       # opening van de kom (kleiner dan de kogel)

KLEUR_KOM = (0.50, 0.58, 0.68, 1)
KLEUR_KOGEL = (1.0, 0.36, 0.03, 1)
ROOD = (0.95, 0.10, 0.10, 1)
GEEL = (1.0, 0.85, 0.1, 1)
WIT = (0.95, 0.95, 0.95, 1)
CYAAN = (0.15, 0.85, 0.95, 1)

for o in list(bpy.data.objects):
    bpy.data.objects.remove(o)
sc = bpy.context.scene


def link(o):
    sc.collection.objects.link(o)
    return o


def mesh_obj(naam, bm):
    me = bpy.data.meshes.new(naam)
    bm.to_mesh(me)
    bm.free()
    return link(bpy.data.objects.new(naam, me))


def bol(naam, r, loc=(0, 0, 0), seg=160, ring=80):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=ring, radius=r)
    o = mesh_obj(naam, bm)
    o.location = loc
    for p in o.data.polygons:
        p.use_smooth = True
    return o


def cil(naam, r, z0, z1, x=0.0, y=0.0, seg=128):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r, depth=z1 - z0)
    o = mesh_obj(naam, bm)
    o.location = (x, y, (z0 + z1) / 2)
    return o


def doos(naam, sx, sy, sz, loc):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1)
    o = mesh_obj(naam, bm)
    o.scale = (sx, sy, sz)
    o.location = loc
    return o


def boolean(o, cutter, op="DIFFERENCE"):
    m = o.modifiers.new(cutter.name, "BOOLEAN")
    m.operation = op
    m.object = cutter
    m.solver = "EXACT"
    cutter.hide_render = True
    cutter.hide_viewport = True
    return m


def kleur(o, c):
    o.color = c


# ---------- de koppeling: kom onder, kogel op een hals erboven ----------
kom = cil("kom", 8.5, -9.0, 4.6)
bm_bevel = kom.modifiers.new("rand", "BEVEL")
bm_bevel.width = 0.6
bm_bevel.segments = 4
holte = bol("holte", R)                     # straal R + spleet, per beeld gezet
opening = cil("opening", OPEN, 0.0, 12.0)
boolean(kom, holte)
boolean(kom, opening)
kleur(kom, KLEUR_KOM)

kogel = bol("kogel", R)
hals = cil("hals", HALS, 0.0, 15.0)
lid = cil("lid", 5.5, 13.0, 26.0)
for o in (hals, lid):
    m = kogel.modifiers.new(o.name, "BOOLEAN")
    m.operation = "UNION"
    m.object = o
    m.solver = "EXACT"
    o.hide_render = True
    o.hide_viewport = True
kleur(kogel, KLEUR_KOGEL)

# doorsnede: alles met y < 0 weg (camera kijkt van -y naar +y)
for o in (kom, kogel):
    snij = doos("snij_" + o.name, 200, 100, 200, (0, -50.0, 0))
    boolean(o, snij)

# kogel kan zakken: vormsleutel op de onderkant (de onderste lagen hangen in de lucht)
kogel.shape_key_add(name="basis")
zak = kogel.shape_key_add(name="zak")
for i, v in enumerate(kogel.data.vertices):
    z = v.co.z
    if z < -2.0:
        f = ((-2.0 - z) / (R - 2.0)) ** 2
        zak.data[i].co.z = z - 0.28 * f


def boog(naam, r, a0, a1, dik, c, z=0.0):
    """Lijn langs een cirkelboog in het snijvlak (y net voor 0), hoeken in graden (0 = +x, 90 = boven)."""
    cu = bpy.data.curves.new(naam, "CURVE")
    cu.dimensions = "3D"
    sp = cu.splines.new("POLY")
    n = 64
    sp.points.add(n - 1)
    for i in range(n):
        a = math.radians(a0 + (a1 - a0) * i / (n - 1))
        sp.points[i].co = (r * math.cos(a), -0.02, z + r * math.sin(a), 1)
    cu.bevel_depth = dik
    cu.bevel_resolution = 4
    o = link(bpy.data.objects.new(naam, cu))
    kleur(o, c)
    return o


def lijn(naam, p0, p1, dik, c):
    cu = bpy.data.curves.new(naam, "CURVE")
    cu.dimensions = "3D"
    sp = cu.splines.new("POLY")
    sp.points.add(1)
    sp.points[0].co = (*p0, 1)
    sp.points[1].co = (*p1, 1)
    cu.bevel_depth = dik
    o = link(bpy.data.objects.new(naam, cu))
    kleur(o, c)
    return o


# rode contactlijnen (spleet 0): aan beide kanten van de doorsnede, langs de hele boog in de kom
rood_l = boog("rood_l", R, 190, 300, 0.09, ROOD)
rood_r = boog("rood_r", R, 240, 350, 0.09, ROOD)
rood_onder = boog("rood_onder", R - 0.05, 255, 285, 0.07, ROOD)
# snijbol: draadmodel van de iets grotere bol
snijbol = bol("snijbol", R + 0.35, seg=48, ring=24)
snijbol.display_type = "WIRE"
kleur(snijbol, GEEL)
# maatlijnen: opening tegen kogel
maat_open = lijn("maat_open", (-OPEN, -1.0, 4.9), (OPEN, -1.0, 4.9), 0.28, GEEL)
maat_kogel = lijn("maat_kogel", (-R, -1.0, 0), (R, -1.0, 0), 0.28, CYAAN)
# printlagen op de doorsnede van de kogel (0,2 mm), onderste lagen apart gekleurd
lagen = []
z = -R + 0.1
while z < R:
    hw = math.sqrt(max(0.0, R * R - z * z))
    if hw > HALS or z < 0:
        lo = lijn(f"laag{len(lagen)}", (-hw + 0.05, -0.03, z), (hw - 0.05, -0.03, z), 0.018,
                  (0.55, 0.28, 0.06, 1))
        lo["z"] = z
        lagen.append(lo)
    z += 0.2
# pijl die naar de onderkant van de kogel wijst
pijl_steel = cil("pijl_steel", 0.35, 0, 4.5)
bm = bmesh.new()
bmesh.ops.create_cone(bm, cap_ends=True, segments=32, radius1=0.9, radius2=0.0, depth=1.6)
pijl_punt = mesh_obj("pijl_punt", bm)
for o in (pijl_steel, pijl_punt):
    kleur(o, GEEL)

# ---------- de spleettest: vijf kogels met 0,2 tot 0,4 mm ----------
test = []
for i, g in enumerate((0.2, 0.25, 0.3, 0.35, 0.4)):
    x = 200 + (i - 2) * 22.0
    k = cil(f"t_kom{i}", 8.0, -7, 3.8, x=x)
    h = bol(f"t_holte{i}", R + g, (x, 0, 0), seg=96, ring=48)
    op = cil(f"t_open{i}", OPEN, 0, 10, x=x)
    boolean(k, h)
    boolean(k, op)
    kleur(k, KLEUR_KOM)
    b = bol(f"t_kogel{i}", R, (x, 0, 0), seg=96, ring=48)
    hh = cil(f"t_hals{i}", HALS, 0, 9, x=x)
    m = b.modifiers.new("hals", "BOOLEAN")
    m.operation = "UNION"
    m.object = hh
    hh.hide_render = hh.hide_viewport = True
    kleur(b, KLEUR_KOGEL)
    cu = bpy.data.curves.new(f"t_txt{i}", "FONT")
    cu.body = f"{g:.2f}".rstrip("0") if g not in (0.2, 0.3, 0.4) else f"{g:.1f}"
    cu.size = 6.0
    cu.extrude = 0.25
    cu.align_x = "CENTER"
    t = link(bpy.data.objects.new(f"t_txt{i}", cu))
    t.location = (x, -11.3, -13.6)
    t.rotation_euler = (math.radians(90), 0, 0)
    kleur(t, WIT)
    test += [k, b, t]
plaat = doos("plaat", 118, 22, 9, (200, 0, -11.5))
kleur(plaat, (0.13, 0.14, 0.17, 1))
test.append(plaat)

# ---------- camera, licht, Workbench ----------
cam_data = bpy.data.cameras.new("cam")
cam_data.clip_start = 0.5
cam_data.clip_end = 2000
cam_data.sensor_fit = "VERTICAL"
cam_data.sensor_height = 36
cam = link(bpy.data.objects.new("cam", cam_data))
sc.camera = cam
doel = link(bpy.data.objects.new("doel", None))
tr = cam.constraints.new("TRACK_TO")
tr.target = doel
tr.track_axis = "TRACK_NEGATIVE_Z"
tr.up_axis = "UP_Y"

sc.render.engine = "BLENDER_WORKBENCH"
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.render.resolution_percentage = 100
sc.display.render_aa = "16"
sh = sc.display.shading
sh.light = "STUDIO"
sh.color_type = "OBJECT"
sh.show_cavity = True
sh.cavity_type = "BOTH"
sh.show_object_outline = True
sh.object_outline_color = (0.05, 0.05, 0.05)
sh.show_specular_highlight = True
sh.background_type = "WORLD"
if sc.world is None:
    sc.world = bpy.data.worlds.new("w")
sc.world.color = (0.105, 0.105, 0.11)
sc.view_settings.view_transform = "Standard"
sc.render.image_settings.file_format = "PNG"
sc.render.image_settings.color_mode = "RGBA"
sc.render.film_transparent = True

draai = link(bpy.data.objects.new("draai", None))   # kom en kogel samen draaien = vastgesmolten, één stuk
bpy.context.view_layer.update()   # anders is matrix_world nog leeg en schuiven kom en opening (bleef een dun plaatje staan)
for o in (kom, kogel, holte, opening, rood_l, rood_r, rood_onder):
    mw = o.matrix_world.copy()
    o.parent = draai
    o.matrix_world = mw
for o in (rood_l, rood_r, rood_onder):
    o.data.bevel_depth = 0.2

ALLE_EXTRA = [rood_l, rood_r, rood_onder, snijbol, maat_open, maat_kogel, pijl_steel, pijl_punt] + lagen


def zet(cam_loc, doel_loc, lens, gap=0.3, toon=(), zakken=0.0, kogel_z=0.0, kogel_rot=0.0, koppeling=True,
        laag_rood=0.0, kogel_weg=False, vast=0.0):
    for o in FIG.values():          # figuur alleen in de figuurshots (die zetten hem daarna weer aan)
        if hasattr(o, "hide_render"):
            o.hide_render = True
    cam.location = cam_loc
    doel.location = doel_loc
    cam_data.lens = lens
    holte.scale = ((R + gap) / R,) * 3
    for o in ALLE_EXTRA:
        o.hide_render = o.name not in toon and not (o in lagen and "lagen" in toon)
    for o in (kom, kogel):
        o.hide_render = not koppeling
    kogel.hide_render = kogel.hide_render or kogel_weg
    for o in test:
        o.hide_render = koppeling
    kogel.data.shape_keys.key_blocks["zak"].value = zakken
    kogel.location.z = kogel_z
    kogel.rotation_euler.y = math.radians(kogel_rot)
    draai.rotation_euler.y = math.radians(vast)
    # hals en lid zijn operanden van de boolean op de kogel (geen kind: dat geeft een kringloop),
    # dus hier zelf om het middelpunt van de kogel draaien
    th = math.radians(vast + kogel_rot)
    for o, zc in ((hals, 7.5), (lid, 19.5)):
        zc += kogel_z
        o.location = (zc * math.sin(th), 0.0, zc * math.cos(th))
        o.rotation_euler.y = th
    for lo in lagen:
        rood = lo["z"] < -R + laag_rood
        lo.color = ROOD if rood else (0.45, 0.18, 0.02, 1)
        lo.data.bevel_depth = 0.05 if rood else 0.018


def glad(u):
    return u * u * (3 - 2 * u)


def mix(a, b, u):
    return tuple(x + (y - x) * u for x, y in zip(a, b))


def staat(shot, u):
    """shot = naam, u = 0..1 binnen het shot. Elk shot beweegt: camera rijdt of iets in beeld verandert."""
    g = glad(u)
    if shot == "fout_a":     # doorsnede heel, spleet 0, rode lijnen
        zet(mix((0, -52, 3), (0, -44, 2), g), (0, 0, -2.5), 50, gap=0.02, toon=("rood_l", "rood_r", "rood_onder"),
            vast=-16 * math.sin(math.pi * min(1, u * 1.4)))
    elif shot == "fout_b":   # schuin, zelfde fout
        zet(mix((-2, -38, 2), (-1, -33, 1.5), g), (0, 0, 2.5), 50, gap=0.02, toon=("rood_l", "rood_r", "rood_onder"),
            vast=14 * math.sin(math.pi * u))
    elif shot == "fout_zoom_a":   # macro op de rechterkant: kogel tegen de kom
        zet(mix((4.4, -16, -1.0), (4.5, -12, -1.2), g), (4.4, 0, -1.2), 50, gap=0.02, toon=("rood_r",))
    elif shot == "fout_zoom_b":   # macro op de onderkant
        zet(mix((0.0, -15, -4.0), (0.0, -11.5, -4.4), g), (0, 0, -4.4), 50, gap=0.02, toon=("rood_onder",))
    elif shot == "snijbol_a":     # kogel weg, een bol snijdt de holte uit de kom (groeit tot net groter dan de kogel)
        zet(mix((0, -44, 1), (0, -38, 0), g), (0, 0, 0.0), 50, gap=-R * 0.9 + (R * 0.9 + 0.35) * glad(min(1, u * 1.3)),
            toon=(), kogel_weg=True)
    elif shot == "snijbol_b":     # de kom is opnieuw gesneden: er is een spleet
        snijbol.scale = (1, 1, 1)
        zet(mix((2, -42, 2), (1, -37, 1.5), g), (0, 0, 2.0), 50, gap=0.35, toon=(),
            kogel_rot=10 * math.sin(2 * math.pi * glad(min(1, u * 1.2))))
    elif shot == "spleet_a":      # macro: de spleet van 0,2 mm, camera rijdt erheen
        zet(mix((3.0, -14, 0.5), (4.9, -8.5, -1.0), g), mix((3.0, 0, 0.0), (4.9, 0, -1.0), g), 50, gap=0.2, toon=())
    elif shot == "spleet_b":      # macro: spleet groeit van 0,2 naar 0,4 (zelfde moment als de stem)
        gg = 0.2 + 0.2 * glad(min(1.0, max(0.0, (u - 0.15) / 0.45)))
        zet(mix((4.9, -8.5, -1.0), (4.9, -9.0, -1.3), g), (4.9, 0, -1.2), 50, gap=gg, toon=())
    elif shot == "lagen_a":       # lagen van 0,2 mm op de doorsnede
        zet(mix((0, -34, 0), (0, -29, -1), g), (0, 0, -1.0), 50, gap=0.4, toon=("lagen",))
    elif shot == "lagen_b":       # onderste lagen rood: die hangen in de lucht
        zet(mix((0, -24, -6), (0, -20, -6.5), g), (0, 0, -3.6), 50, gap=0.4, toon=("lagen",), laag_rood=0.3 + 1.3 * g)
    elif shot == "zakken_a":      # onderkant zakt op de kom (spleet 0,2)
        zet(mix((0, -14, -5.2), (0, -12, -5.4), g), (0, 0, -4.4), 50, gap=0.2,
            toon=("lagen",) + (("rood_onder",) if g > 0.5 else ()), laag_rood=0.9)
    elif shot == "zakken_b":      # zelfde zak, spleet 0,4: blijft vrij
        zet(mix((1.5, -13, -5.2), (0.5, -12, -5.4), g), (0, 0, -4.4), 50, gap=0.4, toon=("lagen",), laag_rood=0.9)
    elif shot == "opening_a":     # maatlijnen: opening smaller dan de kogel
        zet(mix((0, -38, 3), (0, -33, 2), g), (0, 0, 1.0), 50, gap=0.35, toon=("maat_open", "maat_kogel"))
    elif shot == "opening_b":     # kogel schuift omhoog en blijft hangen tegen de rand
        zet(mix((3.9, -11, 3.0), (3.9, -9.5, 3.1), g), (3.9, 0, 3.1), 50, gap=0.35, kogel_z=0.5 * min(1, g * 1.6),
            toon=())
    elif shot == "vrij_a":        # goed gewricht: het lid zwaait, de kom blijft staan
        zet(mix((0, -80, 6), (0, -70, 4), g), (0, 0, 4.0), 50, gap=0.35, toon=(),
            kogel_rot=13 * math.sin(2 * math.pi * u))
    elif shot == "vrij_b":
        zet(mix((-24, -66, 10), (-18, -62, 8), g), (0, 0, 4.0), 50, gap=0.35, toon=(),
            kogel_rot=-13 * math.sin(2 * math.pi * u * 0.75))
    elif shot.startswith("fig_"):
        figuur_staat(shot, u, g)
    elif shot == "test_a":        # spleettest van 0,2 tot 0,4, camera draait
        x = 200 - 24 + 14 * g
        zet((x - 6, -118, 34), (x, 0, -8), 50, koppeling=False)
    elif shot == "test_b":        # dichterbij, rijdt langs de rij
        x = 200 + 10 + 16 * g
        zet((x + 6, -96, 26), (x, 0, -8), 50, koppeling=False)
    else:
        raise ValueError(shot)


FIG = {}


def bouw_figuur():
    """AvatarSample_G (VRoid, CC0) als delen uit Click Joints Pro: de STL's uit dortus-uitgaven/voorbeeldfiguur-G."""
    import glob
    map_ = os.environ.get("FIGUUR", "C:/Users/thijs/Projects/dortus-uitgaven/voorbeeldfiguur-G")
    for p in sorted(glob.glob(os.path.join(map_, "AvatarSample_G_Body_*.stl"))):
        voor = set(bpy.data.objects)
        bpy.ops.wm.stl_import(filepath=p)
        o = (set(bpy.data.objects) - voor).pop()
        naam = os.path.basename(p)[len("AvatarSample_G_Body_"):-4]
        FIG[naam] = o
        kleur(o, (0.86, 0.86, 0.84, 1))
        for f in o.data.polygons:
            f.use_smooth = False
    kleur(FIG["right_upper_arm"], KLEUR_KOGEL)
    kleur(FIG["right_forearm"], KLEUR_KOGEL)
    tors = FIG["torso"]
    tx = sum(v.co.x for v in list(tors.data.vertices)[::50]) / len(list(tors.data.vertices)[::50])
    for kant in ("right", "left"):
        arm = FIG[kant + "_upper_arm"]
        xs = [v.co.x for v in arm.data.vertices]
        binnen = min(xs, key=lambda x: abs(x - tx))       # kant van het lijf: daar zit de kom om de kogel
        lengte = max(xs) - min(xs)
        vs = [v for v in arm.data.vertices if abs(v.co.x - binnen) < 0.16 * lengte]
        pv = Vector((sum(v.co.x for v in vs), sum(v.co.y for v in vs), sum(v.co.z for v in vs))) / len(vs)
        leeg = link(bpy.data.objects.new("schouder_" + kant, None))
        leeg.location = pv
        bpy.context.view_layer.update()
        for o in (arm, FIG[kant + "_forearm"]):
            o.parent = leeg
            o.matrix_parent_inverse = leeg.matrix_world.inverted()
        FIG["piv_" + kant], FIG["schouder_" + kant] = pv, leeg
    piv, as_ = FIG["piv_right"], FIG["schouder_right"]
    ring = bpy.data.curves.new("fring", "CURVE")
    ring.dimensions = "3D"
    sp = ring.splines.new("POLY")
    sp.points.add(63)
    for i in range(64):
        a = 2 * math.pi * i / 63
        sp.points[i].co = (piv.x + 13 * math.cos(a), piv.y + 30, piv.z + 13 * math.sin(a), 1)
    ring.bevel_depth = 1.0
    r = link(bpy.data.objects.new("fring", ring))
    kleur(r, ROOD)
    FIG["piv"], FIG["schouder"], FIG["ring"] = piv, as_, r
    zs = [v.co.z for v in list(tors.data.vertices)[::20]]
    FIG["mid"] = Vector((tx, 0, (min(zs) + 300 * 0.0) / 1 if False else (min(zs) + max(zs)) / 2))


def figuur_staat(shot, u, g):
    if not FIG:
        bouw_figuur()
    piv, mid = FIG["piv"], FIG["mid"]
    voet = min(v.co.z for v in list(FIG["right_shin"].data.vertices)[::10])
    midden = (mid.x, mid.y, (voet + piv.z) / 2 + 25)
    teken = 1 if piv.x > mid.x else -1          # aan welke kant de rechterarm zit
    omlaag = 62                                  # armen langs het lijf: rust, geen T-pose
    if shot == "fig_fout_a":    # hele figuur, snel inzoomen op de schouder; ring rood
        zwaai = 0.0
        k = glad(min(1.0, u * 1.25))
        doel_ = mix(midden, (piv.x, piv.y, piv.z - 20), k)
        cam_ = mix((midden[0] + 60, midden[1] + 820, midden[2] + 40), (piv.x + 45, piv.y + 150, piv.z - 32), k)
        zet(cam_, doel_, 50, koppeling=False)
    else:                       # fig_vrij: de figuur poseert, de rechterarm zwaait vrij om de schouder (kogel, +-20 graden)
        zwaai = 16 * math.sin(2 * math.pi * u * (1.0 if shot == "fig_vrij_a" else 0.8))
        if shot == "fig_vrij_a":
            zet(mix((midden[0] + 110, midden[1] + 600, midden[2] + 30), (midden[0] + 70, midden[1] + 540, midden[2] + 20), g),
                (midden[0], midden[1], midden[2] + 18), 50, koppeling=False)
        else:
            zet(mix((piv.x + 60, piv.y + 175, piv.z - 50), (piv.x + 45, piv.y + 160, piv.z - 55), g),
                (piv.x + 8 * teken, piv.y, piv.z - 48), 50, koppeling=False)
    FIG["schouder_right"].rotation_euler = (0, math.radians(teken * (omlaag + zwaai)), 0)
    FIG["schouder_left"].rotation_euler = (0, math.radians(-teken * omlaag), 0)
    for o in [kom, kogel] + test + ALLE_EXTRA:
        o.hide_render = True
    for o in FIG.values():
        if hasattr(o, "hide_render"):
            o.hide_render = False
    FIG["ring"].hide_render = shot != "fig_fout_a"


cam_data.shift_y = -0.08   # beeld iets omhoog: onderin komen de ondertitels
os.makedirs(UIT, exist_ok=True)
if os.environ.get("PROEF"):        # alleen het middelste beeld per shot, om het kader te keuren
    sc.render.resolution_percentage = 40
    for sh_ in TIJD["shots"]:
        staat(sh_["naam"], float(os.environ["PROEF"]))
        sc.render.filepath = os.path.join(UIT, f"proef_{sh_['naam']}.png")
        bpy.ops.render.render(write_still=True)
    sys.exit(0)
for sh_ in TIJD["shots"]:
    f0, f1 = round(sh_["van"] * FPS), round(sh_["tot"] * FPS)
    for f in range(f0, f1):
        if not (VAN <= f < TOT):
            continue
        pad = os.path.join(UIT, f"b{f:04d}.png")
        if os.path.exists(pad):
            continue
        u = (f - f0) / max(1, f1 - f0 - 1)
        staat(sh_["naam"], u)
        sc.render.filepath = pad
        bpy.ops.render.render(write_still=True)
print("klaar")
