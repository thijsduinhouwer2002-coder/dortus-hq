"""Detailbeeld knie en schouder. Echte STL-delen van de Pro-uitvoer (VRoid D), eigen lichte renderer, geen Blender."""
from scene import *
from laag import overlay,put
import sys,time
N,FPS=100,25
k=np.array([-10.6,-.7605,97.179]);s=np.array([-31.7475,.6491,233.4825])
ease=lambda x:(lambda x:x*x*x*(x*(6*x-15)+10))(min(1,max(0,x)))
def knie(i): return 67.5+67.5*np.sin(2*np.pi*i/N)
def schouder(i):
    t=i/N
    los=1-ease((t-.07)/.20) if t<.5 else ease((t-.75)/.20)
    a=20*ease((t-.27)/.10)*(1-ease((t-.65)/.10));ph=2*np.pi*(t-.27)/.48*1.25+np.pi*.5
    return los,a,ph
S={}
def init():
    th=Part('left_thigh',TEAL);sn=Part('left_shin',OR)
    c=sn.v[sn.f].mean(1);sn.col[(np.hypot(c[:,1]-k[1],c[:,2]-k[2])<4.75)&(abs(c[:,0]-k[0])<2.6)]=lin(AMB)
    to=Part('torso',CREAM,([-60,-60,165],[15,60,275]));c=to.v[to.f].mean(1);to.col[np.linalg.norm(c-s,axis=1)<5.32]=lin(AMB)
    S.update(th=th,sn=sn,to=to,ua=Part('left_upper_arm',TEAL),fa=Part('left_forearm',OR),bg=bg())
def frame(a):
    w,i=a
    if w=='k':
        L=render([S['th'],S['sn']],[(I,k,O),(rot([1,0,0],-knie(i)),k,O)],(k,8.6,-40,8,(235,240)),lights=studio);B=S['bg'][:,:640]
    else:
        los,g,ph=schouder(i);R=rot([0,0,1],42*ease((los-.35)/.65))@rot([0,np.cos(ph),np.sin(ph)],g);p=(R,s,np.array([-19.*los,0,0]))
        L=render([S['to'],S['ua'],S['fa']],[(I,s,O),p,p],(s,8.3,201,9,(192,232)),lights=studio);B=S['bg'][:,640:]
    return a,np.uint8(np.clip(comp(B,L)+.5,0,255))
if __name__=='__main__':
    # python maak.py MAP [frames]; hervat vanzelf, elk half beeld gaat meteen naar schijf. Eén proces, ongeveer 0,3 GB.
    out=sys.argv[1];os.makedirs(out,exist_ok=True)
    ids=range(N) if len(sys.argv)<3 else [int(x) for x in sys.argv[2].split(',')]
    uniek={i:(i if i<=25 else 50-i if i<=50 else i if i<=75 else 150-i) for i in ids}   # knie is symmetrisch
    sk={i:(0 if schouder(i)[0]==1 else i) for i in ids}
    J=[('k',i) for i in sorted(set(uniek.values()))]+[('s',i) for i in sorted(set(sk.values()))]
    pad=lambda w,i:f'{out}/half_{w}{i:03d}.png'
    J=[j for j in J if not os.path.exists(pad(*j))];init();t=time.time()
    for n,j in enumerate(J,1): Image.fromarray(frame(j)[1]).save(pad(*j));print(n,len(J),round(time.time()-t),flush=True)
    ov=overlay('0 to 135°','20° every way')
    for i in ids: put(np.hstack([np.asarray(Image.open(pad(w,x))) for w,x in(('k',uniek[i]),('s',sk[i]))]),ov).save(f'{out}/f{i:03d}.png')
