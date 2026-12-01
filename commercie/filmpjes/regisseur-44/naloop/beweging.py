import subprocess,sys,numpy as np
p=sys.argv[1]
w,h=108,192
raw=subprocess.run(['ffmpeg','-loglevel','error','-i',p,'-t','4','-vf',f'scale={w}:{h},format=gray','-f','rawvideo','-'],capture_output=True).stdout
f=np.frombuffer(raw,np.uint8).reshape(-1,h,w).astype(float)
d=np.abs(np.diff(f,axis=0)).mean(axis=(1,2))
cuts=[i+1 for i,x in enumerate(d) if x>12]
print(f"0-1s gem {d[:30].mean():.2f}  1-2s {d[30:60].mean():.2f}  max0-2 {d[:60].max():.1f}  knippen(beeld) {cuts[:6]}")
