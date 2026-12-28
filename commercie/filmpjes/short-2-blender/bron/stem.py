import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('/tmp/w/k.onnx','/tmp/w/voices.bin')
R=[("a","Don't print your figures like this.",.04),("b","Print them like this!",.25),("c","Take a rigged character in Blender.",.12),("d","Click, Figure from rig.",.25),("e","It adds the joints,",.05),("f","and splits it into ten parts.",.2),("g","Print them, paint them,",.06),("h","and pose your figure!",.5)]
t=0;g=[];u=[]
for s,z,p in R:
    a,sr=k.create(z,voice='af_heart',speed=1.12,lang='en-us'); i=np.where(abs(a)>.004)[0]; a=a[i[0]:i[-1]].astype('f4')
    u.append((s,round(t,2),round(t+len(a)/sr,2),z)); g+=[a,np.zeros(int(p*sr),'f4')]; t+=len(a)/sr+int(p*sr)/sr
g=np.concatenate(g); g*=.89/abs(g).max(); sf.write('/tmp/w/out/stem.wav',g,sr); json.dump(u,open('/tmp/w/out/tijden.json','w')); print(*u,len(g)/sr,sep='\n')
