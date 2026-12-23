"""M49: wat zonder Blender kan. python -B -X utf8 test_zonder_blender.py
1. herkent samen.py op D, E, F en G precies de rok (materiaal) en niets anders?  2. klopt het samenvoegen op die punten met
verzonnen gewichten?  3. geeft oordeel.py NEE waar dat moet?
"""
import copy
import json
import os
import struct
import sys

import numpy as np

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
import oordeel as O  # noqa: E402
import samen as S  # noqa: E402

U = os.path.abspath(os.path.join(HIER, *[".."] * 6, "dortus-uitgaven"))


def lees(pad):
    b=open(pad,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; g=json.loads(b[20:20+n]); B=b[20+n+8:]
    T={5121:np.uint8,5123:np.uint16,5125:np.uint32,5126:np.float32}; K={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
    def acc(i):
        a=g['accessors'][i]; v=g['bufferViews'][a['bufferView']]; t=T[a['componentType']]; k=K[a['type']]
        o=v.get('byteOffset',0)+a.get('byteOffset',0); st=v.get('byteStride',0); s=np.dtype(t).itemsize*k
        if st and st!=s: return np.stack([np.frombuffer(B,t,k,o+j*st) for j in range(a['count'])])
        return np.frombuffer(B,t,a['count']*k,o).reshape(-1,k)
    return g,acc
def wereld(g):
    N=g['nodes']; M={}
    def m(n):
        if 'matrix' in n: return np.array(n['matrix'],float).reshape(4,4).T
        x,y,z,w=n.get('rotation',(0,0,0,1)); A=np.eye(4)
        A[:3,:3]=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])*n.get('scale',(1,1,1))
        A[:3,3]=n.get('translation',(0,0,0)); return A
    kids={c for n in N for c in n.get('children',[])}
    def loop(i,P):
        M[i]=P@m(N[i])
        for c in N[i].get('children',[]): loop(c,M[i])
    for i in range(len(N)):
        if i not in kids: loop(i,np.eye(4))
    return M
def laad(pad):
    g,acc=lees(pad); M=wereld(g); N=g['nodes']; C=np.array([[1,0,0],[0,0,-1],[0,1,0]],float)
    par={c:i for i,n in enumerate(N) for c in n.get('children',[])}
    nm={n.get('name'):i for i,n in enumerate(N)}
    V=[];F=[];D=[];mat=[];n0=0;seen={}
    for i,n in enumerate(N):
        if 'mesh' in n and 'skin' in n:
            J=np.array(g['skins'][n['skin']]['joints'])
            for p in g['meshes'][n['mesh']]['primitives']:
                a=p['attributes']; k=a['POSITION']; ix=acc(p['indices']).reshape(-1,3).astype(int)
                if k not in seen:
                    P=acc(k).astype(float); seen[k]=n0; n0+=len(P); V.append(P@C.T); w=acc(a['WEIGHTS_0']).astype(float); D.append((J[acc(a['JOINTS_0'])],w/w.sum(1,keepdims=True)))
                F.append(ix+seen[k]); mat+=[g['materials'][p['material']]['name']]*len(ix)
    kop={i:C@M[i][:3,3] for i in M}
    return N,par,nm,kop,np.concatenate(V),np.concatenate(F),np.concatenate([d[0] for d in D]),np.concatenate([d[1] for d in D]),np.array(mat)


n_fout = 0


def toets(goed, tekst):
    global n_fout
    n_fout += not goed
    print(("GOED  " if goed else "FOUT  ") + tekst)


