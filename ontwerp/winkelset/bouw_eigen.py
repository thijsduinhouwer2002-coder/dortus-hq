"""Onze eigen figuren (robot, robot-b, hond, tekenpop) door de echte Pro, met een ongesneden kopie ORIGINEEL voor de kleuren.
FIGUUR=hond blender -b --factory-startup --python bouw_eigen.py -- <pro.zip> <uit.blend>"""
import bpy, sys, os, importlib
ARG=sys.argv[sys.argv.index("--")+1:]; ZIP,UIT=ARG[0],ARG[1]
S="C:/Users/thijs/Projects/dortus-hq/commercie/filmpjes/studio"; sys.path.insert(0,S)
if "figuur_uit_rig" not in dir(bpy.ops.click_joints):
    bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
print("[robot] pro", 'figuur_uit_rig' in dir(bpy.ops.click_joints), flush=True)
import figuur_robot as R, figuur_laden as FL
KEUZE=os.environ.get("FIGUUR","robot")
if KEUZE=="robot-b": res=R.laad_robot(220.0, stijl=R.STIJL_B)
elif KEUZE=="robot": res=R.laad_robot(220.0)
else: res=FL.laad_figuur(KEUZE)
rig,fig=res[0],res[1]
org=fig.copy(); org.data=fig.data.copy(); org.name="ORIGINEEL"; bpy.context.scene.collection.objects.link(org); org.hide_set(True); org.hide_render=True
inst=bpy.context.scene.click_joints
inst.speling_mm, inst.as_bron, inst.uit_elkaar, inst.kogel_auto = 0.2,"CURSOR",False,True
FL.actief(fig)
r=bpy.ops.click_joints.figuur_uit_rig()
delen=[o for o in bpy.context.scene.objects if o.type=="MESH" and o.get("cj_figuur") and o.visible_get()]
print("[robot] uitslag",r,"delen",len(delen),[ (o.name,o.get('cj_soort'),o.get('cj_deel')) for o in delen],flush=True)
bpy.ops.wm.save_as_mainfile(filepath=UIT); print("[robot] KLAAR",flush=True)
