"""Maakt de stappenlijsten voor de Blender-opnames: python3 stappen.py -> st/<naam>.json"""
import json,os
os.makedirs('st',exist_ok=True)
W='/home/user/w/'
def prep(blend,naam='samurai',extra=''):
    return f"""
import shutil,os
os.makedirs('/home/maker/Documents/Samurai',exist_ok=True)
P='/home/maker/Documents/Samurai/{naam}.blend';shutil.copy('{W}{blend}',P)
bpy.ops.wm.open_mainfile(filepath=P,load_ui=False)
#KNIP
for m in bpy.data.materials:
    if m.node_tree and 'Principled BSDF' in m.node_tree.nodes and not m.name.lower().startswith(('cj','click')):
        q=m.node_tree.nodes['Principled BSDF'].inputs['Base Color']
        if not q.is_linked: m.diffuse_color=q.default_value
sp=v3d()[1].spaces.active;sp.clip_start=1;sp.clip_end=100000;sp.lens=60
sh=sp.shading;sh.type='SOLID';sh.light='STUDIO';sh.color_type='MATERIAL';sh.show_cavity=True;sh.cavity_type='BOTH';sh.show_object_outline=True
sp.overlay.show_cursor=False;sp.overlay.show_object_origins=False;sp.overlay.show_relationship_lines=False
bpy.context.scene.unit_settings.length_unit='MILLIMETERS'
for o in bpy.context.view_layer.objects:
    o.select_set(False)
    if o.type=='ARMATURE': o.hide_set(True)
i=bpy.context.scene.click_joints;i.speling_mm,i.as_bron,i.uit_elkaar,i.kogel_auto=.2,'CURSOR',False,True
bpy.context.window_manager.cj_labels='NONE'
{extra}
"""
def dicht(soort): return {"doe":"python","code":f"""
W_=v3d()[0]
t=next(t for t in W_.screen.areas if t.type=='{soort}')
with bpy.context.temp_override(window=W_,area=t,region=t.regions[0]): bpy.ops.screen.area_close()
"""}
aan={"doe":"opname","aan":True};uit={"doe":"opname","aan":False}
py=lambda c:{"doe":"python","code":c}
def beeld(k=(20,8),m=(0,0,122),a=560,d=.1,**x): return dict(doe="beeld",kijk=list(k),midden=list(m),afstand=a,duur=d,**x)
def klik(t,**x):
    v=x.pop('vak','paneel');dx=x.pop('dx',0);dy=x.pop('dy',0);w=x.pop('welke',0)
    op=t if isinstance(t,(list,dict)) else dict(tekst=t,vak=v,dx=dx,dy=dy,welke=w)
    return dict(doe="klik",op=op,**{**dict(duur=.6,rust=.2,na=.4),**x})
wacht=lambda s:dict(doe="wacht",sec=s)
muis=lambda p,d=.6:dict(doe="muis",naar=p,duur=d)
toets=lambda t,**x:dict(doe="toets",toets=t,**x)
kies="for o in bpy.context.view_layer.objects: o.select_set(o.name=='Samurai')\nbpy.context.view_layer.objects.active=bpy.data.objects['Samurai']\n"
balk="v3d()[1].spaces.active.show_region_ui=True\n"
tab="#KNIP\ni=bpy.context.scene.click_joints\n[r for r in v3d()[1].regions if r.type=='UI'][0].active_panel_category='Click Joints'\n"
S={}
inst=dict(licht="SOLID",leeg=False)

