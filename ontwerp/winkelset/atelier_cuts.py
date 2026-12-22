"""Click Cuts in dezelfde kamer als Click Joints: het zwaard dat Click Cuts echt in vijf delen sneed (producten/blender-splitser/voorbeeld-zwaard),
op het blauwe podium, uit elkaar langs zijn eigen as, met een gouden pen op elk echt gatenpaar (plek, maat en platte kant uit sj_gaten).
blender -b click_cuts_sword_example.blend --factory-startup --python atelier_cuts.py -- <uitmap> <schaal%>
Omgeving: STAND=heel (alle vijf delen), dichtbij (gevest en stang), nummer (snijvlak 1-2 van deel 1, met gaten en gravure) of testblok (de echte STL van
producten/blender-splitser/testblok), RX RY SAMPLES. Model van onszelf; de pennen staan alleen voor het beeld los."""
import json, math, os, random, sys
import bpy, bmesh
from mathutils import Matrix, Vector
ARG = sys.argv[sys.argv.index("--") + 1:]; UIT = ARG[0]; PROC = int(ARG[1]) if len(ARG) > 1 else 100; STAND = os.environ["STAND"]
def log(t): print(f"[atelier] {t}", flush=True)
sc = bpy.context.scene
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "atelier.py"), encoding="utf-8").read()
def stuk(van, tot): i = SRC.index(van); return SRC[i:SRC.index(tot, i)]
DEEL = sorted((o for o in sc.objects if o.type == "MESH" and o.get("sj_stuk")), key=lambda o: o["sj_stuk"])
log("delen " + ", ".join(f"{o['sj_stuk']}:{o.name}" for o in DEEL)); assert len(DEEL) == 5, "verwacht vijf delen"
MM = {o: [Vector(v.co) for v in o.data.vertices] for o in DEEL}; GAT = {o: json.loads(o.get("sj_gaten", "[]")) for o in DEEL}
for o in list(sc.objects):
    if o not in DEEL: bpy.data.objects.remove(o)
for k in list(sc.collection.children): k.hide_viewport = False
sc.unit_settings.scale_length = 1.0; sc.unit_settings.length_unit = "METERS"
exec(stuk("def lin3(h):", "PAL = {"))                                  # kleuren, mat(), GOUD
P, HELD, RUSTIG, JUICH = {}, None, None, None
def zet(*a, **k): return 0, 0, 0
exec(stuk("# ---------- decor ----------", "def meng(a, b, t):"))      # kamer, podium, licht, camera
RX, RY = int(os.environ["RX"]), int(os.environ["RY"])
exec(stuk('r = sc.render; r.engine', 'for naam in [s for s in os.environ.get("SHOTS"'))   # Cycles, camera(), schiet()

S = 0.34 / 1030 * (10 if STAND == "nummer" else 1)                                                       # meter per mm
# lucht tussen de delen, kantelen om y, x en z, deel van de beeldhoogte, lucht boven, midden in de tegel, lens, diafragma, camera boven het doel
GAP, KY_, KX_, KZ_, VUL, BOVEN, MIDDEN, LENS, FS, ZC = (0.010, 18, -8, 14, 0.84, 0.045, 0.57, 98, 5.6, 0.05) if STAND == "heel" else (0.028, 22, -54, 6, 0.78, 0.08, 0.53, 150, 40, 0.02) if STAND == "dichtbij" else (0.0, 10, -47, 163, 0, 0, 0, 150, 16, 0.03)
VUL = float(os.environ.get("VUL", VUL)); SMAL = f"-{RX}x{RY}" if RY > RX else ""   # staand vak: eigen bestandsnaam
DEEL = [o for o in DEEL if STAND == "heel" or o["sj_stuk"] <= {"dichtbij": 2, "nummer": 1, "testblok": 0}[STAND]]        # dichtbij: gevest en stang, met hun twee pennen
for o in list(sc.objects):
    if o.get("sj_stuk") and o not in DEEL: bpy.data.objects.remove(o)
KANTEL = Matrix.Rotation(math.radians(KY_), 4, "Y") @ Matrix.Rotation(math.radians(KX_), 4, "X") @ Matrix.Rotation(math.radians(KZ_), 4, "Z")  # punt naar links boven, iets naar de camera
def plaats(nr): return KANTEL @ Matrix.Translation((0, 0, (nr - 1) * GAP)) @ Matrix.Scale(S, 4)
VERF = [mat("staal_kling", "#D5DCE4", 0.30, 0.85), mat("staal_stang", "#8F9AA8", 0.36, 0.85), mat("leer", "#6A3B22", 0.58, 0, 0, 0.03), mat("snede", "#6B7480", 0.55)]
def verf(c):                                                            # c in mm: knop en stang donker staal, gevest leer, de rest kling. Alleen verf, de vorm is die van Click Cuts
    if c.z < 43: return 1
    if c.z < 237: return 2
    return 0 if c.z > 262 and abs(c.x) < 27.6 and abs(c.y) < 6.6 else 1
