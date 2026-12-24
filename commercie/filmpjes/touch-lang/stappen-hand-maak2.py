import json,sys
exec(open('maak1.py').read().split("def midden")[0].replace("snel=len(sys.argv)>1","")) 
snel='snel' in sys.argv
st,ei,sp=G['start'],G['eind'],G['stap']
off=lambda:dict(doe='opname',aan=False)
on=lambda:dict(doe='opname',aan=True)
py=lambda c:dict(doe='python',code=c)
wt=lambda s:dict(doe='wacht',sec=s)
mk=lambda n:dict(doe='merk',naam=n)
R=.05
KIJKPUNT=[(st['CharacterA'][0]+st['CharacterB'][0])/2,0,1.27]
hulp='''
def leeg(naam,ob):
    ob.name=naam; ob.empty_display_size=%f; ob.show_in_front=True
def niks():
    for o in bpy.context.view_layer.objects: o.select_set(False)
'''%R
# de twee helpers staan in de python-ruimte van opname.py; losse stappen gebruiken ze
breed='''
bpy.ops.screen.area_move(x=1577,y=500,delta=-330)
'''
smal='''
bpy.ops.screen.area_move(x=1247,y=500,delta=330)
'''
def voeg(nr,wie):
    p=st['Character'+wie]
    return [off(),py("bpy.context.scene.cursor.location=%r; niks()"%p),on(),
      dict(doe='muis',naar={'punt3d':p,'dx':-150 if wie=='A' else 60,'dy':-160 if wie=='A' else -160},duur=.35),
      dict(doe='toets',toets='shift+a',na=.2),
      dict(doe='klik',op={'tekst':'Empty','vak':'nieuw'},duur=.35,na=.2),
      dict(doe='muis',naar={'tekst':'Plain Axes'},duur=.25),dict(doe='muis',naar={'tekst':'Sphere','vak':'beeld'},duur=.35),wt(.15),
      off(),dict(doe='klik',na=.2),py("leeg('Wrist %s',bpy.context.object)"%wie),on(),wt(.45)]
S1=[off(),py(laad%('basis2.blend','Leg|Foot|Toe|Index|Middle|Ring|Little|Thumb')),py(hulp),py("bpy.context.preferences.themes[0].view_3d.empty=(1.0,0.82,0.1)"),dict(doe='sleep',van=[1577,560],naar=[1240,560],duur=.3),
 py("bpy.context.scene.cursor.location=%r; v3d()[1].spaces.active.overlay.show_cursor=True"%st['CharacterA']),
 dict(doe='beeld',kijk='voor',ortho=True,midden=KIJKPUNT,afstand=1.2,duur=.05),dict(doe='muis',naar=[700,700],duur=.05),
 on(),mk('ik-empties'),wt(.2)]+voeg(1,'A')+voeg(2,'B')+[dict(doe='muis',naar={'punt3d':[.03,0,1.3]},duur=.45),wt(.1),off()]
# ---- constraint
S2=[py('''
v3d()[1].spaces.active.overlay.show_cursor=False
niks()
A=bpy.data.objects['CharacterA']; bpy.context.view_layer.objects.active=A; A.select_set(True)
w,a=v3d()
with bpy.context.temp_override(window=w,area=a,region=next(r for r in a.regions if r.type=='WINDOW')): bpy.ops.object.mode_set(mode='POSE')
for b in A.pose.bones: b.select=False
'''),dict(doe='beeld',midden=[-.02,0,1.16],afstand=1.05,duur=.05),dict(doe='muis',naar=[700,420],duur=.05),on(),mk('ik-constraint'),wt(.15),
 dict(doe='klik',op={'bot':A+'J_Bip_L_LowerArm','deel':.45},na=.2),
 dict(doe='klik',op=[1266,831],duur=.5,na=.25),
 dict(doe='klik',op={'tekst':'Add Bone Constraint','vak':'eigenschappen'},duur=.45,na=.2),
 dict(doe='klik',op={'tekst':'Inverse Kinematics'},duur=.45,na=.35),
 dict(doe='klik',op={'tekst':'Chain Length','vak':'eigenschappen','dx':250},dubbel=True,duur=.5,na=.15),
 dict(doe='toets',toets='ctrl+a',na=.05),dict(doe='typ',tekst='2',per_teken=.2),dict(doe='toets',toets='Return',na=.35),
 dict(doe='klik',op={'tekst':'Target','vak':'eigenschappen','dx':250},duur=.5,na=.25),
 dict(doe='klik',op={'tekst':'Wrist A','vak':'nieuw'},duur=.4,na=.3),dict(doe='muis',naar={'punt3d':[.02,0,1.3]},duur=.5),wt(.5),off()]
