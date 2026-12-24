"""3D-beelden voor de film. blender -b <pose>.blend --python render.py -- <shot,shot> <schaal 0.25-1> <samples> [threads]
Schaduwvanger plus doorzichtige film; de achtergrond (zacht verloop) komt er in PIL onder, zie onder.py."""
import bpy,sys,math,os,json
sys.path.insert(0,'/tmp/film');import licht
from mathutils import Vector
namen,schaal,smp,*th=sys.argv[sys.argv.index('--')+1:];schaal=float(schaal)
licht.scene(0,int(smp),int(1920*schaal),int(1080*schaal),threads=int(th[0]) if th else 1)
s=bpy.context.scene;s.render.film_transparent=True;s.cycles.max_bounces=2;s.cycles.transparent_max_bounces=8
fl=bpy.data.materials['vloer'];[o for o in bpy.data.objects if o.type=='MESH' and fl.name in o.data.materials][0].is_shadow_catcher=True
A,B=[bpy.data.objects['Character'+c] for c in 'AB'];P=lambda o,b:o.matrix_world@o.pose.bones['J_Bip_'+b].head
d=P(B,'C_Hips')-P(A,'C_Hips');F=math.degrees(math.atan2(d.y,d.x))-90   # kijkrichting recht op het paar
def hand(x,y,dz=0): 
    v=(P(A,x+'_Middle1')+P(B,y+'_Middle1'))/2;return Vector((v.x,v.y,v.z+dz))
def mid(z): v=(P(A,'C_Hips')+P(B,'C_Hips'))/2;return Vector((v.x,v.y,z))
HH=lambda:hand('L','R') if (P(A,'L_Hand')-P(B,'R_Hand')).length<(P(A,'R_Hand')-P(B,'L_Hand')).length else hand('R','L')
def los(dx,dy=0,dz=0):
    def f(): u=d.normalized();n=Vector((-u.y,u.x,0));B.location+=u*dx+n*dy+Vector((0,0,dz));bpy.context.view_layer.update()
    return f
# naam: (mikpunt, hoek, hoogte, afstand[, beeld-voorbereiding, (draai per beeld, aantal)])
def HU(): v=HH().copy();v.z+=.055;return v
SH={'zweven':(HU,20,3,1.05,los(.075,.02,.01)),'erdoor':(HU,14,4,.85,los(-.035,.012,.018)),'goed':(HU,14,4,.85,None,(-14,60)),
 'ruim':(lambda:mid(1.2),10,3,4.1),'figuren':(lambda:mid(1.2),-14,3,4.1),'handshake':(lambda:hand('R','R',.28),8,5,2.9),'highfive':(lambda:hand('R','R',-.12),-28,5,1.9),
 'highfive-draai':(lambda:hand('R','R',-.12),-46,6,1.95,None,(34,75)),'punch':(lambda:hand('R','L',.03),-32,6,2.4),'hug':(lambda:mid(1.3),14,5,2.9),
 'schouder-voor':(lambda:mid(1.28),180,4,3.1),'schouder-fout':(lambda:(P(A,'R_Shoulder')+P(B,'L_Shoulder'))/2,0,16,1.3),
 'fout-a':(lambda:mid(1.38),195,6,1.5),'fout-b':(lambda:mid(1.38),168,10,1.5),'fout-c':(lambda:mid(1.36),10,14,1.9),
 'haar':(lambda:mid(1.3),186,4,2.9),'slot':(lambda:mid(1.25),-18,3,3.4),'mini':(HU,14,4,.95)}
for n in namen.split(','):
    m,az,el,r,*x=SH[n];c=m() 
    if x and x[0]:x[0]()
    dr,k=x[1] if len(x)>1 else (0,1)
    if schaal<.5:k=1
    os.makedirs('/tmp/film/ruw',exist_ok=True)
    for i in range(k):
        f=f'/tmp/film/ruw/{n}_{i:03d}.png'
        if schaal>.5 and os.path.exists(f):continue
        t=i/(k-1) if k>1 else 0;t=t*t*(3-2*t);licht.cam(c,F+az+dr*t,el,r);s.render.filepath=f if schaal>.5 else f'/tmp/film/kl_{n}.png';s.render.image_settings.color_mode='RGBA';bpy.ops.render.render(write_still=True)
    print('KLAAR',n,flush=True)