OBJ = []
for o in DEEL:
    nr = o["sj_stuk"]; o.parent = None; o.delta_location = (0, 0, 0); o.hide_render = False; o.hide_set(False)
    for m in list(o.modifiers): o.modifiers.remove(m)
    me = o.data; me.materials.clear(); [me.materials.append(m) for m in VERF]
    zs = [v.z for v in MM[o]]; lo, hi = min(zs), max(zs)
    for p in me.polygons:                                               # snijvlak = vlak haaks op het zwaard, aan een kant waar een buur zit
        z = p.center.z; snede = abs(p.normal.z) > 0.98 and ((nr > 1 and z - lo < 0.8) or (nr < 5 and hi - z < 0.8)); p.material_index = 3 if snede else verf(p.center)
    me.polygons.foreach_set("use_smooth", [True] * len(me.polygons)); me.set_sharp_from_angle(angle=math.radians(35)); me.update()
    o.matrix_world = plaats(nr); OBJ.append(o)
gezien, naden = set(), {}
for o in DEEL:
    for g in GAT[o]:
        a, b = sorted((o["sj_stuk"], g["buur"])); s = (a, b, *(round(c, 1) for c in g["p"][:2]))
        if s in gezien or (STAND != "heel" and b > 2): continue
        gezien.add(s); bm = bmesh.new(); r_ = g["pen_d"] / 2; lang = 2 * g.get("diepte", 6.0) - 1
        bmesh.ops.create_cone(bm, cap_ends=True, segments=48, radius1=r_, radius2=r_, depth=lang)
        if g.get("vorm") == "D":
            n = Vector((0, 0, 0)); n[g.get("vlak_as", 0)] = 1; geom = bm.verts[:] + bm.edges[:] + bm.faces[:]
            c = bmesh.ops.bisect_plane(bm, geom=geom, plane_co=n * (g["vlak"] - g.get("speling", 0)), plane_no=n, clear_outer=True)
            bmesh.ops.contextual_create(bm, geom=[e for e in c["geom_cut"] if isinstance(e, bmesh.types.BMEdge)])
        bmesh.ops.bevel(bm, geom=[e for e in bm.edges if e.calc_length() < 1.5 and abs(e.verts[0].co.z - e.verts[1].co.z) < 1e-4], offset=0.3, segments=2, affect="EDGES")
        me = bpy.data.meshes.new("pen"); bm.to_mesh(me); bm.free(); me.materials.append(GOUD)
        for p in me.polygons: p.use_smooth = True
        me.set_sharp_from_angle(angle=math.radians(40)); pen = bpy.data.objects.new(f"pen_{a}{b}", me); sc.collection.objects.link(pen)
        pen.matrix_world = KANTEL @ Matrix.Translation((0, 0, (a - 1 + b - 1) / 2 * GAP)) @ Matrix.Scale(S, 4) @ Matrix.Translation(g["p"]); OBJ.append(pen); naden.setdefault((a, b), []).append(pen)
log(f"pennen {len(gezien)}: " + ", ".join(f"{k[0]}-{k[1]} {len(v)}" for k, v in naden.items())); assert len(gezien) == {"heel": 5, "testblok": 0}.get(STAND, 2), "uitslag.json zegt vijf pennen, twee bij het gevest"
if STAND == "nummer":                                                  # één pen half in het achterste gat, het andere gat leeg
    bpy.context.view_layer.update(); voor = max(naden[(1, 2)], key=lambda o: o.matrix_world.translation.y); OBJ.remove(voor); bpy.data.objects.remove(voor); naden.clear()
