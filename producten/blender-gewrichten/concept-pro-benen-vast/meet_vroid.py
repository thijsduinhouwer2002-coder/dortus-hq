"""Meet per snede of er een deel ontstaat met beide schenen maar niet beide dijen. Zie LEESMIJ.md.
  blender [-b] --factory-startup --python meet_vroid.py -- <vrm als glb> <graden per dijbeen> <RIG|KNEE|H90|BALL>
RIG mag zonder venster, de andere knoppen hebben een venster nodig (xvfb-run). De add-on staat al in het profiel."""
import bpy,sys,time,importlib,os,json,traceback
from math import radians
from mathutils import Matrix,Vector
import addon_utils
pad,hoek,knop=sys.argv[sys.argv.index("--")+1:][:3]; hoek=float(hoek); H=float(os.environ.get("HOOGTE","200"))
addon_utils.enable("bl_ext.user_default.click_joints",default_set=True)
P="bl_ext.user_default.click_joints."
bpy.context.preferences.view.show_splash=False
VENSTER=not bpy.app.background
if VENSTER:
    W=bpy.context.window_manager.windows[0]; A=next(a for a in W.screen.areas if a.type=="VIEW_3D"); RG=next(r for r in A.regions if r.type=="UI")
def main():
    global C,sc,rig,body
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    us=bpy.context.scene.unit_settings; us.system="METRIC"; us.scale_length=.001; us.length_unit="MILLIMETERS"
    bpy.ops.import_scene.gltf(filepath=pad)
    C=bpy.context; sc=C.scene
    for o in list(sc.objects):
        if o.name.startswith("Icosphere"): bpy.data.objects.remove(o)
    rig=next(o for o in sc.objects if o.type=="ARMATURE")
    ms=[o for o in sc.objects if o.type=="MESH"]
    def kies(obs,a):
        for o in C.view_layer.objects:
            if o is not None: o.select_set(False)
        for o in obs: o.select_set(True)
        C.view_layer.objects.active=a; C.view_layer.update()
    C.view_layer.update()
    zs=[(o.matrix_world@Vector(c)).z for o in ms for c in o.bound_box]
    rig.scale=rig.scale*(H/(max(zs)-min(zs))); C.view_layer.update()
    kies(list(sc.objects),rig); bpy.ops.object.transform_apply(location=False,rotation=True,scale=True)
    body=max(ms,key=lambda o:len(o.data.polygons)); kies(ms,body)
    if len(ms)>1: bpy.ops.object.join()
    body=C.view_layer.objects.active
    kop=lambda b: rig.matrix_world@rig.pose.bones[b].head
    if hoek:
        mid=(kop("J_Bip_L_UpperLeg").x+kop("J_Bip_R_UpperLeg").x)/2
        for k in "LR":
            for b,g in ((f"J_Bip_{k}_UpperLeg",hoek),(f"J_Bip_{k}_Foot",-hoek)):
                p=kop(b); t=-1 if kop(f"J_Bip_{k}_UpperLeg").x>mid else 1
                pb=rig.pose.bones[b]
                pb.matrix=rig.matrix_world.inverted()@Matrix.Translation(p)@Matrix.Rotation(radians(g)*t,4,"Y")@Matrix.Translation(-p)@rig.matrix_world@pb.matrix; C.view_layer.update()
    inst=sc.click_joints; inst.voxel_mm=.5; inst.uit_elkaar=False
    try: bpy.ops.click_joints.maak_gesloten()
    except RuntimeError as e: print("## dicht:",str(e)[:200])
    body=C.view_layer.objects.active
    if not any(m.type=="ARMATURE" for m in body.modifiers): body.modifiers.new("Armature","ARMATURE").object=rig
    C.view_layer.update()
    hl=importlib.import_module(P+"betaald.heup_lijm"); R=importlib.import_module(P+"betaald.rig"); F=importlib.import_module(P+"betaald.figuur")
    def punten():
        u={}
        for k in "LR":
            kn,en=kop(f"J_Bip_{k}_LowerLeg"),kop(f"J_Bip_{k}_Foot"); hp=kop(f"J_Bip_{k}_UpperLeg")
            u["scheen"+k]=kn+.75*(en-kn); u["dij"+k]=hp+.45*(kn-hp); u["knie"+k]=kn
        return u
    def vol(d):
        import bmesh
        b=bmesh.new(); b.from_mesh(d.data); v=b.calc_volume(signed=True); b.free(); return v
    def inhoud(d):
        b=R.bvh_van(d,C.evaluated_depsgraph_get()); return [n for n,q in punten().items() if hl._binnen(b,q)]
    def lijst(tag):
        fout=0
        for d in [o for o in sc.objects if o.type=="MESH" and o.visible_get() and o.get("cj_deel")]:
            i=inhoud(d); los=not any(x.startswith("dij") for x in i); beide={"scheenL","scheenR"}<=set(i)
            slecht=beide and los; fout+=slecht
            print("##  ",tag,d.name[:28],d.get("cj_deel"),d.get("cj_soort"),d.get("cj_passing"),"in:",i,"dim",[round(x) for x in d.dimensions],"plek",[round(x,1) for x in d.matrix_world.translation],"vol",round(vol(d)/1000,1),"*** BEIDE BENEN" if slecht else "",flush=True)
        return fout
    t=time.time(); naam=os.path.basename(pad)
    print("## START",naam,"hoek",hoek,knop,"vlakken",len(body.data.polygons),"in lijf",inhoud(body),flush=True)
    if knop=="RIG":
        kies([body],body)
        try: a=bpy.ops.click_joints.figuur_uit_rig()
        except RuntimeError as e: a="FOUT "+str(e)[:300]
        al=F.figuur_gewrichten(sc.objects,body.name)
        over=next((o["cj_rig_overgeslagen"] for o in sc.objects if o.get("cj_rig_overgeslagen")),"")
        f=lijst("rig")
        print("## UITSLAG",naam,hoek,knop,a,len(al),"gewrichten",[x["naam"] for x in al],"overgeslagen:",over,"fout",f,round(time.time()-t),"s",flush=True)
    else:
        f=n=0
        for k in "LR":
            voor={o.name for o in bpy.data.objects}; kies([body],body)
            kn,en=kop(f"J_Bip_{k}_LowerLeg"),kop(f"J_Bip_{k}_Foot")
            # zoals Shift + rechtsklik van voren op de knie: op de huid
            b=R.bvh_van(body,C.evaluated_depsgraph_get()); raak=b.ray_cast(Vector((kn.x,kn.y-10*H,kn.z)),Vector((0,1,0)))[0]
            sc.cursor.matrix=Matrix.Translation(raak or kn); m=""
            from mathutils import Euler
            r3=A.spaces.active.region_3d; r3.view_perspective='ORTHO'; r3.view_rotation=Euler((radians(90),0,0)).to_quaternion(); r3.view_location=kn; r3.view_distance=400; r3.update()
            try:
              with C.temp_override(window=W,area=A,region=RG):
                if knop=="KNEE": a=bpy.ops.click_joints.plaats_preset("INVOKE_DEFAULT",deel="KNEE")
                elif knop=="H90": a=bpy.ops.click_joints.plaats_scharnier("INVOKE_DEFAULT",stand="90")
                else: a=bpy.ops.click_joints.plaats("INVOKE_DEFAULT")
            except RuntimeError as e: a={"FOUT"}; m=str(e)
            m=m or str(list(sc.get("cj_melding") or [""])[0])
            x=lijst(k); f+=x; nieuw=[o for o in bpy.data.objects if o.name not in voor and o.get("cj_deel")]; n+=bool(nieuw)
            print("## ",knop,k,a,"delen",len(nieuw),m.strip()[:220],flush=True)
            R.draai_terug(C,body,voor); body.hide_set(False)
        print("## UITSLAG",naam,hoek,knop,n,"geplaatst",f,"door beide benen",round(time.time()-t),"s",flush=True)

def tik():
    try: main()
    except Exception: print("## "+traceback.format_exc().replace("\n","\n## "),flush=True)
    sys.stdout.flush(); os._exit(0)
if VENSTER: bpy.app.timers.register(tik,first_interval=1)
else: tik()
