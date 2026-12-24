# blender -b --python los.py -- a b pose var uit
import bpy,sys,math,time,json
a,b,pose,var,uit=sys.argv[sys.argv.index('--')+1:]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.extensions.package_install_files(filepath='/tmp/cz/click_together-0.1.4.zip',repo='user_default',enable_on_install=True)
R=[]
for v,x in((a,-.6),(b,.6)):
    old=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=f'/tmp/film/figs/v{v}.glb',bone_heuristic='TEMPERANCE')
    r=[o for o in bpy.data.objects if o not in old and o.type=='ARMATURE'][0];r.location.x=x;r.name='Character'+'AB'[len(R)];R.append(r)
bpy.context.view_layer.update()
s=bpy.context.scene.click_together;s.first,s.second=R;s.pose=pose;s.variation=int(var)
t=time.time();bpy.ops.click_together.touch();print('UITSLAG',a,b,pose,var,s.result,round(time.time()-t))
for m in list(bpy.data.objects):
    if m.name.startswith('Icosphere'): bpy.data.objects.remove(m)
bpy.ops.wm.save_as_mainfile(filepath=uit+'.blend')
