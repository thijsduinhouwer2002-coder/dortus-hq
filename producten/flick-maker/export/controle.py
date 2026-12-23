"""Onafhankelijke controle van een 3MF en STL met Python in plaats van onze eigen lezer.
Gebruik: python controle.py bestand.3mf bestand.stl   (trimesh is alleen nodig voor de laatste stap)"""
import struct, sys, zipfile
import xml.etree.ElementTree as ET
from collections import Counter

C = '{http://schemas.microsoft.com/3dmanufacturing/core/2015/02}'
M = '{http://schemas.microsoft.com/3dmanufacturing/material/2015/02}'

def keur(punten, vlakken):
    randen = Counter((t[k], t[(k + 1) % 3]) for t in vlakken for k in range(3))
    dicht = all(n == 1 and randen[(b, a)] == 1 for (a, b), n in randen.items())
    plat, inhoud = 0, 0.0
    for t in vlakken:
        a, b, c = (punten[i] for i in t)
        u, w = [b[i] - a[i] for i in range(3)], [c[i] - a[i] for i in range(3)]
        k = (u[1]*w[2] - u[2]*w[1], u[2]*w[0] - u[0]*w[2], u[0]*w[1] - u[1]*w[0])
        plat += sum(x*x for x in k) ** .5 < 1e-9
        inhoud += sum(a[i] * k[i] for i in range(3)) / 6
    dubbel = len(vlakken) - len({frozenset(t) for t in vlakken})
    return dicht, plat, dubbel, inhoud

def main(mf, stl):
    fout = 0
    with zipfile.ZipFile(mf) as z:
        assert z.testzip() is None, 'zip beschadigd'
        bestanden = {n: ET.fromstring(z.read(n)) for n in z.namelist()}
    model, inst = bestanden['3D/3dmodel.model'], bestanden['Metadata/model_settings.config']
    kleuren = {g.get('id'): [c.get('color') for c in g] for g in model.iter(M + 'colorgroup')}
    filament = {p.get('id'): {m.get('key'): m.get('value') for m in p.iter('metadata')} for p in inst.iter('part')}
    alle = []
    for o in model.iter(C + 'object'):
        if o.find(C + 'mesh') is None:
            continue
        p = [tuple(float(v.get(a)) for a in 'xyz') for v in o.iter(C + 'vertex')]
        t = [tuple(int(v.get(a)) for a in ('v1', 'v2', 'v3')) for v in o.iter(C + 'triangle')]
        dicht, plat, dubbel, inhoud = keur(p, t)
        goed = dicht and not plat and not dubbel and inhoud > 0
        fout += not goed
        maat = [max(q[i] for q in p) - min(q[i] for q in p) for i in range(3)]
        print('ok  ' if goed else 'FOUT', o.get('name'), kleuren[o.get('pid')][int(o.get('pindex'))], 'filament', filament[o.get('id')]['extruder'],
              f'{len(t)} vlakken, {inhoud:.1f} mm3,', ' x '.join(f'{m:.3f}' for m in maat), 'mm')
        alle += [tuple(struct.unpack('<f', struct.pack('<f', x))[0] for i in d for x in p[i]) for d in t]
    b = open(stl, 'rb').read()
    n = struct.unpack_from('<I', b, 80)[0]
    uit_stl = [struct.unpack_from('<9f', b, 96 + 50 * i) for i in range(n)]
    gelijk = len(b) == 84 + 50 * n and Counter(uit_stl) == Counter(alle)
    fout += not gelijk
    print('ok  ' if gelijk else 'FOUT', f'STL en 3MF hebben dezelfde {n} driehoeken')
    try:
        import trimesh
        s = trimesh.load(stl)
        print('ok  ' if s.is_watertight and s.is_winding_consistent else 'FOUT', 'trimesh', trimesh.__version__, 'leest de STL: dicht', s.is_watertight, 'maat', [round(float(x), 3) for x in s.extents])
        fout += not (s.is_watertight and s.is_winding_consistent)
        g = trimesh.load(mf)
        print('ok  ' if all(q.is_watertight for q in g.geometry.values()) else 'FOUT', 'trimesh leest de 3MF:', sorted(g.geometry), [round(float(x), 3) for x in g.extents])
    except ImportError as e:
        print('niet gedaan, ontbreekt:', e)
    return fout

if __name__ == '__main__':
    sys.exit(1 if main(*sys.argv[1:3]) else 0)
