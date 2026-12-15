"""Start met blender -b --factory-startup --python-exit-code 1 -P proef.py in een schrijfbare map."""
import tempfile
import bpy as b,math as m,os,time
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.render.engine='CYCLES';s.cycles.samples=6;s.cycles.use_denoising=False;s.render.resolution_x=s.render.resolution_y=320;s.render.resolution_percentage=100
s.world=b.data.worlds.new('Studio');s.world.color=(.5,.5,.5)
def mat(c):
 a=b.data.materials.new('mat');a.diffuse_color=(*c,1);return a
def box(p,d,c):
 b.ops.mesh.primitive_cube_add(location=p)
 a=b.context.object;a.dimensions=d;b.ops.object.transform_apply(location=False,rotation=False,scale=True);a.data.materials.append(mat(c))
 v=a.modifiers.new('edge','BEVEL');v.width=.018;v.segments=3;return a
box((0,0,-.08),(50,50,.16),(.57,.59,.63))
box((0,0,1.42),(1.72,1.18,2.84),(.97,.94,.87))
label=box((0,-.594,1.41),(1.66,.018,2.28),(.9,.2,.1))
def txt(z,size):
 b.ops.object.text_add(location=(0,-.615,z),rotation=(m.pi/2,0,0));a=b.context.object;a.data.align_x='CENTER';a.data.size=size;a.data.materials.append(mat((1,1,1)));return a.data
txt(2.07,.26).body='D O R T U S'
txt(.54,.12).body='BLEND    /    100 g'
name=txt(1.19,.32)
b.ops.object.light_add(type='AREA',location=(-3,-4,6));l=b.context.object;l.data.energy=480;l.data.shape='DISK';l.data.size=4
b.ops.object.camera_add();s.camera=c=b.context.object;c.data.type='ORTHO';c.data.ortho_scale=4.1
s.cycles.samples=20
s.cycles.seed=77
from pathlib import Path
root=Path(tempfile.mkdtemp(prefix="catalogus-",dir=os.getcwd()))
os.chdir(root)
print("Resultaten",root)
for d in ['full','patch','base']:Path(d).mkdir(exist_ok=True)
def render(folder,n,col,i):
 a=[-.62,0,.62][i]
 name.body=n;label.data.materials[0].diffuse_color=(*col,1)
 c.location=(6*m.sin(a),-6*m.cos(a),3.1);c.rotation_euler=(Vector((0,0,1.44))-c.location).to_track_quat('-Z','Y').to_euler()
 s.render.filepath=os.path.abspath(f'{folder}/{n}{i}.png');b.ops.render.render(write_still=True)
v1={'LIME':(.04,.31,.16),'BERRY':(.45,.02,.1),'CITRUS':(.66,.16,.01)}
v2=dict(v1,BERRY=(.24,.025,.3))
for folder,data in [('base',v1),('full',v2),('patch',{n:col for n,col in v2.items() if col!=v1[n]})]:
 t=time.time()
 for n,col in data.items():
  for i in range(3):render(folder,n,col,i)
 print('TIMING',folder,round(time.time()-t,2),flush=True)
def pixels(p):
 im=b.data.images.load(str(p))
 result=im.pixels[:]
 b.data.images.remove(im)
 return result
for p in (root/'full').glob('*.png'):
 alt=root/'patch'/p.name
 if not alt.exists():alt=root/'base'/p.name
 assert pixels(p)==pixels(alt),p
assert len(list((root/'full').glob('*.png')))==9
print("Alle negen beelden komen overeen.")
