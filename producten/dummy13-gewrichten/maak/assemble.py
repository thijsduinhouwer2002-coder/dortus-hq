import trimesh, numpy as np, manifold3d as m3, json, sys
SRC="/tmp/d13dl/"; OUT="/tmp/d13out/"; R="/tmp/rnd_d13/"
def man(tm): return m3.Manifold(m3.Mesh(vert_properties=np.asarray(tm.vertices,np.float32), tri_verts=np.asarray(tm.faces,np.uint32)))
def rz(m, deg, about=(0,0)):
    T=trimesh.transformations.rotation_matrix(np.radians(deg),[0,0,1],[about[0],about[1],0]); m=m.copy(); m.apply_transform(T); return m
def leg(th, sh, grip="0.20", ank=0.0):
    W=trimesh.load(f"{OUT}frame, knee and elbow, grip {grip}, 4x.stl"); W.apply_translation([0,0,1.1])
    T=rz(trimesh.load(SRC+"frame-thigh-2x.stl"), th-90)
    S=rz(trimesh.load(SRC+"frame-shin-2x.stl"), sh-270); S.apply_translation([6,0,0])
    A=trimesh.load(f"{OUT}frame, ankle, grip {grip}, 2x.stl")
    # kogel van de scheen ligt op (0,-28,2.5) in scheen-coordinaten
    bc=np.array([0,-28.0]); a=np.radians(sh-270); bc=np.array([bc[0]*np.cos(a)-bc[1]*np.sin(a), bc[0]*np.sin(a)+bc[1]*np.cos(a)])+[6,0]
    A=rz(A, ank); A.apply_translation([bc[0],bc[1],0])
    H=trimesh.load(f"{OUT}frame, hip and shoulder, grip {grip}, 4x.stl"); H.apply_translation([0,27.0,0]); H=rz(H, th-90)
    return dict(thigh=T, knee=W, shin=S, ankle=A, hip=H)
if __name__=="__main__":
    th, sh, ank = map(float, sys.argv[1:4])
    P=leg(th,sh,ank=ank)
    names=list(P)
    for i in range(len(names)):
        for j in range(i+1,len(names)):
            v=(man(P[names[i]])^man(P[names[j]])).volume()
            print(names[i],names[j],"overlap vol %.3f"%v)
    for k,m in P.items(): m.export(R+k+".stl")
