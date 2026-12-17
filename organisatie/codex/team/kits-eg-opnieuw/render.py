# Workbench-render van hoofd en kraag uit de STL-delen: voor (oude kit) en na (nieuwe kit), zelfde camera.
import bpy, sys, os, glob, math
from mathutils import Vector
a = sys.argv[sys.argv.index("--") + 1:]; uit = a[0]; sets = a[1:]   # set = naam=map
os.makedirs(uit, exist_ok=True)
sc = bpy.context.scene
sc.render.engine = "BLENDER_WORKBENCH"; sh = sc.display.shading
sh.light = "STUDIO"; sh.color_type = "SINGLE"; sh.single_color = (0.75, 0.75, 0.75); sh.show_cavity = True; sh.cavity_type = "BOTH"
sc.render.resolution_x = sc.render.resolution_y = 900; sc.render.image_settings.file_format = "PNG"
for naam_map in sets:
    naam, d = naam_map.split("=")
    for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
    obs = []
    for p in sorted(glob.glob(os.path.join(d, "*.stl"))):
        bpy.ops.wm.stl_import(filepath=p); obs.append(bpy.context.selected_objects[0])
    lo = Vector((min(min((o.matrix_world @ Vector(c))[i] for c in o.bound_box) for o in obs) for i in range(3)))
    hi = Vector((max(max((o.matrix_world @ Vector(c))[i] for c in o.bound_box) for o in obs) for i in range(3)))
    h = hi.z - lo.z; doel = Vector(((lo.x + hi.x) / 2, (lo.y + hi.y) / 2, hi.z - 0.17 * h))
    cd = bpy.data.cameras.new("c"); cd.type = "ORTHO"; cd.ortho_scale = 0.36 * h
    cam = bpy.data.objects.new("c", cd); sc.collection.objects.link(cam); sc.camera = cam
    for kant, y, hoek in (("voor", -1, 0), ("achter", 1, 180), ("schuin", -1, 35)):
        r = math.radians(hoek); richting = Vector((math.sin(r) * (1 if kant != "achter" else 0), y * math.cos(r) if kant != "achter" else 1, 0.25)).normalized()
        cam.location = doel + richting * 3 * h
        cam.rotation_euler = (doel - cam.location).to_track_quat("-Z", "Y").to_euler()
        sc.render.filepath = os.path.join(uit, f"{naam}-{kant}.png"); bpy.ops.render.render(write_still=True)
    print("[render]", naam, len(obs), "delen, hoogte", round(h, 2), flush=True)
