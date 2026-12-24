# Maakt de modellen voor het spelletje met de echte knoppen van de add-on
import sys; sys.path.insert(0,'/home/user/m/t'); from lib import *
import mimic_maker
O='/home/user/m/spel/props/'
for n in ('chest','barrel_large','floor_tile_large','wall','wall_corner','torch_mounted','box_large','coin','stool'):
    reset()
    try: load(n)
    except SystemExit as e: print(e); continue
    obs=[o for o in bpy.data.objects]; bpy.ops.object.select_all(action='SELECT'); bpy.ops.export_scene.gltf(filepath=O+n+'.glb')
    P=np.array([(o.matrix_world@v.co)[:] for o in obs if o.type=='MESH' for v in o.data.vertices]); print(n,P.min(0).round(2),P.max(0).round(2))
for n,kw in (('chest',{}),('barrel_large',dict(style='VENOM',teeth='SHARK',eyes=3)),('stool',dict(style='VOID',teeth='NEEDLE'))):
    reset(); bpy.context.scene.render.fps=24
    if hasattr(bpy.types.Scene,'mimic'): mimic_maker.unregister()
    mimic_maker.register(); s=bpy.context.scene.mimic; s.folder=O; s.kind='GLB'
    for k,v in kw.items(): setattr(s,k,v)
    obs=load(n); bpy.ops.object.select_all(action='DESELECT')
    for o in obs: o.select_set(True)
    bpy.context.view_layer.objects.active=obs[0]
    print(bpy.ops.mimic.make(),bpy.ops.mimic.export(),bpy.context.object.name)
