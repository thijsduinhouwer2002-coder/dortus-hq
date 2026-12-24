"""Beide figuren klaarzetten, ingrepen voor de scene en het hand-in-handdoel uitrekenen. -> basis.blend, doel.json"""
import bpy,math,json,re,sys
from mathutils import Matrix,Quaternion,Vector
D=float(sys.argv[sys.argv.index('--')+1]) if '--' in sys.argv else .62
bpy.ops.wm.open_mainfile(filepath='/tmp/film/kt/26_33_handhold_0.blend')
Z=Matrix.Rotation(math.pi,4,'Z')
A,B=[bpy.data.objects['Character'+c] for c in 'AB']
def H(o,b): return Z@o.matrix_world@o.pose.bones[b].matrix
sol={}
for o,s in((A,'L'),(B,'R')):
    sol[o.name]=dict(hand=H(o,f'J_Bip_{s}_Hand').copy(),el=(Z@o.matrix_world@o.pose.bones[f'J_Bip_{s}_LowerArm'].head).copy(),sch=(Z@o.matrix_world@o.pose.bones[f'J_Bip_{s}_UpperArm'].head).copy(),
      vingers={b.name:b.matrix_basis.to_quaternion() for b in o.pose.bones if re.match(rf'J_Bip_{s}_(Index|Middle|Ring|Little|Thumb)',b.name)})
import pickle
bpy.ops.wm.read_factory_settings(use_empty=True)
for v,n in(('v26','CharacterA'),('v33','CharacterB')):
    voor=set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=f'/tmp/film/figs/{v}.glb',bone_heuristic='TEMPERANCE')
    o=next(x for x in bpy.data.objects if x not in voor and x.type=='ARMATURE');o.name=n
    o.rotation_mode='XYZ';o.rotation_euler=(0,0,math.pi);o.location=(-D/2 if n[-1]=='A' else D/2,0,0)
A,B=[bpy.data.objects['Character'+c] for c in 'AB']
for o in list(bpy.data.objects):
    if o.type=='EMPTY' and not o.children: bpy.data.objects.remove(o)
U=lambda:bpy.context.view_layer.update()
U()
def zet(ob,b,g,as_=(0,1,0)):
    pb=ob.pose.bones[b];pb.rotation_mode='QUATERNION'
    r=(ob.matrix_world.to_3x3()@pb.matrix.to_3x3()).to_quaternion()
    pb.rotation_quaternion=pb.rotation_quaternion@(r.inverted()@Quaternion(as_,math.radians(g))@r);U()
for o in(A,B):
    for b in o.pose.bones:b.rotation_mode='QUATERNION'
    zet(o,'J_Bip_L_UpperArm',74);zet(o,'J_Bip_R_UpperArm',-74)
bpy.ops.wm.save_as_mainfile(filepath='/tmp/opname/deel1/basis.blend')
# doel: handen zoals in de opgeloste houding, midden van de polsen op een gekozen plek
ha,hb=sol['CharacterA']['hand'],sol['CharacterB']['hand']
m=(ha.translation+hb.translation)/2
P=lambda o,b:o.matrix_world@o.pose.bones[b].head
sa,sb=P(A,'J_Bip_L_UpperArm'),P(B,'J_Bip_R_UpperArm')
print('schouders',sa,sb)
nw=Vector(((sa.x+sb.x)/2+.0,-.09,.98))
T=Matrix.Translation(nw-m)
uit={'nw':nw[:]}
for o,s in((A,'L'),(B,'R')):
    q=sol[o.name]
    print(o.name,'opgelost: pols tov schouder',q['hand'].translation-q['sch'],'nieuw',(T@q['hand']).translation-P(o,f'J_Bip_{s}_UpperArm'))
    uit[o.name]=dict(hand=[r[:] for r in T@q['hand']],vingers={k:v[:] for k,v in q['vingers'].items()})
json.dump(uit,open('doel.json','w'))