if STAND == "testblok":                                                # blok en pennen zoals Make fit test ze maakte, 68 mm lang; gaten op x 8.5, 25.5, 42.5 en 59.5, y 11.4
    BR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "producten", "blender-splitser", "testblok"); T = 0.23 / 68
    draai_ = Matrix.Rotation(math.radians(9), 4, "Y") @ Matrix.Rotation(math.radians(-46), 4, "X") @ Matrix.Rotation(math.pi, 4, "Z") @ Matrix.Scale(T, 4)
    def haal(n):
        bpy.ops.wm.stl_import(filepath=os.path.join(BR, n)); o = bpy.context.view_layer.objects.active; o.data.transform(o.matrix_world); o.matrix_world = Matrix.Identity(4); o.data.materials.clear(); return o
    blok = haal("fit_test_block.stl"); blok.data.materials.append(mat("blok", "#D5DCE4", 0.42, 0, 0, 0.05)); blok.data.set_sharp_from_angle(angle=math.radians(35)); blok.matrix_world = draai_ @ Matrix.Translation((-34, -8.5, -4)); OBJ.append(blok)
    los = haal("fit_test_pins.stl"); bpy.ops.object.select_all(action="DESELECT"); los.select_set(True); bpy.context.view_layer.objects.active = los; bpy.ops.mesh.separate(type="LOOSE")
    for o, x, hoog in zip(sorted(bpy.context.selected_objects, key=lambda o: (min(v.co.y for v in o.data.vertices), min(v.co.x for v in o.data.vertices))), (8.5, 25.5, 42.5, 59.5), (13, 5.2, 13, 13)):   # pen 2 staat half in gat 0.20
        lo = [min(v.co[i] for v in o.data.vertices) for i in range(3)]; hi = [max(v.co[i] for v in o.data.vertices) for i in range(3)]
        o.data.transform(Matrix.Translation((-(lo[0] + hi[0]) / 2, -(lo[1] + hi[1]) / 2, -lo[2]))); o.data.materials.clear(); o.data.materials.append(GOUD); o.data.polygons.foreach_set("use_smooth", [True] * len(o.data.polygons)); o.data.set_sharp_from_angle(angle=math.radians(40))
        o.matrix_world = draai_ @ Matrix.Translation((x - 34, 11.4 - 8.5, hoog - 4)); OBJ.append(o)
    assert len(OBJ) == 5, "blok plus vier pennen"
bpy.context.view_layer.update()
def punten(obs): return [o.matrix_world @ v.co for o in obs for v in o.data.vertices]
q = punten(OBJ)
if STAND == "nummer": q = [KANTEL @ (Vector((x, y, 206)) * S) for x in (-17, 17) for y in (-17, 17)]   # het snijvlak zelf is het midden
op = Matrix.Translation((-(min(p.x for p in q) + max(p.x for p in q)) / 2, -(min(p.y for p in q) + max(p.y for p in q)) / 2, {"heel": 0.012, "nummer": 0.16, "testblok": 0.09}.get(STAND, 0.05) - min(p.z for p in q)))
for o in OBJ: o.matrix_world = op @ o.matrix_world
bpy.context.view_layer.update()
# staal heeft iets nodig om te spiegelen: een groot zacht vlak dat alleen op het zwaard schijnt
kring = bpy.data.collections.new("zwaard"); sc.collection.children.link(kring); [kring.objects.link(o) for o in OBJ]
for plek, bx, by, watt, kl in (((-0.55, 0.75, 0.55), 0.9, 0.9, 9, (1, 0.96, 0.90)), ((0.60, 0.35, 0.35), 0.35, 0.9, 5, (0.70, 0.84, 1))): lamp("zwaardlicht", plek, (0, 0, 0.18), bx, by, watt * F, kl).light_linking.receiver_collection = kring
q = punten(OBJ) if STAND != "nummer" else [op @ p for p in q]; z0, z1 = min(p.z for p in q), max(p.z for p in q); V = (z1 - z0) / VUL; zd = z1 + V * BOVEN - V / 2; afst = V * LENS / 36
MX = 1 - RY / RX + MIDDEN * RY / RX if RX > RY else 0.5
if STAND in ("nummer", "testblok"): V, LENS, FS, MX, plek = {"nummer": (0.215, 150, 14, 0.66, 0.49), "testblok": (0.27, 98, 9, 0.66, 0.44)}[STAND]; zd = (z0 + z1) / 2 + V * (plek - 0.5); afst = V * LENS / 36
#                # MIDDEN = plek in het vierkant rechts, dat is meteen de tegel
camera(afst, zd + ZC, zd, LENS, FS, MX); bpy.context.view_layer.update()
if STAND == "dichtbij": cd.dof.focus_distance = (sum(punten(naden[(1, 2)]), Vector()) / len(punten(naden[(1, 2)])) - cam.location).length
if STAND == "nummer": cd.dof.focus_distance = (sum(q, Vector()) / len(q) - cam.location).length
log(f"beeldhoogte {V*1000:.0f} mm, afstand {afst:.2f}, doel {zd:.3f}, midden {MX:.3f}")
from bpy_extras.object_utils import world_to_camera_view as wv
r.resolution_percentage = PROC; bpy.context.view_layer.update(); u = [wv(sc, cam, p) for p in punten(OBJ)]; naam = "cuts-" + STAND + SMAL; schiet(naam)
json.dump({"figuur": [round(min(p.x for p in u), 4), round(1 - max(p.y for p in u), 4), round(max(p.x for p in u), 4), round(1 - min(p.y for p in u), 4)], "gewrichten": {}, "aantal": len(gezien)}, open(os.path.join(UIT, naam + ".json"), "w"))
log("beeld " + naam); log("KLAAR")
