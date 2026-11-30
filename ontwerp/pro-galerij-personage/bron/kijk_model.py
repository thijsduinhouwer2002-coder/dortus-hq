# Snelle kijkrender van het Quaternius-personage (CC0) om te zien of het detail genoeg is.
# blender -b --factory-startup --python kijk_model.py -- <gltf> <uit.png>
import bpy, sys, math, mathutils
a = sys.argv[sys.argv.index("--")+1:]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=a[0])
meshes = [o for o in bpy.context.scene.objects if o.type == 'MESH']
pts = [o.matrix_world @ mathutils.Vector(c) for o in meshes for c in o.bound_box]
lo = mathutils.Vector([min(p[i] for p in pts) for i in range(3)]); hi = mathutils.Vector([max(p[i] for p in pts) for i in range(3)])
mid = (lo+hi)/2; h = hi.z-lo.z
print("MAAT", [round(x,3) for x in (hi-lo)], "meshes", [o.name for o in meshes], "tris", sum(len(o.data.polygons) for o in meshes))
sc = bpy.context.scene
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.lens = 60
d = h*2.6; ang = math.radians(-25)
cam.location = mid + mathutils.Vector((math.sin(ang)*d, -math.cos(ang)*d, h*0.08))
cam.rotation_euler = (mid - cam.location).to_track_quat('-Z','Y').to_euler()
for n,(x,y,z,e) in {"key":(-2,-3,3,900),"rim":(2,2,3,700),"fill":(3,-2,1,250)}.items():
    L = bpy.data.objects.new(n, bpy.data.lights.new(n,'AREA')); L.data.energy = e*h*h; L.data.size = h
    L.location = mid + mathutils.Vector((x,y,z))*h; L.rotation_euler = (mid-L.location).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(L)
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (0.02,0.015,0.04,1)
sc.render.engine = 'CYCLES'; sc.cycles.samples = 32; sc.cycles.device = 'CPU'
sc.render.resolution_x, sc.render.resolution_y = 900, 1200
sc.render.filepath = a[1]; bpy.ops.render.render(write_still=True)
