"""Zet de twee figuren klaar en rekent de standen uit voor stappen-hand1.json (de gewone manier) en stappen-hand2.json (met IK).
blender -b --python maak_hand.py   (nodig: /tmp/film/figs/v26.glb, v33.glb en de opgeloste houding /tmp/film/kt/26_33_handhold_0.blend)"""
import bpy,math,json,re,runpy,sys
from mathutils import Matrix,Quaternion,Vector
W='/tmp/opname/deel1/'
sys.argv=['x','--','.62'];runpy.run_path(W+'basis.py')
U=lambda:bpy.context.view_layer.update()
A,B=[bpy.data.objects['Character'+c] for c in 'AB']
P=lambda o,b:o.matrix_world@o.pose.bones[b].head
def draai(ob,b,g):
    pb=ob.pose.bones[b];r=(ob.matrix_world.to_3x3()@pb.matrix.to_3x3()).to_quaternion()
    pb.rotation_quaternion=pb.rotation_quaternion@(r.inverted()@Quaternion((0,1,0),math.radians(g))@r);U()
# ---------------- deel 1: van voren samen, in de diepte uit elkaar
RUST,MEET=74,46
def doel(ob,s,op):
    h=P(ob,f'J_Bip_{s}_UpperArm');t=P(ob,f'J_Bip_{s}_Middle1')
    return h+Matrix.Rotation(math.radians(-op if s=='L' else op),3,'Y')@(t-h)
gA=RUST-MEET;pA=doel(A,'L',gA)
gB=min((g/4 for g in range(0,240)),key=lambda g:abs(doel(B,'R',g).z-pA.z));pB=doel(B,'R',gB)
d=pA.x-pB.x;b0=[o.location.copy() for o in(A,B)]
A.location.x-=d/2;B.location.x+=d/2;B.location.y+=.13+pA.y-pB.y;U()
hz=pA.z;print('DEEL1',gA,gB,'afstand',B.location.x-A.location.x,'hand',doel(A,'L',gA))
bpy.ops.wm.save_as_mainfile(filepath=W+'basis1.blend')
hand1=doel(A,'L',gA)[:]
A.location,B.location=b0;U()
# ---------------- deel 2: IK
D=json.load(open(W+'doel.json'));eind,start={},{}
nam=[(A,'L'),(B,'R')]
for o,s in nam:
    M=Matrix(D[o.name]['hand']);eind[o.name]=M.translation.copy()
start={'CharacterA':eind['CharacterA']+Vector((-.045,0,-.035)),'CharacterB':eind['CharacterB']+Vector((.075,0,-.03))}
Y=lambda g:Quaternion((0,1,0),math.radians(g))
stap={}
for o,s in nam:
    u,f,h=[o.pose.bones[f'J_Bip_{s}_{x}'] for x in('UpperArm','LowerArm','Hand')]
    e=bpy.data.objects.new('t',None);bpy.context.scene.collection.objects.link(e);e.location=start[o.name]
    c=f.constraints.new('IK');c.target=e;c.chain_count=2;U()
    mu,mf=u.matrix.copy(),f.matrix.copy();f.constraints.remove(c)     # startstand vastleggen zonder IK
    u.matrix=mu;U();f.matrix=mf;U()
    for x in(u,f):x.location=(0,0,0);x.scale=(1,1,1)
    U();start[o.name]=P(o,h.name)
    print('start',o.name,start[o.name][:],'eind',eind[o.name][:])
    # eindstand: draaiing van de palm verdelen over bovenarm, onderarm en pols
    c=f.constraints.new('IK');c.target=e;c.chain_count=2;e.location=eind[o.name];U()
    M=o.matrix_world.inverted()@Matrix(D[o.name]['hand']);q0={b:b.rotation_quaternion.copy() for b in(u,f,h)}
    h.matrix=M;U();q=h.matrix_basis.to_quaternion();tw=(2*math.degrees(math.atan2(q.y,q.w))+180)%360-180
    u.rotation_quaternion=q0[u]@Y(tw*.3);f.rotation_quaternion=q0[f]@Y(tw*.45);h.matrix_basis=Matrix();U();h.matrix=M;U()
    q1={b:b.matrix_basis.to_quaternion() for b in(u,f,h)}
    e3=lambda q:[round(math.degrees(v),3) for v in q.to_euler('XYZ')]
    stap[o.name]=dict(palm=[dict(bot=f'{o.name}/{b.name}',lokaal=True,draai=e3(q0[b].inverted()@q1[b])) for b in(u,f,h)],
        vingers={k:e3(Quaternion(v)) for k,v in D[o.name]['vingers'].items()})
    print(o.name,'twist',tw,'pols',stap[o.name]['palm'][2])
    f.constraints.remove(c);bpy.data.objects.remove(e)
    for b in q0:b.rotation_quaternion=q0[b];b.location=(0,0,0)
    U()
bpy.ops.wm.save_as_mainfile(filepath=W+'basis2.blend')
json.dump(dict(gA=gA,gB=gB,hand1=hand1,start={k:v[:] for k,v in start.items()},eind={k:v[:] for k,v in eind.items()},stap=stap),open(W+'getallen.json','w'),indent=1)
