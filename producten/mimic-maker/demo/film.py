import sys; sys.path.insert(0,'/home/user/m/t'); import lib; sys.path.insert(0,'/home/user/m/vast2'); from lib import *
from mimic_maker import build,clips
SC,A,B,STEP,OUT=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
RESX=int(os.environ.get('RX',1920)); os.makedirs(OUT,exist_ok=True)
reset(); sc=bpy.context.scene
cam=stage((RESX,int(os.environ.get('RY',RESX*9//16))),int(os.environ.get('SP',14)))
sc.render.use_persistent_data=True; sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=93
sc.cycles.max_bounces=4; sc.cycles.diffuse_bounces=2; sc.cycles.glossy_bounces=2; sc.cycles.use_adaptive_sampling=True
bpy.data.objects['fl'].hide_render=True
def put(n,loc,rot=0,size=None,k=None):
    old=set(bpy.data.objects); load(n); new=[o for o in bpy.data.objects if o not in old]
    ms=[o for o in new if o.type=='MESH']; 
    bpy.context.view_layer.update()
    P=np.array([(o.matrix_world@v.co)[:] for o in ms for v in o.data.vertices]); lo,hi=P.min(0),P.max(0)
    k=k or (size/max(hi-lo) if size else 1)
    M=Matrix.Translation(loc)@Matrix.Rotation(math.radians(rot),4,'Z')@Matrix.Scale(k,4)@Matrix.Translation((-(lo[0]+hi[0])/2,-(lo[1]+hi[1])/2,-lo[2]))
    for o in new:
        if o.parent is None: o.matrix_world=M@o.matrix_world
    bpy.context.view_layer.update(); return ms
def mimic(n,loc,rot=0,size=2,**kw):
    ms=put(n,(0,0,0),0,size); rig,i=build.make_mimic(bpy.context,ms,opt(**{'detail':'HIGH',**kw}),n)
    for o in ms: o.hide_render=True; o.hide_set(True)
    rig.matrix_world=Matrix.Translation(loc)@Matrix.Rotation(math.radians(rot),4,'Z')@rig.matrix_world
    return rig
def line(rig,items):
    """items: (frame, clip, speed). Zet clips achter elkaar op een tijdlijn."""
    ad=rig.animation_data; acts=clips.of_rig(rig); ad.action=None
    for j,(f,c,*r) in enumerate(items):
        end=items[j+1][0] if j+1<len(items) else 2000
        t=ad.nla_tracks.new(); a=acts[c]; st=t.strips.new(c,int(f),a)
        if hasattr(st,'action_slot'): st.action_slot=a.slots[0]
        st.action_frame_start,st.action_frame_end=0,a.frame_end
        if a['mimic_loop']: st.repeat=max(1,(end-f)/a.frame_end)
        st.extrapolation='HOLD_FORWARD'; st.blend_type='REPLACE'
def room(w=5,d=3,back=6):
    for x in range(-w,w+1):
        for y in range(-d,2): put('floor_tile_large',(x*4,y*4,-.1))
        [put('wall' if x%3 else 'wall_pillar',(x*4,back,4*q)) for q in (0,1)]
def warm(loc,e,s=.6,c=(1,.55,.22)):
    l=bpy.data.lights.new('w','AREA' if s>1 else 'POINT'); l.energy=e; l.color=c
    if s<=1: l.shadow_soft_size=s
    else: l.size=s
    o=bpy.data.objects.new('w',l); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=(-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def camkey(keys):
    for f,loc,tgt,lens in keys:
        cam.location=loc; cam.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); cam.data.lens=lens
        for p in ('location','rotation_euler'): cam.keyframe_insert(p,frame=f)
        cam.data.keyframe_insert('lens',frame=f)
def world(c,s): n=sc.world.node_tree.nodes['Background']; n.inputs[0].default_value=(*c,1); n.inputs[1].default_value=s
if SC=='kist':
    world((.10,.10,.2),.7); room(3,2,5)
    r=mimic('chest',(0,0,0),0,3.0,seed=3); line(r,[(0,'Disguise'),(40,'Wake'),(76,'Idle'),(92,'Chomp'),(120,'Idle')])
    put('coin_stack_medium',(-2.6,-.6,0),20,1.0); put('coin_stack_small',(-1.9,-1.7,0),0,.7); put('barrel_large',(4.4,2.6,0),10,2.8); put('box_small',(-4.4,2.6,0),15,2.2); put('candle_triple',(2.4,-.8,0),0,.8); put('keg',(-6.8,2.4,0),20,2.4)
    warm((2.4,-1.3,1.3),130,.2); warm((-5,1,4),420,.4); warm((5,1,4.4),300,.4)
    camkey([(0,(2.6,-9.5,2.4),(0,0,1.25),42),(44,(1.0,-8.4,2.0),(0,0,1.4),36),(90,(.4,-8.0,1.8),(0,0,1.6),34),(108,(.2,-8.2,1.8),(0,-.3,1.9),31),(140,(.2,-8.4,1.9),(0,0,1.6),34)])
if SC=='voorna':          # standaardinstellingen, dus wat je echt krijgt na een klik
    world((.10,.10,.2),.7); room(3,2,5)
    r=mimic('chest',(0,0,0),0,3.0); line(r,[(0,'Disguise'),(10,'Idle')])
    put('coin_stack_medium',(-2.5,-.6,0),20,1.0); put('candle_triple',(2.3,-.8,0),0,.8)
    warm((2.4,-1.3,1.3),130,.2); warm((-5,1,4),420,.4); warm((5,1,4.4),300,.4)
    camkey([(0,(-1.6,-9.2,2.3),(0,0,1.0),60)])
if SC=='groep':
    world((.13,.13,.24),.9); room(5,2,8)
    P=[('oven',-7.7,1.6,2.8),('keg',-3.8,1.9,2.6),('fridge_B',0,2.4,3.6),('cabinet_medium',3.9,1.9,3.0),(os.environ.get('LAATST','stove_multi'),7.7,1.6,2.8),
       ('food_burger',-4.6,-2.4,1.9),('stool',-1.5,-2.7,1.8),('chest',1.6,-2.8,2.1),('pumpkin_orange',4.7,-2.5,1.9)]
    ST=['FLESH','VENOM','VOID','VENOM','VOID','FLESH','CANDY','FLESH','UNDEAD']; TT=['FANGS','SHARK','FANGS','BLUNT','FANGS','FANGS','SHARK','FANGS','FANGS']; EY=[2,3,2,2,3,2,2,2,1]
    XT={0:dict(eye_size=1.5)}
    for i,(n,x,y,s) in enumerate(P):
        r=mimic(n,(x,y,0),-x*1.8,s,style=ST[i],teeth=TT[i],eyes=EY[i],seed=i+2,pupil=['SLIT','ROUND','SLIT','ROUND','GOAT','SLIT','SLIT','SLIT','ROUND'][i],**XT.get(i,{}))
        w=30+[3,5,1,6,4,7,2,0,8][i]*7
        line(r,[(0,'Disguise'),(w,'Wake'),(w+36,'Idle'),(130+i%3*4,'Hop'),(130+i%3*4+60,'Idle')] if i!=7 else [(0,'Disguise'),(w,'Wake'),(w+36,'Idle'),(150,'Chomp'),(178,'Idle')])
    warm((-7,-4,6),700,.6); warm((7,-4,6),700,.6,(1,.7,.45)); warm((0,-9,5),500,4,(1,.9,.8)); warm((0,5,6),350,.5,(.5,.4,1))
    camkey([(0,(0,-18.5,5.6),(0,0,1.5),36),(100,(0,-17.6,5.2),(0,0,1.5),36),(216,(0,-17.5,5.0),(0,0,1.5),36)])
if SC=='wissel':
    world((.13,.13,.24),.9); room(3,2,5)
    KW=[dict(),dict(style='VENOM',teeth='SHARK',eyes=3,pupil='ROUND',seed=5),dict(style='VOID',teeth='NEEDLE',eyes=9,seed=7),dict(style='CANDY',teeth='BLUNT',eyes=2,pupil='ROUND',eye_size=1.4,smile=1),dict(style='UNDEAD',eyes=1,teeth='FANGS',tooth_size=1.4,pupil='GOAT',seed=4),dict(style='VENOM',eyes=6,teeth='FANGS',tongue_size=1.6,smile=-.5,seed=9)]
    for i,k in enumerate(KW):
        r=mimic('trunk_large_B',(0,0,0),0,3.2,**k); line(r,[(-10,'Idle')])
        for o in [r]+list(r.children):
            for f,h in ((0,i!=0),(i*16,False),((i+1)*16,i!=len(KW)-1)): o.hide_render=h; o.keyframe_insert('hide_render',frame=f)
    warm((-5,-4,5),600,.6); warm((5,-5,4),350,.6,(1,.8,.6)); warm((0,3,5),300,.4,(.5,.4,1))
    camkey([(0,(-3.2,-8.2,2.8),(0,0,1.7),35),(110,(3.0,-8.2,2.6),(0,0,1.7),35)])
if SC=='zijkant':
    world((.13,.13,.24),.9); room(4,2,5)
    for n,x,s,L in (('cabinet_small',-3.6,2.5,[(0,'Hop'),(60,'Idle')]),('pumpkin_orange_jackolantern',0,2.4,[(0,'Idle'),(12,'Chomp'),(40,'Idle'),(52,'Hurt'),(67,'Idle')]),('crate_potatoes',3.7,2.6,[(0,'Idle'),(20,'Death')])):
        line(mimic(n,(x,0,0),-x*2,s,seed=6),L)
    warm((-6,-5,5),700,.6); warm((6,-5,5),500,.6,(1,.8,.6)); warm((0,3,5),300,.4,(.5,.4,1))
    camkey([(0,(0,-11.6,3.0),(0,0,1.5),36),(90,(0,-10.8,2.8),(0,0,1.5),36)])
if SC=='slot':
    world((.10,.10,.2),.7); room(3,2,5)
    r=mimic('chest',(0,0,0),0,3.0,seed=3); line(r,[(-20,'Idle'),(14,'Hide'),(38,'Disguise')])
    put('coin_stack_medium',(-2.6,-.6,0),20,1.0); put('barrel_large',(4.4,2.6,0),10,2.8); put('candle_triple',(2.4,-.8,0),0,.8)
    warm((2.4,-1.3,1.3),130,.2); warm((-5,1,4),420,.4); warm((5,1,4.4),300,.4)
    camkey([(0,(.4,-8.4,1.9),(0,0,1.6),34),(96,(1.2,-9.4,2.3),(0,0,1.3),42)])
for f in range(A,B,STEP):
    p=f'{OUT}/{SC}_{f:04d}.jpg'
    if os.path.exists(p): continue
    sc.frame_set(f); sc.render.filepath=p; bpy.ops.render.render(write_still=True)
