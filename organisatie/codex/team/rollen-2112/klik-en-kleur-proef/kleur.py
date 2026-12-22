# Proef kleurmethode. Vergelijkt vermenigvuldigen, verhouding en optellen met contrastdoel (OKLab).
import numpy as np
from PIL import Image, ImageDraw
lin=lambda c: np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
srgb=lambda c: np.where(c<=.0031308,c*12.92,1.055*np.clip(c,0,None)**(1/2.4)-.055)
M1=np.array([[.4122214708,.5363325363,.0514459929],[.2119034982,.6806995451,.1073969566],[.0883024619,.2817188376,.6299787005]])
M2=np.array([[.2104542553,.7936177850,-.0040720468],[1.9779984951,-2.4285922050,.4505937099],[.0259040371,.7827717662,-.8086757660]])
ok=lambda rgb: np.cbrt(lin(rgb)@M1.T)@M2.T
def rgb_lin(lab): return ((lab@np.linalg.inv(M2).T)**3)@np.linalg.inv(M1).T
def in_gamut(lab):   # verlaag alleen de kleurkracht tot het past, helderheid blijft
    o=lab.copy(); r=rgb_lin(o); fout=np.where(~((r>=-1e-4)&(r<=1+1e-4)).all(1))[0]; b=lab[fout]; lo=np.zeros(len(b)); hi=np.ones(len(b))
    for _ in range(8):
        mid=(lo+hi)/2; t=b.copy(); t[:,1:]*=mid[:,None]; r=rgb_lin(t); f=((r>=-1e-4)&(r<=1+1e-4)).all(1); lo=np.where(f,mid,lo); hi=np.where(f,hi,mid)
    o[fout,1:]*=lo[:,None]; return srgb(np.clip(rgb_lin(o),0,1))
def zacht(d,ruimte): return ruimte*np.tanh(d/ruimte)  # zachte grens, nooit plat wit of zwart
def optellen(rgb,doel,mask=None):
    lab=ok(rgb); t=ok(np.array([doel])/255.)[0]; L=lab[:,0]; anker=50+35*np.clip((t[0]-.7)/.25,0,1); mid=np.percentile(L,anker); d=L-mid   # licht doel: de kleur hoort bij de lichte plekken, zodat er ruimte is voor plooien
    s=np.percentile(np.abs(d),90)+1e-6; wens=np.clip(s,.09,.18)   # contrastdoel
    d=d*min(wens/s,3.0)
    n=np.where(d>0,zacht(d,max(.985-t[0],.03)),zacht(d,max(t[0]-.03,.03))); nL=t[0]+n
    kracht=np.clip(nL/t[0],.55,1.25) if t[0]>0 else 1
    kracht=np.where(nL>t[0],np.clip((1-nL)/(1-t[0]+1e-6),.55,1),kracht)
    return in_gamut(np.stack([nL,t[1]*kracht,t[2]*kracht],1))
def vermenig(rgb,doel): return rgb*np.array(doel)/255.
def verhouding(rgb,doel):
    y=rgb@[.2126,.7152,.0722]; return np.clip((y/np.median(y))[:,None]*np.array(doel)/255.,0,1)
def meet(a,b):
    k=np.random.default_rng(0).integers(0,len(a),20000); a=a[k];b=b[k];A=ok(a)[:,0];B=ok(b)[:,0]; return dict(volgorde=round(float(np.corrcoef(np.argsort(np.argsort(A)),np.argsort(np.argsort(B)))[0,1]),3),contrast=round(float(np.percentile(B,95)-np.percentile(B,5)),3),was=round(float(np.percentile(A,95)-np.percentile(A,5)),3),plat=round(float(((b>=.996).all(1)|(b<=.004).all(1)).mean()*100),1),mid=round(float(np.median(B)),2))
