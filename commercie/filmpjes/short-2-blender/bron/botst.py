"""Painted figure on a desk. usage: bureau.py <outdir> <frames: a-b-step or a,b,c>
0-99: opening (grey one breaks, painted one takes a pose); 100-: closing poses"""
import sys,os,json; sys.path.insert(0,'/tmp/w/scr')
from lib import *
import bmesh
UITM=sys.argv[1]; FR=[int(x) for x in sys.argv[2].split(',')] if '-' not in sys.argv[2] else list(range(*[int(x) for x in sys.argv[2].split('-')]))
os.makedirs(UITM,exist_ok=True); R=math.radians
bpy.ops.wm.open_mainfile(filepath='/tmp/w/figs/O_verf.blend'); S=bpy.context.scene
gez=list(S['gez']); D={o['cj_lid']:o for o in bpy.data.objects if o.name.startswith('Body ')}; G=bpy.data.objects['Body_gesloten']
G.hide_render=True; D['torso']=D.pop('body')
# paint: vertex colours, face from the front picture
vf=mat('verf2',(1,1,1),.42,attr=True); nt=vf.node_tree; n=nt.nodes; b=n['Principled BSDF']; vc=[x for x in n if x.type=='VERTEX_COLOR'][0]
co=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); im=n.new('ShaderNodeTexImage'); im.image=bpy.data.images.load('/tmp/w/figs/O_gezicht.png'); im.extension='EXTEND'
sx=n.new('ShaderNodeSeparateXYZ'); cx=n.new('ShaderNodeCombineXYZ')
def m_(op,a,bv):
    q=n.new('ShaderNodeMath'); q.operation=op; nt.links.new(a,q.inputs[0]); q.inputs[1].default_value=bv; return q.outputs[0]
nt.links.new(co.outputs['Object'],sx.inputs[0]); mx,mz,ma=gez
nt.links.new(m_('ADD',m_('MULTIPLY',sx.outputs[0],-1/ma),mx/ma+.5),cx.inputs[0]); nt.links.new(m_('ADD',m_('MULTIPLY',sx.outputs[2],1/ma),.5-mz/ma),cx.inputs[1])
nt.links.new(cx.outputs[0],im.inputs[0]); at=n.new('ShaderNodeAttribute'); at.attribute_name='gez'; mi=n.new('ShaderNodeMix'); mi.data_type='RGBA'
ml=n.new('ShaderNodeMath'); ml.operation='MULTIPLY'; nt.links.new(at.outputs['Fac'],ml.inputs[0]); nt.links.new(im.outputs['Alpha'],ml.inputs[1])
nt.links.new(ml.outputs[0],mi.inputs[0]); nt.links.new(vc.outputs[0],mi.inputs[6]); nt.links.new(im.outputs[0],mi.inputs[7]); nt.links.new(mi.outputs[2],b.inputs['Base Color'])
for o in D.values():
    o.hide_render=False; o.data.materials.clear(); o.data.materials.append(vf); o.data.polygons.foreach_set('material_index',np.zeros(len(o.data.polygons),int)); o.data.shade_smooth()
# desk and monitor
S,c=scene((.10,.10,.13),(.2,.1,.05),(-150,1000,250),(0,0,150),56); c.data.shift_y=.055; S.view_settings.exposure=.45
for o in list(S.objects):
    if o.type=='MESH' and any(m and m.name=='vloer' for m in o.data.materials): bpy.data.objects.remove(o)
hout=mat('hout',(.36,.19,.09),.38); q=hout.node_tree; w=q.nodes.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value=1; w.inputs['Detail'].default_value=5
mpp=q.nodes.new('ShaderNodeMapping'); mpp.inputs['Scale'].default_value=(.0015,.03,.03); tc=q.nodes.new('ShaderNodeTexCoord'); q.links.new(tc.outputs['Object'],mpp.inputs[0]); q.links.new(mpp.outputs[0],w.inputs['Vector'])
cr=q.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color=(.20,.095,.04,1); cr.color_ramp.elements[1].color=(.50,.28,.14,1); cr.color_ramp.elements[0].position=.3; cr.color_ramp.elements[1].position=.7; q.links.new(w.outputs[0],cr.inputs[0]); q.links.new(cr.outputs[0],q.nodes['Principled BSDF'].inputs['Base Color'])
def doos(x,y,z,dx,dy,dz,m):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z)); o=bpy.context.object; o.scale=(dx,dy,dz); bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); o.data.materials.append(m); return o
doos(0,-450,-15,2400,1900,30,hout); muur=mat('muur',(.30,.36,.46),.9); doos(0,-1420,400,6000,20,3000,muur)
zw=mat('zwart',(.015,.015,.018),.4); X=105; doos(X,-830,330,560,22,330,zw); doos(X,-850,80,50,20,200,zw); doos(X,-850,3,200,150,6,zw)
bpy.ops.mesh.primitive_plane_add(size=1,location=(X,-818,330),rotation=(R(90),0,R(180))); sch=bpy.context.object; sch.scale=(540,304,1)
sm=bpy.data.materials.new('scherm'); sm.use_nodes=True; k=sm.node_tree.nodes; em=k.new('ShaderNodeEmission'); ti=k.new('ShaderNodeTexImage'); ti.image=bpy.data.images.load('/tmp/w/out/scherm.jpg'); sm.node_tree.links.new(ti.outputs[0],em.inputs[0]); em.inputs[1].default_value=.8; sm.node_tree.links.new(em.outputs[0],k['Material Output'].inputs[0]); sch.data.materials.append(sm)
for l in [o for o in S.objects if o.type=='LIGHT']:
    l.data.energy*=1.9; l.location.y*=-1; l.rotation_euler=(Vector((0,0,135))-l.location).to_track_quat('-Z','Y').to_euler()
