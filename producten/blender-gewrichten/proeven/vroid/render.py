import bpy, sys, math
from mathutils import Vector
blend, uit = sys.argv[1], sys.argv[2]
bpy.ops.wm.open_mainfile(filepath=blend)
sc = bpy.context.scene
sc.render.engine = "BLENDER_WORKBENCH"
sc.display.shading.light = "STUDIO"; sc.display.shading.color_type = "RANDOM"
sc.render.resolution_x, sc.render.resolution_y = 1200, 1200
vis = [o for o in sc.objects if o.type == "MESH" and o.visible_get()]
for o in sc.objects:
    if o.type=="MESH" and not o.visible_get(): o.hide_render=True
    if o.name in ("Body",): o.hide_render=True
for o in sc.objects:
    if o.type=="ARMATURE": o.hide_render=True
lo = Vector((min((o.matrix_world@Vector(c)).x for o in vis for c in o.bound_box), min((o.matrix_world@Vector(c)).y for o in vis for c in o.bound_box), min((o.matrix_world@Vector(c)).z for o in vis for c in o.bound_box)))
hi = Vector((max((o.matrix_world@Vector(c)).x for o in vis for c in o.bound_box), max((o.matrix_world@Vector(c)).y for o in vis for c in o.bound_box), max((o.matrix_world@Vector(c)).z for o in vis for c in o.bound_box)))
mid=(lo+hi)/2
import os
ex=float(os.environ.get("CJ_UIT","0"))
if ex:
    for o in vis:
        c=sum((o.matrix_world@Vector(b) for b in o.bound_box), Vector())/8
        o.location += (c-mid)*ex
    bpy.context.view_layer.update()
    lo = Vector((min((o.matrix_world@Vector(c)).x for o in vis for c in o.bound_box), min((o.matrix_world@Vector(c)).y for o in vis for c in o.bound_box), min((o.matrix_world@Vector(c)).z for o in vis for c in o.bound_box)))
    hi = Vector((max((o.matrix_world@Vector(c)).x for o in vis for c in o.bound_box), max((o.matrix_world@Vector(c)).y for o in vis for c in o.bound_box), max((o.matrix_world@Vector(c)).z for o in vis for c in o.bound_box)))
    mid=(lo+hi)/2
size=max(hi-lo)
cam=bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera=cam
cam.data.type="ORTHO"; cam.data.ortho_scale=size*1.1; cam.data.clip_end=10000
cam.location=mid+Vector((0,size*3,0)); cam.rotation_euler=(math.radians(90),0,math.radians(180))
print("OBJECTEN", [o.name for o in vis])
sc.render.filepath=uit; bpy.ops.render.render(write_still=True)
