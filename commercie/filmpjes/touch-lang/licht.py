import bpy,math
from mathutils import Vector
def scene(res,smp,w=None,h=None,threads=1):
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=smp;s.cycles.use_denoising=True;s.cycles.max_bounces=3;s.cycles.transparent_max_bounces=12
    s.render.threads_mode='FIXED';s.render.threads=threads;s.render.resolution_x=w or res;s.render.resolution_y=h or res;s.view_settings.view_transform='Standard';s.render.use_persistent_data=True
    for m in bpy.data.materials:
        if not m.node_tree: continue
        t=m.node_tree
        for e in [n for n in t.nodes if n.type=='EMISSION']:
            p=t.nodes.new('ShaderNodeBsdfPrincipled');p.inputs['Roughness'].default_value=.8;p.inputs['Specular IOR Level'].default_value=.25
            c=e.inputs['Color'];p.inputs['Base Color'].default_value=c.default_value
            if c.is_linked:t.links.new(c.links[0].from_socket,p.inputs['Base Color'])
            for l in list(e.outputs[0].links):t.links.new(p.outputs[0],l.to_socket)
            t.nodes.remove(e)
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;n=w.node_tree.nodes
    b=n.get('Background') or n.new('ShaderNodeBackground');o=n.get('World Output') or n.new('ShaderNodeOutputWorld');w.node_tree.links.new(b.outputs[0],o.inputs[0]);b.inputs[0].default_value=(.62,.7,.9,1);b.inputs[1].default_value=.55
    for nm,e,rot,c,a in(('key',2.6,(50,8,-35),(1,.95,.88),6),('rim',2.2,(-60,0,30),(.7,.8,1),8)):
        l=bpy.data.lights.new(nm,'SUN');l.energy=e;l.angle=math.radians(a);l.color=c;q=bpy.data.objects.new(nm,l);q.rotation_euler=[math.radians(v) for v in rot];s.collection.objects.link(q)
    bpy.ops.mesh.primitive_plane_add(size=80);p=bpy.context.object;m=bpy.data.materials.new('vloer');m.use_nodes=True;z=[x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'][0];z.inputs['Base Color'].default_value=(.16,.2,.32,1);z.inputs['Roughness'].default_value=.7;p.data.materials.append(m)
    c=bpy.data.cameras.new('c');q=bpy.data.objects.new('c',c);c.lens=60;c.clip_start=.01;s.collection.objects.link(q);s.camera=q
def cam(c,az,el,r):
    a,e=math.radians(az),math.radians(el);d=Vector((math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)));q=bpy.context.scene.camera;q.location=Vector(c)+d*r;q.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler()
