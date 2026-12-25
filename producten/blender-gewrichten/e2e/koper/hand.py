"""blender -b --python hand.py -- model uitmap hoogte: elk lichaamsdeel los, zoals een koper zonder skelet: cursor op de huid van voren, knop van dat lichaamsdeel"""
import bpy,sys,os,json,time,importlib,numpy as np
from mathutils import Vector,Matrix
a=sys.argv[sys.argv.index("--")+1:]; model,uit,h=a[0],a[1],float(a[2]); 
bpy.ops.extensions.package_install_files(filepath=os.environ["ZIP"],repo="user_default",enable_on_install=True)
import importlib as _il; print("VERSIE",_il.util.find_spec("bl_ext.user_default.click_joints.betaald.benen_vast") is not None)
M=lambda n:importlib.import_module("bl_ext.user_default.click_joints."+n)
for o in list(bpy.data.objects):bpy.data.objects.remove(o)
if model.endswith(".fbx"): bpy.ops.import_scene.fbx(filepath=model)
else: bpy.ops.import_scene.gltf(filepath=model,bone_heuristic="TEMPERANCE")
sc=bpy.context.scene; rig=max([o for o in sc.objects if o.type=="ARMATURE"],key=lambda r:len(r.data.bones))
rig.animation_data_clear()
for p in rig.pose.bones: p.matrix_basis.identity()
bpy.context.view_layer.update()
ms=[o for o in sc.objects if o.type=="MESH" and not o.name.startswith("Icosph") and (o.parent==rig or any(m.type=="ARMATURE" and m.object==rig for m in o.modifiers))]
dg=bpy.context.evaluated_depsgraph_get(); w=[(o.evaluated_get(dg).matrix_world@Vector(c)).z for o in ms for c in o.evaluated_get(dg).bound_box]
rig.scale=rig.scale*(h/(max(w)-min(w))); bpy.context.view_layer.update()
def kies(o):
    bpy.context.view_layer.update()
    for x in bpy.context.view_layer.objects:
        if x: x.select_set(False)
    o.select_set(True); bpy.context.view_layer.objects.active=o
kies(max(ms,key=lambda o:len(o.data.polygons))); sc.click_joints.voxel_mm=0.8
bpy.ops.click_joints.maak_gesloten(); act=bpy.context.view_layer.objects.active
R=M("betaald.rig"); lijst=R.gewrichten(rig,False); plek={n:(rig.matrix_world@rig.pose.bones[b].head,rig.matrix_world@rig.pose.bones[b].tail,k) for b,k,n in lijst}
voor=R.figuur_voor(rig,lijst)
act.modifiers.clear(); act.parent=None
from mathutils.bvhtree import BVHTree
for x in list(sc.objects):
    if x is not act: bpy.data.objects.remove(x)
act.name="Figuur"; ruw=act.data.copy(); mw=act.matrix_world.copy()
b=BVHTree.FromPolygons([mw@v.co for v in ruw.vertices],[tuple(p.vertices) for p in ruw.polygons])
os.makedirs(uit,exist_ok=True); bpy.context.preferences.edit.use_global_undo=False
me=ruw; me.calc_loop_triangles(); co=np.array([mw@v.co for v in me.vertices]); t=np.array([x.vertices for x in me.loop_triangles])
for naam,(kop,staart,k) in plek.items():
    d=uit+"/"+naam.replace(" ","_"); os.makedirs(d+"/stl",exist_ok=True); [os.remove(d+"/stl/"+x) for x in os.listdir(d+"/stl")]
    for o in list(sc.objects): bpy.data.objects.remove(o)
    ob=bpy.data.objects.new("Figuur",ruw.copy()); ob.matrix_world=mw; sc.collection.objects.link(ob); kies(ob)
    kv=voor
    if k in("KNEE","ELBOW","ANKLE") and os.environ.get("ZIJ","1")=="1":
        lid=(staart-kop).normalized(); zij=Vector((1 if kop.x>0 else -1,0,0))
        kv=Vector((0,0,1)) if abs(lid.dot(zij))>.7 else zij
    hit=b.ray_cast(kop+kv*1.0,-kv)
    if hit[0] is None: continue
    sc.cursor.matrix=Matrix.Translation(hit[0])@kv.to_track_quat('Z','Y').to_matrix().to_4x4()
    r={"h":h,"naam":naam,"maat":[0,0,0]}; t0=time.time()
    # kijkrichting: scherm ontbreekt in -b, dus via de haak van de toets
    G=M("gewricht"); S=M("betaald.scharnier")
    kijk=-kv
    G.kijkrichting=(lambda c,k=None:kijk.copy()); G.kijk_regio=lambda c: type("RV",(),{"view_rotation":kv.to_track_quat('Z','Y')})()
    S.kijk_regio=G.kijk_regio
    for m in ("cursor_lid","betaald.kogel_huid"):
        mm=M(m)
        if hasattr(mm,"kijk_regio"): mm.kijk_regio=G.kijk_regio
        if hasattr(mm,"kijkrichting"): mm.kijkrichting=G.kijkrichting
    try: r["op"]=str(bpy.ops.click_joints.plaats_preset(deel=k))
    except RuntimeError as e: r["op"]="ERR "+str(e)
    r["s"]=round(time.time()-t0,1)
    delen=[o for o in sc.objects if o.get("cj_deel") and o.visible_get()]
    F=M("betaald.figuur"); ac=bpy.context.view_layer.objects.active
    r["rec"]=F.figuur_gewrichten(sc.objects,F.figuur_naam(ac)) if delen else []; r["gew"]=[F.regel(x) for x in r["rec"]]
    r["pas"]=delen[0].get("cj_passing") if delen else None; r["melding"]=[ob.get("cj_weigering")]
    r["delen"]=[{"naam":o.name,**{q:(list(o[q]) if hasattr(o[q],"__len__") and not isinstance(o[q],str) else o[q]) for q in o.keys() if q.startswith("cj_")}} for o in delen]
    r["bot"]=[list(kop*1000),list(staart*1000)]
    np.savez_compressed(d+"/heel.npz",V=co*1000,F=t)
    if delen: sc.click_joints.exportmap=d+"/stl"; bpy.ops.click_joints.exporteer()
    json.dump(r,open(d+"/r.json","w"),default=str); print("HAND",naam,r["op"],r["pas"],r["gew"],r["s"])
