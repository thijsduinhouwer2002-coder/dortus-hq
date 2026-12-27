"""film.py <kwal> <frames of a-b[:stap]> <uitmap>   kwal: proef|klein|groot"""
import bpy,sys,os,random
sys.path.insert(0,'/home/user/w/src')
from math import *
from mathutils import Matrix as M,Vector as V,Quaternion as Q
import held
kwal,reeks,uit=sys.argv[1:4]
FPS=30
# ---------- tijdlijn (s) ----------
T_UI=(3.0,3.3); T_KNAL=3.3; T_DICHT=7.0; T_POSE=8.3; T_SLAG=9.2; T_EIND=10.2; EIND=12.5
def kl(x): return max(0.,min(1.,x))
def glad(x): x=kl(x);return x*x*x*(x*(6*x-15)+10)
def uitexpo(x): x=kl(x);return 1-(1-x)**4
def veer(x,z=.42,w=11): 
    return 0. if x<=0 else 1-exp(-z*w*x)*(cos(w*sqrt(1-z*z)*x)+z/sqrt(1-z*z)*sin(w*sqrt(1-z*z)*x))
def lerp(a,b,t): return a+(b-a)*t
# ---------- figuur ----------
bpy.ops.wm.open_mainfile(filepath='/home/user/w/mod/s3-d.blend')
S=bpy.context.scene
D={}
for o in S.objects:
    if o.type=='MESH' and o.get('cj_figuur')=='Samurai' and o.visible_get():
        D[o.name.replace('Samurai ','')]=o
data={}
for n,o in D.items():
    o.delta_location=(0,0,0);o.delta_rotation_euler=(0,0,0);o.delta_rotation_quaternion=(1,0,0,0)
bpy.context.view_layer.update()
for n,o in D.items():
    me=o.data.copy();me.transform(o.matrix_world);me.update()
    k=o.get('cj_soort');naam=o.get('cj_naam')
    data[n]=dict(me=me,soort=k,naam=naam,c=V(o['cj_centrum']) if 'cj_centrum' in o else None,as_=V(o['cj_as']).normalized(),
        ha=V(o['cj_scharnier_as']).normalized() if 'cj_scharnier_as' in o else None,hp=V(o['cj_scharnier_punt']) if 'cj_scharnier_punt' in o else None)
for o in list(S.objects): bpy.data.objects.remove(o)
OUDER={'head':'body','left upper arm':'body','right upper arm':'body','left thigh':'body','right thigh':'body',
 'left forearm':'left upper arm','right forearm':'right upper arm','left shin':'left thigh','right shin':'right thigh','body':None}
ORDE=['body','head','left upper arm','right upper arm','left thigh','right thigh','left forearm','right forearm','left shin','right shin']
root=bpy.data.objects.new('root',None);S.collection.objects.link(root)
ob={}
for n in ORDE:
    me=data[n]['me'];o=bpy.data.objects.new(n,me);S.collection.objects.link(o);o.parent=root;o.rotation_mode='QUATERNION';ob[n]=o
# ---------- materialen ----------
def mat(naam,kleur,metal,rough,coat=0,emis=0,vlek=.06,bump=0):
    m=bpy.data.materials.new('F_'+naam);nt=m.node_tree;b=nt.nodes['Principled BSDF']
    col=held.FL.srgb(kleur)
    b.inputs['Base Color'].default_value=col;b.inputs['Metallic'].default_value=metal;b.inputs['Roughness'].default_value=rough
    b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.08
    if emis: b.inputs['Emission Color'].default_value=col;b.inputs['Emission Strength'].default_value=emis
    elif False:
        tc=nt.nodes.new('ShaderNodeTexCoord');no=nt.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=.09;no.inputs['Detail'].default_value=6
        mr=nt.nodes.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=.3;mr.inputs['From Max'].default_value=.7
        mr.inputs['To Min'].default_value=rough-vlek;mr.inputs['To Max'].default_value=rough+vlek
        nt.links.new(tc.outputs['Object'],no.inputs['Vector']);nt.links.new(no.outputs['Fac'],mr.inputs['Value']);nt.links.new(mr.outputs['Result'],b.inputs['Roughness'])
    if bump:
        tc=nt.nodes.new('ShaderNodeTexCoord');no=nt.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=1.6;no.inputs['Detail'].default_value=3
        bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=bump;bu.inputs['Distance'].default_value=.12
        nt.links.new(tc.outputs['Object'],no.inputs['Vector']);nt.links.new(no.outputs['Fac'],bu.inputs['Height']);nt.links.new(bu.outputs['Normal'],b.inputs['Normal'])
    return m
