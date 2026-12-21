from r import *
from functools import lru_cache
import os
def lin(h): c=np.array([int(h[i:i+2],16) for i in(0,2,4)])/255;return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def unit(a): a=np.asarray(a,float);return a/np.linalg.norm(a,axis=-1,keepdims=True)
def normals(v,f,it=8,cs=.80):
    N,A=fnorm(v,f);nf=len(f)
    e=np.sort(np.vstack([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),1);fi=np.tile(np.arange(nf),3)
    o=np.lexsort((e[:,1],e[:,0]));e,fi=e[o],fi[o];s=(e[1:]==e[:-1]).all(1);a,b=fi[:-1][s],fi[1:][s]
    M=N.copy();w=np.sqrt(A)[:,None]
    el=np.max([np.linalg.norm(v[f[:,i]]-v[f[:,(i+1)%3]],axis=1) for i in range(3)],0);big=el>2.2;k0=~(big[a]|big[b]);a,b=a[k0],b[k0]
    for _ in range(it):
        k=((M[a]*M[b]).sum(1)>cs);x,y=a[k],b[k];S=M*w
        for j in range(3): S[:,j]+=np.bincount(x,(M[y]*w[y])[:,j],nf)+np.bincount(y,(M[x]*w[x])[:,j],nf)
        M=S/np.maximum(np.linalg.norm(S,axis=1,keepdims=True),1e-12)
    # hoeknormalen: alleen buren binnen de knikhoek
    V=np.zeros((len(v),3));t=f.ravel();MM=np.repeat(M*w*(~big)[:,None],3,0)
    for j in range(3): V[:,j]=np.bincount(t,MM[:,j],len(v))
    V/=np.maximum(np.linalg.norm(V,axis=1,keepdims=True),1e-12)
    C=V[f];bad=((C*M[:,None]).sum(2)<cs+.05)|big[:,None];C[bad]=np.repeat(M[:,None],3,1)[bad];return C
class Part:
    def __init__(s,name,col,box=None): s.v,s.f=load(name,box);s.c=normals(s.v,s.f);s.col=np.tile(lin(col),(len(s.f),1))
def basis(d):
    d=unit(d);h=np.array([0,0,1.]) if abs(d[2])<.95 else np.array([0,1.,0]);r=unit(np.cross(h,d));return r,np.cross(d,r),d
def render(parts,poses,cam,W=640,H=720,ss=2,lights=None,shw=420):
    """parts met poses (R,c,t): v' = R(v-c)+c+t. cam: center,schaal px/mm,az,el,(ox,oy) plek van center"""
    center,scale,az,el,(ox,oy)=cam;a,e=np.radians(az),np.radians(el)
    fwd=np.array([np.sin(a)*np.cos(e),-np.cos(a)*np.cos(e),np.sin(e)]);r=np.array([np.cos(a),np.sin(a),0]);u=np.cross(fwd,r)
    V,F,C,K=[],[],[],[];n=0
    for p,(R,c,t) in zip(parts,poses):
        V.append((p.v-c)@R.T+c+t);F.append(p.f+n);C.append(p.c@R.T);K.append(p.col);n+=len(p.v)
    V,F,C,K=map(np.vstack,(V,F,C,K));w,h=W*ss,H*ss
    q=V-center;D=230.;zc=q@fwd;ps=D/(D-zc)   # licht perspectief
    xy=np.c_[(ox+q@r*scale*ps)*ss,(oy-q@u*scale*ps)*ss]
    zb,fb,ub,vb=raster(xy,-1/(D-zc)*-1,F,w,h);m=np.where(fb>=0)[0];fi=fb[m]
    x=((m%w+.5)/ss-ox)/scale;y=(oy-(m//w+.5)/ss)/scale;ip=zb[m]  # ip=1/(D-z)
    dz=1/ip;P=(x*dz/D)[:,None]*r+(y*dz/D)[:,None]*u+((D-dz)[:,None])*fwd+center
    b1,b2=ub[m][:,None],vb[m][:,None];N=unit(C[fi,0]*(1-b1-b2)+C[fi,1]*b1+C[fi,2]*b2);G,_=fnorm(V,F);G=G[fi]
    view=unit(center+fwd*D-P);flip=(N*view).sum(1)<0;N[flip]-=2*((N*view).sum(1)[flip])[:,None]*view[flip];N=unit(N)
    alb=K[fi];out=np.zeros((len(m),3));spec=np.zeros((len(m),3))
    near=V-center;R0=70.
    for d,col,sp in lights(fwd,r,u):
        lr,lu,ld=basis(d);tx=2*R0/shw
        lxy=np.c_[(near@lr+R0)/tx,(near@lu+R0)/tx];sz,_,_,_=raster(lxy,near@ld,F,shw,shw)
        Q=P-center+G*.30;px=(Q@lr+R0)/tx-.5;py=(Q@lu+R0)/tx-.5;dd=Q@ld+.22
        i0,j0=np.floor(px).astype(int),np.floor(py).astype(int);fx,fy=px-i0,py-j0;vis=np.zeros(len(m))
        for a1,wx in((0,1-fx),(1,fx)):
            for b_,wy in((0,1-fy),(1,fy)):
                I,J=i0+a1,j0+b_;ok=(I>=0)&(I<shw)&(J>=0)&(J<shw)
                vis+=wx*wy*np.where(ok,dd>=sz[np.clip(J,0,shw-1)*shw+np.clip(I,0,shw-1)],True)
        nl=np.clip(N@ld,0,1)*vis;out+=nl[:,None]*col
        if sp: hv=unit(view+ld);spec+=(np.clip((N*hv).sum(1),0,1)**sp*nl)[:,None]*col*sp/26
    fres=.03+.35*(1-np.clip((N*view).sum(1),0,1))**5
    rgb=alb*out+spec*.045+fres[:,None]*np.array([.30,.27,.62])*np.clip(.5+N[:,2:3]*.5,0,1)*.9
    im=np.zeros((h*w,4));im[m,:3]=rgb;im[m,3]=1
    im=im.reshape(H,ss,W,ss,4).mean((1,3));return im
def studio(fwd,r,u):
    L=[];key=unit(-.75*r+.95*u+.85*fwd);kr,ku,_=basis(key)
    for i in range(9):
        t=i*2.39996;q=.24*np.sqrt((i+.5)/9);L.append((unit(key+kr*q*np.cos(t)+ku*q*np.sin(t)),np.array([1.,.93,.84])*1.75/9,48))
    rim=unit(1.0*r+.35*u-.55*fwd);rr,ru,_=basis(rim)
    for i in range(4):
        t=i*2.39996;q=.2*np.sqrt((i+.5)/4);L.append((unit(rim+rr*q*np.cos(t)+ru*q*np.sin(t)),np.array([.62,.60,1.])*1.5/4,20))
    n=20
    for i in range(n):
        zz=1-(i+.5)/n*1.45;t=i*2.39996;q=np.sqrt(max(0,1-zz*zz));d=q*np.cos(t)*r+zz*u+q*np.sin(t)*fwd
        L.append((d,(np.array([.62,.62,.88])*(.6+.4*zz)+np.array([.10,.08,.06]))*1.15/n*1.6,0))
    return L
def bg(W=1280,H=720):
    y,x=np.mgrid[0:H,0:W];im=np.zeros((H,W,3));base=np.array([17,17,33.]);glow=np.array([74,70,142.])
    a=np.zeros((H,W))
    for cx in(W*.25,W*.75): a=np.maximum(a,np.exp(-(((x-cx)/330)**2+((y-H*.44)/330)**2)))
    im=base+(glow-base)*a[...,None]*.95
    d=((x-12)%24==0)&((y-12)%24==0);im[d]+=16;return im
def comp(back,layer):
    b=back/255.;bl=np.where(b<=.04045,b/12.92,((b+.055)/1.055)**2.4);a=layer[...,3:];c=layer[...,:3]
    c=c/(1+.12*c);o=bl*(1-a)+c;o=np.clip(o,0,1);return np.where(o<=.0031308,o*12.92,1.055*o**(1/2.4)-.055)*255
def rot(ax,g):
    ax=unit(ax);a=np.radians(g);K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]);return np.eye(3)+np.sin(a)*K+(1-np.cos(a))*K@K
I=np.eye(3);O=np.zeros(3)
TEAL,OR,CREAM,AMB='2fb3a6','f0702a','cdbd9f','ffb13b'
