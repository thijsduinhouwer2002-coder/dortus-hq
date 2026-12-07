"""Gatproef: voor elke pen 3 mm diep aan beide kanten van de snede leeg (het gat) en 4 punten rondom, 0,6 mm buiten
het gat, in materiaal. Gebruik: python3 gatproef.py <map van draai.mjs> (met orig/ en holes.json)."""
import trimesh, json, numpy as np, glob, sys
d=sys.argv[1]
ps=[trimesh.load(f) for f in sorted(glob.glob(d+'/orig/p*.stl'), key=lambda f:int(f.split('/p')[-1][:-4]))]
H=json.load(open(d+'/orig/holes.json'))
bad=0
for h in H:
    c=np.array(h['at']); a=h['axis']; ax=np.eye(3)[a]; rh=h['d']/2+0.2
    res=[]
    for s in (-1,1):
        q=c+s*3*ax
        inside=sum(p.contains([q])[0] for p in ps)
        ring=[q+(rh+0.6)*sg*np.eye(3)[(a+k)%3] for k in (1,2) for sg in (1,-1)]
        rin=sum(any(p.contains([r])[0] for p in ps) for r in ring)
        res.append((int(inside),rin))
    if res!=[(0,4),(0,4)]: bad+=1; print(h, res)
print(len(H),"holes checked, odd:",bad)
