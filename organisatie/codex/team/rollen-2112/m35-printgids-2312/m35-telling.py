# telt open randen in de VRoid-voorbeelden, zonder Blender
import json,struct,sys,numpy as np
CT={5121:np.uint8,5123:np.uint16,5125:np.uint32,5126:np.float32}
def lees(p):
    b=open(p,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); bin_=b[20+n+8:]
    def acc(i):
        a=j['accessors'][i]; v=j['bufferViews'][a['bufferView']]; c={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']]
        o=v.get('byteOffset',0)+a.get('byteOffset',0); dt=np.dtype(CT[a['componentType']]); st=v.get('byteStride',0)
        if st and st!=dt.itemsize*c:
            r=np.frombuffer(bin_,np.uint8,st*(a['count']-1)+dt.itemsize*c,o); return np.stack([np.frombuffer(r[k*st:k*st+dt.itemsize*c].tobytes(),dt) for k in range(a['count'])])
        return np.frombuffer(bin_,dt,a['count']*c,o).reshape(-1,c)
    P=[];F=[];M=[];k=0
    for m in j['meshes']:
        done={}
        for pr in m['primitives']:
            pi=pr['attributes']['POSITION']
            if pi not in done: v=acc(pi); done[pi]=k; P.append(v); k+=len(v)
            f=acc(pr['indices']).reshape(-1,3).astype(np.int64)+done[pi]; F.append(f); M+= [j['materials'][pr['material']]['name']]*len(f)
    return np.concatenate(P),np.concatenate(F),np.array(M)
def randen(F):
    e=np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1); u,i,c=np.unique(e,axis=0,return_inverse=True,return_counts=True); return u,i.ravel(),c
def delen(F,n):
    p=np.arange(n)
    e=np.concatenate([F[:,[0,1]],F[:,[1,2]]])
    while True:
        a,b=p[e[:,0]],p[e[:,1]]; m=np.minimum(a,b); q=p.copy(); np.minimum.at(q,a,m); np.minimum.at(q,b,m); q=q[q]
        if (q==p).all(): return p
        p=q
for f in sys.argv[1:]:
    P,F,M=lees(f); print('##',f[-5:],'punten',len(P),'vlakken',len(F),'hoogte',np.ptp(P,0).round(3))
    used=np.unique(F); u,i,c=randen(F); print(' ruw: open',(c==1).sum(),'3+',(c>2).sum())
    q,inv=np.unique(np.round(P/1e-4).astype(np.int64),axis=0,return_inverse=True); G=inv.ravel()[F]
    G2=G[(G[:,0]!=G[:,1])&(G[:,1]!=G[:,2])&(G[:,0]!=G[:,2])]; ok=(G[:,0]!=G[:,1])&(G[:,1]!=G[:,2])&(G[:,0]!=G[:,2])
    s=np.sort(G2,1); _,ix=np.unique(s,axis=0,return_index=True); print(' dubbele vlakken na lassen',len(s)-len(ix))
    u,i,c=randen(G2); print(' gelast 0.1mm: punten',len(np.unique(G2)),'open',(c==1).sum(),'3+',(c>2).sum(),'randen',len(c))
    d=delen(G2,len(q)); lab=d[G2[:,0]]; op=set(np.unique(d[u[c==1][:,0]])); L=np.unique(lab); print(' losse delen',len(L),'met open rand',sum(x in op for x in L))
    m=M[ok]
    # open randen over het hele model (een rand telt bij het materiaal van zijn ene vlak)
    faceopen=(c[i]==1).reshape(3,-1).sum(0)
    for n in np.unique(m):
        dl=np.unique(lab[m==n]); print('   ',n,'vlakken',(m==n).sum(),'open randen',faceopen[m==n].sum(),'delen',len(dl),'waarvan open',sum(x in op for x in dl))
    haar=np.unique(lab[np.array(['HAIR' in x for x in m])]); print('    HAAR samen: delen',len(haar),'waarvan open',sum(x in op for x in haar))
