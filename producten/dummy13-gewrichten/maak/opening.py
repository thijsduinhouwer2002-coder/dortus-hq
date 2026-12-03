import trimesh,numpy as np,glob,sys
from scipy.spatial.distance import cdist
def dense(s):
    Q=[]
    for e in s.discrete:
        for a,b in zip(e[:-1],e[1:]):
            n=max(2,int(np.linalg.norm(b-a)/0.01)); Q.append(np.linspace(a,b,n))
    return np.vstack(Q)[:,:2]
def opening(f, c, z, rmax):
    m=trimesh.load(f); Q=dense(m.section([0,0,1],[0,0,z]))-np.array(c)
    r=np.hypot(Q[:,0],Q[:,1]); inner=Q[r<rmax]
    ang=np.sort(np.arctan2(inner[:,1],inner[:,0])); gaps=np.diff(np.r_[ang,ang[0]+2*np.pi]); i=gaps.argmax()
    bis=ang[i]+gaps[i]/2; u=np.array([np.cos(bis),np.sin(bis)]); v=np.array([-u[1],u[0]])
    near=Q[(r<rmax+0.6)&(Q@u>0)]
    L=near[near@v<0]; R=near[near@v>0]
    return cdist(L,R).min(), np.degrees(bis)
for pat,c,dia,zs,rm in [("knee and elbow",(0,0),None,None,None),("hip and shoulder",(0,0),6.0,[2.5],2.95),("ankle",(0,0),6.0,[2.5],2.95)]:
    if dia is None: continue
    fs=[f for f in ["/tmp/d13dl/frame-%s-%s.stl"%(pat.replace(' ','-'),q) for q in ("4x","2x")] if __import__('os').path.exists(f)]+sorted(glob.glob("/tmp/d13out/*%s*"%pat))
    for f in fs:
        for z in zs:
            w,b=opening(f,c,z,rm); print("%-45s z=%.1f opening=%.3f richting=%.0f spreid=%.3f"%(f.split('/')[-1],z,w,b,dia-w))