S.render.resolution_x,S.render.resolution_y=720,1280; S.cycles.samples=int(os.environ.get('SPP','10')); S.cycles.max_bounces=2
S.world.node_tree.nodes['Background'].inputs[0].default_value=(1,.95,.9,1); S.world.node_tree.nodes['Background'].inputs[1].default_value=.35
c.data.dof.use_dof=True; c.data.dof.aperture_fstop=4; c.data.dof.focus_distance=1000
# joints
def om(p,M): return Matrix.Translation(p)@M@Matrix.Translation(-Vector(p))
def sch_(k,g):
    o=D[k]; p=Vector(o['cj_scharnier_punt']); a=Vector(o['cj_scharnier_as']); m=Vector(o['cj_as'])*(1 if k.endswith('shin') else 1)
    lid=sum((Vector(x) for x in o.bound_box),Vector())/8-p
    if (Matrix.Rotation(R(20),4,a)@lid-lid).dot(Vector(o['cj_buigkant']))<0: g=-g
    return om(p,Matrix.Rotation(R(min(g,135)),4,a))
def bol(k,zw,tw,grens):
    """zw: swing (rx,ry,rz) in degrees, tw: twist about the arm or leg itself"""
    o=D[k]; r=Vector(zw); 
    if r.length>grens: r=r*(grens/r.length)
    M=Matrix.Rotation(R(r.length),4,r) if r.length else Matrix()
    return om(Vector(o['cj_centrum']),M@Matrix.Rotation(R(tw),4,Vector(o['cj_as'])))
STAND=dict(hoofd=(0,0,0),hoofdT=0)
for z in('left','right'):
    for q_ in('arm','been'): STAND[q_+z]=(0,0,0); STAND[q_+'T'+z]=0
    STAND['el'+z]=0; STAND['kn'+z]=0
KN={z:np.array([v.co for v in D[z+' shin'].data.vertices])[::40] for z in('left','right')}
def pose(p,draai=0,extra=Matrix()):
    P=dict(STAND); P.update(p); M={'torso':Matrix()}
    M['head']=bol('head',P['hoofd'],P['hoofdT'],20)
    for z in('left','right'):
        M[z+' upper arm']=bol(z+' upper arm',P['arm'+z],P['armT'+z],25); M[z+' forearm']=M[z+' upper arm']@sch_(z+' forearm',P['el'+z])
        M[z+' thigh']=bol(z+' thigh',P['been'+z],P['beenT'+z],20); M[z+' shin']=M[z+' thigh']@sch_(z+' shin',P['kn'+z])
    laag=min(((np.c_[KN[z],np.ones(len(KN[z]))]@np.array(M[z+' shin']).T)[:,2]).min() for z in KN)
    A=extra@Matrix.Rotation(R(draai),4,'Z')@Matrix.Translation((0,0,-laag))
    for k,o in D.items(): o.matrix_world=A@M[k]
def meng(a,b_,u):
    uit={}
    for k in STAND:
        x,y=a.get(k,STAND[k]),b_.get(k,STAND[k]); uit[k]=tuple(i*(1-u)+j*u for i,j in zip(x,y)) if isinstance(x,tuple) else x*(1-u)+y*u
    return uit
exec(open('/tmp/w/scr/houding.py').read())

def boom(k): return BVHTree.FromPolygons([v.co for v in D[k].data.vertices],[p.vertices for p in D[k].data.polygons])
TT={k:boom(k) for k in('torso','head')}; PT={k:np.array([v.co for v in D[k].data.vertices])[::12] for k in('left forearm','right forearm')}
for f in list(range(33,60))+list(range(199,282)):
    zet(f); r=[]
    for k,P in PT.items():
        for t,B in TT.items():
            M=D[t].matrix_world.inverted()@D[k].matrix_world; mx=0
            for c in (np.c_[P,np.ones(len(P))]@np.array(M).T)[:,:3]:
                q,n_,i,d=B.find_nearest(Vector(c),12)
                if q is not None and (Vector(c)-q).dot(n_)<0: mx=max(mx,d)
            if mx>.3: r.append((k,t,round(mx,1)))
    if r: print('F',f,r)
print('KLAAR')
