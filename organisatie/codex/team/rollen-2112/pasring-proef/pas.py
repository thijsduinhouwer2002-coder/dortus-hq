"""Papieren proef N5 (geen productcode): vrije ruimte langs een rechte schuifrichting uit ALLE driehoeken.
r(c) = kleinste afstand van c tot de schaduw van elke driehoek; 1-Lipschitz, dus rooster + h/sqrt2 geeft een harde bovengrens."""
import numpy as np, math
def buis(r,z0,z1,cx=0,cy=0,n=256,buiten=False):
    # wand als facetten; veelhoek raakt cirkel van straal r aan de binnenkant (apothema r)
    R=r/math.cos(math.pi/n); a=np.linspace(0,2*np.pi,n,endpoint=False); p=np.c_[cx+R*np.cos(a),cy+R*np.sin(a)]; q=np.roll(p,-1,0)
    z=lambda x,h:np.c_[x,np.full(len(x),h)]
    A,B,C,D=z(p,z0),z(q,z0),z(q,z1),z(p,z1)
    return np.concatenate([np.stack([A,B,C],1),np.stack([A,C,D],1)])
def blok(c,m):
    c,m=np.array(c,float),np.array(m,float)/2; v=np.array([[x,y,z] for x in(-1,1) for y in(-1,1) for z in(-1,1)])*m+c
    f=[(0,1,3),(0,3,2),(4,6,7),(4,7,5),(0,4,5),(0,5,1),(2,3,7),(2,7,6),(0,2,6),(0,6,4),(1,5,7),(1,7,3)]
    return v[np.array(f)]
def kantel(T,rx,ry):
    a,b=math.radians(rx),math.radians(ry)
    X=np.array([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]]); Y=np.array([[math.cos(b),0,math.sin(b)],[0,1,0],[-math.sin(b),0,math.cos(b)]])
    return T@(X@Y).T
def afst(P,T2,blokn=20000):
    """min afstand van punten P (n,2) tot geprojecteerde driehoeken T2 (m,3,2); 0 binnen een driehoek."""
    uit=np.full(len(P),np.inf)
    for s in range(0,len(T2),blokn):
        t=T2[s:s+blokn]; m=None; pos=np.ones((len(P),len(t)),bool); neg=pos.copy()
        for i in range(3):
            a=t[:,i]; d=t[:,(i+1)%3]-a; L=(d*d).sum(1); L=np.where(L<1e-18,1,L)
            wx=P[:,0:1]-a[:,0]; wy=P[:,1:2]-a[:,1]
            u=np.clip((wx*d[:,0]+wy*d[:,1])/L,0,1); q=(wx-u*d[:,0])**2+(wy-u*d[:,1])**2
            m=q if m is None else np.minimum(m,q); k=d[:,0]*wy-d[:,1]*wx; pos&=k>1e-12; neg&=k<-1e-12
        uit=np.minimum(uit,np.where((pos|neg).any(1),0,np.sqrt(m.min(1))))
    return uit
def grootste(T,z0,z1,zaad=(0,0),bereik=40,verh=(1,1),tol=.05):
    """grootste straal (in x; y = straal*verh) van een ring om een middelpunt binnen `bereik` van zaad."""
    zz=T[:,:,2]; S=T[(zz.max(1)>=z0)&(zz.min(1)<=z1)][:,:,:2]/np.array(verh,float)
    if not len(S): return None
    c=np.array(zaad,float)/np.array(verh); h=bereik/8; g=np.arange(-8,9)*h; K=np.array([(x,y) for x in g for y in g])+c
    while True:
        d=afst(K,S); b=d.max(); boven=b+h/math.sqrt(2)
        if h/math.sqrt(2)<=tol: i=d.argmax(); return b,boven,K[i]*np.array(verh)
        K=K[d>=b-h/math.sqrt(2)]; h/=2   # alleen cellen die het beste nog kunnen halen
        K=np.unique(np.round(np.concatenate([K+np.array(o)*h for o in((-.5,-.5),(-.5,.5),(.5,-.5),(.5,.5))]),9),axis=0)
        h=h
