F=(0,-1,0); A=(0,1,0)
ST={}
VUIST={"Left shoulder":(19,F,10),"Left elbow":120,"Right shoulder":(12,A,0),"Right elbow":80,"Neck":(6,F,16),"Left knee":0,"Right knee":0,"Left hip":(0,(1,0,0),0),"Right hip":(0,(-1,0,0),0)}
REN={"Left shoulder":(19,A,0),"Left elbow":85,"Right shoulder":(19,F,0),"Right elbow":95,"Neck":(4,F,-10),"Left hip":(19,F,0),"Left knee":75,"Right hip":(0,A,0),"Right knee":0}
FLEX={"Left shoulder":(19,(1,0,0),-80),"Left elbow":118,"Right shoulder":(19,(-1,0,0),80),"Right elbow":118,"Neck":(5,A,0),"Left hip":(0,(1,0,0),0),"Right hip":(0,(-1,0,0),0),"Left knee":0,"Right knee":0}
ZWAAI={"Left shoulder":(10,(1,0,0),0),"Left elbow":15,"Right shoulder":(19,(-1,0,0),95),"Right elbow":105,"Neck":(8,(-1,0,0),-14),"Left hip":(0,(1,0,0),0),"Right hip":(0,(-1,0,0),0),"Left knee":0,"Right knee":0}
def meng(p,q,t):
    r={}
    for n in B:
        k=B[n]["cj_soort"]=="KOGEL"; x,y=p.get(n,0),q.get(n,0)
        if k:
            x=x or (0,y[1] if y else (0,0,1),0); y=y or (0,x[1],0)
            v=Vector(x[1]).normalized()*x[0]*(1-t)+Vector(y[1]).normalized()*y[0]*t
            g=v.length; r[n]=(min(g,19.5),v if g>1e-4 else Vector(y[1]),x[2]*(1-t)+y[2]*t)
        else: r[n]=x*(1-t)+y*t
    return r
def spoor(f,keys):
    if f<=keys[0][0]: return keys[0][1]
    for (f0,p),(f1,q) in zip(keys,keys[1:]):
        if f<=f1:
            t=ease((f-f0)/(f1-f0)); return meng(p,q,t) if isinstance(p,dict) else p+(q-p)*t
    return keys[-1][1]
AF={"Neck":26,"Left shoulder":26,"Right shoulder":26,"Left elbow":20,"Right elbow":20,"Left hip":26,"Right hip":26,"Left knee":22,"Right knee":22}
VOET={}
def grond():
    """laagste punt op de vloer"""
    z=1e9
    for o in d:
        if "shin" in o.name:
            if o.name not in VOET:
                c=np.empty(len(o.data.vertices)*3); o.data.vertices.foreach_get("co",c); c=c.reshape(-1,3); VOET[o.name]=c[c[:,2]<c[:,2].min()+25]
            M=np.array(o.matrix_world); z=min(z,float((VOET[o.name]@M[2,:3]+M[2,3]).min()))
    return z
def stand(pose,u):
    zet(B,romp,R,T,pose,u,AF); bpy.context.view_layer.update(); z=grond()
    for o in d: o.matrix_world=Matrix.Translation((0,0,-z))@o.matrix_world
if film=="test":
    studio(300,"#7FA3A0"); instel(w,h,spp); os.makedirs(uit,exist_ok=True)
    for i,(p,u,az) in enumerate(((ST,1,-18),(VUIST,0,-20),(REN,0,-50),(FLEX,0,10),(ZWAAI,0,15))):
        stand(p,u); print("BOTS",i,botsing(d) if u==0 else "",flush=True)
        cam((0,0,165 if u else 150),940 if u else 760,az,6,70); render(f"{uit}/t{i}.jpg")
elif film=="duim":
    # twee kopieen in een beeld: links heel, rechts in delen
    studio(300,"#7FA3A0"); instel(w,h,spp); os.makedirs(uit,exist_ok=True)
    bron.hide_render=False; bron.hide_viewport=False; bron.hide_set(False); print("BRON",bron.dimensions,[m.type for m in bron.modifiers],bron.data.shape_keys)
    bron.data.materials.clear()
    for m in mats[:G]: bron.data.materials.append(m)
    bron.data.polygons.foreach_set("material_index",MI)
    bron.parent=None; bron.matrix_world=Matrix.Translation((-275,120,0))@Matrix.Rotation(.25,4,"Z")@bron.matrix_world
    stand(VUIST if a==1 else ST,1)
    for o in d: o.matrix_world=Matrix.Translation((150,-235,0))@o.matrix_world
    cam((-45,0,166),1060,0,6,70); render(f"{uit}/duim{a}.png")
else:
    studio(300,"#7FA3A0"); instel(w,h,spp); os.makedirs(uit,exist_ok=True)
    if film=="intro":
        POSE=[(75,ST),(110,VUIST),(135,VUIST),(170,REN),(195,REN),(225,FLEX)]; UIT=[(4,1.),(60,0.)]
        AZI=[(0,-30.),(110,-14.),(170,-46.),(225,8.)]; AFST=[(0,930.),(60,800.),(225,760.)]; Z=[(0,172.),(60,155.),(225,152.)]
    elif film=="short":
        POSE=[(66,ST),(100,VUIST),(122,VUIST),(158,REN),(182,REN),(214,FLEX),(232,FLEX),(262,ZWAAI),(290,ZWAAI)]; UIT=[(4,1.),(56,0.)]
        AZI=[(0,-28.),(100,-14.),(158,-46.),(214,6.),(290,18.)]; AFST=[(0,1080.),(60,1000.),(290,980.)]; Z=[(0,205.),(60,190.),(290,190.)]
    else:
        POSE=[(0,FLEX),(8,FLEX),(38,ZWAAI),(58,ZWAAI),(88,VUIST),(108,VUIST),(140,REN),(160,REN),(180,REN)]; UIT=[(0,0.)]
        AZI=[(0,20.),(88,-16.),(140,-48.),(180,-48.)]; AFST=[(0,780.),(180,750.)]; Z=[(0,152.),(180,152.)]
    for f in range(a,b,st):
        p=f"{uit}/{f:03d}.jpg"
        if os.path.exists(p): continue
        t=time.time(); stand(spoor(f,POSE),spoor(f,UIT)); cam((0,0,spoor(f,Z)),spoor(f,AFST),spoor(f,AZI),6,70); render(p); print("TIJD",f,round(time.time()-t,1),flush=True)
