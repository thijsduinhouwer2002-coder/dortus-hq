"""Run with Python and NumPy, passing kit ZIP paths. No extraction."""
from zipfile import ZipFile
from pathlib import Path
from hashlib import sha256
from sys import argv
import numpy as np

def inspect(path):
    print(Path(path).name,sha256(Path(path).read_bytes()).hexdigest())
    meshes={}
    with ZipFile(path) as z:
        for file in sorted(z.namelist()):
            if not file.startswith('fit_test/') or not file.endswith('.stl'):
                continue
            key=Path(file).stem[4:]
            data=z.read(file)
            faces=np.frombuffer(data,'3f4,(3,3)f4,u2',offset=84)['f1']
            assert len(faces)==int.from_bytes(data[80:84],'little')
            v,i=np.unique(faces.reshape(-1,3),axis=0,return_inverse=True)
            t=i.reshape(-1,3)
            edges=np.vstack([t[:,[j,(j+1)%3]] for j in range(3)])
            counts=np.unique(np.sort(edges,axis=1),axis=0,return_counts=True)[1]
            bad=int((counts!=2).sum())
            if bad:
                e=np.unique(np.sort(edges,axis=1),axis=0)[counts!=2]
                print("edge",key,bad,counts[counts!=2].tolist(),np.linalg.norm(v[e[:,0]]-v[e[:,1]],axis=1).tolist())
            meshes[key]=v.astype(float)
    assert all(k[:-1]+('A' if k[-1]=='B' else 'B') in meshes for k in meshes)
    print('pairs',len(meshes)//2)
    for k,v in meshes.items():
        if not k.startswith('ball_') or not k.endswith('_B'): continue
        a=meshes[k[:-1]+'A']
        # Least squares sphere through the upper hemisphere.
        p=a[a[:,2]>a[:,2].max()-5.9]
        fit=np.linalg.lstsq(np.c_[2*p,np.ones(len(p))],(p*p).sum(1),rcond=None)[0]
        center=fit[:3]
        r=np.linalg.norm(p-center,axis=1)
        assert np.ptp(r)<.001 and abs(r.mean()-6)<.001
        b=np.linalg.norm(v[:,:2]-center[:2],axis=1)
        throat=b[v[:,2]<=center[2]].min()
        inner=b[(abs(v[:,2]-center[2])<.01)&(b<7)]
        print(k,round(float(r.mean()),4),round(float(throat/r.mean()*100),2),round(float(inner.min()-r.mean()),4))

def files(path):
    with ZipFile(path) as z:
        return {Path(n).name:z.read(n) for n in z.namelist()
                if Path(n).name.startswith('fit_') and n.endswith('.stl')}

if __name__=='__main__':
    if len(argv)!=3:
        raise SystemExit('Pass full figure ZIP and standalone fit test ZIP')
    inspect(argv[1])
    a,b=map(files,argv[1:])
    assert a and a==b, 'Missing or different STL files'
    print('identical',len(a),sha256(Path(argv[2]).read_bytes()).hexdigest())
