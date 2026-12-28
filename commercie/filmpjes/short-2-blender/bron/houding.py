# arms: twist turns the elbow so the forearm points up or down
GROET=dict(armright=(0,20,0),armTright=95,elright=100,armleft=(0,-20,0),armTleft=60,elleft=96,hoofd=(0,8,0))
HEUP=dict(armright=(0,25,0),armTright=-60,elright=96,armleft=(0,-25,0),armTleft=60,elleft=96,hoofd=(0,-8,0))
JUICH=dict(armright=(0,-20,0),armTright=95,elright=70,armleft=(0,20,0),armTleft=-95,elleft=70,hoofd=(6,0,0),beenleft=(20,0,0),knleft=24,beenright=(-16,0,0),knright=6)
klei=mat('klei',(.6,.6,.6),.55,attr=True); nt=klei.node_tree; va=[n for n in nt.nodes if n.type=='VERTEX_COLOR'][0]; bw=nt.nodes.new('ShaderNodeRGBToBW'); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[3].default_value=.42; mr.inputs[4].default_value=.62
nt.links.new(va.outputs[0],bw.inputs[0]); nt.links.new(bw.outputs[0],mr.inputs[0]); nt.links.new(mr.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color']); breuk=mat('breuk',(.9,.88,.84),.6)
def deel(naam,test):
    me=G.data.copy(); o=bpy.data.objects.new(naam,me); S.collection.objects.link(o); me.materials.clear(); me.materials.append(klei); me.materials.append(breuk)
    bm=bmesh.new(); bm.from_mesh(me)
    for f in bm.faces: f.material_index=0; f.smooth=True
    bmesh.ops.delete(bm,geom=[f for f in bm.faces if not test(f.calc_center_median())],context='FACES')
    for f in bmesh.ops.holes_fill(bm,edges=[e for e in bm.edges if e.is_boundary],sides=0)['faces']: f.material_index=1; f.smooth=False
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS'); bm.to_mesh(me); bm.free(); return o
tand=lambda a:3.0*math.sin(a*1.1)+2.0*math.sin(a*2.7+1)
been=lambda p:p.x<-.5 and p.z<92+tand(p.x+p.y*.6)
arm=lambda p:p.x<-64+tand(p.z*1.4+p.y*.6) and p.z>150
rest,bn,ar=deel('rest',lambda p:not been(p) and not arm(p)),deel('been',been),deel('arm',arm)
T=Matrix.Translation; Rot=Matrix.Rotation
def breek(f):
    t=f/24; g=Vector((-95,-2,234)); ta=t+.06; z=max(7,234-1400*ta*ta)
    ar.matrix_world=T((-30*ta-95,70*ta,z))@Rot(min(ta,.42)*9,4,'Y')@Rot(min(ta,.42)*3.6,4,'X')@T(-g)
    tb=max(0,t-.25); gb=Vector((-11,0,45)); h=min(R(86),21*tb*tb)
    bn.matrix_world=T((-10-90*min(tb,.5),-6+60*min(tb,.5),45-33*math.sin(h)))@Rot(-h,4,'Y')@T(-gb)
    tv=max(0,t-.4); h=min(R(17),tv*tv*2.2); rest.matrix_world=T((14,0,0))@Rot(-h,4,'Y')@T((-14,0,0))
def zet(f):
    oud=f<33
    for o in (rest,bn,ar): o.hide_render=not oud
    for o in D.values(): o.hide_render=oud
    if oud: breek(f); return
    zw=lambda f0: 9*math.sin((f-f0)/24*2*math.pi*1.6)*ease((f-f0)/6)
    if f<60:
        u=uit((f-31)/11); p=meng({},GROET,u); p['elright']+=zw(42) if f>42 else 0; pose(p,draai=-8*u); return
    if f<223: u=uit((f-198)/9); pose(meng({},HEUP,u),draai=14*u-8*ease((f-207)/16)); return
    if f<247: u=uit((f-223)/9); pose(meng(HEUP,JUICH,u),draai=6+26*ease((f-223)/9)-8*ease((f-232)/14)); return
    u=uit((f-247)/9); p=meng(JUICH,GROET,u); p['elright']+=zw(256) if f>256 else 0; pose(p,draai=24-32*ease((f-247)/10))
