"""Hulp voor het figuur van Click Joints Pro: elk deel draait om het gewricht dat de add-on zelf maakte."""
from lib import *
import json
def laad(blend,avatar=True):
    bpy.ops.wm.open_mainfile(filepath=blend)
    sc=bpy.context.scene
    d=[o for o in sc.objects if o.type=="MESH" and o.get("cj_figuur") and not o.hide_get()]
    for o in sc.objects:
        if o.type=="MESH" and o not in d and o.name!="Body": o.hide_render=True
    for o in sc.objects:
        if o.type in("ARMATURE","EMPTY"): o.hide_render=True
    B={o["cj_naam"]:o for o in d if o.get("cj_deel")=="B"}; romp=[o for o in d if o.get("cj_deel")!="B"]
    return d,B,romp
def kleuren(d,basis="#EFE7DA",acc="#EE6A24"):
    a,b=mat("filament",basis,.5),mat("gewricht",acc,.45)
    # alleen de vlakken die de add-on bij een gewricht maakte, dicht bij dat gewricht
    Z=[]
    for o in d:
        if o.get("cj_deel")!="B": continue
        if o["cj_soort"]=="KOGEL": Z.append((Vector(o["cj_centrum"]),o["cj_kogel_r"]*1.9))
        else: Z.append((Vector(o["cj_scharnier_punt"]),16 if "hip" in o["cj_naam"] else 9.5 if "knee" in o["cj_naam"] else 7.5))
    for o in d:
        ix=[i for i,m in enumerate(o.data.materials) if m and m.name.startswith("Click Joints")]
        v=[1 if p.material_index in ix and any((o.matrix_world@p.center-c).length<r for c,r in Z) else 0 for p in o.data.polygons]
        o.data.materials.clear(); o.data.materials.append(a); o.data.materials.append(b)
        o.data.polygons.foreach_set("material_index",v)
        for m in list(o.modifiers): o.modifiers.remove(m)
        vg=o.data; 
    return a,b
OUDER={"Left elbow":"Left shoulder","Right elbow":"Right shoulder","Left knee":"Left hip","Right knee":"Right hip","Left ankle":"Left knee","Right ankle":"Right knee"}
def rust(d): return {o.name:o.matrix_world.copy() for o in d}
def om(p,as_,g): p=Vector(p); return Matrix.Translation(p)@Matrix.Rotation(math.radians(g),4,Vector(as_).normalized())@Matrix.Translation(-p)
def zet(B,romp,R,teken,pose,uit=0.0,afst=None,heel=Matrix()):
    """pose: naam -> graden (scharnier) of (graden, richting, draai om eigen as) (kogel). uit: 0..1 uit elkaar."""
    M={}
    def m(n):
        if n in M: return M[n]
        o=B[n]; as_=Vector(o["cj_as"]).normalized(); g=pose.get(n,0)
        if o["cj_soort"]=="SCHARNIER":
            assert -1e-6<=g<=o["cj_bereik_graden"]+1e-6,(n,g); L=om(o["cj_scharnier_punt"],o["cj_scharnier_as"],teken[n]*g)
        else:
            b,ri,tw=g if g else (0,(0,0,1),0); ber=o.get("cj_bereik_graden") or (30 if n=="Neck" else 20); assert b<=ber+1e-6,(n,b,ber)
            ax=as_.cross(Vector(ri)); c=o["cj_centrum"]
            L=(om(c,ax,b) if b and ax.length>1e-6 else Matrix())@om(c,as_,tw)
        L=Matrix.Translation(as_*(afst or {}).get(n,14)*uit)@L
        p=OUDER.get(n); M[n]=(m(p)@L) if p in B else heel@L
        return M[n]
    for n,o in B.items(): o.matrix_world=m(n)@R[o.name]
    for o in romp: o.matrix_world=heel@R[o.name]
def tekens(B):
    """draairichting: knie naar achteren (+Y achter? VRoid kijkt naar +Y), elleboog en heup naar voren"""
    t={}
    for n,o in B.items():
        if o["cj_soort"]!="SCHARNIER": continue
        L=om(o["cj_scharnier_punt"],o["cj_scharnier_as"],30); u=Vector(o["cj_scharnier_punt"])+Vector(o["cj_as"])*20
        voor=(L@u-u).y>0; t[n]=1 if voor==("knee" not in n) else -1
    return t

def botsing(d,paren=None):
    """raken delen elkaar? geeft (deel, deel, aantal vlakken)"""
    from mathutils.bvhtree import BVHTree
    bpy.context.view_layer.update(); T={}
    for o in d:
        me=o.data; T[o.name]=BVHTree.FromPolygons([o.matrix_world@v.co for v in me.vertices],[p.vertices[:] for p in me.polygons])
    n=[o.name for o in d]; uit=[]
    for i,a in enumerate(n):
        for b in n[i+1:]:
            k=len(T[a].overlap(T[b]))
            if k: uit.append((a,b,k))
    return uit
