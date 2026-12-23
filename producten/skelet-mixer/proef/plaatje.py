"""Maakt een rustig plaatje van een gebogen model: botkleur op een donkere tafel, zacht licht.

Gebruik: python3 plaatje.py <model.stl> <plaatje.png> [breedte] [stralen] [boven]
"""
import sys
import numpy as np
import trimesh
from PIL import Image

bron, doel = sys.argv[1:3]
breed = int(sys.argv[3]) if len(sys.argv) > 3 else 1600
stralen = int(sys.argv[4]) if len(sys.argv) > 4 else 48
boven = len(sys.argv) > 5
hoog = breed * 3 // 4

net = trimesh.load(bron, process=False)
# Leg de langste kant schuin in beeld.
p = net.vertices[:, :2] - net.vertices[:, :2].mean(0)
as_ = np.linalg.svd(p[:: max(1, len(p) // 20000)], full_matrices=False)[2][0]
if as_[0] < 0:
    as_ = -as_
draai = -np.arctan2(as_[1], as_[0]) + np.radians(0 if boven else 12)
net.apply_transform(trimesh.transformations.rotation_matrix(draai, [0, 0, 1]))
rand = net.bounds.copy()
tafel = trimesh.creation.box(bounds=[[-3000, -3000, -5], [3000, 3000, 0]])
aantal = len(net.faces)
alles = trimesh.util.concatenate([net, tafel])
straal = trimesh.ray.ray_pyembree.RayMeshIntersector(alles)

helling = np.radians(88 if boven else 52)
kijk = -np.array([0, -np.cos(helling), np.sin(helling)])
rechts = np.array([1.0, 0, 0])
op = np.cross(rechts, kijk)
hoeken = net.vertices
u, v = hoeken @ rechts, hoeken @ op
midden = np.array([(u.min() + u.max()) / 2, (v.min() + v.max()) / 2])
maat = max((u.max() - u.min()) / breed, (v.max() - v.min()) / hoog) * 1.12

# Vloeiende overgangen, maar scherpe randen blijven scherp.
glad = trimesh.graph.smooth_shade(net, angle=np.radians(38))
glad_n, glad_f = glad.vertex_normals, glad.faces

gok = np.random.default_rng(1)
zon = np.array([-0.55, 0.45, 0.85]); zon /= np.linalg.norm(zon)
AA = 4
beeld = np.zeros((hoog * breed, 3))
gx, gy = np.meshgrid(np.arange(breed), np.arange(hoog))
for a in range(AA):
    dx, dy = gok.random(2)
    px = (gx.ravel() + dx - breed / 2) * maat + midden[0]
    py = -(gy.ravel() + dy - hoog / 2) * maat + midden[1]
    start = px[:, None] * rechts + py[:, None] * op - kijk * 1500
    richting = np.broadcast_to(kijk, start.shape)
    raak = straal.intersects_first(start, richting)
    n = np.where(raak[:, None] < aantal, alles.face_normals[raak], [0.0, 0, 1])
    vlak = alles.triangles[raak]
    t = np.einsum("ij,ij->i", vlak[:, 0] - start, alles.face_normals[raak]) / (alles.face_normals[raak] @ kijk)
    plek = start + kijk * t[:, None]
    bot = raak < aantal
    # Normaal binnen de driehoek uitsmeren.
    f = glad_f[raak[bot]]
    b = trimesh.triangles.points_to_barycentric(glad.vertices[f], plek[bot])
    g = np.einsum("ij,ijk->ik", np.nan_to_num(b, nan=1 / 3), glad_n[f])
    n[bot] = g / np.maximum(np.linalg.norm(g, axis=1, keepdims=True), 1e-9)
    kleur = np.where(bot[:, None], [0.86, 0.79, 0.65], [0.035, 0.045, 0.06])
    licht = np.zeros((len(raak), 3))
    van = plek + alles.face_normals[raak] * 0.02
    for _ in range(max(1, stralen // AA)):
        r = gok.normal(size=n.shape); r /= np.linalg.norm(r, axis=1, keepdims=True)
        d = n + r; d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9)
        vrij = ~straal.intersects_any(van, d)
        lucht = 0.55 + 0.5 * np.clip(d[:, 2:3], 0, 1)
        licht += np.where(vrij[:, None], lucht * [0.62, 0.72, 0.9], [0.05, 0.04, 0.03])
        z = zon + gok.normal(size=n.shape) * 0.07; z /= np.linalg.norm(z, axis=1, keepdims=True)
        sterk = np.clip(np.einsum("ij,ij->i", n, z), 0, 1)
        sterk *= ~straal.intersects_any(van, z)
        licht += sterk[:, None] * np.array([1.5, 1.35, 1.1])
    beeld += kleur * licht / max(1, stralen // AA)
beeld /= AA
beeld = beeld * 0.5
beeld = beeld * (2.51 * beeld + 0.03) / (beeld * (2.43 * beeld + 0.59) + 0.14)
uit = (np.clip(beeld, 0, 1) ** (1 / 2.2) * 255).astype(np.uint8).reshape(hoog, breed, 3)
Image.fromarray(uit).save(doel)
