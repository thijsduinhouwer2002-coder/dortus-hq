"""Maakt de stappenlijsten T1 tot T7 voor opname.py. python3 maak_stappen.py <uitmap>
CharacterA = AvatarSample_G (blijft staan, First), CharacterB = AvatarSample_D (Second). Elk `merk` wordt een eigen shot (knip.py).
Stappen en maten komen uit touch-lang (stappen-addon-*.json, stappen-hand1.json); nieuw is dat elke klik een `eis` met vangnet heeft."""
import json, os, sys
UIT = sys.argv[1]; os.makedirs(UIT, exist_ok=True); DUO = "/home/maker/Documents/Duo"


class L:
    def __init__(s): s.s = []
    def d(s, doe, **k): s.s.append(dict(doe=doe, **k)); return s
    def merk(s, n, rust=.2): s.d("merk", naam=n); return s.d("wacht", sec=rust) if rust else s
    def wacht(s, t): return s.d("wacht", sec=t)
    def klik(s, op, duur=.5, na=.25, **k): return s.d("klik", op=op, duur=duur, rust=.1, na=na, **k)
    def tekst(s, t, vak="scherm", duur=.5, na=.25, welke=0, dx=0, **k): return s.klik(dict(tekst=t, vak=vak, welke=welke, dx=dx), duur, na, **k)
    def muis(s, naar, duur=.6): return s.d("muis", naar=naar, duur=duur)
    def toets(s, t, na=.3): return s.d("toets", toets=t, na=na)
    def beeld(s, duur, **k): return s.d("beeld", duur=duur, **k)
    def py(s, c): return s.d("python", code=c)
    def film(s, b): return s.d("opname", aan=b)
    def eis(s, wat, waar, nood="", **k): return s.d("eis", wat=wat, waar=waar, nood=nood, **k)
    def meet(s, naam, waarde): return s.d("meet", naam=naam, waarde=waarde)
    def uit(s, code, **instel): json.dump(dict(instel=instel, stappen=s.s + [dict(doe="merk", naam="einde")]), open(f"{UIT}/{code}.json", "w"), indent=1); print(code, len(s.s), "stappen")


# ---------- T1: installeren ----------
VENSTER = """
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
def erin(): return any(k.endswith('.click_together') for k in bpy.context.preferences.addons.keys())
"""
ZIP = "click-together-0.1.4.zip"
a = L().film(False).py(VENSTER).film(True).merk("open").tekst("Edit", "boven", .4).tekst("Preferences", "nieuw", .4, .4)
a.eis("Preferences open", "len(bpy.context.window_manager.windows)>1", "bpy.ops.screen.userpref_show('INVOKE_DEFAULT')", geduld=16).tekst("Get Extensions", duur=.5, na=.5)
a.merk("pijl", .1).klik([1585, 197], .6, .35, label="pijltje").tekst("Install from Disk", duur=.5, na=.5).merk("zip", .1).tekst(ZIP, duur=.5, na=.3).tekst("Install from Disk", duur=.45, na=.4, welke=-1)
a.eis("add-on geinstalleerd", "erin()", f"bpy.ops.extensions.package_install_files(filepath='/home/maker/Downloads/{ZIP}', repo='user_default', enable_on_install=True)", geduld=40).muis([760, 392], .5).wacht(.9).uit("T1")

