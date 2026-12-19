"""Lokaliseer randen met meer dan twee vlakken in een binaire STL in mm.

python3 toets_curaranden.py Body_torso.stl
Model voor identiteitsmatrix, geen voorspelling van de hoektest of printbaarheid.
https://github.com/Ultimaker/CuraEngine/blob/4.13.0/src/mesh.cpp
Zie ook src/utils/{FMatrix4x3.cpp,Coord_t.h,Point3.h} van dezelfde versie.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path
import struct
import sys


def meet(data, modus):
    vakken = defaultdict(list)

    @lru_cache(None)
    def punt(x, y, z):
        if modus == "exact":
            return x, y, z
        p = tuple(int(v * 1000 + (0.5 if v > 0 else -0.5)) for v in (x, y, z))
        if modus == "micron":
            return p
        # C++ deelt gehele getallen richting nul, ook bij negatieve posities.
        a, b, c = (int((v + 15) / 30) for v in p)
        vak = vakken[(a ^ (b << 10) ^ (c << 20)) & 0xffffffff]
        for q in vak:
            if sum((i - j)**2 for i, j in zip(p, q)) <= 900:
                return q
        vak.append(p)
        return p

    randen = Counter()
    vervallen = 0
    def vlakken():
        for i, t in enumerate(struct.iter_unpack("<12x9f2x", memoryview(data)[84:])):
            a, b, c = sorted(punt(*t[i:i+3]) for i in (0, 3, 6))
            yield i, () if a == b or b == c else ((a, b), (a, c), (b, c))

    for _, r in vlakken():
        if not r:
            vervallen += 1
            continue
        randen.update(r)
    ids = [i for i, r in vlakken() if any(randen[e] > 2 for e in r)]
    print("STL-driehoeken vanaf nul", len(ids), ids[:100])
    print(modus, "vervallen", vervallen, "incidenties", dict(sorted(Counter(randen.values()).items())))
    for rand, aantal in randen.most_common(3):
        if aantal > 2:
            print(aantal, rand)


if __name__ == "__main__":
    for pad in sys.argv[1:]:
        data = Path(pad).read_bytes()
        if len(data) < 84 or len(data) != 84 + 50 * struct.unpack_from("<I", data, 80)[0]:
            raise ValueError("Verwacht binaire STL met juiste lengte")
        print(Path(pad).name)
        for modus in ("exact", "micron", "samenvoegen"):
            meet(data, modus)
