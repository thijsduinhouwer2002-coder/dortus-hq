import bpy,os,math
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
s.render.engine='CYCLES';s.cycles.samples=4;s.cycles.max_bounces=2;s.cycles.use_denoising=True
s.render.resolution_percentage=100;s.render.resolution_x=560;s.render.resolution_y=480
s.world=bpy.data.worlds.new('W');s.world.color=(.12,.13,.15)
camera=bpy.data.cameras.new('C');camera.type='ORTHO';camera.ortho_scale=102
s.camera=bpy.data.objects.new('C',camera);s.collection.objects.link(s.camera)
for pos,strength in [((80,100,100),3),((-100,0,45),1.5)]:
 d=bpy.data.lights.new('sun','SUN');d.energy=strength;d.angle=.25
 o=bpy.data.objects.new('sun',d);s.collection.objects.link(o);o.rotation_euler=(-Vector(pos)).to_track_quat('-Z','Y').to_euler()
for k in 'DEFG':
 obs=[]
 for n in ('torso','head'):
  p=os.path.abspath(k+'/Body_'+n+'.stl')
  if os.path.isfile(p):
   bpy.ops.wm.stl_import(filepath=p);obs.append(bpy.context.object)
 top=max(v[2] for o in obs for v in o.bound_box)
 target=Vector((0,0,top-41));cam=s.camera;cam.location=target+Vector((47,160,29));cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler()
 s.render.filepath=os.path.abspath(k+'-check.png');bpy.ops.render.render(write_still=True)
 for o in obs:bpy.data.objects.remove(o,do_unlink=True)
