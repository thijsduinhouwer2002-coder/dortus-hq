"""Controleert een gedownloade STL van Maze Gift, zonder code van het programma zelf."""
import sys, numpy as np, trimesh, manifold3d as m3
from scipy import ndimage as nd
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
NA=900; DZ=0.15
def man(t):
    return m3.Manifold(m3.Mesh64(vert_properties=np.asarray(t.vertices,float),tri_verts=np.asarray(t.faces,np.uint64)))
def field(t,zs,which):
    M=man(t); out=np.full((len(zs),NA),np.inf if which=='in' else 0.0); th=(np.arange(NA)+.37)*2*np.pi/NA; d=np.c_[np.cos(th),np.sin(th)]
    for k,z in enumerate(zs):
        ps=[np.asarray(p) for p in M.slice(float(z)).to_polygons()]
        if not ps: continue
        a=np.concatenate(ps); b=np.concatenate([np.roll(p,-1,0) for p in ps]); e=b-a
        den=d[:,:1]*e[None,:,1]-d[:,1:]*e[None,:,0]
        with np.errstate(all='ignore'):
            r=(a[None,:,0]*e[None,:,1]-a[None,:,1]*e[None,:,0])/den; s=(a[None,:,0]*d[:,1:]-a[None,:,1]*d[:,:1])/den
        ok=(s>=0)&(s<=1)&(r>1e-6)
        out[k]=np.where(ok,r,np.inf).min(1) if which=='in' else np.where(ok,r,0).max(1)
    return out
def label(f):
    l,n=nd.label(f,np.ones((3,3)) if f is None else None)
    for a,b in zip(l[:,0],l[:,-1]):
        if a and b and a!=b: l[l==b]=a
    return l
def label8(f):
    l,n=nd.label(f,np.ones((3,3)))
    for i in range(len(l)):
        for j in(-1,0,1):
            if 0<=i+j<len(l):
                a,b=l[i,0],l[i+j,-1]
                if a and b and a!=b: l[l==b]=a
    return l