# ---------- T2: importeren ----------
KIJK = dict(kijk=[180, 3], midden=[-.7, 0, 1.02], afstand=2.7)
RIGS = "rigs=lambda: sorted([o for o in bpy.data.objects if o.type=='ARMATURE'],key=lambda o:o.name)\n"
BESTAND = """
def venster():
    w=bpy.context.window_manager.windows[0]; a=next(a for a in w.screen.areas if a.type=='FILE_BROWSER')
    return bpy.context.temp_override(window=w,screen=w.screen,area=a,region=next(r for r in a.regions if r.type=='WINDOW'))
def aantal():
    with venster(): return len(bpy.context.selected_files)
"""
KAAL = "ov=v3d()[1].spaces.active.overlay; ov.show_bones=False; ov.show_extras=False; ov.show_object_origins=False\n"
a = L().film(False).beeld(.1, **KIJK).py(RIGS + KAAL + BESTAND).film(True).merk("menu").tekst("File", "boven", .4).tekst("Import", "nieuw", .4).muis([400, 455], .25).tekst("glTF 2.0", duur=.4, na=.5)
a.eis("importvenster open", "bestand_op() is not None", "with hier(): bpy.ops.import_scene.gltf('INVOKE_DEFAULT')", geduld=16).merk("kies", .1).tekst("CharacterA.glb", duur=.5, na=.3).tekst("CharacterB.glb", duur=.4, na=.4, met="shift")
a.eis("beide bestanden gekozen", "aantal()==2", "with venster(): bpy.ops.file.select_all(action='SELECT')", esc=False)
a.d("zeker", op=dict(tekst="Import glTF 2.0", welke=-1), duur=.5, rust=.3, na=.05, label="Import glTF 2.0", waar="len(rigs())==2", nog=["klik", "toets:Return", "with venster(): bpy.ops.file.execute()"])
a.eis("twee figuren binnen", "len(rigs())==2", "for o in list(bpy.data.objects): bpy.data.objects.remove(o)\nfor n in 'AB': bpy.ops.import_scene.gltf(filepath='%s/Character'+n+'.glb')" % DUO, geduld=60).py("belicht()").merk("opzij", .3)
a.muis([760, 600], .3).toets("g", .1).toets("x", .1).muis([1307, 600], .8).klik([1307, 600], .1, .5)
a.eis("een opzij", "abs(rigs()[0].location.x-rigs()[1].location.x)>1", "rigs()[1].location.x=-1.4").wacht(.8).uit("T2")

# ---------- het paar met de add-on ----------
PAAR = f"for n in 'AB': bpy.ops.import_scene.gltf(filepath='{DUO}/Character'+n+'.glb')\n" + RIGS + """
A,B=rigs(); A.name,B.name='CharacterA','CharacterB'
belicht(); stokjes()
for o in bpy.context.selected_objects: o.select_set(False)
bpy.context.view_layer.objects.active=None
A.location.x,B.location.x=0,-1.4
c=bpy.data.collections.get('glTF_not_exported')
if c: bpy.context.view_layer.layer_collection.children[c.name].exclude=True
""" + KAAL + """
M=__import__('sys').modules['bl_ext.user_default.click_together']; STAT=M.STATUS; ct=bpy.context.scene.click_together
def van(o):
    return o and M.armature_of(o)
def _paneel(context):                 # zonder videokaart alleen het paneel hertekenen tijdens het rekenen; het rekenen zelf blijft echt
    for r in v3d()[1].regions:
        if r.type=='UI': r.tag_redraw()
M.CLICKTOGETHER_OT_touch.redraw=staticmethod(_paneel)
def seconden(): return int(ct.result.split('(')[1].split()[0])
"""
BEGONNEN = "STAT['progress']>=0 or bool(ct.result)"; KLAAR = "STAT['progress']<0 and bool(ct.result)"
DRUK = "with hier(): bpy.ops.click_together.touch('INVOKE_DEFAULT')"
def los(v): return f"ct.first,ct.second=A,B; ct.pose='handhold'; ct.variation={v}\nbpy.ops.click_together.touch()\nprint('UITSLAG',ct.result,flush=True)\nassert ct.good, ct.result\nfor o in bpy.context.selected_objects: o.select_set(False)\nbpy.context.view_layer.objects.active=None\n"
def raakt(a): return a.eis("They touch", "ct.good and ct.result.startswith('They touch')", "", esc=False).meet("seconden", "seconden()").meet("melding", "ct.result")
def rekenen(a, **k): return a.eis("rekent", BEGONNEN, DRUK, esc=False).d("reken", klaar=KLAAR, **k)

