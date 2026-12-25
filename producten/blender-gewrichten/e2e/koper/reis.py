"""klantroute volgens de docs: blender -b --python reis.py -- model uit hoogte_m [stap,...]"""
import bpy, sys, os, json, time, io, contextlib, re
from mathutils import Vector
a=sys.argv[sys.argv.index("--")+1:]; model,uit,h=a[0],a[1],float(a[2]); extra=set(a[3].split(",")) if len(a)>3 else set()
os.makedirs(uit,exist_ok=True); R={"model":os.path.basename(model),"h":h}
zipf=os.environ["ZIP"]; bpy.ops.extensions.package_install_files(filepath=zipf,repo="user_default",enable_on_install=True)
import importlib as _il; print("VERSIE",_il.util.find_spec("bl_ext.user_default.click_joints.betaald.benen_vast") is not None)
def op(f,**k):
    t=time.time()
    try: r=str(f(**k))
    except RuntimeError as e: r="ERR "+str(e).strip()
    return r, round(time.time()-t,1)
for o in list(bpy.data.objects):bpy.data.objects.remove(o)
if model.endswith(".fbx"): bpy.ops.import_scene.fbx(filepath=model)
elif model.endswith(".blend"): bpy.ops.wm.open_mainfile(filepath=model)
elif model.endswith(".stl"): bpy.ops.wm.stl_import(filepath=model)
else: bpy.ops.import_scene.gltf(filepath=model,bone_heuristic="TEMPERANCE")
sc=bpy.context.scene
rigs=[o for o in sc.objects if o.type=="ARMATURE"]; rig=max(rigs,key=lambda r:len(r.data.bones)) if rigs else None
ms=[o for o in sc.objects if o.type=="MESH" and not o.name.startswith("Icosphere") and o.visible_get()]
if rig: ms=[o for o in ms if o.parent==rig or any(m.type=="ARMATURE" and m.object==rig for m in o.modifiers)]
def box(obs):
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); w=[o.evaluated_get(dg).matrix_world@Vector(c) for o in obs for c in o.evaluated_get(dg).bound_box]
    return [min(v[i] for v in w) for i in range(3)],[max(v[i] for v in w) for i in range(3)]
if "rust" in extra and rig:
    rig.animation_data_clear()
    for p in rig.pose.bones: p.matrix_basis.identity()
lo,hi=box(ms); f=h/(hi[2]-lo[2])
top=rig or ms[0]
if rig:
    while top.parent and "ouder" in extra: top=top.parent
top.scale=top.scale*f
bpy.context.view_layer.update()
lo,hi=box(ms); R["maat"]=[round((hi[i]-lo[i])*1000) for i in range(3)]; R["meshes"]=[(o.name,len(o.data.polygons)) for o in ms]
body=next((o for o in ms if o.name.lower().startswith("body")),None) or max(ms,key=lambda o:len(o.data.polygons))
def kies(o):
    for x in bpy.context.view_layer.objects: x.select_set(False)
    o.select_set(True); bpy.context.view_layer.objects.active=o
kies(body)
if "geen_dicht" not in extra:
    R["check"]=op(bpy.ops.click_joints.controleer)
    if not body.get("cj_gesloten") or "altijd_dicht" in extra: R["dicht"]=op(bpy.ops.click_joints.maak_gesloten)
act=bpy.context.view_layer.objects.active; R["na_dicht"]=(act.name,len(act.data.polygons))
import numpy as np
def dump(o,pad):
    dg=bpy.context.evaluated_depsgraph_get(); e=o.evaluated_get(dg); me=e.to_mesh(); me.calc_loop_triangles()
    co=np.empty(len(me.vertices)*3); me.vertices.foreach_get("co",co); co=co.reshape(-1,3)
    M=np.array(o["_m"] if "_m" in o else o.matrix_world); M=M.reshape(4,4)
    t=np.empty(len(me.loop_triangles)*3,dtype=np.int32); me.loop_triangles.foreach_get("vertices",t)
    np.savez_compressed(pad,V=(co@M[:3,:3].T+M[:3,3])*1000*sc.unit_settings.scale_length,F=t.reshape(-1,3)); e.to_mesh_clear()
dump(act,uit+"/heel.npz")
if "beeldje" in extra:
    sc.click_joints.exportmap=uit; R["beeldje"]=op(bpy.ops.click_joints.maak_beeldje); 
else:
    if rig: R["rig"]=op(bpy.ops.click_joints.figuur_uit_rig,meer="meer" in extra)
    delen=[o for o in sc.objects if o.get("cj_deel") and o.visible_get()]
    act=bpy.context.view_layer.objects.active
    R["over"]=(act.get("cj_rig_overgeslagen","") or "").split("; ")
    import importlib; fig=importlib.import_module("bl_ext.user_default.click_joints.betaald.figuur"); 
    R["gew"]=[fig.regel(x) for x in fig.figuur_gewrichten(sc.objects,fig.figuur_naam(act))]
    R["rec"]=[x for x in fig.figuur_gewrichten(sc.objects,fig.figuur_naam(act))]
    R["delen"]=[{"naam":o.name,"lid":o.get("cj_lid"),**{k:(list(o[k]) if hasattr(o[k],"__len__") and not isinstance(o[k],str) else o[k]) for k in o.keys() if k.startswith("cj_") and not hasattr(o[k],"keys") and k not in("cj_rig_overgeslagen",)}} for o in delen]
    if delen:
        m=uit+"/stl"; os.makedirs(m,exist_ok=True); [os.remove(m+"/"+x) for x in os.listdir(m)]
        sc.click_joints.exportmap=m; R["export"]=op(bpy.ops.click_joints.exporteer); R["n_stl"]=len(os.listdir(m))
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=uit+"/f.blend",compress=True)
json.dump(R,open(uit+"/r.json","w"),indent=1,default=str)
print("REIS",R["model"],R["maat"],R.get("dicht"),R.get("rig"),len(R.get("gew",[])),R.get("beeldje"))