F={'ivoor':mat('ivoor','E9E2D2',0,.32,.6),'rood':mat('rood','A3101F',.15,.26,1),'goud':mat('goud','E0A02E',1,.24),
 'staal':mat('staal','8A9099',1,.34),'donker':mat('donker','1D2026',.75,.36,.2),'vizier':mat('vizier','07080B',0,.08,1),
 'led':mat('led','37E6FF',0,.3,emis=7),'kling':mat('kling','E6EAF0',.75,.27,vlek=.04),'voeg':mat('voeg','FF4A1C',0,.38,.25)}
nt=F['voeg'].node_tree;VAL=nt.nodes.new('ShaderNodeValue');at=nt.nodes.new('ShaderNodeAttribute');at.attribute_name='eigen';mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA'
mx.inputs[6].default_value=held.FL.srgb('FF4A1C');nt.links.new(at.outputs['Color'],mx.inputs[7]);nt.links.new(mx.outputs[2],nt.nodes['Principled BSDF'].inputs['Base Color']);MENG=mx.inputs[0]
for sock,a_,b_ in(('Metallic',0,0),('Roughness',.38,.62),('Specular IOR Level',.5,.25),('Coat Weight',0,0)):   # na het samenvoegen mat donker, spiegelt de lampen niet
    q=nt.nodes.new('ShaderNodeMapRange');q.inputs['To Min'].default_value=a_;q.inputs['To Max'].default_value=b_;nt.links.new(VAL.outputs[0],q.inputs['Value']);nt.links.new(q.outputs['Result'],nt.nodes['Principled BSDF'].inputs[sock])
nt.links.new(VAL.outputs[0],MENG);MENG=VAL.outputs[0]
def zetmat(me):
    idx=[]
    namen=[m.name if m else '' for m in me.materials]
    keys=list(F)
    voor={i:(keys.index(n[4:].split('.')[0]) if n.startswith('toy_') else keys.index('voeg')) for i,n in enumerate(namen)}
    new=[voor.get(p.material_index,keys.index('voeg')) for p in me.polygons]
    me.materials.clear()
    for k in keys: me.materials.append(F[k])
    me.polygons.foreach_set('material_index',new)
# de add-on kleurt na het knippen vlakken groen (passing). Buitenhuid krijgt de eigen kleur terug, nieuwe vlakken (gewricht) worden oranje.
from mathutils.bvhtree import BVHTree
with bpy.data.libraries.load('/home/user/w/mod/s3.blend') as (src,dst): dst.objects=['Samurai']
huid=dst.objects[0].data;huid.calc_loop_triangles();LT=[(tuple(l.vertices),l.polygon_index) for l in huid.loop_triangles];hb=BVHTree.FromPolygons([v.co for v in huid.vertices],[a for a,_ in LT])
hpm=[p.material_index for p in huid.polygons];hm=[hpm[b] for _,b in LT];keys=list(F)
def huidkleur(me):
    new=[];kl=[]
    me.calc_loop_triangles();gr={}
    for l in me.loop_triangles:
        if l.area>gr.get(l.polygon_index,(-1,))[0]: a_=[me.vertices[i].co for i in l.vertices];gr[l.polygon_index]=(l.area,(a_[0]+a_[1]+a_[2])/3)
    for p in me.polygons:
        loc,nor,i,d=hb.find_nearest(gr[p.index][1])
        new.append(hm[i] if d<.06 else keys.index('voeg'))
        k='donker'
        kl.append(held.FL.srgb({'ivoor':'E9E2D2','donker':'0B0C0F'}.get(k,'0B0C0F')))
    me.materials.clear()
    for k in keys: me.materials.append(F[k])
    me.polygons.foreach_set('material_index',new)
    at=me.attributes.new('eigen','FLOAT_COLOR','FACE');at.data.foreach_set('color',[c for x in kl for c in x])