paneel=kies+balk+tab
A0=430
huid="""
r=bpy.data.objects['Rig'];o=bpy.data.objects['Samurai'];r.hide_set(False);bpy.context.view_layer.update()
for m in list(o.modifiers): o.modifiers.remove(m)
# stijve gewichten per lichaamsdeel, zoals een robot hoort te bewegen
dl={}
with bpy.data.libraries.load('/home/user/w/mod/s3-d.blend') as (q,d): d.objects=[n for n in q.objects if n.startswith('Samurai ')]
from mathutils.kdtree import KDTree
pts=[(p.matrix_basis@v.co,p.name.replace('Samurai ','')) for p in d.objects if p and p.type=='MESH' for v in p.data.vertices]
kd=KDTree(len(pts))
for k,(c,_) in enumerate(pts): kd.insert(c,k)
kd.balance()
naam={'body':'Spine1','head':'Head','left upper arm':'LeftArm','left forearm':'LeftForeArm','right upper arm':'RightArm','right forearm':'RightForeArm','left thigh':'LeftUpLeg','left shin':'LeftLeg','right thigh':'RightUpLeg','right shin':'RightLeg'}
G={}
for v in o.data.vertices:
    n=naam.get(pts[kd.find(v.co)[1]][1],'Spine1');G.setdefault(n,[]).append(v.index)
for n,vs in G.items(): o.vertex_groups.new(name='mixamorig:'+n).add(vs,1,'REPLACE')
print('GEWICHT',{n:len(v) for n,v in G.items()})
o.parent=r;md=o.modifiers.new('Armature','ARMATURE');md.object=r
r.data.display_type='STICK';r.show_in_front=True
bpy.context.view_layer.objects.active=r;r.select_set(True);bpy.ops.object.mode_set(mode='POSE')
for b in r.pose.bones: b.select=False
"""
S['skelet']=[py(prep('mod/s3.blend',extra=huid)),beeld((14,6),(0,0,128),470),aan,wacht(.8),dict(doe="bot_echt",bot="Rig/mixamorig:LeftArm",graden=50,duur=1.5),wacht(.2),dict(doe="bot_echt",bot="Rig/mixamorig:RightArm",graden=-45,duur=1.5),wacht(.3),beeld((-22,6),(0,0,128),470,d=1.8),wacht(.8)]
S['maat']=[py(prep('mod/s3.blend')),beeld(a=A0),aan,wacht(.5),klik({"punt3d":[0,-20,165]}),wacht(.3),toets('n'),wacht(2.6),dict(doe="merk",naam="tab"),klik({"tab":"Click Joints"}),wacht(1.0)]
S['dicht']=[py(prep('mod/s3.blend',extra=paneel)),beeld(a=A0),aan,wacht(.5),klik("Check mesh"),wacht(3.0)]
S['strip']=[py(prep('mod/s3.blend',extra=paneel+"i.toon_bereik=False")),beeld(a=A0),aan,wacht(.4),dict(doe="wiel",tikken=-6,op=[1690,700]),wacht(.4),klik("Fit test: ball"),wacht(1.0),py("""
c=[o.matrix_world@Vector(k) for o in bpy.context.view_layer.objects if o.name.startswith('Fit ') and o.visible_get() for k in o.bound_box]
print('STRIP',[(round(min(p[i] for p in c)),round(max(p[i] for p in c))) for i in range(3)])
"""),beeld((52,42),(60,53,28),250,d=1.8),wacht(2.0)]
S['stripuit']=[py(prep('mod/s3.blend',extra=paneel+"i.toon_bereik=False")),beeld((52,42),(60,53,28),250),aan,wacht(.3),dict(doe="wiel",tikken=-6,op=[1690,700]),wacht(.3),klik("Fit test: ball"),wacht(.6),dict(doe="merk",naam="begin"),dict(doe="wiel",tikken=-14,op=[1690,700]),wacht(.4),klik("Export STL"),wacht(2.5)]
S['speling']=[py(prep('mod/s3.blend',extra=paneel)),beeld(a=A0),aan,wacht(.4),klik("Clearance (mm)",dubbel=True),wacht(.4),toets("ctrl+a"),dict(doe="typ",tekst="0.20",per_teken=.18),wacht(.3),toets("Return"),wacht(1.2)]
S['knop']=[py(prep('mod/s3.blend',extra=paneel+"i.uit_elkaar=True")),beeld(a=A0),aan,wacht(.8),dict(doe="merk",naam="klik"),klik("Figure from rig",duur=.9),dict(doe="wacht_tot",waar="any(o.get('cj_figuur') for o in bpy.context.scene.objects)",max=400,film=1.0),dict(doe="merk",naam="klaar"),wacht(1.2),beeld((-25,8),a=A0+40,d=2.5),wacht(.8),beeld((20,8),a=A0+40,d=2.5),wacht(1.0)]
S['lijst']=[py(prep('mod/s3-d.blend',extra=balk+tab)),beeld((30,8),(10,0,125),A0),aan,wacht(.4),dict(doe="wiel",tikken=-40,op=[1690,700]),wacht(3.0)]
S['buig']=[py(prep('mod/s3-d.blend',extra="i.uit_elkaar=False\n"+balk+tab)),beeld((62,8),(15,0,140),380),aan,wacht(.4),klik({"object":"Samurai left forearm"}),wacht(.3),dict(doe="wiel",tikken=-12,op=[1690,700]),wacht(.6),
 dict(doe="sleep",van=dict(tekst="Show bend range",vak="paneel",dx=-130,dy=28),naar=dict(tekst="Show bend range",vak="paneel",dx=100,dy=28),duur=3.0),wacht(1.2),dict(doe="merk",naam="over"),
 dict(doe="sleep",van=dict(tekst="Show bend range",vak="paneel",dx=100,dy=28),naar=dict(tekst="Show bend range",vak="paneel",dx=140,dy=28),duur=.8),wacht(2.0)]
S['klein']=[py(prep('proef/klein.blend',extra=balk+tab)),beeld((20,8),(0,0,60),215),aan,wacht(1.0),beeld((-20,8),(0,0,60),215,d=3),wacht(1.0)]
S['rok']=[py(prep('proef/rok.blend',extra=balk+tab)),beeld((20,8),a=A0),aan,wacht(1.0),beeld((-20,8),a=A0,d=3),wacht(1.0)]
S['export']=[py(prep('mod/s3-d.blend',extra=balk+tab)),beeld(a=A0),aan,wacht(.4),dict(doe="wiel",tikken=-14,op=[1690,700]),wacht(.5),klik("3MF"),wacht(.4),klik("STL"),wacht(.4),klik("Export STL"),wacht(2.5)]
S['deel']=[py(prep('mod/s3-d.blend',extra="i.uit_elkaar=True\n"+balk+tab)),beeld((30,8),(10,0,125),A0),aan,wacht(.5),klik({"object":"Samurai left thigh"}),wacht(.8),beeld((55,18),(20,0,95),190,d=2.2),wacht(1.5)]
_i=json.load(open('/home/user/dortus-hq/commercie/filmpjes/touch-lang/stappen-addon-installeren.json'))['stappen'][1:]
S['installeren']=json.loads(json.dumps(_i).replace('click_together-0.1.4.zip','click_joints_pro-1.2.32.zip').replace('Click Together','Click Joints').replace('click_together','click_joints'))
def bouw(n,s):
    r=[uit]
    for q in s:
        if q['doe']=='python' and '#KNIP' in q['code']:
            x,*y=q['code'].split('#KNIP');r+=[py(x),dicht('PROPERTIES'),dicht('OUTLINER')]+[py(z) for z in y]
        else: r.append(q)
    return [json.loads(json.dumps(q).replace('/Documents/Samurai','/Documents/'+n)) for q in r]
def schrijf():
    for n,s in S.items(): json.dump(dict(instel={**inst},stappen=bouw(n,s)),open(f'st/{n}.json','w'),indent=1)
if __name__=='__main__': schrijf()
