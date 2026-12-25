"""vijandige handelingen; blender -b --python vijand.py -- uitmap"""
import bpy,sys,os,json,time,importlib,glob,zipfile
import numpy as np, bmesh, math
from mathutils import Vector,Matrix
uit=sys.argv[sys.argv.index("--")+1]; os.makedirs(uit,exist_ok=True)
bpy.ops.extensions.package_install_files(filepath=os.environ["ZIP"],repo="user_default",enable_on_install=True)
M=lambda n:importlib.import_module("bl_ext.user_default.click_joints."+n)
sc=bpy.context.scene; vl=lambda:bpy.context.view_layer
def leeg():
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    for c in list(bpy.data.collections): bpy.data.collections.remove(c)
    sc.unit_settings.scale_length=1.0
def kies(o):
    vl().update()
    for x in vl().objects: x.select_set(False)
    o.select_set(True); vl().objects.active=o
def staaf(naam="Arm",L=.12,r=.012,mat=None,kegel=False):
    bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=64,radius1=r,radius2=r*(.6 if kegel else 1),depth=L)
    bmesh.ops.subdivide_edges(bm,edges=[e for e in bm.edges if abs(e.verts[0].co.z-e.verts[1].co.z)>L*.5],cuts=20)
    bmesh.ops.triangulate(bm,faces=bm.faces[:]); me=bpy.data.meshes.new(naam); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new(naam,me); sc.collection.objects.link(o)
    if mat is not None: o.matrix_world=mat
    kies(o); return o
def op(f,**k):
    try: return str(f(**k))
    except RuntimeError as e: return "ERR "+str(e).strip()[:200]
def delen(): vl().update(); return [o for o in sc.objects if o.get("cj_deel") and o.visible_get()]
def cur(p,z=(0,0,1)): sc.cursor.matrix=Matrix.Translation(p)@Vector(z).to_track_quat('Z','Y').to_matrix().to_4x4()
def uitvoer(n,fmt="STL"):
    m=f"{uit}/{n}"; os.makedirs(m,exist_ok=True); [os.remove(x) for x in glob.glob(m+"/*")]
    i=sc.click_joints; i.exportmap=m
    for k in i.bl_rna.properties:
        if k.type=="ENUM" and any(e.identifier in("STL","MF3","3MF") for e in k.enum_items): 
            ids=[e.identifier for e in k.enum_items]; setattr(i,k.identifier,"STL" if fmt=="STL" else [x for x in ids if x!="STL"][0])
    r=op(bpy.ops.click_joints.exporteer); return r,sorted(os.listdir(m))
def pr(*a): print("VIJAND",*a,flush=True)
I=sc.click_joints; I.as_bron="CURSOR"
def test(naam):
    def w(f):
        leeg(); sc.click_joints.as_bron="CURSOR"; sc.click_joints.uit_elkaar=True
        try: pr(naam,"|",*[x for x in f()])
        except Exception as e:
            import traceback; pr(naam,"| CRASH",repr(e)[:200],traceback.format_exc()[-300:].replace("\n"," / "))
    return w
def inv(f,**k): return op(lambda **q:f("INVOKE_DEFAULT",**q),**k)
@test("twee gewrichten met Exploded view aan (knop)")
def _():
    o=staaf(L=.2); cur((0,0,-.05)); a=inv(bpy.ops.click_joints.plaats); d=[x for x in delen() if x["cj_deel"]=="B"][0]; kies(d); v=max((d.matrix_world@Vector(c)).z for c in d.bound_box); versch=v-.1
    cur((0,0,.04+versch)); b=inv(bpy.ops.click_joints.plaats); D=delen(); c=[tuple(x.get("cj_centrum",())) for x in D]; return a,b,"verschoven mm",round(versch*1000,2),"middens z",sorted({round(q[2]*1000,1) for q in c if q}),len(D),uitvoer("twee")
@test("tweede scharnier met Exploded view aan (knop)")
def _():
    o=staaf(L=.2); cur((0,0,-.05)); a=inv(bpy.ops.click_joints.plaats_scharnier); d=[x for x in delen() if x["cj_deel"]=="B"][0]; kies(d); versch=max((d.matrix_world@Vector(c)).z for c in d.bound_box)-.1
    cur((0,0,.04+versch)); b=inv(bpy.ops.click_joints.plaats_scharnier); return a,b,"verschoven mm",round(versch*1000,2),"z",sorted({round(x["cj_scharnier_punt"][2]*1000,1) for x in delen() if "cj_scharnier_punt" in x}),len(delen())
@test("preset elleboog op verschoven deel (knop)")
def _():
    o=staaf(L=.2); cur((0,0,-.05)); a=inv(bpy.ops.click_joints.plaats_scharnier); d=[x for x in delen() if x["cj_deel"]=="B"][0]; kies(d); versch=max((d.matrix_world@Vector(c)).z for c in d.bound_box)-.1
    cur((0,0,.04+versch)); b=inv(bpy.ops.click_joints.plaats_preset,deel="ELBOW"); return a,b,"verschoven mm",round(versch*1000,2),"z",sorted({round(x["cj_scharnier_punt"][2]*1000,1) for x in delen() if "cj_scharnier_punt" in x}),len(delen())
