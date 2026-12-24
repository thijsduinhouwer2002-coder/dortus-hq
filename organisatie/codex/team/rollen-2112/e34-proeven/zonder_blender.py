"""E34: dezelfde fouten zonder Blender, met de nagedane Blender van E11 (concept-030/proef). Draai: python -B -X utf8 zonder_blender.py"""
import os,sys,time
sys.dont_write_bytecode=True
P0=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),*[".."]*5,"producten/bind-to-rig/concept-030/proef"))
sys.path.insert(0,P0)
import numpy as np
import nepblender as nb, click_bind as cb
from click_bind import kern,hulp,snel
src=open(P0+"/test_nep.py",encoding="utf-8").read()
ns={"nb":nb,"np":np}
exec(src[src.index("def koker"):src.index("klassiek = []")],ns)
koker,pop=ns["koker"],ns["pop"]
def meld(r,n): 
    reg,w=cb.melding(r,n); return ("WARNING" if w else "INFO")+" | "+" | ".join(reg)
objs,arm,namen=pop(); r=kern.bind(objs,arm); W=nb.gewichten(objs,namen); print("GEWOON",meld(r,5))
def versch(A,B): return round(100*float((np.abs(A-B).sum(1)>0.5).mean()),1)
# grondvlak
for g in (5,20,100):
    o,a,_=pop(); vl=nb.mesh("vloer",np.array([[-g,-g,0],[g,-g,0],[g,g,0],[-g,g,0]],float),np.array([[0,1,2],[0,2,3]]))
    r=kern.bind(o+[vl],a); print("VLOER",2*g,"m: % anders",versch(nb.gewichten(o,namen),W),meld(r,6))
# rig ernaast / schaal
for naam,f in (("5 m ernaast",lambda k:k+np.array([5,0,0])),("rig 100x kleiner",lambda k:k*.01),("rig 100x groter",lambda k:k*100)):
    o,_,_=pop(); o2,a,_=pop()
    from mathutils import Vector
    for b in a.data.bones:
        b.head_local=Vector(f(np.array(list(b.head_local)))); b.tail_local=Vector(f(np.array(list(b.tail_local))))
    t=time.time(); r=kern.bind(o,a); print("RIG",naam,versch(nb.gewichten(o,namen),W),round(time.time()-t,1),"s",meld(r,5))
# slang
for n in (5,10,20):
  P,T=koker((0,0,.1),(4,0,.1),.1,m=60)
  m=nb.mesh("slang",P,T); kop=np.array([[4*i/n,0,.1] for i in range(n)]); st=kop+[4/n,0,0]
  a=nb.rig([f"Bone.{i:03d}" for i in range(n)],[i-1 for i in range(n)],kop,st)
  print("SLANG",n,hulp.standaard(a)); r=kern.bind([m],a); print("  ",meld(r,1))
  kop=np.array([[0,0,4*i/n] for i in range(n)]); st=kop+[0,0,4/n]
  a=nb.rig([f"Bone.{i:03d}" for i in range(n)],[i-1 for i in range(n)],kop,st)
  print("TENTAKEL",n,hulp.standaard(a))
# twee modifiers
o,a,_=pop(); from types import SimpleNamespace as N
g=N(name="Gezicht"); o[0].modifiers.append(N(name="Face",type="ARMATURE",object=g)); o[0].modifiers.append(N(name="Body",type="ARMATURE",object=a))
kern.bind(o,a); print("MODS",[(m.name,m.object.name) for m in o[0].modifiers])
# losse botten zonder ouder: been van boven naar beneden getekend
P,T=koker((0,0,0),(0,0,2),.1,m=40); m=nb.mesh("been",P,T)
a=nb.rig(["dij","scheen","voet"],[-1,-1,-1],np.array([[0,0,2],[0,0,1],[0,0,.1]],float),np.array([[0,0,1],[0,0,.1],[0,0,0]],float))
r=kern.bind([m],a); w=nb.gewichten([m],["dij","scheen","voet"]); z=P[:,2]
print("LOS",r["hulpbotten"],meld(r,1)); 
for zz in (1.5,.5): print(zz,w[abs(z-zz)<.03].mean(0).round(2))
# oog groot
print([n for n in ("Boogie","Doogie","eyelid.L","Eyebrow","googly") if snel.OOG.search(n)], [n for n in ("Propeller","property_x","shoulder","tail_target") if hulp.HOUDER.search(n) or hulp.STUUR.search(n)])
