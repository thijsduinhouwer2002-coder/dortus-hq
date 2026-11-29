# Proef #549 (Bram 29 nov): robot gewoon / zonder Limit Rotation / als FBX (fbx_m), met _kijk een nep-vooraanzicht en Axis View direction.
# Gebruik: blender -b --factory-startup --python proeven/proef_549_fbx.py -- <pro zip> <gewoon|zonder|fbx_m|gewoon_kijk|fbx_m_kijk>
import importlib, os, sys
import bpy
from mathutils.geometry import intersect_point_line
HIER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "e2e")
os.environ["CJ_HOOGTE"] = "220"
_src = open(os.path.join(HIER, "proef_mens.py"), encoding="utf-8").read().replace("\nmain()\n", "\n")
M = {"__name__": "proef_mens", "__file__": os.path.join(HIER, "proef_mens.py")}
exec(compile(_src, "proef_mens.py", "exec"), M)
A = M["A"]
STUDIO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "commercie", "filmpjes", "studio")
args = sys.argv[sys.argv.index("--") + 1:]
zip_, modus = args[0], args[1]
A["installeer"](zip_)
sys.path.insert(0, STUDIO)
import figuur_laden as FL
import figuur_robot as R
def log(t): print(f"[p549] {t}", flush=True)
arm, fig, p = R.laad_robot(220.0)
def huid(arm, fig):
    mw = fig.matrix_world
    botten = [(b.name, arm.matrix_world @ b.head_local, arm.matrix_world @ b.tail_local) for b in arm.data.bones if b.use_deform]
    groepen = {g.name: g for g in fig.vertex_groups}
    per = {}
    for v in fig.data.vertices:
        pp = mw @ v.co; best, bd = None, 1e30
        for naam, kop, staart in botten:
            q, t = intersect_point_line(pp, kop, staart)
            q = kop if t < 0 else staart if t > 1 else q
            d = (pp - q).length_squared
            if d < bd: best, bd = naam, d
        per.setdefault(best, []).append(v.index)
    for naam, idx in per.items():
        if naam in groepen: groepen[naam].add(idx, 1.0, "REPLACE")
for pb in arm.pose.bones:
    lr = [c for c in pb.constraints if c.type == "LIMIT_ROTATION"]
    if lr: log(f"grens {pb.name}: {[ (round(c.min_x,2), round(c.max_x,2)) for c in lr]} ik={pb.use_ik_limit_x}")
if modus == "zonder":
    for pb in arm.pose.bones:
        for c in list(pb.constraints):
            if c.type == "LIMIT_ROTATION": pb.constraints.remove(c)
        pb.use_ik_limit_x = False
if modus.startswith("fbx"):
    fig.modifiers.clear()
    arm.name, fig.name = "Armature", "Robot"
    for o in bpy.context.view_layer.objects: o.select_set(o in (arm, fig))
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.parent_set(type="ARMATURE_NAME")
    huid(arm, fig)
    for o in bpy.context.view_layer.objects: o.select_set(o in (arm, fig))
    fbx = os.path.join(os.environ.get("TMPDIR", "/tmp"), "robot549.fbx")
    bpy.ops.export_scene.fbx(filepath=fbx, use_selection=True, add_leaf_bones=False, bake_anim=False,
                             object_types={"ARMATURE", "MESH"}, mesh_smooth_type="FACE")
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    us = bpy.context.scene.unit_settings
    if modus.startswith("fbx_m"):
        us.system, us.scale_length, us.length_unit = "METRIC", 1.0, "METERS"
    imp = getattr(bpy.ops.wm, "fbx_import", None)
    try:
        bpy.ops.wm.fbx_import(filepath=fbx); log("ingebouwde fbx-lezer")
    except Exception as e:
        log(f"wm.fbx_import mislukt {e}; oude lezer"); bpy.ops.import_scene.fbx(filepath=fbx)
    bpy.context.view_layer.update()
    arm = next(o for o in bpy.context.scene.objects if o.type == "ARMATURE")
    fig = next(o for o in bpy.context.scene.objects if o.type == "MESH")
    log(f"na import: rig schaal {tuple(round(s,4) for s in arm.scale)} fig {fig.name} afm {tuple(round(d,4) for d in fig.dimensions)} mods {[m.type for m in fig.modifiers]} parent {fig.parent and fig.parent.name}")
    for pb in arm.pose.bones:
        if any(k in pb.name for k in ("Arm", "Leg", "Neck")):
            b = pb.bone
            log(f"bot {pb.name} len {(arm.matrix_world @ b.tail_local - arm.matrix_world @ b.head_local).length:.4f} x-as {tuple(round(v,2) for v in (arm.matrix_world.to_3x3() @ b.matrix_local.to_3x3()).col[0].normalized())} c={[c.type for c in pb.constraints]}")
inst = bpy.context.scene.click_joints
inst.speling_mm, inst.as_bron, inst.uit_elkaar, inst.kogel_auto = 0.2, "CURSOR", False, True
if modus.endswith("kijk"):
    import mathutils, math
    class Nep: view_rotation = mathutils.Euler((math.radians(90), 0, 0)).to_quaternion()
    for mod in ("gewricht", "betaald.scharnier"):
        mm = importlib.import_module("bl_ext.user_default.click_joints." + mod)
        mm.kijk_regio = lambda context: Nep()
    inst.as_bron = "KIJK"
    log("as_bron KIJK met nep-vooraanzicht")
A["actief"](fig)
naam = fig.name
try:
    r = bpy.ops.click_joints.figuur_uit_rig()
except RuntimeError as e:
    r = f"fout {str(e).strip()[:300]}"
F = importlib.import_module("bl_ext.user_default.click_joints.betaald.figuur")
alle = F.figuur_gewrichten(bpy.context.scene.objects, naam)
delen = [o for o in bpy.context.scene.objects if o.get("cj_figuur") == naam and o.type == "MESH"]
over = next((o.get("cj_rig_overgeslagen") for o in delen if o.get("cj_rig_overgeslagen")), "") or ""
log(f"UITSLAG {modus} {r} {len(alle)}: {[F.regel(x) for x in alle]}")
log(f"OVER {over}")
log(f"as_bron na afloop {inst.as_bron}")
