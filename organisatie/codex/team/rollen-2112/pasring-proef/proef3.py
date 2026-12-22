import sys,json,time; sys.path.insert(0,sys.argv[1]); from pas import *
W=sys.argv[2]
# --- 4. echte mesh: FlightHelmet (CC0), Y omhoog
G=json.load(open(W+"/FlightHelmet.gltf")); B=open(W+"/FlightHelmet.bin","rb").read()
def acc(i):
    a=G["accessors"][i]; v=G["bufferViews"][a["bufferView"]]; dt={5126:np.float32,5123:np.uint16,5125:np.uint32}[a["componentType"]]; k={"SCALAR":1,"VEC3":3}[a["type"]]
    return np.frombuffer(B,dt,a["count"]*k,v.get("byteOffset",0)+a.get("byteOffset",0)).reshape(-1,k)
D={}
for m in G["meshes"]:
    p=m["primitives"][0]; V=acc(p["attributes"]["POSITION"])[:,[0,2,1]]*1000.; D[m["name"]]=V[acc(p["indices"]).reshape(-1,3).astype(int)].astype(float)
def rand(T):
    q=np.round(T.reshape(-1,3),3); _,i=np.unique(q,axis=0,return_inverse=True); f=i.reshape(-1,3); e=np.sort(np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),1); _,n=np.unique(e,axis=0,return_counts=True); return int((n!=2).sum())
for k,v in D.items(): print(k,len(v),"driehoeken, foute randen",rand(v),"hoogte",v[:,:,2].min().round(),v[:,:,2].max().round())
def hoofd(T,top,b=154,l=200,half=100,niv=6):
    """grootste schaal van een vast hoofd (halve ellipsoide, daaronder recht door) met top op hoogte `top`, zelfde middelpunt voor alle lagen"""
    L=[]
    for h in np.linspace(5,half,niv):
        f=math.sqrt(1-((half-h)/half)**2); S=T[T[:,:,2].min(1)<=top-h][:,:,:2]
        S=S[(np.abs(S).min(1).max(1)<160)]
        if len(S): L.append((np.array([b/2*f,l/2*f]),S.astype(np.float32)))
    c=np.array([0.,0.]); h=8.; K=np.array([(x,y) for x in np.arange(-40,41,h) for y in np.arange(-40,41,h)])
    while h>.9:
        d=np.min([afst(K/a,S/a) for a,S in L],0); i=d.argmax(); best=d[i],K[i]; h/=2; K=K[i]+np.array([(x,y) for x in np.arange(-3,4)*h for y in np.arange(-3,4)*h])
    return best

def hoofd2(T,top,b=154,l=200,half=100,niv=6):
    L=[]
    for h in np.linspace(5,half,niv):
        f=math.sqrt(1-((half-h)/half)**2); S=T[T[:,:,2].min(1)<=top-h][:,:,:2]
        if len(S): L.append((np.array([b/2*f,l/2*f]),S))
    K=np.array([(x,y) for x in np.arange(-24,25,8.) for y in np.arange(-96,65,8.)]); h=8.
    for _ in range(4):
        d=np.min([afst(K/a,S/a) for a,S in L],0); o=np.argsort(-d)[:6]; best=d[o[0]],K[o[0]]; h/=2
        K=np.unique((K[o][:,None]+np.array([(x,y) for x in(-1,0,1) for y in(-1,0,1)])*h).reshape(-1,2),axis=0)
    return best
L=D["LeatherParts_low"]; mx=716.
for d in (5,15,30,45): r=hoofd2(L,mx-d); print("leer, top",d,"mm onder buitenkant: schaal",round(r[0],2),"midden",r[1],flush=True)
P=D["RubberWood_low"]; c=np.array([[0,-55.]]); 
for n in ("LeatherParts_low","RubberWood_low"):
    T=D[n]; T=T[(T[:,:,2].min(1)<=640)&(T[:,:,2].max(1)>=296)][:,:,:2]; print(n,"afstand tot middelpunt (0,-55):",afst(c,T)[0].round(1))
big=np.concatenate([buis(100,0,155,n=2048)]*250)[:1000000]; t=time.time(); r=afst(np.array([[1.,2.]]),big[:,:,:2]); print(len(big),"driehoeken, een middelpunt exact:",round(time.time()-t,2),"s", r.round(3), "verwacht",round(100-math.hypot(1,2),3))
for h in (4,155):
    T=kantel(buis(100,0,h),0,5); print("hoogte",h,"5 graden scheef:",round(2*grootste(T,-50,400)[0],1))
