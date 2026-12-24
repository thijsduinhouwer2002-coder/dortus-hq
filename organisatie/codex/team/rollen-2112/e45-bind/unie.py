import json,sys,os,itertools
D=os.path.dirname(os.path.abspath(__file__)); P=D+"/producten/bind-to-rig/proef/"
sys.path.insert(0,"C:/Users/thijs/Projects/dortus-hq/organisatie/codex/team/rollen-2112/m27-bindmeting-2312")
import maat
W=(("surface-heat-2312","figuren.json"),("examen-025-2312","figuren3.json"),("laatste-ronde-2412","figuren4.json"))
L=[]
for m,f in W:
    fs=json.load(open(P+m+"/"+f,encoding="utf8"))
    for x in fs:
        p=P+m+"/uitslag/"+x["id"]+".json"
        L.append((x["id"],json.load(open(p,encoding="utf8")) if os.path.exists(p) else None))
print(len(L),L[0][1].keys() if L[0][1] else None)
json.dump(L[0][1],open(D+"/vb.json","w"),indent=1)
R=[]
for i,u in L:
    r=dict(u["routes"]); r["cb"]=r.get("click_bind_024") or r["click_bind"]; R.append((i,r))
B=maat.bruikbaar
def ok(r,k): return k in r and B(r[k])
K=("automatisch","splitsen","voxelkopie","surface_heat","cb")
print({k:sum(ok(r,k) for _,r in R) for k in K}, [k for k in R[0][1]])
for n in range(2,6):
    for c in itertools.combinations(K,n): print(sum(any(ok(r,k) for k in c) for _,r in R),c)
def kies(r,ks):
    c=[k for k in ks if k in r and not maat.mislukt(r[k])]
    return min(c,key=lambda k:r[k]["rek_max_pct"]) if c else None
for ks in (("cb","voxelkopie"),("cb","voxelkopie","splitsen"),("cb","voxelkopie","automatisch","splitsen"),("cb","voxelkopie","surface_heat"),K):
    s=[(kies(r,ks),r) for _,r in R]; print("laagste rek",ks,sum(bool(k) and B(r[k]) for k,r in s),"unie",sum(any(ok(r,k) for k in ks) for _,r in R))
    # cb tenzij rek hoog
    s=[("cb" if not maat.mislukt(r["cb"]) and r["cb"]["rek_max_pct"]<=10 else kies(r,ks),r) for _,r in R]; print("  cb tenzij waarschuwing",sum(bool(k) and B(r[k]) for k,r in s))
print("20:")
H="C:/Users/thijs/Projects/dortus-hq/producten/bind-to-rig/concept-030/uitslag-hp-2412/"
U="C:/Users/thijs/Projects/dortus-uitgaven/bindmeting-2312/"
T=[]
for f in sorted(os.listdir(H)):
    if not f.endswith(".json"): continue
    n=json.load(open(H+f,encoding="utf8"))["routes"]["click_bind"]; o=json.load(open(U+f,encoding="utf8"))["routes"]
    c={"auto":o["automatisch"],"split":o["splitsen"],"v024":o["click_bind"],"v030":n}
    T.append((f,{k:B(v) for k,v in c.items()})); print(f,T[-1][1],n.get("tijd_s"),n.get("rek_max_pct"),n.get("fout_pct"))
print({k:sum(t[1][k] for t in T) for k in T[0][1]},"unie",sum(any(t[1].values()) for t in T),"v030+gratis",sum(t[1]["v030"] or t[1]["auto"] or t[1]["split"] for t in T))
ts=sorted(json.load(open(H+f,encoding="utf8"))["routes"]["click_bind"].get("tijd_s") or 0 for f in os.listdir(H) if f.endswith(".json")); print("tijden",ts,sum(ts))
print("=====")
eigen={"kaykit-barbarian","kaykit-knight","kaykit-skeleton-mage","cesiumman","riggedfigure","michelle","soldier","xbot"}
Q=[(i,r) for i,r in R if i not in eigen]; ks=("cb","voxelkopie","splitsen"); print(len(Q),{k:sum(ok(r,k) for _,r in Q) for k in K},"kies",sum(bool(kies(r,ks)) and B(r[kies(r,ks)]) for _,r in Q))
from collections import Counter
print(Counter(kies(r,ks) for _,r in R))
v=Counter(); 
for i,r in R:
    k=kies(r,ks)
    for g in ("voxelkopie","surface_heat","cb"): v[g,maat.vergelijk(r[k],r[g]) if k else (0 if maat.mislukt(r[g]) else -1)]+=1
print(v)
fk=("automatisch","splitsen","voxelkopie"); print("gratis kiezer",sum(bool(kies(r,fk)) and B(r[kies(r,fk)]) for _,r in R))
print("bruikbaar gekozen maar fout voorspeld: rek<=10 maar niet bruikbaar", sum(1 for _,r in R if (k:=kies(r,ks)) and r[k]["rek_max_pct"]<=10 and not B(r[k])), "rek<=10 en bruikbaar", sum(1 for _,r in R if (k:=kies(r,ks)) and r[k]["rek_max_pct"]<=10 and B(r[k])))
w=0;W2=Counter()
for f in sorted(os.listdir(H)):
    if not f.endswith(".json"): continue
    n=json.load(open(H+f,encoding="utf8"))["routes"]["click_bind"]; o=json.load(open(U+f,encoding="utf8"))["routes"]
    for naam,c in (("030+split",{"n":n,"s":o["splitsen"]}),("030+split+auto+024",{"n":n,"s":o["splitsen"],"a":o["automatisch"],"o":o["click_bind"]})):
        g={k:x for k,x in c.items() if not maat.mislukt(x)}; k=min(g,key=lambda k:g[k]["rek_max_pct"]); W2[naam,k,B(g[k])]+=1
print(W2)
print("#####")
import statistics as st
for k in ("voxelkopie","splitsen","cb"):
    t=sorted(r[k].get("tijd_s") or 0 for _,r in R if k in r); print(k,len(t),"mid",st.median(t),"p90",t[int(.9*len(t))],"max",t[-1])
aw=[(i,r) for i,r in R if not ok(r,"automatisch")]; print("AW faalt",len(aw),"cb",sum(ok(r,"cb") for _,r in aw),"kiezer",sum(bool(kies(r,ks)) and B(r[kies(r,ks)]) for _,r in aw), "leeg cb >1%",sum(maat.mislukt(r["cb"]) for _,r in R))
print("20 AW faalt",sum(not t[1]["auto"] for t in T),"030",sum(t[1]["v030"] and not t[1]["auto"] for t in T)); print("mid tijd 20",st.median(ts))
print("@@@@@"); print("90 beste gratis",sum(any(ok(r,k) for k in ("automatisch","splitsen","voxelkopie","surface_heat")) for _,r in Q))
print("leeg 030",[json.load(open(H+f,encoding="utf8"))["routes"]["click_bind"]["leeg"] for f in sorted(os.listdir(H)) if f.endswith(".json")])
