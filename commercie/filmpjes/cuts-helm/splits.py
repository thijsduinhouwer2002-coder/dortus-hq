import bpy,numpy as np,sys,json,time,bmesh
sys.path.insert(0,'/home/user/dortus-hq/producten/blender-splitser')
P=sys.argv[1]; 
bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene
import split_joints; split_joints.register()
s.unit_settings.system,s.unit_settings.scale_length,s.unit_settings.length_unit="METRIC",.001,"MILLIMETERS"
d=np.load('helm.npz'); me=bpy.data.meshes.new('Helmet'); me.from_pydata(d['v'].tolist(),[],d['t'].tolist()); o=bpy.data.objects.new('Helmet',me); s.collection.objects.link(o)
bpy.context.view_layer.objects.active=o; o.select_set(True)
m=o.modifiers.new('d','DECIMATE'); m.ratio=.16; bpy.ops.object.modifier_apply(modifier='d')
me.shade_smooth()
bpy.ops.wm.save_as_mainfile(filepath='/tmp/w/helm.blend')
i=s.split_joints; i.printer=P; t=time.time()
print(bpy.ops.split_joints.split_to_fit(), round(time.time()-t,1),'s', len(me.polygons))
from split_joints import in_een_klik as k
print(k.uitslag_tekst(s)); print(i.uitslag); print(i.meldingen); print('formaat',i.formaat)
for q in s.objects:
    if q.get('sj_stuk'):
        bm=bmesh.new();bm.from_mesh(q.data);ok=all(len(e.link_faces)==2 for e in bm.edges);bm.free()
        print(q.name,q.get('sj_status'),ok,[round(a) for a in q.get('sj_maat_mm',[])],len(q.data.polygons),[round(c) for c in q.location])
print([(q.name,dict((a,str(q[a])[:40]) for a in q.keys())) for q in s.objects if not q.get('sj_stuk')])
bpy.ops.wm.save_as_mainfile(filepath=f'/tmp/w/split_{P}.blend')