def eilanden(vrm,mat,img,maat):
    import json,struct
    b=open(vrm,'rb').read(); l=struct.unpack('<I',b[12:16])[0]; g=json.loads(b[20:20+l]); B=20+l+8
    def acc(i):
        a=g['accessors'][i]; v=g['bufferViews'][a['bufferView']]; dt={5121:'u1',5123:'<u2',5125:'<u4',5126:'<f4'}[a['componentType']]; n={'SCALAR':1,'VEC2':2,'VEC3':3}[a['type']]
        return np.frombuffer(b,dt,a['count']*n,B+v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,n)
    lap=[]
    for m in g['meshes']:
        for p in m['primitives']:
            if p.get('material')==mat:
                uv=acc(p['attributes']['TEXCOORD_0']); idx=acc(p['indices']).reshape(-1,3).astype(int); lap.append(uv[idx])
    T=np.concatenate(lap); k=np.round(T.reshape(-1,2)*8192).astype(int); _,inv=np.unique(k,axis=0,return_inverse=True); inv=inv.ravel(); tri=inv.reshape(-1,3); ou=list(range(inv.max()+1))
    def z(x):
        while ou[x]!=x: ou[x]=ou[ou[x]]; x=ou[x]
        return x
    for a,b2,c in tri: ou[z(a)]=z(b2); ou[z(c)]=z(b2)
    wort=np.array([z(t[0]) for t in tri]); lab=Image.new('I',maat,0); d=ImageDraw.Draw(lab); info=[]
    for n,w in enumerate(np.unique(wort),1):
        for t in T[wort==w]: d.polygon([(float(x)*maat[0],float(y)*maat[1]) for x,y in t],fill=n,outline=n)
    return np.asarray(lab),len(T)
if __name__=='__main__':
    def im(n,s=None):
        x=Image.open(n).convert('RGBA'); return np.asarray(x.resize(s) if s else x)/255.
    haar=im('img24.png').copy(); haar[...,:3]=srgb(lin(haar[...,:3])*np.array([.09803922,.141176477,.219607845]))   # textuur maal _Color, lineair benaderd
    ros=im('img27.png'); top=im('img17.png',(1024,1024)); E,nt=eilanden('AvatarSample_D.vrm',10,17,(1024,1024))
    print('trui: driehoeken',nt,'eilanden',E.max(),'pixels per eiland',np.bincount(E.ravel())[1:].tolist())
    rng=np.random.default_rng(3); pal=rng.random((E.max()+1,3)); pal[0]=.1; Image.fromarray((pal[E]*255).astype('uint8')).save('eilanden-trui.png')
    L=ok(top[...,:3].reshape(-1,3))[:,0].reshape(1024,1024)
    groot=np.zeros(E.shape,bool); licht=groot.copy()
    for n in range(1,E.max()+1):
        q=E==n; med=np.median(L[q]); y=np.where(q)[0].mean()
        if q.sum()>800: print(' eiland',n,'px',int(q.sum()),'midden L %.2f'%med,'y %.0f'%y)
        if med<.5 and y>380: groot|=q
        if med>=.5: licht|=q
    from PIL import ImageFilter
    ruim=lambda q: np.asarray(Image.fromarray((q*255).astype('uint8')).filter(ImageFilter.MaxFilter(9)))>0
    vrij=E==0; groot=groot|(ruim(groot)&vrij); licht=licht|(ruim(licht)&vrij&~groot)   # rand 4 pixels ruimer tegen naden
    gevallen=[('haar-donker-naar-roze',haar,None,(255,170,200)),('haar-donker-naar-blond',haar,None,(240,215,150)),('haar-koper-naar-zwart',ros,None,(38,36,44)),
              ('blouse-licht-naar-donker',top,licht,(35,38,60)),('trui-donker-naar-licht',top,groot,(245,240,232)),('trui-donker-naar-rood',top,groot,(200,40,50))]
    for naam,a,deel,doel in gevallen:
        h,w=a.shape[:2]; f=a[...,:3].reshape(-1,3); m=np.ones(len(f),bool) if deel is None else deel.ravel(); uit=[f]
        for fn in (vermenig,verhouding,optellen):
            o=f.copy(); r=fn(f[m],doel); o[m]=r; uit.append(o); print(naam,fn.__name__,meet(f[m],r))
        Image.fromarray((np.dstack([uit[3].reshape(h,w,3),a[...,3]])*255+.5).astype('uint8')).save(f'uit-{naam}.png')
        S=420; rij=Image.new('RGB',(S*4,S+22),'white'); d=ImageDraw.Draw(rij)
        for i,(o,t) in enumerate(zip(uit,['voor','vermenigvuldigen','verhouding','onze methode'])):
            p=Image.fromarray((np.clip(o,0,1).reshape(h,w,3)*255+.5).astype('uint8')); p.thumbnail((S,S)); rij.paste(p,(i*S,22)); d.text((i*S+5,5),t,fill='black')
        rij.save(f'vergelijk-{naam}.png')
