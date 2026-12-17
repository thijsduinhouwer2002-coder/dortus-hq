import struct, sys, collections, math
f=open(sys.argv[1],'rb').read(); n=struct.unpack('<I',f[80:84])[0]
key={}; tris=[]
def k(v):
    t=tuple(round(c,4) for c in v)
    if t not in key: key[t]=len(key)
    return key[t]
for i in range(n):
    o=84+i*50; d=struct.unpack('<12f',f[o:o+48])
    tris.append((k(d[3:6]),k(d[6:9]),k(d[9:12])))
pts=[None]*len(key)
for t,i in key.items(): pts[i]=t
ec=collections.Counter()
for a,b,c in tris:
    for e in ((a,b),(b,c),(c,a)): ec[tuple(sorted(e))]+=1
bad=[(e,c) for e,c in ec.items() if c!=2]
print('driehoeken',n,'randen niet 2x gedeeld',len(bad), 'open(1x)',sum(1 for e,c in bad if c==1),'>2x',sum(1 for e,c in bad if c>2))
for P in ((2.08,8.65,246.06),(-3.0,7.47,245.95)):
    best=min(math.dist(P,pts[e[0]]) for e,c in bad)
    near=sum(1 for e,c in bad if math.dist(P,pts[e[0]])<5)
    print('punt',P,'dichtste afwijkende rand %.2f mm, binnen 5 mm: %d'%(best,near))
