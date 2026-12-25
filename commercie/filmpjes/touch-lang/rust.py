import bpy,sys,math
sys.path.insert(0,'/tmp/film');import licht
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
for v,x in(('26',-.78),('33',.78)):
    old=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=f'/tmp/film/figs/v{v}.glb');[setattr(o.location,'x',x) for o in bpy.data.objects if o not in old and o.type=='ARMATURE']
for m in list(bpy.data.objects):
    if m.name.startswith('Icosphere'): bpy.data.objects.remove(m)
licht.scene(0,10,1920,1080,threads=4);s=bpy.context.scene;s.render.film_transparent=True;s.cycles.max_bounces=2;s.cycles.transparent_max_bounces=8
fl=bpy.data.materials['vloer'];[o for o in bpy.data.objects if o.type=='MESH' and fl.name in o.data.materials][0].is_shadow_catcher=True
for l in bpy.data.objects:
    if l.type=='LIGHT': l.rotation_euler.rotate_axis('X',0);
r=bpy.data.objects.new('r',None);s.collection.objects.link(r)
for l in list(bpy.data.objects):
    if l.type=='LIGHT': l.parent=r
r.rotation_euler.z=math.pi
licht.cam((0,0,1.05),90,4,5.4);s.render.filepath='/tmp/film/rust.png';s.render.image_settings.color_mode='RGBA';bpy.ops.render.render(write_still=True)
