import bpy, os, math
from mathutils import Vector
ZIP = "/home/claude/cgt/click_joints_pro-1.2.12.zip"
UIT = "/home/claude/vroidproef/uit"
if "figuur_uit_rig" not in dir(bpy.ops.click_joints):
    bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
bpy.ops.wm.open_mainfile(filepath=os.path.join(UIT, "d_temp.blend"))
sc = bpy.context.scene
try:
    bpy.context.window_manager.cj_scharnier_boog = False
except Exception:
    pass
def paar(naam):
    a = b = None
    for o in sc.objects:
        if o.get("cj_figuur") and o.get("cj_naam") == naam and o.get("cj_soort", "") == "SCHARNIER":
            if o.get("cj_deel") == "A": a = o
            elif o.get("cj_deel") == "B": b = o
    return a, b
def midden(o):
    bpy.context.view_layer.update()
    vs = [o.matrix_world @ v.co for v in o.data.vertices]
    return sum(vs, Vector()) / len(vs)
def laagste_punt(o):
    vs = [o.matrix_world @ v.co for v in o.data.vertices]
    return min(vs, key=lambda v: v.z)
for o in sc.objects:
    if o.type == "MESH" and (not o.get("cj_figuur") or not o.visible_get()):
        o.hide_render = True
for naam in ("Left knee", "Right knee", "Left elbow", "Right elbow"):
    a, b = paar(naam)
    print("[pose]", naam, "a", a.name if a else None, "b", b.name if b else None, "buigkant", list(a.get("cj_buigkant", [])) if a else None)
    if b is None: continue
    m0 = midden(b)
    bpy.context.view_layer.objects.active = b
    bpy.context.window_manager.cj_scharnier_pose = 75.0
    bpy.context.view_layer.update()
    m1 = midden(b)
    d = m1 - m0
    print(f"[pose] {naam}: gesteld {b.get('cj_pose_graden')}, midden B verschuift x {d.x:+.1f} y {d.y:+.1f} z {d.z:+.1f} mm (avatar kijkt naar +Y)")
# render
sc.render.engine = "BLENDER_WORKBENCH"
sc.display.shading.light = "STUDIO"
sc.display.shading.color_type = "RANDOM"
sc.render.resolution_x, sc.render.resolution_y = 900, 900
objs = [o for o in sc.objects if o.type == "MESH" and o.get("cj_figuur") and o.visible_get()]
alle = [o.matrix_world @ Vector(c) for o in objs for c in o.bound_box]
c = sum(alle, Vector()) / len(alle)
cam_d = bpy.data.cameras.new("c"); cam_d.type = "ORTHO"; cam_d.ortho_scale = 340
cam = bpy.data.objects.new("c", cam_d); sc.collection.objects.link(cam); sc.camera = cam
cam_d.clip_end = 10000
for nm, pos in (("zij", Vector((800, 0, 0))), ("voor", Vector((0, 800, 0))), ("schuin", Vector((560, 560, 150)))):
    cam.location = c + pos
    cam.rotation_euler = (c - cam.location).to_track_quat("-Z", "Y").to_euler()
    sc.render.filepath = f"/home/claude/vroidproef/uit/pose_{nm}.png"
    bpy.ops.render.render(write_still=True)
    print("[pose] beeld", sc.render.filepath)
