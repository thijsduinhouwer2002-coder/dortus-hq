# Gebruikerstest Click Cuts (#923): wat een koper doet met een echt model, met de zip die kopers krijgen.
# Gebruik: blender -b --factory-startup --python test/gebruikerstest.py -- <zip> <model> <maat_mm> <uitmap> [printer] [rot_x]
# Stappen: zip installeren zoals Install from Disk, model importeren, op maat zetten (zoals Print size),
# Split to fit, Check (kleur per stuk), Draw cut één keer op het grootste stuk, magneten één keer,
# Export 3MF (één bestand op bedden) en STL per deel, een beeld van de stukken.
import bpy, sys, os, time, json, math, importlib, traceback
from mathutils import Vector

args = sys.argv[sys.argv.index("--") + 1:]
ZIP, MODEL, HOOGTE, UIT = args[0], args[1], float(args[2]), args[3]
PRINTER = args[4] if len(args) > 4 else "X1P1"
ROT_X = float(args[5]) if len(args) > 5 else 0.0  # een koper zet een liggend beeld rechtop (R X 90)
os.makedirs(UIT, exist_ok=True)
U = {"blender": bpy.app.version_string, "model": os.path.basename(MODEL), "printer": PRINTER, "stappen": []}


def log(*a):
    print("[gt]", *a, flush=True)


def stap(naam, f):
    t = time.time()
    try:
        r = f()
        ok = r is not False
        uit = "" if r in (None, True, False) else str(r)
    except Exception as e:
        ok, uit = False, repr(e)[:400]
        traceback.print_exc()
    d = round(time.time() - t, 1)
    U["stappen"].append({"stap": naam, "ok": ok, "s": d, "uit": uit})
    log("GOED" if ok else "FOUT", naam, f"({d} s)", uit)
    return ok


def sj():
    return bpy.context.scene.split_joints


def kies(obj):
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj


def stukken():
    return sorted((o for o in bpy.context.scene.objects if o.get("sj_stuk") and o.visible_get()), key=lambda o: o["sj_stuk"])


def pennen():
    return [o for o in bpy.context.scene.objects if o.get("sj_pennen")]


def driehoeken(o):
    return sum(len(p.vertices) - 2 for p in o.data.polygons)


def stand():
    st = stukken()
    kleur = {}
    for o in st:
        kleur[o.get("sj_status", "?")] = kleur.get(o.get("sj_status", "?"), 0) + 1
    rood = [f"{int(o['sj_stuk'])}: {controle().tekst(o)}" for o in st if o.get("sj_status") == "rood"]
    oranje = [f"{int(o['sj_stuk'])}: {controle().tekst(o)}" for o in st if o.get("sj_status") == "oranje"]
    return {"stukken": len(st), "kleur": kleur, "rood": rood, "oranje": oranje, "uitslag": sj().uitslag,
            "meldingen": sj().meldingen, "pennen": [(int(p["sj_pennen"]), p.get("sj_pen_vorm", "")) for p in pennen()],
            "magneten": dict(importlib.import_module("bl_ext.user_default.click_cuts.eigenschappen").magneten(bpy.context.scene))}


def controle():
    return importlib.import_module("bl_ext.user_default.click_cuts.controle")


# 1. installeren zoals Install from Disk (Edit > Preferences > Get Extensions > Install from Disk)
def installeer():
    r = bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
    return r == {"FINISHED"} and hasattr(bpy.types.Scene, "split_joints")


if not stap("zip installeren (Install from Disk)", installeer):
    sys.exit(1)