# ---------- T3: kiezen en drukken ----------
a = L().film(False).py(PAAR).beeld(.1, **KIJK).film(True).merk("beide").klik(dict(punt3d=[-1.4, 0, 1.15]), .6).klik(dict(punt3d=[0, 0, 1.2]), .6, .4, met="shift")
a.eis("beide gekozen, A actief", "{van(o) for o in bpy.context.selected_objects}=={A,B} and van(bpy.context.view_layer.objects.active)==A", "kies(B.name,A.name)")
a.merk("tab").toets("n", .5).klik(dict(tab="Click Together"), .7, .4).merk("use", .1).tekst("Use Selected", "paneel", .6, .5)
a.eis("Use Selected", "ct.first==A and ct.second==B", "ct.first,ct.second=A,B").merk("houding", .1).tekst("Handshake", "paneel", .5, .4).tekst("Holding Hands", "nieuw", .5, .5)
a.eis("Holding Hands", "ct.pose=='handhold'", "ct.pose='handhold'").merk("druk", .1).tekst("Make Them Touch", "paneel", .6, .05).merk("zoeken", 0)
raakt(rekenen(a, om=.5)).merk("raakt", .4).muis(dict(tekst="They touch", vak="paneel", dx=130, dy=14), .7).wacht(.4).beeld(3.6, kijk=[180, 3], midden=[-.2, 0, 1.2], afstand=1.5).wacht(.8).uit("T3")

# ---------- T4: rondkijken ----------
HAND = [dict(bot="CharacterA/J_Bip_L_Hand", deel=0), dict(bot="CharacterB/J_Bip_R_Hand", deel=0), dict(bot="CharacterA/J_Bip_L_Middle2", deel=0), dict(bot="CharacterB/J_Bip_R_Middle2", deel=0)]
a = raakt(L().film(False).py(PAAR).py(los(0))).beeld(.1, kijk=[180, 3], midden=[-.2, 0, 1.12], afstand=1.75).muis([1180, 900], .1).film(True).merk("erheen").beeld(2.1, midden=HAND, afstand=.30, kijk=[180, 6]).wacht(.4)
a.merk("rond", 0).beeld(2.4, kijk=[211, 18]).beeld(2.4, kijk=[182, 44]).wacht(.3).merk("dichtbij", 0).beeld(2.2, kijk=[186, 14], afstand=.19).wacht(.6).uit("T4")

# ---------- T5: andere variatie ----------
a = L().film(False).py(PAAR).py(los(0)).beeld(.1, kijk=[180, 3], midden=[-.2, 0, 1.15], afstand=1.75).toets("n", .3).klik(dict(tab="Click Together"), .5).muis([700, 800], .1).film(True)
a.merk("getal", .4).tekst("Variation", "paneel", .8, .3, dx=300).toets("ctrl+a", .1).d("typ", tekst="1").wacht(.2).toets("Return", .3).eis("Variation 1", "ct.variation==1", "ct.variation=1")
a.merk("weer", .1).tekst("Make Them Touch", "paneel", .6, .05); raakt(rekenen(a, om=.8).py("v3d()[1].tag_redraw()")).merk("klaar", .3).muis(dict(tekst="They touch", vak="paneel", dx=130, dy=20), .6).wacht(1.4).uit("T5", ui_scale=1.7)

