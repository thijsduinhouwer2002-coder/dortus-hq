import numpy as np, time
from skimage import measure
from scipy import ndimage as nd
S=1.0
x=np.arange(-128,129,S,dtype=np.float32); y=np.arange(-172,212,S,dtype=np.float32); z=np.arange(-186,206,S,dtype=np.float32)
X,Y,Z=np.meshgrid(x,y,z,indexing='ij',sparse=True)
def ss(a,b,v): t=np.clip((v-a)/(b-a),0,1); return t*t*(3-2*t)
def norm(f):
    g=np.gradient(f,S); return f/np.maximum(np.sqrt(g[0]**2+g[1]**2+g[2]**2),1e-3)
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
dn=np.maximum(-Z,0)
a=112-10*ss(30,130,dn)+0*Z
bf=138-6*ss(60,160,dn)+16*np.exp(-(X/17)**2)*ss(95,25,dn)*ss(75,0,Z)      # neusrug
bb=138-20*ss(20,95,dn)+34*ss(100,165,dn)                                  # nek naar buiten
b=np.where(Y<0,bf,bb)
r=np.sqrt((X/a)**2+(Y/b)**2+(np.maximum(Z,0)/132)**2)
f=norm((r-1).astype(np.float32)*120)
print('huid',f.shape,flush=True)
ax=np.abs(X)
# oogopening (amandel, schuin omhoog) + spleet, min neusplaat, in vooraanzicht
c,s=np.cos(.22),np.sin(.22); ex,ez=ax-49,Z+34
u=ex*c+ez*s; w=-ex*s+ez*c
eye=(np.sqrt((u/37)**2+(w/np.where(w>0,17,15))**2)-1)*16
slit=np.maximum(ax-(8.5+7*ss(-120,-60,Z)+5*ss(-140,-185,Z)), Z+40)
op=smin(eye,slit,14)
neus=np.maximum(ax-(6.5+5*ss(-50,-88,Z)*ss(-104,-88,Z)+4*ss(-45,-20,Z)), -(Z+99))
op=np.maximum(op,-neus)
op=np.where(Y<0,op,60).astype(np.float32); op=np.broadcast_to(op,f.shape)
# onderrand: wangen lopen naar voren in een punt
uu=Y/138
zb=-128-44*ss(-.25,-.8,uu)+18*np.exp(-((uu-.08)/.22)**2)-22*ss(.35,.9,uu)
rand=np.broadcast_to((zb-Z).astype(np.float32),f.shape)
dop=np.maximum(op,rand)                # >0 rand = weg; op<0 = weg
weg=np.minimum(op,-rand)               # <0 = weg
weg=nd.gaussian_filter(weg,1.2)
rim=3.2*ss(9,6.5,weg)
wb=np.broadcast_to(eye,f.shape)
brow=3.0*np.exp(-((wb-17)/3.2)**2)*ss(-34,-14,Z)*ss(-12,-55,Y)
kam_basis=4.0*ss(19,16.5,ax)*ss(-60,-40,np.where(Y<0,Z-95,Z))   # band onder de kam
h=np.maximum(np.maximum(rim,brow),kam_basis)
h=nd.gaussian_filter(h.astype(np.float32),.8)
shell=np.maximum(f-h,-(f+4.0))
shell=np.maximum(shell,-weg)
# kam
phi=np.arctan2(Z,-(Y-6))               # 0 = voor, pi/2 = boven, pi = achter
phi=np.where(phi<-np.pi/2,phi+2*np.pi,phi)
top=8+52*ss(.62,1.15,phi)*(1-.35*ss(2.3,3.6,phi))
groef=1.5*np.sin(phi*62+f*.012)
half=9.5+3.5*ss(5,55,f)+groef*ss(10,16,f)
kam=np.maximum(np.maximum(ax-half,f-top-1.4*np.sin(phi*62)),-(f+1.5))
kam=np.maximum(kam,np.maximum((.62-phi)*130,(phi-3.62)*130))
kam=nd.gaussian_filter(kam.astype(np.float32),.9)
tot=smin(shell,kam,3).astype(np.float32)
tot=nd.gaussian_filter(tot,.6)
tot[[0,-1]]=5;tot[:,[0,-1]]=5;tot[:,:,[0,-1]]=5
lab,n=nd.label(tot<0); 
if n>1:
    gr=np.bincount(lab.ravel())[1:]; keep=gr.argmax()+1; print('delen',n,gr); tot[(lab>0)&(lab!=keep)]=1
v,t,_,_=measure.marching_cubes(tot,0,spacing=(S,)*3)
v+=[x[0],y[0],z[0]]; v[:,2]-=v[:,2].min()
if np.einsum('ij,ij->i',v[t[:,0]],np.cross(v[t[:,1]],v[t[:,2]])).sum()<0: t=t[:,::-1]
np.savez('helm.npz',v=v.astype(np.float32),t=t.astype(np.int32)); print(len(v),len(t),np.ptp(v,axis=0))
