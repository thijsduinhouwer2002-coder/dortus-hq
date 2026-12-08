# Eigen model (CC0, Dortus): gedraaide vaas, 400 mm hoog, massief en dicht. Gemaakt met code, geen bron van derden.
import numpy as np, trimesh
H, NZ, NT = 400.0, 260, 240
z = np.linspace(0, H, NZ); t = np.linspace(0, 2*np.pi, NT, endpoint=False)
def straal(zz):  # bolle buik, smalle hals, uitlopende rand
    u = zz / H
    return 62 + 38*np.sin(np.pi*u*0.95)**1.6 - 26*np.exp(-((u-0.86)/0.07)**2) + 14*np.clip((u-0.9)/0.1, 0, 1)**2
V = []
for zz in z:
    r = straal(zz); draai = 2.2*np.pi*zz/H
    rr = r * (1 + 0.075*np.cos(12*(t - draai)))   # 12 ribben die een kwart slag draaien
    V += list(np.c_[rr*np.cos(t), rr*np.sin(t), np.full(NT, zz)])
V = np.array(V); F = []
for i in range(NZ-1):
    for j in range(NT):
        a, b, c, d = i*NT+j, i*NT+(j+1)%NT, (i+1)*NT+j, (i+1)*NT+(j+1)%NT
        F += [[a, b, d], [a, d, c]]
onder, boven = len(V), len(V)+1
V = np.vstack([V, [0, 0, 0], [0, 0, H]])
for j in range(NT):
    F.append([onder, (j+1)%NT, j]); F.append([boven, (NZ-1)*NT+j, (NZ-1)*NT+(j+1)%NT])
m = trimesh.Trimesh(V, F, process=True); 
if m.volume < 0: m.invert()
m.vertices -= m.bounds[0]
print('mm', m.extents.round(1), 'dicht', m.is_watertight, 'faces', len(m.faces))
m.export('vaas-400mm.stl')
