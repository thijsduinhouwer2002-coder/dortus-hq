import sys,types,math,os,glob,time
sys.path.insert(0,'/home/user/dortus-hq/producten/mimic-maker')
import bpy, numpy as np
from mathutils import Vector, Matrix
D=dict(front='-Y',auto_height=True,height=.55,smile=.5,lips=1,mouth_depth=1,teeth='FANGS',tooth_size=1,tooth_count=1,tongue=True,tongue_size=1,eyes=2,eye_size=1,pupil='SLIT',style='FLESH',opening=1,seed=1,detail='MEDIUM')
def opt(**k): return types.SimpleNamespace(**{**D,'detail':os.environ.get('DET',D['detail']),**k})
def find(n):
    for r,_,fs in os.walk('/home/user/m'):
        for f in fs:
            if f in (n+'.gltf',n+'.gltf.glb',n+'.glb'): return os.path.join(r,f)
    raise SystemExit('niet gevonden '+n)
def load(n):
    old=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=n if '/' in n else find(n))
    return [o for o in bpy.data.objects if o not in old and o.type=='MESH']
def reset(): bpy.ops.wm.read_factory_settings(use_empty=True); bpy.context.scene.render.fps=24
def stage(res=(480,480),samples=24):
    sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=samples; sc.cycles.use_denoising=True
    sc.render.resolution_x,sc.render.resolution_y=res; sc.view_settings.view_transform='AgX'
    w=bpy.data.worlds.new('w'); sc.world=w; 
    w.use_nodes=True
    w.node_tree.nodes['Background'].inputs[0].default_value=(.16,.17,.22,1); w.node_tree.nodes['Background'].inputs[1].default_value=1
    def area(loc,e,s,c):
        l=bpy.data.lights.new('l','AREA'); l.energy=e; l.size=s; l.color=c; o=bpy.data.objects.new('l',l); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=(-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    area((-4,-6,6),700,3,(1,.93,.82)); area((5,-3,3),200,4,(.6,.75,1)); area((1,6,5),500,3,(.7,.6,1))
    me=bpy.data.meshes.new('fl'); me.from_pydata([(-200,-200,0),(200,-200,0),(200,200,0),(-200,200,0)],[],[(0,1,2,3)]); f=bpy.data.objects.new('fl',me); sc.collection.objects.link(f)
    mt=bpy.data.materials.new('fl'); mt.use_nodes=True; mt.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.13,.12,.16,1); me.materials.append(mt)
    c=bpy.data.cameras.new('c'); c.lens=55; o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); sc.camera=o; return o
def aim(cam,center,dist,az=-28,el=14):
    a,e=math.radians(az),math.radians(el); d=Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))
    cam.location=Vector(center)+d*dist; cam.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler()