for naam, pad in (("D", "click-bind-modellen/D.glb"), ("E", "click-bind-modellen/E.glb"), ("F", "click-bind-modellen/F.glb"),
                  ("avatar_g", "recept-video/avatars/avatar_g.glb")):
    N, par, nm, kop, V, F, J, W, mat = laad(os.path.join(U, pad))
    h = float(np.ptp(V[:, 2]))
    E = np.unique(np.sort(np.r_[F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]], axis=1), axis=0)
    k = lambda n: kop[nm[n]]  # noqa: E731
    zij = -(V[:, 0] - k("J_Bip_C_Hips")[0])          # VRoid in deze as: links is -x
    lab = S.eilanden(V, F, np.zeros(len(V), int), h)
    z = {"enkel": k("J_Bip_L_Foot")[2], "knie": k("J_Bip_L_LowerLeg")[2]}
    rok, hoog = S.rokpunten(V, E, lab, zij, z["knie"], k("J_Bip_L_UpperLeg")[2], h)
    stof = np.zeros(len(V), bool)
    stof[F[np.array(["Bottoms" in m or "Onepice" in m for m in mat])].ravel()] = True
    toets(rok.any() and (rok & ~stof).sum() == 0 and (rok | hoog)[stof].all(),
          f"{naam}: rok {rok.sum()} punten, {(rok & ~stof).sum()} buiten de rokstof; losse rokstof boven het kruis {(stof & ~rok).sum()}")
    houd = rok | hoog
    toets(not (houd[E[:, 0]] != houd[E[:, 1]]).any(), f"{naam}: geen rand tussen W0- en W1-punten")
    # verzonnen gewichten: 0 vloer, 1 heup, a: 2 dij 3 knie 4 voet, b: 5 6 7
    kol = {"vloer": [0], "heup": 1, "a": {"boom": [2, 3, 4], "knie": 3, "voet": 4}, "b": {"boom": [5, 6, 7], "knie": 6, "voet": 7}}
    rng = np.random.default_rng(1)
    W0, W1 = np.zeros((len(V), 8)), np.zeros((len(V), 8))
    W0[:, [0, 1, 4]] = rng.dirichlet([1, 1, 1], len(V))
    W1[:, [1, 4, 7]] = rng.dirichlet([1, 1, 1], len(V))
    Wn, info = S.voeg_samen(W0, W1, V, zij, houd, z, kol)
    laag = (V[:, 2] < z["knie"]) & ~houd
    toets(info["poort"] and np.allclose(Wn.sum(1), 1) and Wn[:, 0].max() == 0 and ((Wn > 0).sum(1) <= 4).all()
          and np.allclose(Wn[houd][:, 1], W0[houd][:, 0] + W0[houd][:, 1]) and Wn[laag & (zij > 0)][:, 5:].max() == 0
          and Wn[laag & (zij < 0)][:, 2:5].max() == 0 and np.allclose(Wn[~houd & ~laag], W1[~houd & ~laag]),
          f"{naam}: samenvoegen klopt, {info}")
    W0[:, 1] += W0[:, 0]
    W0[:, 0] = 0
    Wn, info = S.voeg_samen(W0, W1, V, zij, houd, z, kol)
    toets(not info["poort"] and (Wn == W0).all(), f"{naam}: geen vloergewicht, dan blijft alles gelijk")


def nep(naam):
    dicht = {"model": naam, "samen": {"poort": False}, "bind": {"voor": {}}, "poses": {}}
    if naam in O.DICHT:
        return dicht
    goed = dict(rek_max=1.0, rek_p99=.1, rek_h=0., afw_max=1., afw_p95=.1)
    slecht = dict(rek_max=500., rek_p99=200., rek_h=5., afw_max=9., afw_p95=6.)
    p = {"sets": {s: {"eigen": dict(goed), "voor": dict(slecht), "na": dict(slecht), "nieuw": dict(goed)}
                  for s in ("schoen_a", "naad_a", "dij_a", "rok", "rest")}, "rok_verschoven": 0.0,
         "door_de_rok": {"bedekt_eigen": 100, "voor": 3.0, "na": 3.0, "nieuw": 4.0},
         **{v: {"slechter_rok": 0, "slechter": 5, "nieuwe_scheur": 0, "beter": 900} for v in ("na", "nieuw")}}
    pr = {"pose_rek": .05, "pose_waarschuwingen": []}
    return {"model": naam, "samen": {"poort": True}, "vloer_max_nieuw": 0.0, "poses": {"knie_a": p, "heup": copy.deepcopy(p)},
            "bind": {"voor": dict(pr), "nieuw": {**pr, "lege_punten": 0, "som_fout": 0.0, "botten_per_punt": 4}}}


vers = lambda: {n: nep(n) for n in O.OPEN + O.DICHT}  # noqa: E731
toets(O.oordeel(vers())[0] == 0, "alles goed: JA")
K = lambda m: m["E"]["poses"]["knie_a"]  # noqa: E731
for tekst, doe in {
    "schoen nog gescheurd": lambda m: K(m)["sets"]["schoen_a"]["nieuw"].update(rek_max=240.),
    "nieuwe scheur in de huid": lambda m: K(m)["nieuw"].update(nieuwe_scheur=1),
    "te veel randen slechter": lambda m: K(m)["nieuw"].update(slechter=91),
    "rok slechter": lambda m: K(m)["nieuw"].update(slechter_rok=1),
    "been door de rok": lambda m: K(m)["door_de_rok"].update(nieuw=8.1),
    "blijft op de vloer als de heup omhoog gaat": lambda m: m["E"]["poses"]["heup"]["sets"]["rest"]["nieuw"].update(rek_max=11.),
    "poort open bij Fox": lambda m: m["Fox"]["samen"].update(poort=True),
    "poort dicht bij D": lambda m: m["D"]["samen"].update(poort=False),
    "posecontrole omhoog": lambda m: m["F"]["bind"]["nieuw"].update(pose_rek=.06),
}.items():
    m = vers()
    doe(m)
    toets(O.oordeel(m)[0] == 1, tekst + ": NEE")
m = vers()
del m["avatar_g"]
toets(O.oordeel(m)[0] == 2, "figuur ontbreekt: niet compleet")
print("KLAAR,", n_fout, "fout")
sys.exit(bool(n_fout))
