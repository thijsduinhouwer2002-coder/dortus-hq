import colorsys, itertools
W=(204,172,136)
def lab(c):
    def f(u):
        u/=255; return ((u+0.055)/1.055)**2.4 if u>0.04045 else u/12.92
    r,g,b=map(f,c); X=(0.4124*r+0.3576*g+0.1805*b)/0.9505; Y=0.2126*r+0.7152*g+0.0722*b; Z=(0.0193*r+0.1192*g+0.9505*b)/1.089
    g_=lambda t: t**(1/3) if t>0.008856 else 7.787*t+16/116
    return (116*g_(Y)-16, 500*(g_(X)-g_(Y)), 200*(g_(Y)-g_(Z)))
def mix(t): return tuple(W[i]*(1-t[3])+t[i]*255*t[3] for i in range(3))
import sys
def show(T):
    m={k:mix(v) for k,v in T.items()}
    for k,v in m.items(): print(k, tuple(int(x) for x in v))
    L={k:lab(v) for k,v in m.items()}
    pr=sorted(((sum((a-b)**2 for a,b in zip(L[x],L[y]))**.5,x,y) for x,y in itertools.combinations(T,2)))
    for d,x,y in pr[:6]: print(f"{d:5.1f} {x}-{y}")
OUD={"schat":(1.0,0.76,0.12,0.28),"kookpot":(1.0,0.44,0.16,0.26),"bed":(1.0,0.46,0.56,0.24),"boeken":(0.14,0.62,0.62,0.28),"spin":(0.20,0.24,0.62,0.28),"harnas":(0.32,0.54,0.96,0.28),"botten":(0.32,0.22,0.60,0.28),"hoedenrek":(0.74,0.38,0.96,0.27)}
NIEUW={"schat":(1.0,0.80,0.10,0.29),"kookpot":(0.86,0.16,0.08,0.29),"bed":(1.0,0.42,0.72,0.29),"boeken":(0.20,0.72,0.30,0.29),"spin":(0.10,0.36,0.40,0.29),"harnas":(0.36,0.62,1.0,0.29),"botten":(0.24,0.16,0.50,0.29),"hoedenrek":(0.62,0.20,0.96,0.29)}
print("OUD");show(OUD);print("NIEUW");show(NIEUW)
N2={"schat":(1.0,0.80,0.10,0.40),"kookpot":(0.88,0.18,0.08,0.40),"bed":(1.0,0.46,0.74,0.40),"boeken":(0.24,0.74,0.30,0.40),"spin":(0.08,0.42,0.46,0.42),"harnas":(0.40,0.66,1.0,0.44),"botten":(0.20,0.14,0.46,0.42),"hoedenrek":(0.66,0.22,1.0,0.42)}
print("N2");show(N2)
