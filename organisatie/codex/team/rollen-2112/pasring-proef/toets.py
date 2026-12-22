import sys; sys.path.insert(0,sys.argv[1]); from pas import *
def ring(r): return buis(100,0,5,0,0),
A=np.concatenate([buis(100,0,5,-10),buis(100,150,155,10)])
def m(n,T,**k):
    r=grootste(T,-1,400,**k); print(f"{n}: maat {2*r[0]:.2f} (hooguit {2*r[1]:.2f}) midden {r[2].round(1)}")
m("Codex: 2 x 200, 20 verschoven",A)
m("goed: recht 200",buis(100,0,155))
m("los blok 4 mm op x=70",np.concatenate([buis(100,0,155),blok((70,0,80),(4,4,4))]))
m("dubbele wand 200 binnen, 210 buiten",np.concatenate([buis(100,0,155),buis(105,0,155)]))
m("  zelfde, normalen om",np.concatenate([buis(100,0,155)[:,::-1],buis(105,0,155)]))
T=buis(100,0,155); hoek=np.degrees(np.arctan2(T[:,:,1].mean(1),T[:,:,0].mean(1)))
m("open: 90 graden wand weg, zaad vrij 40",T[abs(hoek)>45])
m("open: 10 graden wand weg",T[abs(hoek)>5])
for g in (0,3,5,10): m(f"recht 200 lang 155, gekanteld {g}",kantel(buis(100,0,155),0,g))
