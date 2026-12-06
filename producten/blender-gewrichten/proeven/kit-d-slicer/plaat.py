# Zet delen naast elkaar op een bed (rijen, 10 mm tussenruimte), alleen verschuiven, niet draaien of schalen.
import sys, trimesh, os
bx, by, uit = float(sys.argv[1]), float(sys.argv[2]), sys.argv[3]; files = sys.argv[4:]
os.makedirs(uit, exist_ok=True)
ms = [(f, trimesh.load(f)) for f in files]
ms.sort(key=lambda t: -(t[1].bounds[1][1] - t[1].bounds[0][1]))
x = y = 10.0; rij = 0.0; gap = 10.0
for f, m in ms:
    sx, sy = m.extents[0], m.extents[1]
    if x + sx > bx - 5: x = 10.0; y += rij + gap; rij = 0.0
    m.apply_translation([x - m.bounds[0][0], y - m.bounds[0][1], -m.bounds[0][2]])
    x += sx + gap; rij = max(rij, sy)
    m.export(os.path.join(uit, os.path.basename(f)))
print("hoogste rij eindigt op y =", round(y + rij, 1), "van", by)
