"""robfilm.py blend deel(intro|outro|plaat) w h van tot stap uit spp  -- 30 bps, eigen robot na Figure from rig (verkochte 1.2.30)"""
import sys,time; sys.path.insert(0,__import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from fig import *
import numpy as np
A=sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else sys.argv[1:]
bl,film,w,h,a,b,st,uit,spp=A[:9]; w,h,a,b,st,spp=map(int,(w,h,a,b,st,spp))
sc_=None
bpy.ops.wm.open_mainfile(filepath=bl); sc=bpy.context.scene
bron=bpy.data.objects.get("Robot") or bpy.data.objects["Figuur"]
d=[o for o in sc.objects if o.type=="MESH" and o.get("cj_figuur") and o.visible_get()]
for o in sc.objects:
    if o not in d: o.hide_render=True
B={o["cj_naam"]:o for o in d if o.get("cj_deel")=="B"}; romp=[o for o in d if o.get("cj_deel")!="B"]
inst=sc.click_joints if hasattr(sc,"click_joints") else None
# uit-elkaar staat in de add-on via matrix/delta? meet: rusthouding is wereldmatrix = identiteit
print("MATRIX",{o.name:[round(x,2) for x in o.matrix_world.to_translation()] for o in d})
for o in d:
    o.matrix_world=Matrix(); 
    for m in list(o.modifiers): o.modifiers.remove(m)
    o.shape_key_clear() if o.data.shape_keys else None
# kleuren: huidvlakken krijgen de kleur van de oorspronkelijke robot terug (de add-on kleurt ze groen), gewrichtsvlakken een eigen kleur
from mathutils.kdtree import KDTree
me=bron.data; n=len(me.polygons); C=np.empty(n*3); me.polygons.foreach_get("center",C); C=C.reshape(-1,3); MI=np.empty(n,int); me.polygons.foreach_get("material_index",MI)
kd=KDTree(n)
for i,c in enumerate(C): kd.insert(c,i)
kd.balance()
K={"toy_wit":("F3F1EA",.45),"toy_oranje":("FF6A1F",.45),"toy_blauw":("1F44B0",.4),"toy_metaal":("8E95A3",.35),"toy_donker":("3A404D",.5),"toy_vizier":("15171E",.2),"toy_led":("4DF0FF",.4)}
namen=[m.name for m in me.materials]
mats=[mat("r_"+x,K[x][0],K[x][1],.6 if x=="toy_led" else 0) for x in namen]+[mat("gewricht","#F7B52C",.42)]
G=len(namen); DK=namen.index('toy_donker')
PT=[(Vector(o['cj_centrum']),o['cj_kogel_r']*2.1) if o['cj_soort']=='KOGEL' else (Vector(o['cj_scharnier_punt']),13) for o in B.values()]
for o in d:
    c=np.empty(len(o.data.polygons)*3); o.data.polygons.foreach_get("center",c); c=c.reshape(-1,3)
    v=np.empty(len(c),np.int32)
    for i,x in enumerate(c):
        _,j,r=kd.find(x); v[i]=MI[j] if r<.45 else G if any((Vector(x)-q).length<rr for q,rr in PT) else DK
    o.data.materials.clear()
    for m in mats: o.data.materials.append(m)
    o.data.polygons.foreach_set("material_index",v)
bpy.context.view_layer.update()
R=rust(d)
def tek(n,wil):   # wil: richting (wereld) waar het uiteinde heen moet
    o=B[n]; L=om(o["cj_scharnier_punt"],o["cj_scharnier_as"],30); u=Vector(o["cj_scharnier_punt"])+Vector(o["cj_as"])*20
    return 1 if (L@u-u).dot(Vector(wil))>0 else -1
T={n:tek(n,(0,1,0) if "knee" in n else (0,-1,0)) for n,o in B.items() if o["cj_soort"]=="SCHARNIER"}
if __name__=="__main__":
    exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"robposes.py")).read())
