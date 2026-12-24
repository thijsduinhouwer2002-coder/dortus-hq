"""Maakt de stappenlijsten van de add-on-shots. Kliktijden = seconden vanaf het begin van het shot."""
import json
DOEL="/home/user/dortus-hq/commercie/filmpjes/touch-lang/"
class L:
    def __init__(s): s.s=[]; s.t=0
    def merk(s,n): s.s.append(dict(doe="merk",naam=n)); s.t=0; return s
    def op(s,t):
        if t-s.t>0.02: s.s.append(dict(doe="wacht",sec=round(t-s.t,3))); s.t=round(s.t+round((t-s.t)*30)/30,3)
        return s
    def klik(s,t,op,duur=.5,na=.1,rust=.1,**k):
        """klik precies op filmtijd t"""
        s.op(t-duur-rust); s.s.append(dict(doe="klik",op=op,duur=duur,rust=rust,na=na,**k)); s.t+=duur+rust+.1+na; return s
    def toets(s,t,k,na=.1): s.op(t); s.s.append(dict(doe="toets",toets=k,na=na)); s.t+=na; return s
    def muis(s,naar,duur=.6): s.s.append(dict(doe="muis",naar=naar,duur=duur)); s.t+=duur; return s
    def beeld(s,duur,**k): s.s.append(dict(doe="beeld",duur=duur,**k)); s.t+=duur; return s
    def py(s,c): s.s.append(dict(doe="python",code=c)); return s
    def aan(s,b): s.s.append(dict(doe="opname",aan=b)); return s
    def ruw(s,d=0,**k): s.s.append(k); s.t+=d; return s
    def uit(s,naam,**instel): json.dump(dict(instel=instel,stappen=s.s),open(DOEL+naam,"w"),indent=1,ensure_ascii=False)

# ---------------------------------------------------------------- installeren
ZIJ="""
G=belicht.__globals__; D=G['X_']
prefs=bpy.context.preferences
prefs.extensions.use_online_access_handled=True   # zelfde als de knop Continue Offline
prefs.extensions.repos['extensions.blender.org'].enabled=False   # geen melding dat internet uit staat
prefs.use_preferences_save=True                   # geen knop Save Preferences met sterretje
def _dicht():
    for w in bpy.context.window_manager.windows:
        for a in w.screen.areas:
            if a.type=='FILE_BROWSER' and a.spaces.active.show_region_toolbar: a.spaces.active.show_region_toolbar=False
    # zonder vensterbeheer valt het losse venster half buiten beeld: naar het midden, zoals een vensterbeheerder doet
    for c in D.screen().root.query_tree().children:
        g=c.get_geometry()
        if 300<g.width<1900 and c.get_attributes().map_state==2 and (g.x,g.y,g.width,g.height)!=(300,170,1320,740):
            print('VENSTER',g.x,g.y,g.width,g.height,flush=True); c.configure(x=300,y=170,width=1320,height=740); D.sync()
    return 0.0
bpy.app.timers.register(_dicht)
"""
ZIP="click_together-0.1.4.zip"
i=L().aan(False).py(ZIJ).aan(True).merk("installeren")
i.klik(.6,dict(tekst="Edit",vak="boven"),.4).klik(1.2,dict(tekst="Preferences",vak="nieuw"),.35,na=.2)
i.klik(2.2,dict(tekst="Get Extensions"),.45,na=.2)
i.klik(3.2,[1585,197],.5,na=.15)
i.klik(4.2,dict(tekst="Install from Disk"),.5,na=.2)
i.klik(5.0,dict(tekst=ZIP),.4,na=.1)
i.klik(5.6,dict(tekst="Install from Disk",welke=-1),.35,na=.2)
i.muis([760,392],.5).ruw(1,doe="wacht",sec=.7)
i.uit("stappen-addon-installeren.json")

