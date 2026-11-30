"""#609: Exact met Self Intersection (en Hole Tolerant) op de buste uit #426 en op drie overlappende bollen, Blender 4.2.
Draaien: blender -b --factory-startup --python test/proef_609_zelf.py (na bash e2e/maak_zip.sh). Uitslag 30 nov in #609."""
import sys, time, importlib, bpy, bmesh
sys.path.insert(0, "/home/claude/dortus-hq/producten/blender-splitser/e2e")
import modellen
from hulp import dicht, maat, past
bpy.ops.extensions.package_install_files(filepath="/tmp/click_cuts.zip", repo="user_default", enable_on_install=True)
_sp = importlib.import_module("bl_ext.user_default.click_cuts.splitsen")
oud = _sp.boolean
def stukken():
    c = bpy.data.collections.get(_sp.STUKKEN)
    return [o for o in c.objects if o.type == "MESH" and not o.name.startswith("Pins")] if c else []
def maak(gaten):
    def f(doel, gereedschap, actie, solver):
        oud(doel, gereedschap, actie, solver)
        if solver == "EXACT" and actie == "INTERSECT":
            doel.modifiers[-1].use_self = True
            doel.modifiers[-1].use_hole_tolerant = gaten
    return f
def bollen():
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=64, v_segments=32, radius=100.0)
    r = bmesh.ops.create_uvsphere(bm, u_segments=64, v_segments=32, radius=70.0)
    bmesh.ops.translate(bm, verts=r["verts"], vec=(120.0, 0, 0))
    r = bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=24, radius=30.0)
    bmesh.ops.translate(bm, verts=r["verts"], vec=(0, -90.0, 30.0))
    me = bpy.data.meshes.new("Bollen"); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new("Bollen", me); bpy.context.scene.collection.objects.link(ob)
    return ob
for naam, model, patch in (("bollen_zonder", bollen, None), ("bollen_zelf", bollen, maak(False)), ("buste_zelf_gaten", lambda: modellen.suzanne_overlap(420.0), maak(True))):
    s = modellen.mm_scene(); s.split_joints.printer = "A1"; s.split_joints.voxel_mm = 1.5
    ob = model(); modellen.actief(ob)
    bpy.ops.split_joints.plan()
    _sp.boolean = patch or oud
    t = time.time()
    try: r = bpy.ops.split_joints.split()
    except RuntimeError as e: r = str(e)[:80]
    dt = time.time() - t
    _sp.boolean = oud
    st = stukken()
    print(f"[proef] {naam}: {r} bron {len(ob.data.polygons)}, {len(st)} stukken, vlakken {sum(len(o.data.polygons) for o in st)}, dicht {sum(dicht(o)[0] for o in st)}/{len(st)}, vol {sum(dicht(o)[2] for o in st):.0f}, {dt:.1f} s", flush=True)
    for o in st: print("[proef]   ", o.name, len(o.data.polygons), dicht(o), flush=True)
