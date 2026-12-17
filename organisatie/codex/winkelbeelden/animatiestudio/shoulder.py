import bpy,os,math
from mathutils import Vector,Matrix
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
s.render.engine='CYCLES';s.cycles.samples=int(os.getenv('SAMPLES',5));s.cycles.max_bounces=3;s.cycles.use_denoising=True
s.render.resolution_percentage=int(os.getenv('SIZE',40));s.render.resolution_x=1440;s.render.resolution_y=900
s.world=bpy.data.worlds.new('W');s.world.color=(.10,.13,.20)
s.view_settings.look='AgX - Medium High Contrast'
def paint(m,c,metal=.12):
 if not m:m=bpy.data.materials.new('Studio')
 m.use_nodes=True
 p=m.node_tree.nodes.get('Principled BSDF')
 p.inputs['Base Color'].default_value=tuple((x/255)**2.2 for x in bytes.fromhex(c))+(1,)
 p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=.32
 return m
with bpy.data.libraries.load(os.path.abspath('robot.blend')) as (a,b):b.objects=[n for n in a.objects if n.startswith('hero_')]
colors={'toy_wit':'fff3dc','toy_blauw':'1859c7','toy_oranje':'ff6714','toy_metaal':'879abc','toy_led':'68fff6','toy_donker':'233453','toy_vizier':'101e33'}
for o in b.objects:
 s.collection.objects.link(o)
 o.data.shade_smooth();o.data.set_sharp_from_angle(angle=.64)
 for i,m in enumerate(o.data.materials):
  if not m:o.data.materials[i]=paint(None,'ff8b16')
  elif 'Click Joints' in m.name:o.data.materials[i]=paint(None,'183559')
  elif m.name in colors:paint(m,colors[m.name])
 if 'body' in o.name:
  me=o.data;me.materials.append(paint(None,'ff9816'));gold=len(me.materials)-1
  for p in me.polygons:
   x,y,z=p.center
   if z>130:p.material_index=gold if x>26 and z<178 else 4
 if 'left' in o.name and 'arm' in o.name:
  c=Vector((38,-4,168));o.matrix_world=Matrix.Translation(c+Vector((24,0,0)))@Matrix.Rotation(math.radians(36),4,'Z')@Matrix.Rotation(math.radians(56),4,'X')@Matrix.Translation(-c)
def point(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
for pos,power,size,col in [((-90,-150,305),1.1e6,170,(1,.79,.60)),((190,-135,190),6e5,130,(.60,.8,1)),((70,90,267),1.4e6,90,(1,.55,.23))]:
 d=bpy.data.lights.new('softbox','AREA');d.energy=power;d.size=size;d.color=col
 o=bpy.data.objects.new('light',d);s.collection.objects.link(o);o.location=pos;point(o,(30,0,165))
bpy.ops.mesh.primitive_plane_add(size=2000,location=(0,145,150),rotation=(math.pi/2,0,0))
bpy.context.object.data.materials.append(paint(None,'203047',0))
d=bpy.data.cameras.new('C');d.lens=85;d.clip_end=1600
cam=bpy.data.objects.new('C',d);s.collection.objects.link(cam);s.camera=cam
target=Vector((20,0,176));cam.location=target+Vector((40,-450,66));point(cam,target)
s.render.filepath=os.path.abspath('shoulder.png');bpy.ops.render.render(write_still=True)