# ---- samen
def dic(o): return {'punt3d':list(o)}
eB=[st['CharacterA'][i]+ei['CharacterB'][i]-ei['CharacterA'][i] for i in range(3)]
S3=[dict(doe='sleep',van=[1240,560],naar=[1577,560],duur=.3),py('''
w,a=v3d()
c=bpy.data.objects['CharacterB'].pose.bones['J_Bip_R_LowerArm'].constraints.new('IK'); c.target=bpy.data.objects['Wrist B']; c.chain_count=2
with bpy.context.temp_override(window=w,area=a,region=next(r for r in a.regions if r.type=='WINDOW')): bpy.ops.object.mode_set(mode='OBJECT')
niks()
for o in bpy.data.objects: o.hide_select=not o.name.startswith('Wrist')
bpy.context.view_layer.objects.active=bpy.data.objects['Wrist B']
'''),dict(doe='beeld',midden=[.03,0,1.2],afstand=1.3,duur=.05),dict(doe='muis',naar=dic([.02,0,1.35]),duur=.05),on(),mk('ik-samen'),wt(.1),
 dict(doe='klik',op={'punt3d':[st['CharacterB'][0]+R,st['CharacterB'][1],st['CharacterB'][2]]},duur=.4,na=.1),
 dict(doe='toets',toets='g',na=.1),dict(doe='muis',naar=dic([eB[0]+R,eB[1],eB[2]]),duur=.7),wt(.08),dict(doe='klik',na=.15),
 dict(doe='klik',op={'punt3d':[st['CharacterA'][0]-R,st['CharacterA'][1],st['CharacterA'][2]]},met='shift',duur=.4,na=.15),
 dict(doe='toets',toets='ctrl+p',na=.3),dict(doe='klik',op={'tekst':'Object','vak':'nieuw'},duur=.4,na=.35),
 off(),py("niks()"),on(),
 dict(doe='klik',op={'punt3d':[st['CharacterA'][0]-R,st['CharacterA'][1],st['CharacterA'][2]]},duur=.35,na=.15),
 dict(doe='toets',toets='g',na=.1)]
def naarA(p,d): return dict(doe='muis',naar=dic([p[0]-R,p[1],p[2]]),duur=d)
a0=ei['CharacterA']
S3+=[naarA([a0[0]-.02,a0[1],a0[2]+.2],.8),naarA([a0[0]+.1,a0[1],a0[2]+.12],.6),naarA(a0,.75),wt(.08),dict(doe='klik',na=.1),wt(.5),off()]
# ---- vingers
kies='''
for o in (bpy.data.objects['CharacterA'],bpy.data.objects['CharacterB']):
    for b in o.pose.bones: b.select=bool(re.search(%r,o.name[-1]+'/'+b.name))
'''
S4=[py('''
for o in bpy.data.objects: o.hide_select=False
bpy.data.objects['Wrist A'].location=%r; bpy.context.view_layer.update()
print('PLEK',[tuple(round(v,4) for v in bpy.data.objects[n].matrix_world.translation) for n in ('Wrist A','Wrist B')])
for n in 'AB':
    for b in bpy.data.objects['Character'+n].pose.bones:
        if re.search('Index|Middle|Ring|Little|Thumb',b.name): b.hide=False
niks()
w,a=v3d()
for n in 'BA':
    o=bpy.data.objects['Character'+n]; o.select_set(True); bpy.context.view_layer.objects.active=o
with bpy.context.temp_override(window=w,area=a,region=next(r for r in a.regions if r.type=='WINDOW')): bpy.ops.object.mode_set(mode='POSE')
for n in 'AB':
    e=bpy.data.objects['Wrist '+n]; e.empty_display_size=.02
'''%(a0,)),py(kies%'A/J_Bip_L_(Lower|Hand)'),
 dict(doe='beeld',ortho=False,kijk=[4,4],midden=[.012,-.09,.95],afstand=.38,duur=.05),dict(doe='muis',naar=[900,190],duur=.05),on(),mk('ik-vingers'),wt(.3),
 dict(doe='bot',botten=sp['CharacterA']['palm'],duur=1.1),py(kies%'B/J_Bip_R_(Lower|Hand)'),wt(.1),
 dict(doe='bot',botten=sp['CharacterB']['palm'],duur=1.1),wt(.1)]
for v in ('Index','Middle','Ring','Little','Thumb'):
    S4+=[py(kies%v),wt(.07),dict(doe='bot',duur=.62,botten=[dict(bot=c+'/'+k,lokaal=True,draai=d) for c in sp for k,d in sp[c]['vingers'].items() if v in k])]
S4+=[wt(.1),py(kies%'niets'+'\no=v3d()[1].spaces.active.overlay; o.show_bones=False; o.show_extras=False'),dict(doe='beeld',kijk=[26,15],afstand=.32,duur=1.8),wt(.8),mk('einde')]
delen={'1':S1,'2':S2,'3':S3,'4':S4}
S=S1+S2+S3+S4
if 'een' in sys.argv: S=S1+[mk('einde')]
if snel:
    for s in S[:-len(S4)]:
        if s['doe']=='wacht':s['sec']=.034
        if s['doe'] in('beeld','bot') and 'duur' in s:s['duur']=.1
        elif 'duur' in s:s['duur']=.15
json.dump({'instel':{'muis_begin':[500,800]},'stappen':S},open('een.json' if 'een' in sys.argv else 'vier.json' if snel else 'stappen-hand2.json','w'),indent=1)
