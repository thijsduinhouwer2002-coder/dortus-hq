import sys,os,json,glob,numpy as np,manifold3d as mf,math
def stl(p):
    d=np.fromfile(p,dtype=np.dtype([('n','<f4',3),('v','<f4',(3,3)),('a','<u2')]),offset=84)['v'].reshape(-1,3)
    u,i=np.unique(d,axis=0,return_inverse=True); F=i.reshape(-1,3)
    ok=(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2]); return u.astype(float),F[ok]
def rand(F):
    e=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]).astype(np.int64);k=int(F.max())+1
    _,inv,n=np.unique(e.min(1)*k+e.max(1),return_inverse=True,return_counts=True)
    s=np.bincount(inv,np.where(e[:,0]<e[:,1],1,-1)); return int((s!=0).sum()),int(((s==0)&(n>2)).sum())
def man(V,F):
    m=mf.Mesh(V.astype(np.float32),F.astype(np.uint32)); m.merge(); r=mf.Manifold(m); return r if r.status()==mf.Error.NoError else None
def rot(ax,t):
    ax=ax/np.linalg.norm(ax);K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]);return np.eye(3)+math.sin(t)*K+(1-math.cos(t))*K@K
def keur(u):
    R=json.load(open(u+'/r.json')); out=[]; P={}
    for d in R.get('delen',[]):
        import re
        c=[p for p in glob.glob(u+'/stl/*.stl') if os.path.basename(p)[:-4]==re.sub(r'[^\w\-]','_',d['naam'])]
        if not c: out.append(f"GEEN BESTAND {d['naam']}"); continue
        V,F=stl(c[0]); o,dub=rand(F); m=man(V,F)
        if o or m is None: out.append(f"OPEN {d['naam']} {o} randen man={m is not None}")
        if m is None: continue
        if dub: out.append(f"dubbele rand {d['naam']} {dub}")
        cs=sorted(m.decompose(),key=lambda x:-x.volume()); los=[round(x.volume(),2) for x in cs[1:]]
        if los: out.append(f"{'LOS STUK' if max(los)>1 else 'kruimel'} {d['naam']}: {cs[0].volume():.0f} + {los[:6]}")
        P[d['naam']]=(m,d)
    if P:
        n=list(P)
        for i in range(len(n)):
            for j in range(i):
                a,b=P[n[i]][0],P[n[j]][0]; v=(a^b).volume()
                if v>0.05: out.append(f"OVERLAP in rust {n[i]} x {n[j]} {v:.2f} mm3")
                else:
                    lijm='LIJM' in(P[n[i]][1].get('cj_deel'),P[n[j]][1].get('cj_deel'))
                    g=a.min_gap(b,1.0)
                    if g<0.1 and not lijm: out.append(f"SPLEET {n[i]} x {n[j]} {g:.3f} mm")
        z=np.load(u+'/heel.npz'); H=man(z['V'],z['F'])
        if H:
            t=mf.Manifold.batch_boolean([p[0] for p in P.values()],mf.OpType.Add); weg=H-t
            gr=sorted([(c.volume(),c.bounding_box()) for c in weg.decompose()],key=lambda x:-x[0])[:3]
            R['weg']=round(100*weg.volume()/H.volume(),1); out.append(f"weg {R['weg']}% erbij {(t-H).volume()/H.volume()*100:.1f}%  volume {H.volume()/1000:.0f} cm3")
        for rec in R['rec']:
            nr=rec['nr']; pt=np.array(rec['punt'])
            par=[k for k,(m,d) in P.items() if nr in [x['nr'] for x in json.loads(d.get('cj_gewrichten','[]'))]]
            if len(par)<2: out.append(f"{rec['naam']}: {len(par)} delen met dit gewricht"); continue
            key='cj_snijpunt'
            src=[k for k in par if key in P[k][1] and np.abs(np.array(P[k][1][key])-pt).max()<2e-3*1 and (P[k][1].get('cj_soort')=='SCHARNIER')==(rec['soort']=='HINGE')]
            if not src: out.append(f"{rec['naam']}: geen as"); continue
            d=P[src[0]][1]; ax=np.array(d['cj_as']); g=rec['graden'] or 0
            sc=1000.
            # B = deel dat verder langs as ligt
            def c(k): return P[k][0].bounding_box()
            B=src[0]
            ball=mf.Manifold.sphere(12*max(1,R['h']/.3)).translate((pt*sc).tolist())
            A=max([k for k in par if k!=B],key=lambda k:(P[k][0]^ball).volume())
            # B = kant die verder langs de as ligt
            def pos(k): 
                m=P[k][0]^ball; b=m.to_mesh().vert_properties[:,:3]; return float((b@ax).mean()) if len(b) else 0
            if pos(A)>pos(B): A,B=B,A
            if rec['soort']=='HINGE':
                h=np.array(d['cj_scharnier_as']); c0=np.array(d['cj_scharnier_punt'])*sc; s=1 if np.dot(np.cross(h,ax),np.array(d['cj_buigkant']))>0 else -1
                res=[]
                for fr in (.25,.5,.75,.97):
                    M=rot(h,s*math.radians(g*fr)); T=np.hstack([M,(c0-M@c0)[:,None]]); res.append((P[B][0].transform(T)^P[A][0]).volume())
            else:
                c0=np.array(d['cj_centrum'])*sc; e=np.cross(ax,[1,0,0] if abs(ax[0])<.8 else [0,1,0]); e/=np.linalg.norm(e); f=np.cross(ax,e); res=[]
                for k in range(8):
                    q=math.cos(k*math.pi/4)*e+math.sin(k*math.pi/4)*f; M=rot(q,math.radians(max(0,g-1))); T=np.hstack([M,(c0-M@c0)[:,None]]); res.append((P[B][0].transform(T)^P[A][0]).volume())
            if max(res)>1: out.append(f"BOTST {rec['naam']} {rec['soort']} belooft {g}: overlap {[round(x,1) for x in res]} mm3")
            if g<15: out.append(f"BIJNA VAST {rec['naam']} {g}")
    return R,out
if __name__=="__main__":
    for u in sys.argv[1:]:
        if not os.path.exists(u+'/r.json'): print('##',os.path.basename(u),'geen uitslag'); continue
        R,o=keur(u); print('##',os.path.basename(u),R['maat'],'dicht',R.get('dicht'),'rig',(R.get('rig') or ['',0])[1],'s',len(R.get('gew',[])),'gew',[x.split(' · ')[0]+' '+x.split(' · ')[2] for x in R.get('gew',[])]); [print('   ',x) for x in o]; [print('    over:',x[:230]) for x in R.get('over',[]) if x]
