# colours of the avatar onto the cut parts; face via a front projection so the eyes stay sharp
import sys; sys.path.insert(0,'/tmp/w/scr')
bron,DOEL=sys.argv[1],sys.argv[2]
from lib import *
from mathutils.geometry import barycentric_transform as bt
bpy.ops.wm.open_mainfile(filepath=bron); S=bpy.context.scene
sys.path.insert(0,'/tmp/w/addons'); import click_joints; click_joints.register(); S.click_joints.uit_elkaar=False; bpy.context.view_layer.update()
N=('Body','Face','Hair001')
# flat front picture of the head without hair
S.render.engine='CYCLES'; S.cycles.samples=8; S.cycles.use_denoising=False; S.view_settings.view_transform='Standard'
fo=bpy.data.objects['Face']; bb=[fo.matrix_world@Vector(c) for c in fo.bound_box]; mx=(min(b.x for b in bb)+max(b.x for b in bb))/2; mz=(min(b.z for b in bb)+max(b.z for b in bb))/2; ma=max(max(b.x for b in bb)-min(b.x for b in bb),max(b.z for b in bb)-min(b.z for b in bb))*1.04
ho={o.name:(o.hide_render,o.hide_get()) for o in bpy.data.objects}
for o in bpy.data.objects: o.hide_render=o.name!='Face'
c=bpy.data.objects.new('k',bpy.data.cameras.new('k')); S.collection.objects.link(c); S.camera=c; c.data.type='ORTHO'; c.data.ortho_scale=ma; c.data.clip_end=5000
c.location=(mx,600,mz); c.rotation_euler=(math.radians(90),0,math.radians(180))
S.world=bpy.data.worlds.new('zw'); S.render.film_transparent=True
S.render.resolution_x=S.render.resolution_y=1536; S.render.resolution_percentage=100; S.render.image_settings.file_format='PNG'; S.render.image_settings.color_mode='RGBA'; S.render.filepath='/tmp/w/figs/O_gezicht.png'; bpy.ops.render.render(write_still=True)
dg=bpy.context.evaluated_depsgraph_get()
V=[];F=[];FU=[];FM=[];FO=[];imgs=[]
def img_of(m):
    for n in m.node_tree.nodes:
        if n.type=='TEX_IMAGE' and n.image and n.image.size[0]: return n.image
for nm in N:
    o=bpy.data.objects[nm]; me=o.data; base=len(V); M=o.matrix_world; V+=[tuple(M@v.co) for v in me.vertices]; uv=me.uv_layers[0].data; mm=[]
    for m in me.materials:
        im=img_of(m); mm.append(len(imgs)); imgs.append((np.array(im.pixels[:],dtype=np.float32).reshape(im.size[1],im.size[0],-1) if im else None))
        fac=[np.array(i.default_value)[:3] for n in m.node_tree.nodes if n.type=='MIX' and n.blend_type=='MULTIPLY' for i in n.inputs if i.type=='RGBA' and not i.links]
        imgs[-1]=(imgs[-1],m.name,fac[0] if fac else 1.0)
    me.calc_loop_triangles()
    for t in me.loop_triangles:
        naam=imgs[mm[t.material_index]][1]
        if any(x in naam for x in('Highlight','EyeExtra','Eyeline','Eyelash','Brow')): continue
        F.append([base+i for i in t.vertices]); FU.append([tuple(uv[l].uv) for l in t.loops]); FM.append(mm[t.material_index]); FO.append(nm)
T=BVHTree.FromPolygons(V,F)
delen=[o for o in bpy.data.objects if o.type=='MESH' and (o.get('cj_deel') or o.get('cj_lid')) and o.name.startswith('Body ')]
g=bpy.data.objects['Body_gesloten']; o=g; o.data=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear()
lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
for o in delen+[g]:
    me=o.data; n=len(me.vertices); C=np.ones((n,4),np.float32); Q=np.zeros(n,np.float32)
    for v in me.vertices:
        p,no,i,d=T.find_nearest(v.co); a=imgs[FM[i]][0]
        if a is not None:
            u=bt(p,*[Vector(V[k]) for k in F[i]],*[Vector((*x,0)) for x in FU[i]]); px=a[int(u.y%1*(a.shape[0]-1)),int(u.x%1*(a.shape[1]-1))]
            if px.shape[0]>3 and px[3]<.3: px=np.array([.6,.6,.6]) if FO[i]=='Hair001' else px
            C[v.index,:3]=lin(px[:3])*imgs[FM[i]][2]
        Q[v.index]=float(FO[i]=='Face' and v.normal.y>.15)
    me.color_attributes.new('verf','FLOAT_COLOR','POINT').data.foreach_set('color',C.ravel())
    me.attributes.new('gez','FLOAT','POINT').data.foreach_set('value',Q)
    print(o.name,n,o.get('cj_soort'),[(i,m and m.name,sum(p.material_index==i for p in me.polygons)) for i,m in enumerate(me.materials)])
A=bpy.data.objects['Armature']; import json
json.dump([(b.name.replace('J_Bip_',''),tuple(A.matrix_world@b.head_local),tuple(A.matrix_world@b.tail_local)) for b in A.data.bones if 'J_Bip' in b.name],open('/tmp/w/out/botO.json','w'))
S['gez']=[mx,mz,ma]
for o in list(bpy.data.objects):
    if o not in delen and o is not g: bpy.data.objects.remove(o)
g.hide_set(False); bpy.ops.wm.save_as_mainfile(filepath=DOEL,compress=True)
