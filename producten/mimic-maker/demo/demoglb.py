import sys; sys.path.insert(0,'/home/user/m/t'); from lib import *
import mimic_maker; reset(); mimic_maker.register(); os.makedirs('web/d',exist_ok=True)
L=[('chest',dict()),('pumpkin_orange',dict(style='UNDEAD',eyes=1,seed=4)),('food_burger',dict(pupil='ROUND')),('fridge_B',dict(style='VOID')),('armchair',dict(style='CANDY',teeth='BLUNT',pupil='ROUND')),('keg',dict(style='VENOM',teeth='SHARK',eyes=3)),('book_single',dict(teeth='NEEDLE',eyes=6,seed=3)),('stool',dict(style='UNDEAD',seed=2))]
base={k:D[k] for k in mimic_maker.KEYS}
for n,kw in L:
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    obs=load(n)
    for o in bpy.context.selected_objects: o.select_set(False)
    for o in obs: o.select_set(True)
    bpy.context.view_layer.objects.active=obs[0]; s=bpy.context.scene.mimic; s.live=False; s.together=True; s.folder='/home/user/m/web/d'
    for k,v in {**base,**kw}.items(): setattr(s,k,v)
    bpy.ops.mimic.make(); r=bpy.context.object; r.name=n; bpy.ops.mimic.export()
