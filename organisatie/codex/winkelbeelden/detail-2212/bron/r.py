import numpy as np
from PIL import Image
P='C:/Users/thijs/dortus-lokaal/pro-schouder/voor-D/parts/Body_%s.stl'
def load(n,box=None):
    d=np.fromfile(P%n,dtype=np.dtype([('n','<f4',3),('v','<f4',(3,3)),('a','<u2')]),offset=84)
    v=d['v'].astype(np.float64)
    if box is not None:
        c=v.mean(1);k=np.all((c>box[0])&(c<box[1]),1);v=v[k]
    q,inv=np.unique(np.round(v.reshape(-1,3),4),axis=0,return_inverse=True)
    f=inv.reshape(-1,3);f=f[(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,0]!=f[:,2])]
    return q,f
def fnorm(v,f):
    n=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]);a=np.linalg.norm(n,axis=1,keepdims=True);return n/np.maximum(a,1e-12),a[:,0]/2
def raster(xy,z,f,W,H):
    """returns face-id and bary buffers; depth: groter z = dichterbij"""
    a,b,c=xy[f[:,0]],xy[f[:,1]],xy[f[:,2]]
    lo=np.ceil(np.minimum(np.minimum(a,b),c)-.5).astype(int);hi=np.floor(np.maximum(np.maximum(a,b),c)-.5).astype(int)
    lo=np.maximum(lo,0);hi=np.minimum(hi,[W-1,H-1]);w=hi-lo+1
    det=(b[:,0]-a[:,0])*(c[:,1]-a[:,1])-(b[:,1]-a[:,1])*(c[:,0]-a[:,0])
    k=np.where((w>0).all(1)&(np.abs(det)>1e-9))[0]
    zb=np.full(W*H,-1e18);fb=np.full(W*H,-1,np.int64);ub=np.zeros(W*H,np.float32);vb=np.zeros(W*H,np.float32)
    cnt=w[k,0]*w[k,1];cum=np.cumsum(cnt);s=0
    while s<len(k):
        base=cum[s-1] if s else 0
        e=max(s+1,np.searchsorted(cum,base+3_000_000));kk=k[s:e];n=cnt[s:e];s=e
        t=np.repeat(np.arange(len(kk)),n);off=np.arange(len(t))-np.repeat(np.cumsum(n)-n,n)
        kt=kk[t];ww=w[kt,0];px=lo[kt,0]+off%ww;py=lo[kt,1]+off//ww
        dx=px+.5-a[kt,0];dy=py+.5-a[kt,1];D=det[kt]
        E1=b[kt]-a[kt];E2=c[kt]-a[kt]
        u=(dx*E2[:,1]-dy*E2[:,0])/D;v=(E1[:,0]*dy-E1[:,1]*dx)/D
        m=(u>=-1e-6)&(v>=-1e-6)&(u+v<=1+1e-6)
        kt,px,py,u,v=kt[m],px[m],py[m],u[m],v[m]
        zz=z[f[kt,0]]*(1-u-v)+z[f[kt,1]]*u+z[f[kt,2]]*v;i=py*W+px
        o=np.argsort(zz,kind='stable');i,zz,kt,u,v=i[o],zz[o],kt[o],u[o],v[o]
        # laatste schrijver wint = dichtstbij
        g=np.full(W*H,-1,np.int64);g[i]=np.arange(len(i));j=np.where(g>=0)[0];gj=g[j]
        up=zz[gj]>zb[j];j,gj=j[up],gj[up];zb[j]=zz[gj];fb[j]=kt[gj];ub[j]=u[gj];vb[j]=v[gj]
    return zb,fb,ub,vb