# 2. schone scene in mm, model importeren zoals een koper (File > Import)
def importeer():
    bpy.ops.wm.read_homefile(use_factory_startup=True)
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete()
    us = bpy.context.scene.unit_settings
    us.system = "METRIC"; us.length_unit = "MILLIMETERS"; us.scale_length = 0.001
    sj().printer = PRINTER
    voor = set(bpy.data.objects)
    ext = os.path.splitext(MODEL)[1].lower()
    if ext in (".glb", ".gltf"):
        bpy.ops.import_scene.gltf(filepath=MODEL)
    elif ext == ".ply":
        bpy.ops.wm.ply_import(filepath=MODEL)
    elif ext == ".stl":
        bpy.ops.wm.stl_import(filepath=MODEL)
    elif ext == ".obj":
        bpy.ops.wm.obj_import(filepath=MODEL)
    nieuw = [o for o in bpy.data.objects if o not in voor and o.type == "MESH"]
    # een koper voegt de delen samen (Ctrl+J) als de import er meer geeft
    kies(nieuw[0])
    for o in nieuw:
        o.select_set(True)
    if len(nieuw) > 1:
        bpy.ops.object.join()
    m = bpy.context.active_object
    U["import_objecten"] = len(nieuw)
    U["vlakken"] = driehoeken(m)
    # 3. op printmaat: het veld Print size (mm) onder het model, hier de hoogte (grootste maat)
    bpy.context.view_layer.update()
    U["maat_voor"] = [round(x, 3) for x in m.dimensions]
    return f"{len(nieuw)} object(en), {U['vlakken']} driehoeken, maat {U['maat_voor']}"


stap("model importeren", importeer)
M = bpy.context.active_object


def op_maat():
    # zelfde als het veld Print size (mm): grootste maat naar HOOGTE
    m = M
    if ROT_X:
        m.rotation_euler.x += math.radians(ROT_X)
        bpy.context.view_layer.update()
    f = HOOGTE / max(m.dimensions)
    m.scale = tuple(s * f for s in m.scale)
    bpy.context.view_layer.update()
    kies(m)
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    U["maat_mm"] = [round(x, 1) for x in m.dimensions]
    U["dicht_voor"] = importlib.import_module("bl_ext.user_default.click_cuts.gesloten").is_gesloten(m)[0]
    return f"{U['maat_mm']} mm, waterdicht: {U['dicht_voor']}"


stap(f"op maat {HOOGTE:.0f} mm", op_maat)
BRON = M.name


# 4. Split to fit (rechtsklik of knop), Check is de kleur per stuk die meteen volgt
def split_to_fit():
    kies(bpy.data.objects[BRON])
    t = time.time()
    try:
        r = bpy.ops.split_joints.split_to_fit()
    except RuntimeError as e:
        return f"geweigerd: {str(e).strip()[:200]} / uitslag {sj().uitslag!r}"
    U["split_s"] = round(time.time() - t, 1)
    U["na_split"] = stand()
    return r == {"FINISHED"} and len(stukken()) >= 2 and f"{r} {U['na_split']}"


stap("Split to fit + Check", split_to_fit)


# 5. Draw cut één keer: een lijn dwars over het grootste stuk in het vooraanzicht (kijk langs +Y)
def draw_cut():
    vs = importlib.import_module("bl_ext.user_default.click_cuts.vrije_snede")
    st = stukken()
    stuk = max(st, key=lambda o: o.dimensions.x * o.dimensions.y * o.dimensions.z)
    kies(stuk)
    pts = vs.punten_wereld(stuk)
    mn, mx = pts.min(axis=0), pts.max(axis=0)
    zx = (mn[0] + mx[0]) / 2.0
    y = mn[1] - 20.0
    # lijn van onder naar boven dwars over het midden, iets scheef zoals met de hand
    p1 = (zx - 5.0, y, mn[2] - 5.0)
    p2 = (zx + 5.0, y, mx[2] + 5.0)
    kader = vs.vlak_uit_lijn(p1, p2, (0.0, 1.0, 0.0), pts, marge=1.0, tri=vs.driehoeken(stuk))
    if kader is None:
        return "lijn gaf geen vlak"
    snede = vs.zet_vlak(bpy.context, stuk, *kader)
    kies(snede)
    n_voor = len(stukken())
    nr = int(stuk.get("sj_stuk", 0))
    try:
        r = bpy.ops.split_joints.vrije_snede()
    except RuntimeError as e:
        return f"Cut piece geweigerd: {str(e).strip()[:200]}"
    U["na_draw"] = stand()
    return r == {"FINISHED"} and f"{r} stuk {nr}: {n_voor} naar {len(stukken())} stukken"