# ---------- T6: hoofden draaien ----------
HOOFD = """
from mathutils import Matrix
for o in (A,B):
    for b in o.pose.bones:
        if any(w in b.name for w in ('Thumb','Index','Middle','Ring','Little','Bust','Eye','Shoulder','Toe')): b.hide=True
ov.show_bones=True
def hoofd(o): return o.matrix_world@o.pose.bones['J_Bip_C_Head'].head
def kijkt(o,a):
    # hoeveel het hoofd naar de ander gedraaid staat, in graden (min = weg van de ander)
    pb=o.pose.bones['J_Bip_C_Head']; r=(o.matrix_world@pb.matrix@pb.bone.matrix_local.inverted()).to_3x3(); v=r@Vector((0,1,0)); w=o.matrix_world.to_3x3()@Vector((0,1,0)); n=hoofd(a)-hoofd(o)
    h=lambda q: math.atan2(q.y,q.x); g=lambda x:(math.degrees(x)+180)%360-180
    return g(h(v)-h(w))*(1 if g(h(n)-h(w))>0 else -1)
def keer(o,a,graden):
    pb=o.pose.bones['J_Bip_C_Head']; w=o.matrix_world.to_3x3()@Vector((0,1,0)); n=hoofd(a)-hoofd(o); s=1 if w.x*n.y-w.y*n.x>0 else -1
    m=o.matrix_world@pb.matrix; T=Matrix.Translation(m.translation); pb.matrix=o.matrix_world.inverted()@T@Matrix.Rotation(math.radians(s*(graden-kijkt(o,a))),4,'Z')@T.inverted()@m; bpy.context.view_layer.update()
RUST_B=kijkt(B,A); print('RUST',round(RUST_B,1),round(kijkt(A,B),1),flush=True)
"""
a = raakt(L().film(False).py(PAAR).py(los(0))).py(HOOFD).beeld(.1, kijk=[184, 5], midden=[-.2, 0, 1.12], afstand=1.75).film(True).merk("pose").klik(dict(bot="CharacterA/J_Bip_C_Chest"), .5).klik(dict(bot="CharacterB/J_Bip_C_Chest"), .5, .3, met="shift").toets("ctrl+Tab", .5)
a.eis("Pose Mode met beide", "bpy.context.mode=='POSE' and A.mode=='POSE' and B.mode=='POSE'", "kies(A.name,B.name)\nwith hier(): bpy.ops.object.mode_set(mode='POSE')")
KOP = "CharacterB/J_Bip_C_Head"          # proefdraai buiten beeld: welke kant op draait het hoofd als de muis naar rechts gaat?
a.film(False).klik(dict(bot=KOP), .3, .1).muis(dict(bot=KOP, deel=0, dx=0, dy=-150), .2).toets("r", .2).toets("z", .2).muis(dict(bot=KOP, deel=0, dx=80, dy=-127), .5).wacht(.2)
a.py("bpy.context.view_layer.update(); proef=kijkt(B,A)-RUST_B; KANT=1 if proef>0 else -1; film['metingen']['proefdraai']=round(proef,1); print('PROEFDRAAI',round(RUST_B,1),round(proef,1),flush=True)").toets("Escape", .4).film(True)
for n, wie, ander, x in (("hoofd1", "B", "A", "80*KANT"), ("hoofd2", "A", "B", "-80*KANT")):
    b = f"Character{wie}/J_Bip_C_Head"; a.merk(n, .1).klik(dict(bot=b), .5, .1).eis("hoofd gekozen", f"bpy.context.active_pose_bone==bot_van({b!r})[1]", f"for p in bpy.context.selected_pose_bones or []: p.select=False\nbpy.context.view_layer.objects.active={wie}; {wie}.data.bones.active=bot_van({b!r})[1].bone; bot_van({b!r})[1].select=True", esc=False)
    a.muis(dict(bot=b, deel=0, dx=0, dy=-150), .25).toets("r", .1).toets("z", .1).muis(dict(bot=b, deel=0, dx=x, dy=-127), .9).klik(dict(rel=[1, 0]), .05, .2).eis(f"hoofd {wie} naar de ander", f"12<kijkt({wie},{ander})<60", f"keer({wie},{ander},30)")
a.film(False).py("ov.show_bones=False").film(True).merk("samen", .2).beeld(2.4, midden=[-.2, 0, 1.22], afstand=1.25, kijk=[182, 4]).wacht(1.0).uit("T6")