for n,o in ob.items():
    huidkleur(o.data)
    bpy.context.view_layer.objects.active=o;o.select_set(True)
    bpy.ops.object.shade_smooth_by_angle(angle=radians(32));o.select_set(False)
heel=bpy.data.objects.new('heel',huid);S.collection.objects.link(heel);heel.parent=root;heel.rotation_mode='QUATERNION'
huid.materials.clear();
for k in keys: huid.materials.append(F[k])
huid.polygons.foreach_set('material_index',hpm)
smooth_=bpy.context.view_layer.objects;smooth_.active=heel;heel.select_set(True);bpy.ops.object.shade_smooth_by_angle(angle=radians(32));heel.select_set(False)
# katana, los model, hoort bij de rechtervuist
p=held.R.punten(220.);bm=held.B2(held.NAMEN)
ha,h2,el=p['r-hand'],p['r-hand-2'],p['r-elbow']
Mh,_=held.lid(el,ha);H=Mh.copy();H.translation=ha
c=H@V((0,0,12.));Z=M.Translation(c)@held.Rz(-15)@held.Rx(4)
bm.buis(Z@V((0,30,0)),Z@V((0,-12,0)),2.7,2.7,'donker',bollen=False)
for y in range(29,9,-4): bm.buis(Z@V((0,y+.7,0)),Z@V((0,y-.7,0)),3.05,3.05,'rood',bollen=False)
bm.buis(Z@V((0,32,0)),Z@V((0,29.4,0)),3.3,3.3,'goud',bollen=False)
bm.buis(Z@V((0,-11,0)),Z@V((0,-13,0)),8,8,'goud',bollen=False)
bm.buis(Z@V((0,-13,0)),Z@V((0,-17,0)),3.6,3.4,'goud',bollen=False)
n=30;on=[];bo=[]
for i in range(n+1):
    t=i/n;y=13+138*t;kr=11*t*t;on.append((y,-3.5+kr+.5*t));bo.append((y,3.5+kr-.5*t))
on[-1]=(155,3+11*1.0)
bm.plaat(on+bo[:-1][::-1],2.0,'kling',Z@held.Rz(-90),.75)
me=bpy.data.meshes.new('katana');bm.bm.to_mesh(me)
for nn in held.NAMEN: me.materials.append(bpy.data.materials.new('toy_'+nn))
zetmat(me);zw=bpy.data.objects.new('katana',me);S.collection.objects.link(zw);zw.parent=root;zw.rotation_mode='QUATERNION'
bpy.context.view_layer.objects.active=zw;zw.select_set(True);bpy.ops.object.shade_smooth_by_angle(angle=radians(28));zw.select_set(False)
if os.environ.get('KAT'): bpy.data.libraries.write('/home/user/w/mod/katana.blend',{zw});sys.exit()
# ---------- houding ----------
TEKEN={}
for n in('left forearm','right forearm','left shin','right shin'):
    d=data[n];pt=d['hp']+d['as_']*30;r=M.Rotation(.5,3,d['ha'])@(pt-d['hp'])
    voor=(r-(pt-d['hp'])).y
    TEKEN[n]=(1 if voor<0 else -1) if 'forearm' in n else (1 if voor>0 else -1)
