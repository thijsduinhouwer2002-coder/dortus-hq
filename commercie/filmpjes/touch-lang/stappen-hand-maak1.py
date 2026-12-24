import json,sys
snel=len(sys.argv)>1
G=json.load(open('getallen.json'));h=G['hand1']
A,B='CharacterA/','CharacterB/'
laad='''
import re
with bpy.data.libraries.load('/tmp/opname/deel1/%s') as (van,naar): naar.objects=[n for n in van.objects]
for o in naar.objects: bpy.context.scene.collection.objects.link(o)
bpy.context.view_layer.update()
stokjes(); belicht()
for o in bpy.data.objects:
    if o.type=='ARMATURE':
        for b in o.pose.bones:
            if re.search(%r,b.name): b.hide=True
    if o.type=='EMPTY': o.hide_set(True)
    o.select_set(False)
bpy.context.view_layer.objects.active=None
sp=v3d()[1].spaces.active; sp.shading.studiolight_intensity=0.62
'''
def midden(): return [{'bot':A+'J_Bip_L_Middle2'},{'bot':B+'J_Bip_R_Middle2'}]
S=[dict(doe='opname',aan=False),
 dict(doe='python',code=laad%('basis1.blend','Leg|Foot|Toe|Index|Middle|Ring|Little|Thumb')),
 dict(doe='beeld',kijk='voor',ortho=True,midden=[0.02,0,1.3],afstand=1.62,duur=.05),
 dict(doe='opname',aan=True),
 dict(doe='merk',naam='moeilijk'),dict(doe='wacht',sec=.25),
 dict(doe='klik',op={'bot':A+'J_Bip_C_Chest'}),dict(doe='klik',op={'bot':B+'J_Bip_C_Chest'},met='shift'),
 dict(doe='wacht',sec=.2),dict(doe='toets',toets='ctrl+Tab'),dict(doe='wacht',sec=1.0),
 dict(doe='bot_echt',bot=A+'J_Bip_L_UpperArm',graden=G['gA'],duur=1.3),
 dict(doe='bot_echt',bot=B+'J_Bip_R_UpperArm',graden=-G['gB'],duur=1.3),dict(doe='wacht',sec=.4),
 dict(doe='merk',naam='voorkant'),
 dict(doe='beeld',midden=[h[0],h[1],h[2]+.05],zoom=2.2,duur=2.3),dict(doe='wacht',sec=.5),
 dict(doe='opname',aan=False),dict(doe='beeld',ortho=False,duur=.05),dict(doe='opname',aan=True),
 dict(doe='merk',naam='gat'),
 dict(doe='beeld',midden=midden(),kijk=[6,72],zoom=1.45,duur=1.8),dict(doe='wacht',sec=.8),
 dict(doe='merk',naam='dichterbij'),
 dict(doe='beeld',midden=[{'bot':A+'J_Bip_L_Middle2'},{'bot':A+'J_Bip_L_Middle2'},{'bot':B+'J_Bip_R_Middle2'}],kijk=[28,48],zoom=1.35,duur=1.0),
 dict(doe='richt',bot=B+'J_Bip_R_UpperArm',punt={'bot':B+'J_Bip_R_Middle1'},doel={'bot':A+'J_Bip_L_Middle1'},duur=1.5),dict(doe='wacht',sec=.8),
 dict(doe='merk',naam='einde')]
if snel:
    for s in S:
        if s['doe']=='wacht':s['sec']=.034
        if 'duur' in s:s['duur']=.1
json.dump({'instel':{'muis_begin':[760,800]},'stappen':S},open('proef1.json' if snel else 'stappen-hand1.json','w'),indent=1)
