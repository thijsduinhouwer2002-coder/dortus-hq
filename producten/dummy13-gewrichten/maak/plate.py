import trimesh, numpy as np
OUT="/tmp/d13out/"
rows=[("knee and elbow","4x"),("hip and shoulder","4x"),("ankle","2x")]
ms=[]; y=0; PITCH=19.0
for name,q in rows:
    h=0
    for i,g in enumerate(("0.15","0.20","0.25")):
        m=trimesh.load(f"{OUT}frame, {name}, grip {g}, {q}.stl")
        m.apply_translation(-m.bounds[0]); m.apply_translation([7.5+i*PITCH-m.extents[0]/2, y, 0])
        ms.append(m); h=max(h,m.extents[1])
    y+=h+4
P=trimesh.util.concatenate(ms)
P.export(OUT+"test plate, one of each grip.stl"); print(P.bounds.round(2).tolist(), len(P.split(only_watertight=False)), P.is_watertight)
