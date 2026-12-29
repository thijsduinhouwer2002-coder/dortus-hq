"""hoofdbeeld 2400x1200: heel -> delen met gewrichten -> houding. blender -b k40_bak.blend -P hero.py -- uit pct spp"""
import sys,time; sys.path.insert(0,'/tmp/w/scr'); UIT_,PCT_,SPP_=sys.argv[-3:]
s=open('/tmp/w/scr/held.py').read().split("exec(open(")[0].replace("v,beeld,pct,spp=sys.argv[-4:]","v='k40'"); exec(s)
with bpy.data.libraries.load('/tmp/w/figs/k40h_bak.blend') as (a,b): b.objects=['Heel']
HEEL=b.objects[0]; S.collection.objects.link(HEEL)
STOF=mk('stofresten',(.02,.012,.012),1)
for k_,o_ in D.items():
    gi=[i for i,m in enumerate(o_.data.materials) if m and m.name=='scharnier']; o_.data.materials.append(STOF); st=len(o_.data.materials)-1
    for f_ in o_.data.polygons:
        if f_.material_index in gi:
            m_=f_.center
            goed=any((m_-Vector(D[q]['cj_scharnier_punt'])).length<(17 if 'shin' in q else 9.5) and ('shin' in q or max((o_.data.vertices[i_].co-Vector(D[q]['cj_scharnier_punt'])).length for i_ in f_.vertices)<11) for q in D if 'cj_scharnier_punt' in D[q]) or (m_-Vector(D['head']['cj_centrum'])).length<24
            if not goed or (k_=='body' and m_.y>19): f_.material_index=st
for m__,k__ in((STOF,(.03,.012,.012)),):
    b__=m__.node_tree.nodes['Principled BSDF']; b__.inputs['Base Color'].default_value=(*k__,1); b__.inputs['Specular IOR Level'].default_value=0; b__.inputs['Roughness'].default_value=1
groen((0,.36,.07),.55); KL.inputs['Specular IOR Level'].default_value=.2
Rz=lambda g:Matrix.Rotation(R(g),4,'Z'); Tr=lambda x,y,z:Matrix.Translation((x,y,z))
X=(-296,0,296)
DONK=mk('donkerlid',(.035,.018,.018),.8)
DONK.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.03,.012,.012,1); DONK.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=0
for m__ in(STOF,DONK):
    nt=m__.node_tree; no=nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=.35; no.inputs['Detail'].default_value=6; tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],no.inputs['Vector'])
    ra=nt.nodes.new('ShaderNodeValToRGB'); ra.color_ramp.elements[0].position=.35; ra.color_ramp.elements[1].position=.7; ra.color_ramp.elements[0].color=(.004,.002,.002,1); ra.color_ramp.elements[1].color=(.022,.009,.009,1)
    nt.links.new(no.outputs[0],ra.inputs[0]); nt.links.new(ra.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color'])
def kopie(M,E,donker=False):
    for k,o in D.items():
        q=o.copy()
        if donker:
            q.data=o.data.copy()
            for i,m in enumerate(q.data.materials):
                if m and m.name=='scharnier': q.data.materials[i]=DONK
        S.collection.objects.link(q); q.hide_render=False; q.matrix_world=E@M.get(k,Matrix())
HEEL.hide_render=False; HEEL.matrix_world=Tr(X[0],0,0)@Rz(14)
u=.8
U=dict(zip(('head','left forearm','right forearm','left shin','right shin'),((0,0,13),(17,0,-13),(-17,0,-13),(9,0,-26),(-9,0,-26))))
kopie({k:Tr(*(Vector(w)*u)) for k,w in U.items()},Tr(X[1],0,26*u)@Rz(0))
import os
HK,LE,RE,RK,LK,DR=[float(x) for x in os.environ.get('POSE','-24,95,45,80,0,25').split(',')]
P3={'head':bol('head',(0,0,0),HK),'left forearm':sch('left forearm',LE),'right forearm':sch('right forearm',RE),'right shin':sch('right shin',RK),'left shin':sch('left shin',LK)}
kopie(P3,Tr(X[2],0,0)@Rz(DR),True)
for o in D.values(): o.hide_render=True
# decor: rustige donkerblauwe studio
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.03,.045,.07,1); w.node_tree.nodes['Background'].inputs[1].default_value=.8
import bmesh
vl=mk('studio',(.022,.036,.062),.6); me=bpy.data.meshes.new('b'); bm=bmesh.new(); pr=[(-1600,-8),(500,-8)]+[(500+260*math.sin(R(a)),252-260*math.cos(R(a))) for a in range(6,91,6)]+[(760,2600)]
r=[[bm.verts.new((x,y,z)) for x in(-4000,4000)] for y,z in pr]
for p,q in zip(r,r[1:]): bm.faces.new((p[0],p[1],q[1],q[0])).smooth=True
bm.to_mesh(me); bo=bpy.data.objects.new('b',me); S.collection.objects.link(bo); me.materials.append(vl)
sok=mk('sok',(.03,.035,.045),.35,.6); ring=mk('ring',(1,.45,.12),em=5); ringg=mk('ringg',(.05,1,.45),em=4)
for i,x in enumerate(X):
    a=cil(-4,100,8,sok,1.5); a.location.x=x
    a=cil(-6.5,103,2.6,ringg if i==1 else ring); a.location.x=x
for x in X:
    C=(x,0,160)
    lamp((x-240,-480,470),C,170,4.2e6,(1,.93,.85)); lamp((x+230,-300,150),C,200,1.0e6,(.6,.8,1),400)
    lamp((x+150,330,420),C,120,4e6,(1,.62,.35),300); lamp((x-150,330,380),C,120,4e6,(.4,.75,1),300)
lamp((0,300,900),(0,760,420),500,1.1e7,(.25,.6,1),1800)
c=camera(80); kijk(c,(0,0,172),1440,0,2)
instel(int(PCT_),int(SPP_)); S.render.resolution_x,S.render.resolution_y=2400,1200
if os.environ.get('DICHT'):
    S.render.resolution_x=S.render.resolution_y=640
    h=26*u; K=Vector(D['left shin']['cj_scharnier_punt']); N=Vector(D['head']['cj_centrum'])
    for naam,p,az,hg,af in(('nek',N+Vector((0,0,h+15)),-20,6,300),('knie',K+Vector((4,0,h-13)),62,8,230),('knie2',K+Vector((4,0,h-13)),25,10,230)):
        kijk(c,p,af,az,hg); lamp(c.location+Vector((0,0,60)),p,60,1.5e5,(1,1,1)); S.render.filepath=UIT_+naam+'.png'; bpy.ops.render.render(write_still=True)
    sys.exit()
S.render.filepath=UIT_; t=time.time(); bpy.ops.render.render(write_still=True); print('KLAAR',time.time()-t)
