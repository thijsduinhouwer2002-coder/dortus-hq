# Kopersreis Click Cuts, deel 2 (#529): wat een koper na de snelstart met een echt model doet.
# Gebruik: blender -b --factory-startup --python test/kopersreis_verder.py -- <zip> <uitmap>
# Elke stap begint met een schone scene in mm, printer A1, en zegt GOED, DREMPEL of FOUT.
import bpy, sys, os, time, traceback, bmesh

args = sys.argv[sys.argv.index("--") + 1:]
ZIP, UIT = args[0], args[1]
os.makedirs(UIT, exist_ok=True)

def log(*a):
    print("[reis2]", *a, flush=True)

def sj():
    return bpy.context.scene.split_joints

def stap(naam, f):
    t = time.time()
    try:
        r = f()
        log("GOED" if r is not False else "DREMPEL", naam, "(%.1f s)" % (time.time() - t), "" if r in (None, True, False) else r)
    except Exception as e:
        log("FOUT", naam, "(%.1f s)" % (time.time() - t), repr(e)[:500])
        traceback.print_exc()

def kies(obj):
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj

def stukken():
    c = bpy.data.collections.get("Click Cuts pieces")
    if not c:
        return []
    return [o for o in c.all_objects if o.type == "MESH" and not o.name.lower().startswith("pin")]

def stand():
    s = sj()
    st = stukken()
    kleuren = {}
    for o in st:
        k = o.get("split_joints_kleur") or o.get("kleur") or "?"
        kleuren[k] = kleuren.get(k, 0) + 1
    return "stukken=%d uitslag=%r meldingen=%r" % (len(st), s.uitslag[:200], s.meldingen[:300])

def schoon_mm():
    bpy.ops.wm.read_homefile(use_factory_startup=True)
    bpy.ops.object.select_all(action="SELECT"); bpy.ops.object.delete()
    u = bpy.context.scene.unit_settings
    u.system = "METRIC"; u.length_unit = "MILLIMETERS"; u.scale_length = 0.001
    sj().printer = "A1"

def aap(maat=300, niveau=2):
    bpy.ops.mesh.primitive_monkey_add(size=maat)
    m = bpy.context.active_object
    if niveau:
        md = m.modifiers.new("s", "SUBSURF"); md.levels = niveau
        bpy.ops.object.modifier_apply(modifier=md.name)
    return m

def split(m):
    kies(m)
    return bpy.ops.split_joints.split_to_fit()

r = bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
log("installeren", r, hasattr(bpy.types.Scene, "split_joints"))

# 1. Open model (niet waterdicht): Suzanne zoals ze is, ogen en hals open. Veel downloads en sculpts zijn zo.
def open_model():
    schoon_mm(); m = aap()
    return "%s %s" % (split(m), stand())
stap("open model (Suzanne met gaten), Split to fit", open_model)

# 2. Geschaald maar niet toegepast: een koper drukt S 0.5 in Object Mode en splitst meteen.
def schaal_niet_toegepast():
    schoon_mm(); m = aap(600)
    bpy.ops.object.convert(target="MESH")
    m.scale = (0.5, 0.5, 0.5)
    r = split(m)
    st = stukken()
    groot = max((max(o.dimensions) for o in st), default=0)
    return "%s grootste stuk=%.0f mm %s" % (r, groot, stand())
stap("S 0.5 niet toegepast, Split to fit", schaal_niet_toegepast)

# 3. Gedraaid object (OBJ uit een Y-up programma: rotatie 90 graden op X in het object).
def gedraaid():
    schoon_mm(); m = aap()
    m.rotation_euler = (1.5708, 0, 0)
    r = split(m)
    st = stukken()
    groot = max((max(o.dimensions) for o in st), default=0)
    return "%s grootste stuk=%.0f mm %s" % (r, groot, stand())
stap("gedraaid object (rotatie X 90), Split to fit", gedraaid)

# 4. Ver van het midden en zwevend (model staat op 1 m van de oorsprong).
def ver_weg():
    schoon_mm(); m = aap()
    m.location = (1000, -800, 500)
    return "%s %s" % (split(m), stand())
stap("model 1 m van de oorsprong, Split to fit", ver_weg)

# 5. Twee losse delen naast elkaar (beeld met los voetstuk), niet overlappend.
def twee_delen():
    schoon_mm(); m = aap()
    bpy.ops.mesh.primitive_cylinder_add(radius=140, depth=40, location=(0, 0, -200))
    v = bpy.context.active_object
    kies(m); v.select_set(True)
    bpy.ops.object.join()
    return "%s %s" % (split(bpy.context.active_object), stand())
stap("model plus los voetstuk in één object, Split to fit", twee_delen)

# 6. Zwaar model: Suzanne met subdivisie 5 (±500.000 driehoeken), zoals een scan of sculpt.
def zwaar():
    schoon_mm(); m = aap(300, 5)
    n = sum(len(p.vertices) - 2 for p in m.data.polygons)
    t = time.time()
    r = split(m)
    return "%s driehoeken=%d tijd=%.1f s %s" % (r, n, time.time() - t, stand())
stap("zwaar model ±500k driehoeken, Split to fit", zwaar)

# 7. Nog een keer drukken: koper kiest een andere printer en drukt opnieuw Split to fit op hetzelfde model.
def opnieuw():
    schoon_mm(); m = aap()
    split(m)
    n1 = len(stukken())
    sj().printer = [i.identifier for i in sj().bl_rna.properties["printer"].enum_items][0]
    bron = bpy.data.objects.get("Suzanne")
    if bron is None:
        return "bron weg na eerste split: %s" % [o.name for o in bpy.data.objects][:10]
    bron.hide_set(False)
    r = split(bron)
    return "%s eerst %d stukken, daarna %s, objecten in scene=%d" % (r, n1, stand(), len(bpy.data.objects))
stap("andere printer en nog eens Split to fit", opnieuw)

# 8. Model in een meter-scene dat wel klopt (beeld van 0,4 m in een gewone Blender-scene).
def meter_scene():
    bpy.ops.wm.read_homefile(use_factory_startup=True)
    bpy.ops.object.select_all(action="SELECT"); bpy.ops.object.delete()
    sj().printer = "A1"
    m = aap(0.3)
    return "%s %s" % (split(m), stand())
stap("meter-scene, model 0,4 m, Split to fit", meter_scene)

log("KLAAR", bpy.app.version_string)