# ---------------------------------------------------------------- import
KIJK=dict(kijk=[180,3],midden=[-.7,0,1.02],afstand=2.7)
m=L().aan(False).beeld(.1,**KIJK).py("ov=v3d()[1].spaces.active.overlay; ov.show_bones=False; ov.show_extras=False; ov.show_object_origins=False").aan(True).merk("import")
m.klik(.5,dict(tekst="File",vak="boven"),.35).klik(1.1,dict(tekst="Import",vak="nieuw"),.35).muis([400,455],.25).klik(1.9,dict(tekst="glTF 2.0"),.35,na=.2)
m.klik(2.7,dict(tekst="CharacterA.glb"),.4).klik(3.2,dict(tekst="CharacterB.glb"),.25,met="shift").klik(3.9,dict(tekst="Import glTF 2.0",welke=-1),.45,na=0)
m.py("belicht()")
m.op(4.4).muis([760,600],.3).toets(0,"g",na=.07).toets(0,"x",na=.07).muis([1307,600],.6).op(0)
m.ruw(0,doe="klik",na=.5)
m.uit("stappen-addon-import.json")

# ---------------------------------------------------------------- hoofdpaar
IMP=lambda map_: f"""
for n in 'AB': bpy.ops.import_scene.gltf(filepath='/home/maker/Documents/{map_}/Character'+n+'.glb')
"""
KLAAR="""
rigs=sorted([o for o in bpy.data.objects if o.type=='ARMATURE'],key=lambda o:o.name)
for o,n in zip(rigs,('CharacterA','CharacterB')): o.name=n
A,B=rigs
belicht()
stokjes()
for o in bpy.context.selected_objects: o.select_set(False)
bpy.context.view_layer.objects.active=None
A.location.x,B.location.x=0,-1.4
c=bpy.data.collections.get('glTF_not_exported')
if c: bpy.context.view_layer.layer_collection.children[c.name].exclude=True
ov=v3d()[1].spaces.active.overlay; ov.show_bones=False; ov.show_extras=False; ov.show_object_origins=False
STAT=__import__('sys').modules['bl_ext.user_default.click_together'].STATUS
"""
SNEL="belicht.__globals__['INSTEL']['lussen']=%d"
KLAARREK=dict(doe="wacht_tot",waar="STAT['progress']<0",max=200)
HAND=[dict(bot="CharacterA/J_Bip_R_Middle1"),dict(bot="CharacterB/J_Bip_L_Middle1")]
SAMEN=[-.2,0,1.12]
HAND=[dict(bot="CharacterA/J_Bip_L_Hand",deel=0),dict(bot="CharacterB/J_Bip_R_Hand",deel=0),dict(bot="CharacterA/J_Bip_L_Middle2",deel=0),dict(bot="CharacterB/J_Bip_R_Middle2",deel=0)]
LOS="for o in bpy.context.selected_objects: o.select_set(False)\nbpy.context.view_layer.objects.active=None\n"
LOSOP=lambda v=0: "s=bpy.context.scene.click_together; s.first,s.second=A,B; s.pose='handhold'; s.variation=%d\nbpy.ops.click_together.touch()\nprint('UITSLAG',s.result,flush=True)\n"%v+LOS
# Zonder videokaart kost elke hertekening van het 3D-beeld meer tijd dan het rekenen zelf. Tijdens het rekenen verandert dat beeld
# toch niet, dus alleen het paneel laten hertekenen. Het rekenen en de seconden in het paneel blijven echt.
LICHT="""
M=__import__('sys').modules['bl_ext.user_default.click_together']
def _paneel(context):
    for r in v3d()[1].regions:
        if r.type=='UI': r.tag_redraw()
M.CLICKTOGETHER_OT_touch.redraw=staticmethod(_paneel)
"""
AF="print('UITSLAG',bpy.context.scene.click_together.result,flush=True)"
k=L().aan(False).py(IMP("Duo")).py(KLAAR).py(LICHT).beeld(.1,**KIJK).aan(True).merk("knop")
k.klik(.8,dict(punt3d=[-1.4,0,1.15]),.5).klik(1.6,dict(punt3d=[0,0,1.2]),.5,met="shift").toets(2.6,"n",na=.3)
k.klik(4.3,dict(tab="Click Together"),.7)
k.klik(6.0,dict(tekst="Use Selected",vak="paneel"),.6)
k.klik(7.5,dict(tekst="Handshake",vak="paneel"),.5).klik(8.6,dict(tekst="Holding Hands",vak="nieuw"),.5)
k.klik(10.1,dict(tekst="Make Them Touch",vak="paneel"),.6,na=0)
k.merk("zoeken").py(SNEL%0).ruw(0,**KLAARREK).py(SNEL%3+"; "+AF).merk("raakt")
k.op(.6).muis(dict(tekst="They touch",vak="paneel",dx=130,dy=14),.7).op(1.6).beeld(5,kijk=[180,3],midden=[-.2,0,1.2],afstand=1.5).op(7.6)
k.uit("stappen-addon.json")


