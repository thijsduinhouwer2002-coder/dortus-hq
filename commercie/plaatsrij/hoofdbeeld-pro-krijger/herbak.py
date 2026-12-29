"""bakt de verf opnieuw op de bestaande delen (uv en scharniervlakken blijven): blender -b k40_bak.blend -P herbak.py"""
import bpy,os,time
src=open('/tmp/w/scr/bakG.py').read(); S=bpy.context.scene
delen=[o for o in bpy.data.objects if o.type=='MESH' and o.get('cj_lid') and '_gesloten' not in o.name]
br=[bpy.data.objects['Object_7'],bpy.data.objects['Object_9']]
for o in bpy.data.objects: o.hide_render=o not in br
for o in br: o.hide_set(False)
for o in delen: o.hide_set(False)
S.render.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.samples=1; S.cycles.use_denoising=False
B=S.render.bake; B.use_selected_to_active=True; B.cage_extrusion=.8; B.max_ray_distance=2.4; B.margin=6; B.use_clear=True
bronmat={m for o in br for m in o.data.materials if m}
exec(src[src.index('def zetpas'):src.index('heeft=lambda')])
for pas in('kleur','mr','normaal','spec'):
    t=time.time(); zetpas(pas)
    for o in delen:
        k=o['cj_lid'].replace(' ','_'); m=o.data.materials[0]; n=m.node_tree.nodes; N=4096 if k=='body' else 2048
        im=bpy.data.images.new('nieuw',N,N,is_data=pas in('mr','normaal')); oud=bpy.data.images[k+'_'+pas]
        tn=n.new('ShaderNodeTexImage'); tn.image=im; n.active=tn
        for x in o.data.materials:
            if x is not m:
                x.use_nodes=True; q=x.node_tree.nodes.get('dump') or x.node_tree.nodes.new('ShaderNodeTexImage'); q.name='dump'; q.image=bpy.data.images.get('dump') or bpy.data.images.new('dump',8,8); x.node_tree.nodes.active=q
        bpy.ops.object.select_all(action='DESELECT'); [x.select_set(True) for x in br]; o.select_set(True); bpy.context.view_layer.objects.active=o
        for x in delen: x.hide_render=x is not o
        bpy.ops.object.bake(type='NORMAL' if pas=='normaal' else 'EMIT'); im.pack()
        for q in n:
            if q.type=='TEX_IMAGE' and q.image==oud: q.image=im
        n.remove(tn); im.name=k+'_'+pas+'_2'
    print('PAS',pas,time.time()-t,flush=True)
zetpas('normaal')
bpy.ops.wm.save_as_mainfile(filepath='/tmp/w/figs/k40v_bak.blend')
