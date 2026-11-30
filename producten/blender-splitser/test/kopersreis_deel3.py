# Kopersreis Click Cuts, deel 3 (#529): wat een koper na de snelstart met een echt model doet.
# Gebruik: blender -b --factory-startup --python test/kopersreis_verder.py -- <zip> <uitmap>
# Elke stap begint met een schone scene in mm, printer A1, en zegt GOED, DREMPEL of FOUT.
import bpy, sys, os, time, traceback, bmesh

args = sys.argv[sys.argv.index("--") + 1:]
ZIP, UIT = args[0], args[1]
os.makedirs(UIT, exist_ok=True)

def log(*a):
    print("[reis3]", *a, flush=True)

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

def volume():
    tot = 0.0
    for o in stukken():
        bm = bmesh.new(); bm.from_mesh(o.data); bm.transform(o.matrix_world)
        tot += abs(bm.calc_volume()); bm.free()
    return tot

def pennen():
    return len([o for o in bpy.data.objects if o.name.lower().startswith("pin")])

r = bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
log("installeren", r, hasattr(bpy.types.Scene, "split_joints"))

# 0. Ijkpunt: hele Suzanne zonder modifiers.
def ijk():
    schoon_mm(); m = aap()
    return "%s vol=%.0f %s" % (split(m), volume(), stand())
stap("ijkpunt Suzanne heel", ijk)

# 1. Halve figuur met een Mirror-modifier die niet is toegepast (zo maakt bijna iedereen een figuur).
def mirror_mod():
    schoon_mm(); m = aap()
    bm = bmesh.new(); bm.from_mesh(m.data)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.x < -1e-4], context="VERTS")
    bm.to_mesh(m.data); bm.free()
    m.modifiers.new("Mirror", "MIRROR")
    return "%s vol=%.0f %s" % (split(m), volume(), stand())
stap("halve figuur met Mirror-modifier niet toegepast", mirror_mod)

# 2. Dunne schaal: een vlak met Solidify (lampenkap, masker).
def solidify():
    schoon_mm()
    bpy.ops.mesh.primitive_uv_sphere_add(radius=150)
    m = bpy.context.active_object
    bm = bmesh.new(); bm.from_mesh(m.data)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -60], context="VERTS")
    bm.to_mesh(m.data); bm.free()
    md = m.modifiers.new("Solid", "SOLIDIFY"); md.thickness = 3
    return "%s vol=%.0f %s" % (split(m), volume(), stand())
stap("halve bol 300 mm met Solidify 3 mm niet toegepast", solidify)

# 3. Model staat nog in Edit Mode als de koper op Split to fit drukt.
def edit_mode():
    schoon_mm(); m = aap()
    bpy.ops.object.mode_set(mode="EDIT")
    try:
        r = bpy.ops.split_joints.split_to_fit()
    except Exception as e:
        r = "poll/fout: %r" % e
    if bpy.context.object and bpy.context.object.mode != "OBJECT":
        bpy.ops.object.mode_set(mode="OBJECT")
    return "%s vol=%.0f %s" % (r, volume(), stand())
stap("model in Edit Mode, Split to fit", edit_mode)

# 4. Scene in inches (Amerikaanse koper), model 12 inch.
def inches():
    bpy.ops.wm.read_homefile(use_factory_startup=True)
    bpy.ops.object.select_all(action="SELECT"); bpy.ops.object.delete()
    u = bpy.context.scene.unit_settings
    u.system = "IMPERIAL"; u.length_unit = "INCHES"; u.scale_length = 1.0
    sj().printer = "A1"
    m = aap(0.3048 * 0.75)  # ±12 inch Suzanne in meters
    return "%s vol=%.0f %s" % (split(m), volume(), stand())
stap("inch-scene, model ±12 inch", inches)

# 5. Geimporteerd met een ouder-empty die schaal en draaiing draagt (GLB/FBX uit een ander programma).
def ouder():
    schoon_mm(); m = aap(3)
    bpy.ops.object.empty_add(location=(0, 0, 0))
    e = bpy.context.active_object
    e.scale = (100, 100, 100); e.rotation_euler = (1.5708, 0, 0)
    m.parent = e
    bpy.context.view_layer.update()
    return "%s maat=%s vol=%.0f %s" % (split(m), tuple(round(x) for x in m.dimensions), volume(), stand())
stap("model onder een empty met schaal 100 en rotatie X 90", ouder)

# 6. Twee losse figuren geselecteerd en dan Split to fit.
def twee_geselecteerd():
    schoon_mm(); a = aap(); b = aap(); b.location.x = 500
    kies(a); b.select_set(True)
    bpy.context.view_layer.objects.active = b
    r = bpy.ops.split_joints.split_to_fit()
    namen = sorted({o.get("split_joints_bron", "?") for o in stukken()})
    return "%s bronnen=%s vol=%.0f %s" % (r, namen, volume(), stand())
stap("twee losse figuren geselecteerd", twee_geselecteerd)

# 7. Gekoppelde kopie (Alt+D): delen de mesh; mag de andere kopie niet slopen.
def linked():
    schoon_mm(); a = aap()
    kies(a); bpy.ops.object.duplicate_move_linked(TRANSFORM_OT_translate={"value": (500, 0, 0)})
    b = bpy.context.active_object
    v0 = len(a.data.vertices)
    r = split(a)
    return "%s mesh gedeeld=%s verts voor=%d na=%d b zichtbaar=%s %s" % (r, a.data == b.data, v0, len(b.data.vertices), b.visible_get(), stand())
stap("gekoppelde kopie (Alt+D) splitsen", linked)

# 8. Tekst of curve geselecteerd (logo, naambordje).
def tekst():
    schoon_mm()
    bpy.ops.object.text_add(); t = bpy.context.active_object
    t.data.body = "DORTUS"; t.data.extrude = 5; t.scale = (60, 60, 60)
    kies(t)
    try:
        r = bpy.ops.split_joints.split_to_fit()
    except Exception as e:
        r = "poll/fout: %r" % str(e)[:200]
    return "%s vol=%.0f %s" % (r, volume(), stand())
stap("tekstobject 3D (DORTUS, 5 mm diep)", tekst)

# 9. Ctrl+Z na Split to fit: is het model terug zoals het was?
def undo():
    schoon_mm(); m = aap(); n = m.name
    split(m)
    try:
        bpy.ops.ed.undo()
        r = "undo ok"
    except Exception as e:
        r = "undo niet in achtergrond: %r" % str(e)[:100]
    o = bpy.data.objects.get(n)
    return "%s model=%s zichtbaar=%s" % (r, bool(o), o.visible_get() if o else None)
stap("Ctrl+Z na Split to fit", undo)

log("KLAAR", bpy.app.version_string)