VAST=lambda e: "e=v3d()[1].spaces.active.overlay\n"+e
c=L().aan(False).py(IMP("Duo")).py(KLAAR).py(LOSOP()).beeld(.1,kijk=[180,3],midden=SAMEN,afstand=1.75).muis([1180,900],.1).aan(True).merk("controleren")
c.beeld(2.1,midden=HAND,afstand=.26,kijk=[180,6]).op(2.5).beeld(2.0,kijk=[211,18]).beeld(2.5,kijk=[182,44]).op(7.4)
c.uit("stappen-addon-controleren.json")

VERBERG="""
for o in rigs:
    for b in o.pose.bones:
        if any(w in b.name for w in ('Thumb','Index','Middle','Ring','Little','Bust','Eye','Shoulder','Toe')): b.hide=True
v3d()[1].spaces.active.overlay.show_bones=True
"""
a=L().aan(False).py(IMP("Duo")).py(KLAAR).py(LOSOP()+VERBERG).beeld(.1,kijk=[198,5],midden=[-.2,0,.95],afstand=2.15).aan(True).merk("aanpassen")
a.klik(.8,dict(bot="CharacterA/J_Bip_C_Chest"),.5).klik(1.5,dict(bot="CharacterB/J_Bip_C_Chest"),.4,met="shift").toets(2.3,"ctrl+Tab",na=.3)
def as_draai(t,bot,as_,van,naar,duur):
    """echte klik op het bot, dan R en de as, muis om het draaipunt, klik"""
    a.klik(t,dict(bot=bot),.5,na=.1).muis(dict(bot=bot,deel=0,dx=van[0],dy=van[1]),.25).toets(0,"r",na=.07).toets(0,as_,na=.07)
    a.muis(dict(bot=bot,deel=0,dx=naar[0],dy=naar[1]),duur).ruw(.2,doe="klik",na=.1)
as_draai(3.7,"CharacterB/J_Bip_C_Head","z",(0,-150),(-105,-105),.9)
as_draai(6.0,"CharacterA/J_Bip_R_UpperLeg","x",(-60,170),(0,170),.8)
a.op(8.3).beeld(2.0,midden=[-.2,0,1.2],afstand=1.15,kijk=[186,6]).op(10.9)
a.uit("stappen-addon-aanpassen.json")

v=L().aan(False).py(IMP("Duo2")).py(KLAAR).py(LICHT).py(LOSOP(0)).beeld(.1,kijk=[180,3],midden=[-.2,0,1.15],afstand=1.75)
v.toets(0,"n").klik(0,dict(tab="Click Together")).muis([700,800],.1).aan(True).merk("variatie")
v.t=0
v.op(.6).muis(dict(tekst="Not quite",vak="paneel",dx=190,dy=20),.8)
v.klik(5.7,dict(tekst="Variation",vak="paneel",dx=300),.8,na=.2).op(6.2).ruw(.1,doe="typ",tekst="1").toets(6.5,"Return",na=.1)
v.klik(7.2,dict(tekst="Make Them Touch",vak="paneel"),.6,na=0)
v.ruw(0,doe="wacht_tot",waar="STAT['progress']<0",max=200,film=.5).py(AF).ruw(0,doe="wacht",sec=1.6)
v.uit("stappen-addon-variatie.json",ui_scale=1.7)
