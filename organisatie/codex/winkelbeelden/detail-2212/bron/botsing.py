# telt punten van deel A die (gegeneraliseerd windingsgetal) binnen deel B liggen, per hoek
from r import *
def wind(p,v,f,ch=400):
    A,B,C=v[f[:,0]],v[f[:,1]],v[f[:,2]];o=np.zeros(len(p))
    for i in range(0,len(p),ch):
        q=p[i:i+ch,None];a,b,c=(A-q).astype('f4'),(B-q).astype('f4'),(C-q).astype('f4')
        la,lb,lc=[np.sqrt((x*x).sum(2)) for x in(a,b,c)]
        n=(a*np.cross(b,c)).sum(2);d=la*lb*lc+(a*b).sum(2)*lc+(b*c).sum(2)*la+(a*c).sum(2)*lb
        o[i:i+ch]=2*np.arctan2(n,d).sum(1)/(4*np.pi)
    return o
def rot(ax,g):
    ax=np.array(ax,float)/np.linalg.norm(ax);a=np.radians(g);K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]);return np.eye(3)+np.sin(a)*K+(1-np.cos(a))*K@K
def vol(v,f): return np.einsum('ij,ij->i',v[f[:,0]],np.cross(v[f[:,1]],v[f[:,2]])).sum()/6
rng=np.random.default_rng(1)
def test(mov,fix,c,ax,g,R=22,n=1200):
    v=(mov[0]-c)@rot(ax,g).T+c;out=[]
    for P,(w,f) in((v,fix),(fix[0],(v,mov[1]))):
        k=np.linalg.norm(P-c,axis=1)<R;q=P[k];lo,hi=w.min(0),w.max(0);q=q[((q>lo)&(q<hi)).all(1)]
        if len(q)>n:q=q[rng.choice(len(q),n,replace=False)]
        out.append((int((wind(q,w,f)>.5).sum()),len(q)))
    return out
if __name__=='__main__':
    th=load('left_thigh');sn=load('left_shin');print('volumes',vol(*th),vol(*sn))
    k=np.array([-10.6,-.7605,97.179]);s=np.array([-31.7475,.6491,233.4825])
    for g in(0,30,60,90,110,120,125,130,135): print('knie',g,test(sn,th,k,[1,0,0],-g),flush=True)
    to=load('torso',([-60,-60,200],[0,60,262]));ua=load('left_upper_arm')
    for n,ax in(('op/neer',[0,1,0]),('voor/achter',[0,0,1])):
        for g in(-20,-15,-10,0,10,15,20): print('schouder',n,g,test(ua,to,s,ax,g),flush=True)
