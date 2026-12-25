"""3D-beelden R1 tot R4 (Cycles, stilstaand). Elk beeld is een render, geen foto.
  blender -b <s7-schoon of s6-zonder>.blend --python-exit-code 1 --python renders.py -- <R1|R2|R3-goed|R3-zonder|R4> <map met standen> <assets> <uit.jpg> [schaal 0.25-1] [samples]
R1 figuur in kleur op een eiken bureau, R2 hetzelfde in één kleur, R3 van schuin onder, R4 het gezicht in één kleur."""
import bpy, json, math, os, sys
from mathutils import Matrix, Vector
A = sys.argv[sys.argv.index("--") + 1:]; WAT, STAND, ASSETS, UIT = A[:4]; SCHAAL = float(A[4]) if len(A) > 4 else 1.; SMP = int(A[5]) if len(A) > 5 else 160
G = json.load(open(f"{STAND}/getallen.json")); sc = bpy.context.scene; KLEUR = WAT == "R1"; MM = .001
een = next(o for o in sc.objects if o.type == "MESH" and o.visible_get()); print("[render]", WAT, een.name, len(een.data.polygons), flush=True)
sys.path.insert(0, os.environ.get("KLEURMAP") or os.path.join(os.path.dirname(os.path.abspath(__file__)), *[".."] * 5, "ontwerp", "winkelset"))


def stof(naam, kleur, ruw=.5, metaal=0.):
    m = bpy.data.materials.new(naam); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (*kleur, 1); b.inputs["Roughness"].default_value = ruw; b.inputs["Metallic"].default_value = metaal; return m


m = een.matrix_world.copy(); een.parent = None; een.matrix_world = Matrix.Identity(4); een.data.transform(m)   # alles in wereldmaat, los van de rig
een.data.materials.clear(); een.data.materials.append(stof("grijs", (.50, .50, .52), .55)); een.data.polygons.foreach_set("material_index", [0] * len(een.data.polygons)); een.data.shade_smooth()
if KLEUR:                                   # de textuur van de avatar zelf op het dichte figuur (alleen de render, niet de STL)
    import kleur_vroid
    with bpy.data.libraries.load(f"{STAND}/bron.blend") as (van, naar): naar.objects = list(van.objects)
    erbij = [o for o in naar.objects if o]; orig = [o for o in erbij if o.type == "MESH" and o.data.materials]
    for o in erbij: sc.collection.objects.link(o); o.name = "ORIG_" + o.name; o.hide_set(o not in orig)
    bpy.context.view_layer.update(); kleur_vroid.kleur(bpy, [een], orig, lambda t: print("[render]", t, flush=True))
for o in list(sc.objects):
    if o is not een: bpy.data.objects.remove(o)
sc.unit_settings.scale_length = 1.; sc.unit_settings.length_unit = "METERS"
# van mm naar m, voorkant naar de camera (de avatar kijkt naar +Y, de camera staat aan de kant van -Y), voeten op 0
HOOG = G["hoogte_mm"] * MM; DRAAI = {"R1": 168, "R2": 168, "R4": 172}.get(WAT, 180 - 24); z0 = min(v.co.z for v in een.data.vertices) if "zonder" not in WAT else None
if WAT.startswith("R3"): z0 = 0.
een.matrix_world = Matrix.Rotation(math.radians(DRAAI), 4, "Z") @ Matrix.Scale(MM, 4) @ Matrix.Translation((0, 0, -z0)); bpy.context.view_layer.update()


def blok(naam, maat, plek, m, draai=0., rond=.002):
    bpy.ops.mesh.primitive_cube_add(size=1, location=plek, rotation=(0, 0, math.radians(draai))); o = bpy.context.object; o.name = naam; o.scale = maat; o.data.materials.append(m)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); b = o.modifiers.new("rand", "BEVEL"); b.width = rond; b.segments = 3; return o


def lamp(naam, plek, doel, maat, watt, kleur):
    l = bpy.data.lights.new(naam, "AREA"); l.shape = "RECTANGLE"; l.size, l.size_y = maat; l.energy = watt; l.color = kleur; o = bpy.data.objects.new(naam, l); sc.collection.objects.link(o)
    o.location = plek; o.rotation_euler = (Vector(doel) - Vector(plek)).to_track_quat("-Z", "Y").to_euler(); return o