# ---------- T7: de gewone manier ----------
GEWOON = f"DUO='{DUO}'\n" + """
import re
from mathutils import Matrix,Quaternion
def bij(): bpy.context.view_layer.update()
R=[]
for n,x in (('A',-.31),('B',.31)):
    oud=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=DUO+'/Character'+n+'.glb',bone_heuristic='TEMPERANCE')
    o=next(q for q in bpy.data.objects if q not in oud and q.type=='ARMATURE'); o.name='Character'+n; o.rotation_mode='XYZ'; o.rotation_euler=(0,0,math.pi); o.location=(x,0,0); R.append(o)
A,B=R; bij()
def P(o,b): return o.matrix_world@o.pose.bones[b].head
def zet(o,b,g):
    pb=o.pose.bones[b]; pb.rotation_mode='QUATERNION'; r=(o.matrix_world.to_3x3()@pb.matrix.to_3x3()).to_quaternion()
    pb.rotation_quaternion=pb.rotation_quaternion@(r.inverted()@Quaternion((0,1,0),math.radians(g))@r); bij()
for o in R: zet(o,'J_Bip_L_UpperArm',74); zet(o,'J_Bip_R_UpperArm',-74)
QA=A.pose.bones['J_Bip_L_UpperArm'].rotation_quaternion.copy(); QB=B.pose.bones['J_Bip_R_UpperArm'].rotation_quaternion.copy()
def doel(o,s,op):                                     # waar komt de hand als de arm `op` graden omhoog gaat
    h,t=P(o,'J_Bip_%s_UpperArm'%s),P(o,'J_Bip_%s_Middle1'%s); return h+Matrix.Rotation(math.radians(-op if s=='L' else op),3,'Y')@(t-h)
GA=28; pA=doel(A,'L',GA); GB=min((g/4 for g in range(0,240)),key=lambda g:abs(doel(B,'R',g).z-pA.z)); pB=doel(B,'R',GB)
A.location.x-=(pA.x-pB.x)/2; B.location.x+=(pA.x-pB.x)/2; B.location.y+=.13+pA.y-pB.y; bij()      # van voren samen, in de diepte 13 cm uit elkaar
HAND1=doel(A,'L',GA); print('GEWOON',GA,GB,tuple(HAND1),tuple(doel(B,'R',GB)),flush=True)
stokjes(); belicht()
c=bpy.data.collections.get('glTF_not_exported')
if c: bpy.context.view_layer.layer_collection.children[c.name].exclude=True
for o in bpy.context.view_layer.objects:
    if o.type=='ARMATURE':
        for b in o.pose.bones:
            if re.search('Leg|Foot|Toe|Index|Middle|Ring|Little|Thumb',b.name): b.hide=True
    if o.type=='EMPTY': o.hide_set(True)
    o.select_set(False)
bpy.context.view_layer.objects.active=None; v3d()[1].spaces.active.shading.studiolight_intensity=.62
"""
M2 = "J_Bip_L_Middle2", "J_Bip_R_Middle2"
a = L().film(False).py(GEWOON).beeld(.05, kijk="voor", ortho=True, midden=[.02, 0, 1.3], afstand=1.62).film(True).merk("arm").klik(dict(bot="CharacterA/J_Bip_C_Chest"), .4).klik(dict(bot="CharacterB/J_Bip_C_Chest"), .4, met="shift").toets("ctrl+Tab", .5)
a.eis("Pose Mode met beide", "bpy.context.mode=='POSE' and A.mode=='POSE' and B.mode=='POSE'", "kies(A.name,B.name)\nwith hier(): bpy.ops.object.mode_set(mode='POSE')").d("bot_echt", bot="CharacterA/J_Bip_L_UpperArm", graden="GA", duur=1.1).d("bot_echt", bot="CharacterB/J_Bip_R_UpperArm", graden="-GB", duur=1.1)
a.eis("handen van voren samen", "(lambda p,q: math.hypot(p.x-q.x,p.z-q.z)<.05 and abs(p.y-q.y)>.08)(P(A,'J_Bip_L_Middle1'),P(B,'J_Bip_R_Middle1'))", "A.pose.bones['J_Bip_L_UpperArm'].rotation_quaternion=QA; B.pose.bones['J_Bip_R_UpperArm'].rotation_quaternion=QB; bij(); zet(A,'J_Bip_L_UpperArm',-GA); zet(B,'J_Bip_R_UpperArm',GB)")
a.merk("voorkant", 0).beeld(1.8, midden=dict(py="(HAND1[0],HAND1[1],HAND1[2]+.05)"), zoom=2.2).wacht(.4).film(False).beeld(.05, ortho=False).film(True)
a.merk("gat", 0).beeld(1.8, midden=[dict(bot="CharacterA/" + M2[0]), dict(bot="CharacterB/" + M2[1])], kijk=[6, 72], zoom=1.45).wacht(.6)
a.merk("erdoor", 0).beeld(.9, midden=[dict(bot="CharacterA/" + M2[0]), dict(bot="CharacterA/" + M2[0]), dict(bot="CharacterB/" + M2[1])], kijk=[28, 48], zoom=1.35)
a.d("richt", bot="CharacterB/J_Bip_R_UpperArm", punt=dict(bot="CharacterB/J_Bip_R_Middle1"), doel=dict(bot="CharacterA/J_Bip_L_Middle1"), duur=1.3).wacht(.5).beeld(3.2, kijk=[2, 24], zoom=1.15).wacht(.3).uit("T7", muis_begin=[760, 800])
