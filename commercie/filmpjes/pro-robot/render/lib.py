import bpy,math,os
from mathutils import Matrix,Vector,Quaternion
def srgb(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c)+(1,)
def mat(naam,kleur,ruw=.55,em=0):
    m=bpy.data.materials.new(naam); m.use_nodes=True
    p=next(n for n in m.node_tree.nodes if n.type=="BSDF_PRINCIPLED")
    p.inputs["Base Color"].default_value=srgb(kleur); p.inputs["Roughness"].default_value=ruw
    if em: p.inputs["Emission Color"].default_value=srgb(kleur); p.inputs["Emission Strength"].default_value=em
    return m
def textuurmat(m,em=.3):
    """zelfde textuur, gewoon materiaal zodat het licht erop valt"""
    img=next((n.image for n in m.node_tree.nodes if n.type=="TEX_IMAGE" and n.image and n.outputs[0].links),None) or next((n.image for n in m.node_tree.nodes if n.type=="TEX_IMAGE" and n.image),None)
    nm=bpy.data.materials.new("r_"+m.name); nm.use_nodes=True; t=nm.node_tree
    p=next(n for n in t.nodes if n.type=="BSDF_PRINCIPLED"); p.inputs["Roughness"].default_value=.7
    p.inputs["Specular IOR Level"].default_value=.2
    if img:
        x=t.nodes.new("ShaderNodeTexImage"); x.image=img
        t.links.new(x.outputs["Color"],p.inputs["Base Color"]); t.links.new(x.outputs["Alpha"],p.inputs["Alpha"])
        t.links.new(x.outputs["Color"],p.inputs["Emission Color"]); p.inputs["Emission Strength"].default_value=em
    return nm
def studio(H,vloer="#8FB0B5",z0=0,voor=-1,licht=1.0):
    """egale achterwand met ronde overgang, drie zachte lampen. voor=-1: kijker staat aan -Y"""
    sc=bpy.context.scene; W=H*14; r=H*1.2; pts=[(-H*8,0)]+[(H*2.2+r*math.sin(a),r-r*math.cos(a)) for a in [i*math.pi/2/16 for i in range(17)]]+[(H*2.2+r,H*9)]
    vs=[];fs=[]
    for y,z in pts: vs+=[(-W,-voor*y,z0+z),(W,-voor*y,z0+z)]
    for i in range(len(pts)-1): fs.append((2*i,2*i+1,2*i+3,2*i+2))
    me=bpy.data.meshes.new("wand"); me.from_pydata(vs,[],fs); me.materials.append(mat("wand",vloer,.95))
    for p in me.polygons: p.use_smooth=True
    o=bpy.data.objects.new("wand",me); sc.collection.objects.link(o)
    w=bpy.data.worlds.new("w"); w.use_nodes=True; sc.world=w
    b=next(n for n in w.node_tree.nodes if n.type=="BACKGROUND"); b.inputs[0].default_value=(1,1,1,1); b.inputs[1].default_value=.55*licht
    mid=Vector((0,0,z0+H*.55))
    for n,p,s,e in (("sleutel",(-1.6*H,voor*2.2*H,z0+2.4*H),1.3*H,62),("vul",(2.4*H,voor*1.6*H,z0+1.1*H),2.2*H,16),("rand",(1.2*H,-voor*1.6*H,z0+2.3*H),1.0*H,40)):
        l=bpy.data.lights.new(n,"AREA"); l.shape="DISK"; l.size=s; l.energy=e*H*H*licht
        q=bpy.data.objects.new(n,l); q.visible_camera=False; sc.collection.objects.link(q); q.location=p; q.rotation_euler=(mid-q.location).to_track_quat("-Z","Y").to_euler()
def cam(doel,afstand,azi=0,ele=5,lens=70,voor=-1):
    sc=bpy.context.scene; c=sc.camera
    if not c or c.name!="cam_":
        c=bpy.data.objects.new("cam_",bpy.data.cameras.new("cam_")); sc.collection.objects.link(c); sc.camera=c
    c.data.lens=lens; c.data.sensor_fit="VERTICAL"; c.data.sensor_height=36; c.data.clip_end=1e5; c.data.clip_start=.001*afstand
    a,e=math.radians(azi),math.radians(ele); d=Vector(doel)
    c.location=d+Vector((math.sin(a)*math.cos(e)*-voor,voor*math.cos(a)*math.cos(e),math.sin(e)))*afstand
    c.rotation_euler=(d-c.location).to_track_quat("-Z","Y").to_euler()
    return c
def instel(w,h,spp=16):
    sc=bpy.context.scene; r=sc.render; r.engine="CYCLES"; c=sc.cycles
    c.device="CPU"; c.samples=spp; c.use_denoising=True; c.use_adaptive_sampling=True; c.adaptive_threshold=.05
    c.denoising_quality='BALANCED'; c.denoising_prefilter='FAST'; c.max_bounces=3; c.diffuse_bounces=2; c.transparent_max_bounces=12; r.use_persistent_data=True
    r.resolution_x,r.resolution_y,r.resolution_percentage=w,h,100
    sc.view_settings.view_transform="Standard"; r.image_settings.file_format="JPEG" ; r.image_settings.quality=95
def render(p): bpy.context.scene.render.filepath=p; bpy.ops.render.render(write_still=True)
def ease(t): t=max(0,min(1,t)); return t*t*t*(t*(6*t-15)+10)
def draai(rig,bot,as_,g):
    """draai een posebot g graden om een as in de wereld (bovenop wat er staat)"""
    pb=rig.pose.bones[bot]; bpy.context.view_layer.update()
    q=rig.matrix_world.to_3x3().inverted()@Vector(as_); k=pb.head.copy()
    pb.matrix=Matrix.Translation(k)@Matrix.Rotation(math.radians(g),4,q.normalized())@Matrix.Translation(-k)@pb.matrix
    bpy.context.view_layer.update()
def staaf(naam,rig,botten,m,dik):
    """staafje langs de echte posebotten, altijd bijgewerkt"""
    if naam in bpy.data.objects: bpy.data.objects.remove(bpy.data.objects[naam])
    vs=[];fs=[];seg=10;bpy.context.view_layer.update()
    for b in botten:
        pb=rig.pose.bones[b]; k,t=rig.matrix_world@pb.head,rig.matrix_world@pb.tail; L=(t-k).length
        a=(t-k).normalized(); u=a.orthogonal().normalized(); w=a.cross(u); o=len(vs)
        for f,r in ((0,.1),(.12,1),(1,.12)):
            vs+=[k+(t-k)*f+(u*math.cos(2*math.pi*i/seg)+w*math.sin(2*math.pi*i/seg))*dik*r for i in range(seg)]
        for j in (0,1): fs+=[(o+j*seg+i,o+j*seg+(i+1)%seg,o+(j+1)*seg+(i+1)%seg,o+(j+1)*seg+i) for i in range(seg)]
    me=bpy.data.meshes.new(naam); me.from_pydata(vs,[],fs); me.materials.append(m); ob=bpy.data.objects.new(naam,me); bpy.context.scene.collection.objects.link(ob); return ob