def wereld(sterk, hdr=None, kleur=(.5, .55, .62)):
    w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; n = w.node_tree.nodes; b = n.get("Background") or n.new("ShaderNodeBackground"); u = n.get("World Output") or n.new("ShaderNodeOutputWorld")
    w.node_tree.links.new(b.outputs[0], u.inputs[0]); b.inputs[0].default_value = (*kleur, 1); b.inputs[1].default_value = sterk
    if hdr: e = n.new("ShaderNodeTexEnvironment"); e.image = bpy.data.images.load(hdr); w.node_tree.links.new(e.outputs[0], b.inputs[0])


cam = bpy.data.cameras.new("cam"); C = bpy.data.objects.new("cam", cam); sc.collection.objects.link(C); sc.camera = C


def kijk(plek, doel, lens, fstop=None, scherp=None):
    C.location = plek; C.rotation_euler = (Vector(doel) - Vector(plek)).to_track_quat("-Z", "Y").to_euler(); cam.lens = lens; cam.clip_start = .01
    if fstop: cam.dof.use_dof = True; cam.dof.aperture_fstop = fstop; cam.dof.focus_distance = (Vector(scherp or doel) - Vector(plek)).length


def bureau():
    m = bpy.data.materials.new("eiken"); m.use_nodes = True; t = m.node_tree; b = t.nodes["Principled BSDF"]; c = t.nodes.new("ShaderNodeTexCoord"); q = t.nodes.new("ShaderNodeMapping"); q.inputs["Scale"].default_value = (1.1,) * 3; t.links.new(c.outputs["Object"], q.inputs[0])
    def beeld(naam, los=True):
        n = t.nodes.new("ShaderNodeTexImage"); n.image = bpy.data.images.load(os.path.abspath(f"{ASSETS}/eiken_{naam}.jpg")); n.projection = "BOX"; n.projection_blend = .1; t.links.new(q.outputs[0], n.inputs[0])
        if los: n.image.colorspace_settings.name = "Non-Color"
        return n
    t.links.new(beeld("diff", False).outputs[0], b.inputs["Base Color"]); t.links.new(beeld("rough").outputs[0], b.inputs["Roughness"])
    k = t.nodes.new("ShaderNodeNormalMap"); k.inputs["Strength"].default_value = .5; t.links.new(beeld("nor").outputs[0], k.inputs["Color"]); t.links.new(k.outputs[0], b.inputs["Normal"])
    blok("blad", (2.2, .9, .03), (.1, .22, -.015), m)
    bpy.ops.mesh.primitive_plane_add(size=6, location=(0, 1.35, 1), rotation=(math.radians(90), 0, 0)); bpy.context.object.data.materials.append(stof("muur", (.50, .47, .43), .9))
    # achteraan, onscherp: boeken, een beker met potloden
    links = -.47
    for i, (h, d, kl) in enumerate(((.235, .030, (.05, .11, .17)), (.215, .024, (.55, .16, .08)), (.245, .036, (.62, .56, .44)), (.205, .022, (.10, .22, .17)), (.228, .028, (.33, .30, .34)))): blok(f"boek{i}", (d, .16, h), (links + d / 2, .47, h / 2), stof(f"boek{i}", kl, .7), 0, .0015); links += d + .001
    kl = stof("beker", (.70, .69, .66), .3)
    bpy.ops.mesh.primitive_cylinder_add(radius=.041, depth=.095, location=(.34, .30, .0476), vertices=96, end_fill_type="NOTHING"); o = bpy.context.object; o.data.materials.append(kl); s = o.modifiers.new("dik", "SOLIDIFY"); s.thickness = .004; o.data.shade_smooth()
    bpy.ops.mesh.primitive_circle_add(radius=.040, location=(.34, .30, .004), vertices=96, fill_type="NGON"); bpy.context.object.data.materials.append(kl)
    for i, (x, y, r, kk) in enumerate(((.33, .31, 9, (.75, .45, .05)), (.352, .295, -8, (.06, .16, .35)), (.342, .318, 4, (.55, .08, .07)))): bpy.ops.mesh.primitive_cylinder_add(radius=.0036, depth=.17, location=(x, y, .092), rotation=(math.radians(-r * .6), math.radians(r), 0), vertices=6); bpy.context.object.data.materials.append(stof(f"potlood{i}", kk, .45))
    voor = set(sc.objects); bpy.ops.import_scene.gltf(filepath=os.path.abspath(f"{ASSETS}/meetlint/meetlint.gltf")); nieuw = [o for o in sc.objects if o not in voor]; w = [o for o in nieuw if o.parent not in nieuw]
    e = bpy.data.objects.new("lint", None); sc.collection.objects.link(e)
    for o in w: o.parent = e
    e.location = (.17, -.02, 0); e.rotation_euler.z = math.radians(-28); bpy.context.view_layer.update()
    c = [o.matrix_world @ Vector(q) for o in nieuw if o.type == "MESH" for q in o.bound_box]; m0 = [min(q[i] for q in c) for i in range(3)]; m1 = [max(q[i] for q in c) for i in range(3)]; print("[render] meetlint", [round(b - a, 3) for a, b in zip(m0, m1)], flush=True)
    e.location.z -= m0[2]; e.location.x += .17 - (m0[0] + m1[0]) / 2; e.location.y += -.02 - (m0[1] + m1[1]) / 2
    wereld(.35, os.path.abspath(f"{ASSETS}/werkplaats.hdr")); lamp("raam", (-1.15, -.55, .95), (0, 0, .12), (.9, 1.2), 24, (1, .955, .89)); lamp("zacht", (1.2, -.9, .7), (0, 0, .15), (1., 1.), 4, (.80, .88, 1)); lamp("muurlicht", (-.7, .75, 1.3), (.1, 1.35, .5), (.7, .5), 7, (1, .85, .68))