@test("tweede scharnier met Bend 60 aan (knop)")
def _():
    o=staaf(L=.2); cur((0,0,-.05)); a=inv(bpy.ops.click_joints.plaats_scharnier); d=[x for x in delen() if x["cj_deel"]=="B"][0]; kies(d)
    p=[q.identifier for q in d.bl_rna.properties if "cj" in q.identifier]+[q.identifier for q in sc.click_joints.bl_rna.properties]+[q for q in dir(bpy.context.window_manager) if q.startswith("cj")]
    for h in (sc.click_joints,bpy.context.window_manager,d):
        for q in ("scharnier_graden","cj_scharnier_graden","pose_scharnier","cj_buig","cj_bend"):
            if hasattr(h,q): setattr(h,q,60)
    vl().update(); mw=d.matrix_world.copy(); em=M("uit_elkaar").echte_matrix(d); wens=mw@em.inverted()@Vector((0,0,.04)); as_=(mw.to_3x3()@em.to_3x3().inverted()@Vector((0,0,1)))
    cur(wens,as_); b=inv(bpy.ops.click_joints.plaats_scharnier); return a,b,"z",sorted({round(x["cj_scharnier_punt"][2]*1000,1) for x in delen() if "cj_scharnier_punt" in x}),p[-14:]
@test("schaal 0.01 op object")
def _():
    o=staaf(L=12,r=1.2,mat=Matrix.Scale(.01,4)); cur((0,0,0)); return op(bpy.ops.click_joints.plaats),[tuple(round(1000*v,1) for v in d.dimensions) for d in delen()],uitvoer("schaal")
@test("ongelijke schaal 1,1,2")
def _():
    o=staaf(L=.06,mat=Matrix.Diagonal((1,1,2,1))); cur((0,0,0)); return op(bpy.ops.click_joints.plaats),[tuple(round(1000*v,1) for v in d.dimensions) for d in delen()]
@test("gespiegeld -1")
def _():
    o=staaf(mat=Matrix.Diagonal((-1,1,1,1)),kegel=True); cur((0,0,0)); return op(bpy.ops.click_joints.plaats_scharnier),len(delen()),uitvoer("spiegel")
@test("scene in mm (unit scale .001)")
def _():
    sc.unit_settings.scale_length=.001; o=staaf(L=120,r=12); cur((0,0,0)); return op(bpy.ops.click_joints.plaats),[tuple(round(v,1) for v in d.dimensions) for d in delen()],uitvoer("mm")
@test("gelijke namen na export")
def _():
    o=staaf("Arm/links"); cur((0,0,0)); a=op(bpy.ops.click_joints.plaats); o=staaf("Arm:links",mat=Matrix.Translation((.1,0,0))); cur((.1,0,0)); b=op(bpy.ops.click_joints.plaats); return a,b,[d.name for d in delen()],uitvoer("naam")
@test("rare namen")
def _():
    o=staaf("腕 é/\\*?"); cur((0,0,0)); a=op(bpy.ops.click_joints.plaats); return a,uitvoer("raar"),uitvoer("raar3",fmt="3MF")
@test("cursor buiten de mesh")
def _():
    o=staaf(); cur((.1,0,0)); return op(bpy.ops.click_joints.plaats),op(bpy.ops.click_joints.plaats_scharnier),op(bpy.ops.click_joints.plaats_preset,deel="NECK"),len(delen())
@test("cursor bij het uiteinde")
def _():
    o=staaf(); cur((0,0,.058)); return op(bpy.ops.click_joints.plaats),op(bpy.ops.click_joints.plaats_scharnier),len(delen())
@test("lege mesh / leeg object")
def _():
    o=bpy.data.objects.new("leeg",bpy.data.meshes.new("leeg")); sc.collection.objects.link(o); kies(o); return op(bpy.ops.click_joints.plaats),op(bpy.ops.click_joints.controleer),op(bpy.ops.click_joints.maak_gesloten),op(bpy.ops.click_joints.maak_beeldje),op(bpy.ops.click_joints.figuur_uit_rig)
@test("vlak zonder dikte")
def _():
    bpy.ops.mesh.primitive_grid_add(size=.1); o=vl().objects.active; return op(bpy.ops.click_joints.controleer),op(bpy.ops.click_joints.maak_gesloten),op(bpy.ops.click_joints.maak_beeldje)
@test("edit mode")
def _():
    o=staaf(); cur((0,0,0)); bpy.ops.object.mode_set(mode="EDIT"); r=op(bpy.ops.click_joints.plaats); bpy.ops.object.mode_set(mode="OBJECT"); return r,len(delen())
@test("shape keys en modifier")
def _():
    o=staaf(); o.shape_key_add(name="Basis"); k=o.shape_key_add(name="dik"); k.value=1
    for v in k.data: v.co=Vector((v.co.x*1.3,v.co.y*1.3,v.co.z))
    o.modifiers.new("s","SUBSURF").levels=1; cur((0,0,0)); return op(bpy.ops.click_joints.plaats),[tuple(round(1000*v,1) for v in d.dimensions) for d in delen()]
@test("bewaren en openen, dan exporteren")
def _():
    o=staaf(); cur((0,0,0)); a=op(bpy.ops.click_joints.plaats_scharnier); p=uit+"/t.blend"; bpy.ops.wm.save_as_mainfile(filepath=p); bpy.ops.wm.open_mainfile(filepath=p); global sc; sc=bpy.context.scene; return a,len(delen()),uitvoer("open")
@test("beeldje van blokkenpop met schaal .002")
def _():
    o=staaf(L=60,r=8,mat=Matrix.Scale(.002,4)); r=op(bpy.ops.click_joints.maak_beeldje); vl().update(); x=vl().objects.active; return r,x.name,tuple(round(1000*v,1) for v in x.dimensions)
@test("teststrips")
def _():
    r=[]; 
    for s in("KOGEL","SCHARNIER","OPENING"): r.append(op(bpy.ops.click_joints.testkaart,soort=s))
    return r,len(delen()),len(uitvoer("strip")[1])
@test("alles weg na export, map weg")
def _():
    o=staaf(); cur((0,0,0)); op(bpy.ops.click_joints.plaats); sc.click_joints.exportmap="/proc/nietbestaand/x"; return (op(bpy.ops.click_joints.exporteer),)