def draai(c,q): return M.Translation(c)@q.to_matrix().to_4x4()@M.Translation(-c)
GRENS={'head':25,'left upper arm':24,'right upper arm':24,'left thigh':20,'right thigh':20,'left forearm':139,'right forearm':139,'left shin':119,'right shin':119}
def houd(pose,uitst):
    """pose: naam -> graden (scharnier) of [(as,graden)]; uitst: naam -> mm langs de as van het gewricht."""
    W={}
    for n in ORDE:
        d=data[n]
        if n=='body': W[n]=M.Identity(4);continue
        v=pose.get(n);m=M.Identity(4)
        if v:
            if d['soort']=='KOGEL':
                qq=Q()
                for a,g in v:
                    if abs(V(a).dot(d['as_']))<.999: qq=Q(V(a).normalized(),radians(g))@qq
                if degrees(qq.angle)>GRENS[n]+.2: print('BUITEN BEREIK',n,degrees(qq.angle))
                q=Q()
                for a,g in v: q=Q(V(a).normalized(),radians(g))@q
                m=draai(d['c'],q)
            else:
                if not -.01<=v<=GRENS[n]: print('BUITEN BEREIK',n,v)
                m=draai(d['hp'],Q(d['ha'],radians(v*TEKEN[n])))
        e=uitst.get(n,0)
        W[n]=W[OUDER[n]]@M.Translation(d['as_']*e)@m
    return W
def meng(a,b,t):
    r={}
    for n in set(a)|set(b):
        x,y=a.get(n),b.get(n)
        if isinstance(x or y,list):
            aa=x or [(k,0) for k,_ in y];bb=y or [(k,0) for k,_ in x]
            r[n]=[(k,lerp(g,h,t)) for (k,g),(_,h) in zip(aa,bb)]
        else: r[n]=lerp(x or 0,y or 0,t)
    return r
X,Y,Zz=(1,0,0),(0,1,0),(0,0,1)
def pose(kop=(0,0),la=(0,0,0),le=0,ra=(0,0,0),re=0,lh=(0,0),lk=0,rh=(0,0),rk=0):
    # armen: (voor/achter, zij, om lengteas); X-draai negatief = naar voren
    return {'head':[(X,kop[1]),(Zz,kop[0])],
     'left upper arm':[(tuple(data['left upper arm']['as_']),la[2]),(X,la[0]),(Y,la[1])],'left forearm':le,
     'right upper arm':[(tuple(data['right upper arm']['as_']),ra[2]),(X,ra[0]),(Y,ra[1])],'right forearm':re,
     'left thigh':[(X,lh[0]),(Y,lh[1])],'left shin':lk,'right thigh':[(X,rh[0]),(Y,rh[1])],'right shin':rk}
RUST=pose(le=8,re=8)
exec(open('/home/user/w/src/poses.py').read())
VOETEN=[]
import numpy as np
for n in('left shin','right shin'):
    me=ob[n].data;a=np.empty(len(me.vertices)*3);me.vertices.foreach_get('co',a);a=a.reshape(-1,3);VOETEN.append((n,a[a[:,2]<22]))
def laagst(W):
    z=[]
    for n,a in VOETEN:
        m=np.array(W[n]);z.append((a@m[2,:3]+m[2,3]).min())
    return z
# ---------- decor ----------
def smooth(o,g=30):
    bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.shade_smooth_by_angle(angle=radians(g));o.select_set(False)
bv=held.B2(list(F))
def ring(r0,r1,z0,z1,m,rd): bv.schaal_langs(V((0,0,z0)),V((0,0,z1)),0,1,r0,r1,m,rond=rd)
import bmesh
def schijf(r0,r1,z0,z1,m,rd):
    oud=set(bv.bm.verts);bmesh.ops.create_cone(bv.bm,cap_ends=True,segments=128,radius1=r0,radius2=r1,depth=z1-z0)
    nw=[v for v in bv.bm.verts if v not in oud]
    es=list({e for v in nw for e in v.link_edges if e.calc_face_angle(0)>.6})
    bmesh.ops.bevel(bv.bm,geom=es,offset=rd,segments=3,affect='EDGES',profile=.5)
    bv._klaar([v for v in bv.bm.verts if v not in oud],m,M.Translation((0,0,(z0+z1)/2)))