def check(path):
    R={}; t=trimesh.load(path); t.merge_vertices(); parts=list(t.split(only_watertight=False))
    R['delen']=len(parts); R['dicht']=all(p.is_watertight and p.is_winding_consistent and p.volume>0 for p in parts); R['status']=[str(man(p).status()).split('.')[-1] for p in parts]
    R['z0']=[round(float(p.bounds[0,2]),3) for p in parts]; R['maat']=np.round(t.extents,1).tolist()
    if len(parts)!=2: return R
    R['los_op_bed']=round(man(parts[0]).min_gap(man(parts[1]),30),2)
    parts.sort(key=lambda p:p.bounds[:,0].mean()); prep=[]
    for p in parts:   # as = midden van de onderkant
        q=p.copy(); v=q.vertices; low=v[v[:,2]<.01]; q.apply_translation([-(low[:,0].min()+low[:,0].max())/2,-(low[:,1].min()+low[:,1].max())/2,0]); prep.append(q)
    box,cov=prep; cov=cov.copy(); H=cov.bounds[1,2]; cov.apply_transform([[-1,0,0,0],[0,1,0,0],[0,0,-1,0],[0,0,0,1]])
    top=box.bounds[1,2]
    zs=np.arange(DZ*.51,top,DZ); B=field(box,zs,'out')
    clow=cov.bounds[0,2]; cz=np.arange(clow+DZ*.51,clow+14,DZ); C=field(cov,cz,'in')
    wall=np.median(C[C<1e9]); body=np.median(B[int(.5*len(zs)):].max(1)); R['speling_wand']=round(float(wall-body),3); 
    pin=np.argwhere(C<wall-.12); pr=C[pin[:,0],pin[:,1]]; tip=pr.min(); R['pen_in_groef']=round(float(body-tip),2)
    pc=int(round(np.median(pin[:,0][pr<tip+.02]))); 
    # pen is los van naad: zet hoeken rond midden
    tipA=pin[:,1][pr<tip+.02]; ac=int(round(np.angle(np.exp(1j*tipA*2*np.pi/NA).mean())*NA/2/np.pi))
    pad=np.zeros((60,NA)); F=np.vstack([B,pad])   # boven de doos is alles vrij
    def free(extra):
        bl=np.zeros(F.shape,bool)
        for (i,j),r in zip(pin,pr):
            dz=i-pc; da=j-ac; hit=F>=r+extra
            hit=np.roll(hit,-da,1); s=np.ones_like(hit)
            if dz>0: s[:-dz]=hit[dz:]; s[-dz:]=False
            elif dz<0: s[-dz:]=hit[:dz]
            else: s=hit
            bl|=s
        return ~bl
    g=max(0,float(wall-body))
    for naam,extra in(('',0),('_scheef',g+.1)):
        f=free(extra); n=len(zs); l=label(f)
        up=l[-1,0]; reach=(l==up); low=np.argwhere(reach)[:,0].min(); R['laagste_pen_z'+naam]=round(float(zs[low]),2)
        rim=n-1-int(.9/DZ); row=f[rim]; R['uitgangen'+naam]=int(((row)&~np.roll(row,1)).sum())
        w=label8(~f[:rim+1]); ids=[i for i in np.unique(w) if i and (w==i).sum()>8]; R['wandstukken'+naam]=len(ids)
        rest=[i for i in np.unique(l[:rim]) if i and i!=up and (l==i).sum()>30]; R['losse_holtes'+naam]=len(rest)
        if naam=='': F0=f; reach0=reach
    # weg door het midden van de groeven
    sub=reach0; tile=np.hstack([sub]*3); D=nd.distance_transform_edt(tile)[:,NA:2*NA]; idx=-np.ones(sub.shape,int); idx[sub]=np.arange(sub.sum())
    I,J,W=[],[],[]
    for dz,da in((0,1),(1,0),(1,1),(1,-1)):
        a=idx[:len(idx)-dz] if dz else idx; b=np.roll(idx,-da,1)[dz:]; da_=D[:len(D)-dz] if dz else D; ok=(a>=0)&(b>=0)
        I.append(a[ok]);J.append(b[ok]);W.append(np.hypot(dz,da)/np.minimum(da_[ok],1e3)**3+1e-9)
    N=sub.sum(); G=coo_matrix((np.concatenate(W),(np.concatenate(I),np.concatenate(J))),(N,N)).tocsr()
    rows=np.argwhere(sub); lows=rows[rows[:,0]<low+int(1.2/DZ)]; s=lows[np.argmax(D[lows[:,0],lows[:,1]])]; e=np.array([len(F)-1,0])
    # doel: echte dichte stand is alle rij-0 plekken; neem de verste weg ervandaan niet, maar de beste rij-0-plek
    dist,pre=dijkstra(G,directed=False,indices=idx[tuple(s)],return_predecessors=True); k=idx[tuple(e)]; P=[]
    while k>=0: P.append(rows[k]); k=pre[k]
    P=np.array(P[::-1]); P=P[P[:,0]<n+8]
    MB=man(box); MC=man(cov); base_z=cz[pc]; gaps=[]
    for i in np.linspace(0,len(P)-1,45).astype(int):
        r,a=P[i]; lift=zs[0]+r*DZ-base_z; turn=(a-ac)*360/NA
        gaps.append((MC.rotate((0,0,turn)).translate((0,0,lift)).min_gap(MB,3),turn,lift))
    # Het raster is grof (0,15 mm), dus schuif de krapste standen iets op naar het echte midden van de groef.
    deg=360/NA; best=[]
    for g0,turn,lift in sorted(gaps)[:6]:
        for h in (.5,.25,.12):
            g0,turn,lift=max((MC.rotate((0,0,turn+x*h*deg)).translate((0,0,lift+y*h*DZ*1.5)).min_gap(MB,3),turn+x*h*deg,lift+y*h*DZ*1.5) for x in(-1,0,1) for y in(-1,0,1))
        best.append(g0)
    R['weg_stappen']=len(P); R['kleinste_ruimte_onderweg']=round(min(best),3)
    R['binnen_wijd']=round(2*float(np.median(field(box,[top/2],'in'))),2)
    return R
def fouten(R):
    if R['delen']!=2: return ['niet precies twee delen']
    eisen={'niet dicht':R['dicht'] and set(R['status'])=={'No error'},'niet plat op het bed':max(map(abs,R['z0']))<.01,
        'delen te dicht op elkaar op het bed':R['los_op_bed']>=2,'te weinig ruimte onderweg':R['kleinste_ruimte_onderweg']>=.25,
        'pen steekt te weinig in de groef':R['pen_in_groef']-R['speling_wand']>=1,'niet te openen vanuit de onderste rij':R['laagste_pen_z']<14}
    for s in ('','_scheef'):   # _scheef: deksel de volle speling opzij geduwd
        eisen['meer of minder dan een uitgang'+s]=R['uitgangen'+s]==1; eisen['doolhof heeft een tweede weg'+s]=R['wandstukken'+s]==1
        eisen['afgesloten gang'+s]=R['losse_holtes'+s]==0
    return [k for k,ok in eisen.items() if not ok]
if __name__=='__main__':
    from multiprocessing import Pool
    slecht=0
    with Pool(4) as p:
        for f,r in zip(sys.argv[1:],p.imap(check,sys.argv[1:])):
            e=fouten(r); slecht+=bool(e); print('FOUT' if e else 'goed',f.split('/')[-1],e or '',r,flush=True)
    sys.exit(bool(slecht))