stap("Draw cut + Cut piece op het grootste stuk", draw_cut)


# 6. magneten één keer: Joints op Magnet, opnieuw Split to fit op het model
def magneten():
    sj().verbinder = "MAGNET"
    b = bpy.data.objects.get(BRON)
    if b is None:
        return "bron weg"
    b.hide_set(False)
    kies(b)
    t = time.time()
    try:
        r = bpy.ops.split_joints.split_to_fit()
    except RuntimeError as e:
        return f"geweigerd: {str(e).strip()[:200]} / uitslag {sj().uitslag!r}"
    U["magneet_s"] = round(time.time() - t, 1)
    U["na_magneet"] = stand()
    return r == {"FINISHED"} and f"{r} {U['na_magneet']}"


stap("magneten: Joints Magnet + Split to fit", magneten)


def beeld(naam):
    sc = bpy.context.scene
    st = stukken() + pennen()
    sc.render.engine = "BLENDER_WORKBENCH"
    sc.display.shading.color_type = "MATERIAL"
    sc.display.shading.light = "STUDIO"
    sc.render.resolution_x, sc.render.resolution_y = 1200, 900
    hoeken = [o.matrix_world @ Vector(c) for o in st for c in o.bound_box]
    mn = Vector((min(p.x for p in hoeken), min(p.y for p in hoeken), min(p.z for p in hoeken)))
    mx = Vector((max(p.x for p in hoeken), max(p.y for p in hoeken), max(p.z for p in hoeken)))
    mid = (mn + mx) / 2
    r = (mx - mn).length
    cam_d = bpy.data.cameras.new("gt"); cam_d.lens = 50; cam_d.clip_end = r * 20
    cam = bpy.data.objects.new("gt", cam_d); sc.collection.objects.link(cam)
    richting = Vector((0.9, -1.4, 0.8)).normalized()
    cam.location = mid + richting * r * 1.6
    cam.rotation_euler = (mid - cam.location).to_track_quat("-Z", "Y").to_euler()
    sc.camera = cam
    sc.render.filepath = os.path.join(UIT, naam)
    bpy.ops.render.render(write_still=True)
    return sc.render.filepath


stap("beeld van de stukken", lambda: beeld("stukken.png"))


# 7. Export 3MF (één bestand op bedden) en STL per deel
def export(formaat, een):
    inst = sj()
    inst.formaat = formaat
    if formaat == "3MF":
        inst.een_bestand = een
    inst.plat = True
    inst.exportmap = os.path.join(UIT, formaat.lower()) + os.sep
    t = time.time()
    try:
        r = bpy.ops.split_joints.exporteer()
    except RuntimeError as e:
        return f"geweigerd: {str(e).strip()[:200]}"
    best = list(bpy.context.scene.get("sj_laatste_export", []))
    U[f"export_{formaat}"] = {"bestanden": best, "uitslag": bpy.context.scene.get("sj_export_uitslag", ""),
                              "s": round(time.time() - t, 1)}
    return r == {"FINISHED"} and bool(best) and f"{len(best)} bestand(en), {bpy.context.scene.get('sj_export_uitslag', '')}"


stap("Export 3MF, één bestand op bedden", lambda: export("3MF", True))
stap("Export STL per deel", lambda: export("STL", False))

U["bed"] = list(importlib.import_module("bl_ext.user_default.click_cuts.eigenschappen").bed(bpy.context.scene))
with open(os.path.join(UIT, "uitslag.json"), "w") as f:
    json.dump(U, f, indent=1, default=str)
log("KLAAR", json.dumps({k: U[k] for k in ("blender", "model") if k in U}))
