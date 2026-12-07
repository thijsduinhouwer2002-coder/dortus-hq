# Eigen model (Dortus, CC0): gedraaide vaas met ribben, 40 cm hoog, dicht (massief), voor "Too big for your printer? Part 1".
import numpy as np, struct, sys
H, NZ, NT = 400.0, 220, 288
z = np.linspace(0, H, NZ)
def prof(z):
    u = z / H
    return 52 + 46*np.sin(np.pi*np.clip(u/0.78, 0, 1))**1.4 * (u < 0.78) + (u >= 0.78)*(0) + 38*np.clip((u-0.80)/0.2, 0, 1)**2 + 8
th = np.linspace(0, 2*np.pi, NT, endpoint=False)
Z, T = np.meshgrid(z, th, indexing='ij')
R = prof(Z) * (1 + 0.075*np.cos(12*T + 2.2*np.pi*Z/H))
R[:3] = prof(Z[:3]) * 0.985  # vlakke, ronde voet
R = R * 0.76
X, Y = R*np.cos(T), R*np.sin(T)
P = np.stack([X, Y, Z], -1).reshape(-1, 3)
idx = lambda i, j: i*NT + (j % NT)
tri = []
for i in range(NZ-1):
    for j in range(NT):
        a, b, c, d = idx(i, j), idx(i, j+1), idx(i+1, j), idx(i+1, j+1)
        tri += [(a, b, d), (a, d, c)]
P = np.vstack([P, [0, 0, 0], [0, 0, H]]); cb, ct = len(P)-2, len(P)-1
for j in range(NT):
    tri.append((cb, idx(0, j+1), idx(0, j)))
    tri.append((ct, idx(NZ-1, j), idx(NZ-1, j+1)))
tri = np.array(tri)
v = P[tri]; n = np.cross(v[:,1]-v[:,0], v[:,2]-v[:,0]); n /= np.linalg.norm(n, axis=1, keepdims=True)+1e-12
with open('vaas-400mm.stl', 'wb') as f:
    f.write(b'Dortus vaas 400mm CC0'.ljust(80, b' ')); f.write(struct.pack('<I', len(tri)))
    for k in range(len(tri)):
        f.write(struct.pack('<12fH', *n[k], *v[k].ravel(), 0))
print('driehoeken', len(tri), 'maat', P.min(0).round(1), P.max(0).round(1))
