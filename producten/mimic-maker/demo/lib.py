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
import bmesh
def _mk(n,parts):
    me=bpy.data.meshes.new(n); bm=bmesh.new()
    for p in parts:
        k=p[0]
        if k=='box': bmesh.ops.create_cube(bm,size=1,matrix=Matrix.Translation(p[2])@Matrix.Diagonal((*p[1],1)))
        if k=='cyl': bmesh.ops.create_cone(bm,cap_ends=p[4] if len(p)>4 else True,segments=32,radius1=p[1][0],radius2=p[1][1],depth=p[1][2],matrix=Matrix.Translation(p[2])@(Matrix.Rotation(p[3],4,'Y') if len(p)>3 else Matrix()))
        if k=='tor':
            R,r,c=p[1],p[2],p[3]; N,M=28,10
            v=[[bm.verts.new((c[0]+(R+r*math.cos(b))*math.cos(a),c[1]+r*math.sin(b),c[2]+(R+r*math.cos(b))*math.sin(a))) for b in np.arange(M)*2*math.pi/M] for a in np.arange(N)*2*math.pi/N]
            for i in range(N):
                for j in range(M): bm.faces.new((v[i][j],v[i][(j+1)%M],v[(i+1)%N][(j+1)%M],v[(i+1)%N][j]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    o=bpy.data.objects.new(n,me); bpy.context.scene.collection.objects.link(o); m=bpy.data.materials.get('hout') or bpy.data.materials.new('hout'); m.use_nodes=True; m.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.45,.28,.14,1); me.materials.append(m); return o
def legs(w,d,h,t): return [('box',(t,t,h),(x*(w/2-t),y*(d/2-t),h/2)) for x in (-1,1) for y in (-1,1)]
def _mok():
    o=_mk('mok',[('cyl',(.4,.4,.9),(0,0,.45))]); bm=bmesh.new(); bm.from_mesh(o.data)
    bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.normal.z>.9],context='FACES'); bm.to_mesh(o.data); bm.free()
    s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.05; h=_mk('oor',[('tor',.24,.055,(.52,0,.45))]); return [o,h]
def _tekst():
    bpy.ops.object.text_add(); t=bpy.context.object; t.data.body='MAGIC'; t.data.extrude=.12; t.rotation_euler.x=math.pi/2; bpy.context.view_layer.update(); return [t]
S={'s_tafel':lambda:[_mk('t',[('box',(1.6,.8,.05),(0,0,.73))]+legs(1.6,.8,.71,.06))],
'x_kruk':lambda:[_mk('t',[('box',(.42,.42,.05),(0,0,.62))]+legs(.42,.42,.6,.05))],
'x_kast':lambda:[_mk('t',[('box',(.04,.3,1.8),(-.43,0,.9)),('box',(.04,.3,1.8),(.43,0,.9)),('box',(.86,.02,1.8),(0,.14,.9))]+[('box',(.84,.28,.03),(0,0,z)) for z in (.03,.45,.9,1.35,1.78)])],
'x_mok':_mok,
'x_theepot':lambda:[_mk('t',[('cyl',(.35,.45,.5),(0,0,.25)),('cyl',(.45,.2,.3),(0,0,.65)),('cyl',(.06,.06,.12),(0,0,.86)),('tor',.24,.05,(.55,0,.42)),('cyl',(.09,.05,.6),(-.62,0,.45),-.7)])],
'x_jas':lambda:[_mk('t',[('cyl',(.36,.3,1.0),(0,0,.6)),('cyl',(.09,.11,.85),(-.47,0,.62),.12),('cyl',(.09,.11,.85),(.47,0,.62),-.12),('box',(.5,.2,.16),(0,0,1.02)),('box',(1.0,.18,.14),(0,0,1.0))])],
'x_tekst':_tekst,
'x_doos':lambda:[_mk('t',[('box',(1,.8,.03),(0,0,.015)),('box',(1,.03,.7),(0,-.385,.35)),('box',(1,.03,.7),(0,.385,.35)),('box',(.03,.8,.7),(-.485,0,.35)),('box',(.03,.8,.7),(.485,0,.35))])],
'x_blokken':lambda:[_mk('t',[('box',(.5,.5,.5),(0,0,.25)),('box',(.4,.4,.4),(.7,.1,.2)),('box',(.3,.3,.3),(-.6,0,.15)),('box',(.3,.3,.3),(0,0,.7))])]}
S['x_tafel']=S.pop('s_tafel')
_load=load
def load(n):
    if n in S:
        r=S[n](); bpy.context.view_layer.update(); return r
    return _load(n)