if WAT in ("R1", "R2"): bureau(); kijk((.10, -1.30, .245), (.025, 0, HOOG * .50), 62, 4., (0, -.03, HOOG * .6))
elif WAT == "R4": bureau(); kijk((.05, -.62, HOOG * .90), (0, 0, HOOG * .875), 150, 8, (0, -.03, HOOG * .87))
else:                                       # van schuin onder, zelfde camera en licht voor met en zonder dikte
    z = G["punten"]["zoom_mm"]; m = een.matrix_world @ Vector((z[0], z[1], z[2])); m.z += .012; el, d = math.radians(-34), .50; plek = m + Vector((0, -math.cos(el), math.sin(el))) * d; kijk(plek, m, 50)
    wereld(.55, None, (.10, .13, .20)); lamp("sleutel", plek + Vector((-.45, -.05, .30)), m, (.5, .5), 9, (1, .96, .9)); lamp("vul", plek + Vector((.55, .1, -.05)), m, (.5, .5), 3.2, (.72, .84, 1)); lamp("rand", m + Vector((.25, .55, .35)), m, (.4, .4), 8, (1, .9, .8))
r = sc.render; r.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = SMP; sc.cycles.use_adaptive_sampling = True; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 6
r.resolution_x, r.resolution_y, r.resolution_percentage = 2560, 1440, round(100 * SCHAAL); r.film_transparent = False; r.use_persistent_data = False; sc.view_settings.view_transform = "AgX"
try: sc.view_settings.look = "AgX - Medium High Contrast"
except TypeError as e: print("[render] look:", e)
if os.environ.get("KIJKJE"):               # alleen om de opstelling te controleren: snelle Workbench-weergave, geen Cycles
    r.engine = "BLENDER_WORKBENCH"; r.resolution_percentage = 25; sc.display.shading.color_type = "TEXTURE"; sc.display.shading.light = "STUDIO"; sc.view_settings.view_transform = "Standard"; sc.view_settings.look = "None"
r.image_settings.file_format = "JPEG"; r.image_settings.quality = 96; r.filepath = os.path.abspath(UIT); bpy.ops.render.render(write_still=True); print("[render] KLAAR", UIT, flush=True)