schijf(74,74,-24,-17.5,'donker',1.5);schijf(69,68,-18,-6,'staal',1);schijf(73,71,-7,0,'donker',1.6)
schijf(74.3,74.3,-19.6,-18.4,'goud',.4);schijf(72.9,72.9,-4.4,-3.1,'goud',.4)
for i in range(40):
    a=2*pi*i/40;bv.bol((68.7*cos(a),68.7*sin(a),-12),1.7,'goud')
me=bpy.data.meshes.new('voet');bv.bm.to_mesh(me)
for k in F: me.materials.append(F[k])
voet=bpy.data.objects.new('voet',me);S.collection.objects.link(voet);smooth(voet);voet.rotation_mode='XYZ'
bpy.ops.mesh.primitive_plane_add(size=6000,location=(0,0,-24));vl=bpy.context.object
m=mat('vloer','0D1014',0,.5,vlek=.09);m.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=.22;vl.data.materials.append(m)
nt=m.node_tree;pb=nt.nodes['Principled BSDF'];ou=nt.nodes['Material Output']
g=nt.nodes.new('ShaderNodeNewGeometry');sp=nt.nodes.new('ShaderNodeSeparateXYZ');mr=nt.nodes.new('ShaderNodeMapRange');mr.interpolation_type='SMOOTHERSTEP'
mr.inputs['From Min'].default_value=80;mr.inputs['From Max'].default_value=1000
em=nt.nodes.new('ShaderNodeEmission');em.inputs[0].default_value=(.080,.099,.142,1);mx=nt.nodes.new('ShaderNodeMixShader')
nt.links.new(g.outputs['Position'],sp.inputs[0]);nt.links.new(sp.outputs['Y'],mr.inputs['Value']);nt.links.new(mr.outputs['Result'],mx.inputs[0])
nt.links.new(pb.outputs[0],mx.inputs[1]);nt.links.new(em.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],ou.inputs[0])
bpy.ops.mesh.primitive_plane_add(size=1,location=(0,1100,600),rotation=(pi/2,0,0));aw=bpy.context.object;aw.scale=(5000,3000,1)
m=bpy.data.materials.new('wand');nt=m.node_tree;nt.nodes.clear()
tc=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');gr=nt.nodes.new('ShaderNodeTexGradient');gr.gradient_type='SPHERICAL'
cr=nt.nodes.new('ShaderNodeValToRGB');em=nt.nodes.new('ShaderNodeEmission');ou=nt.nodes.new('ShaderNodeOutputMaterial')
mp.inputs['Scale'].default_value=(3.6,2.1,1);mp.inputs['Location'].default_value=(0,.62,0)
cr.color_ramp.elements[0].color=(.010,.013,.020,1);cr.color_ramp.elements[1].color=(.095,.118,.17,1);cr.color_ramp.interpolation='EASE'
nt.links.new(tc.outputs['Object'],mp.inputs[0]);nt.links.new(mp.outputs[0],gr.inputs[0]);nt.links.new(gr.outputs['Fac'],cr.inputs[0]);nt.links.new(cr.outputs[0],em.inputs[0]);nt.links.new(em.outputs[0],ou.inputs[0])
aw.data.materials.append(m)
w=bpy.data.worlds.new('w');S.world=w;w.node_tree.nodes['Background'].inputs[0].default_value=(.02,.026,.04,1)
def lamp(p,doel,e,sx,sy,kl=(1,1,1)):
    l=bpy.data.lights.new('l','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=e;l.color=kl
    o=bpy.data.objects.new('l',l);S.collection.objects.link(o);o.location=p;o.rotation_euler=(V(doel)-V(p)).to_track_quat('-Z','Y').to_euler();return o
nt=m.node_tree;nt.links.remove(em.inputs[0].links[0])
_g=nt.nodes.new('ShaderNodeNewGeometry');_s=nt.nodes.new('ShaderNodeSeparateXYZ');_m=nt.nodes.new('ShaderNodeMapRange');_m.interpolation_type='SMOOTHSTEP'
_m.inputs['From Min'].default_value=-60;_m.inputs['From Max'].default_value=620;_c=nt.nodes.new('ShaderNodeMix');_c.data_type='RGBA'
_c.inputs[6].default_value=(.080,.099,.142,1);_c.inputs[7].default_value=(.012,.016,.024,1)
nt.links.new(_g.outputs['Position'],_s.inputs[0]);nt.links.new(_s.outputs['Z'],_m.inputs['Value']);nt.links.new(_m.outputs['Result'],_c.inputs[0]);nt.links.new(_c.outputs[2],em.inputs[0])
lamp((330,-480,420),(0,0,130),6.2e6,260,340,(1,.95,.88))
lamp((-430,-300,180),(0,0,120),1.7e6,160,420,(.72,.84,1))
lamp((-330,360,330),(0,0,140),6.5e6,90,420,(.62,.8,1))
lamp((360,330,230),(0,0,120),5.5e6,90,420,(1,.62,.40))
lamp((0,60,640),(0,0,120),2.6e6,300,160)
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam'));S.collection.objects.link(cam);S.camera=cam
cam.data.sensor_fit='VERTICAL';cam.data.sensor_height=36;cam.data.lens=70;cam.data.clip_end=9000;cam.data.clip_start=5
cam.data.dof.use_dof=True;cam.data.dof.aperture_fstop=.028   # mm-schaal
exec(open('/home/user/w/src/regie.py').read())
L=lambda h,d,x,z,f=.05:(0,h,d,(x,0,z),70,f)
CAMS=[(0,L(150,640,0,133)),(3.25,L(140,570,0,136)),(3.29,L(140,570,0,136)),(3.75,L(170,860,0,150)),(5.0,L(180,820,0,150)),(6.9,L(200,780,0,156)),(8.2,L(130,600,0,132)),(8.8,L(170,610,-14,176)),(9.6,L(165,595,-14,176)),(10.5,L(120,640,-6,150)),(12.5,L(115,615,-6,150))]
DRAAI=[(0,38),(3.25,12),(3.29,12),(3.31,6),(6.9,-28),(8.3,0),(9.2,-14),(10.5,-8),(12.5,8)]
# ---------- keyframes ----------
a,b=(reeks.split(':')[0].split('-')+[None])[:2];stap=int(reeks.split(':')[1]) if ':' in reeks else 1
frames=[int(x) for x in reeks.split(',')] if ',' in reeks else list(range(int(a),int(b or a)+1,stap))
def zet(f):
    t=f/FPS
    P,E,rz,bz,camera=regie(t)
    knip=t>=T_KNAL-.05 or TESTP is not None
    if not knip: P={}
    W=houd(P,E if knip else {})
    R0=M.Identity(4)
    for _ in range(4):
        z=laagst({n:R0@W[n] for n in W})
        if E: break
        R0=M.Rotation(-(z[0]-z[1])/46*-1,4,'Y')@R0
    hoog=-min(z)+bz
    root.matrix_world=M.Rotation(rz,4,'Z')@M.Translation((SCHUIF(t),0,hoog))@R0
    heel.hide_render=knip
    for n in ORDE: ob[n].hide_render=not knip
    MENG.default_value=KLEUR(t)
    voet.rotation_euler=(0,0,rz)
    for n in ORDE: ob[n].matrix_basis=W[n]
    zw.matrix_basis=W['right forearm']@M.Translation((0,0,0))
    pos,doel,lens,fst=camera
    cam.location=pos;cam.rotation_euler=(V(doel)-V(pos)).to_track_quat('-Z','Y').to_euler();cam.data.lens=lens
    cam.data.dof.focus_distance=(V(doel)-V(pos)).length-12;cam.data.dof.aperture_fstop=fst
    return z
if os.environ.get('BOTS'):
    def tb(o): return BVHTree.FromPolygons([o.matrix_world@v.co for v in o.data.vertices],[tuple(p.vertices) for p in o.data.polygons])
    for nm in('RUST','KLAAR','HEF','SLAG','HELD'):
        TESTP=globals()[nm];zet(300);bpy.context.view_layer.update();T_={n:tb(o) for n,o in list(ob.items())+[('katana',zw)]}
        k=list(T_);print(nm,[(a,b_,len(T_[a].overlap(T_[b_]))) for i,a in enumerate(k) for b_ in k[i+1:] if T_[a].overlap(T_[b_])])
    TESTP=None
    for f in range(350,440,3):
        zet(f);bpy.context.view_layer.update();T_={n:tb(o) for n,o in list(ob.items())+[('katana',zw)]};k=list(T_)
        r_=[(a,b_,len(T_[a].overlap(T_[b_]))) for i,a in enumerate(k) for b_ in k[i+1:] if (a,b_)!=('right forearm','katana') and T_[a].overlap(T_[b_])]
        if r_: print('BOTS',f,r_)
    print('oranje buiten',{n:sum(1 for p in o.data.polygons if p.material_index==keys.index('voeg')) for n,o in ob.items()});sys.exit()
mb=kwal=='groot'
if mb:
    todo=sorted({g for f in frames for g in(f-1,f,f+1)})
    vq={}
    for g in todo:
        zet(g)
        for o in [heel]+list(ob.values()): o.keyframe_insert('hide_render',frame=g)
        MENG.keyframe_insert('default_value',frame=g);bpy.context.view_layer.update()
        for o in[root,voet,cam,zw]+list(ob.values()):
            if o.rotation_mode=='QUATERNION':
                q=o.rotation_quaternion.copy()
                if o.name in vq and q.dot(vq[o.name])<0:q.negate();o.rotation_quaternion=q
                vq[o.name]=q;o.keyframe_insert('rotation_quaternion',frame=g)
            else:o.keyframe_insert('rotation_euler',frame=g)
            o.keyframe_insert('location',frame=g)
        cam.data.keyframe_insert('lens',frame=g);cam.data.dof.keyframe_insert('focus_distance',frame=g);cam.data.dof.keyframe_insert('aperture_fstop',frame=g)
r=S.render;S.cycles.device='CPU';r.engine='CYCLES';r.fps=FPS
r.resolution_x,r.resolution_y=1920,1080;r.resolution_percentage={'proef':25,'klein':50,'groot':75}[kwal]
S.cycles.samples=int(os.environ.get('SPP',{'proef':16,'klein':20,'groot':12}[kwal]));S.cycles.use_adaptive_sampling=True;S.cycles.adaptive_threshold=.03
S.cycles.use_denoising=True;S.cycles.denoiser='OPENIMAGEDENOISE';S.cycles.max_bounces=3;S.cycles.diffuse_bounces=1;S.cycles.glossy_bounces=3;S.cycles.use_light_tree=False;S.cycles.denoising_prefilter='FAST';S.cycles.denoising_quality='BALANCED';S.cycles.transmission_bounces=0
S.cycles.sample_clamp_indirect=4;S.cycles.sample_clamp_direct=6;S.cycles.caustics_reflective=False;S.cycles.caustics_refractive=False;S.cycles.seed=7
r.use_persistent_data=True;r.use_motion_blur=mb;r.motion_blur_shutter=.45
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=float(os.environ.get('EXPO','0'))
r.image_settings.file_format='JPEG' if kwal=='proef' else 'PNG';r.image_settings.color_mode='RGB';r.image_settings.compression=15
os.makedirs(uit,exist_ok=True)
if os.environ.get('DREAD'): r.threads_mode='FIXED';r.threads=int(os.environ['DREAD'])
for f in frames:
    pad=f"{uit}/{f:04d}"+('.jpg' if kwal=='proef' else '.png')
    if kwal=='groot' and os.path.exists(pad): continue
    S.frame_set(f)
    if not mb: print('voeten',f,[round(x,1) for x in zet(f)])
    r.filepath=pad;bpy.ops.render.render(write_still=True)
