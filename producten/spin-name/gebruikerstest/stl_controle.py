"""Controleert een gedownloade STL van Spin Name, los van de code die hem maakt.

Gebruik: python3 stl_controle.py naam.stl [plaatje.png]
Nodig: numpy, trimesh, shapely, manifold3d, scipy, networkx, matplotlib

Alles komt uit het bestand zelf: losse onderdelen, middelpunten, tanden en ruimte.
Daarna draait het grootste wiel een hele slag met de klok mee. Elk volgend tandwiel
wordt alleen geduwd als de tanden elkaar echt raken, zoals in het echt.
"""
import sys
import numpy as np, trimesh, manifold3d as m3
from shapely.affinity import rotate, translate
from shapely.geometry import Polygon
from shapely.prepared import prep

MIN_RUIMTE = 0.25
STAP = 2.0

def manifold(mesh):
    return m3.Manifold(m3.Mesh(np.asarray(mesh.vertices, np.float32), np.asarray(mesh.faces, np.uint32)))

def doorsnede(mesh, z):
    pad = mesh.section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1])
    if pad is None:
        return None
    vlak = Polygon()
    for lijn in pad.discrete:
        if len(lijn) > 3:
            vlak = vlak.symmetric_difference(Polygon(lijn[:, :2]).buffer(0))
    return vlak

def middelpunt(vlak):
    """Kleinste-kwadraten cirkel door de tandpunten."""
    p = np.array(vlak.exterior.coords)
    c = (p.min(0) + p.max(0)) / 2
    for _ in range(30):
        r = np.hypot(*(p - c).T)
        top = p[r > r.max() - 0.15]
        A = np.c_[2 * top, np.ones(len(top))]
        c = np.linalg.lstsq(A, (top ** 2).sum(1), rcond=None)[0][:2]
    return c, np.hypot(*(p - c).T).max()

def tanden(vlak, c):
    p = np.array(vlak.exterior.segmentize(0.05).coords) - c
    r, a = np.hypot(*p.T), np.arctan2(p[:, 1], p[:, 0])
    raster = np.linspace(-np.pi, np.pi, 4096, endpoint=False)
    o = np.argsort(a)
    s = np.interp(raster, a[o], r[o], period=2 * np.pi)
    return int(np.argmax(np.abs(np.fft.rfft(s - s.mean()))[5:60]) + 5)

def main(pad, plaatje=None):
    fouten = []
    heel = trimesh.load(pad)
    delen = sorted(heel.split(only_watertight=False), key=lambda d: -d.extents[0] * d.extents[1])
    for i, d in enumerate(delen):
        if not (d.is_watertight and d.is_winding_consistent and d.volume > 0):
            fouten.append(f"deel {i} is niet dicht of staat binnenstebuiten")
        if d.volume < 5:
            fouten.append(f"deel {i} is een los kruimeltje van {d.volume:.2f} mm3")
        if abs(d.bounds[0][2] - heel.bounds[0][2]) > 0.01:
            fouten.append(f"deel {i} ligt niet op het bed, maar {d.bounds[0][2]:.2f} mm erboven")
    lijst, wielen = delen[0], delen[1:]
    H = lijst.bounds[1][2] - lijst.bounds[0][2]
    midz = 3.5
    M = [manifold(d) for d in delen]
    for i, m in enumerate(M):
        if m.is_empty() or m.status() != m3.Error.NoError:
            fouten.append(f"deel {i} wordt door de rekenbibliotheek geweigerd: {m.status()}")

    vlakken = [doorsnede(w, midz) for w in wielen]
    mid = [middelpunt(v) for v in vlakken]
    z = [tanden(v, c) for v, (c, _) in zip(vlakken, mid)]

    # Ruimte in de printstand, elk paar.
    print_ruimte = 9.0
    for i in range(len(M)):
        for j in range(i + 1, len(M)):
            g = M[i].min_gap(M[j], 3.0)
            print_ruimte = min(print_ruimte, g)
            if g < MIN_RUIMTE:
                fouten.append(f"deel {i} en {j} hebben in de printstand maar {g:.3f} mm ruimte")

    # Ruimte tussen elk wiel en de lijst over een hele slag van dat wiel.
    draai_ruimte = 9.0
    for k, (c, _) in enumerate(mid):
        for hoek in np.arange(0, 360, 360 / z[k] / 4)[:4].tolist() + list(range(0, 360, 30)):
            g = M[0].min_gap(M[k + 1].translate([-c[0], -c[1], 0]).rotate([0, 0, float(hoek)]).translate([c[0], c[1], 0]), 3.0)
            draai_ruimte = min(draai_ruimte, g)
    if draai_ruimte < MIN_RUIMTE:
        fouten.append(f"een wiel komt tijdens het draaien op {draai_ruimte:.3f} mm van de lijst")

    # Kan een wiel eruit vallen? Omhoog, omlaag en opzij schuiven moet vastlopen.
    speling_z = []
    for k in range(len(wielen)):
        for richting in (1, -1):
            vast = next((s for s in np.arange(0.1, 9, 0.1) if (M[k + 1].translate([0, 0, richting * s]) ^ M[0]).volume() > 0.01), None)
            speling_z.append(vast or 99)
            if vast is None:
                fouten.append(f"wiel {k + 1} valt uit de lijst ({'omhoog' if richting > 0 else 'omlaag'})")

    # Wie duwt wie: tandwielen waarvan de tandcirkels in elkaar grijpen.
    aandrijver = int(np.argmax(z))
    buur = {k: [j for j in range(len(wielen)) if j != k and np.hypot(*(mid[k][0] - mid[j][0])) < mid[k][1] + mid[j][1] - 0.2] for k in range(len(wielen))}
    ouder, volgorde = {aandrijver: None}, [aandrijver]
    for k in volgorde:
        for j in buur[k]:
            if j not in ouder:
                ouder[j] = k
                volgorde.append(j)
            elif ouder[k] != j and ouder[j] != k:
                fouten.append(f"wielen {k + 1} en {j + 1} grijpen in elkaar buiten de rij om")
    if len(volgorde) != len(wielen):
        fouten.append(f"{len(wielen) - len(volgorde)} wielen draaien niet mee")

    kern = [translate(v, -c[0], -c[1]).simplify(0.003) for v, (c, _) in zip(vlakken, mid)]
    zet = lambda k, a: translate(rotate(kern[k], a, origin=(0, 0)), *mid[k][0])
    hoek = {k: 0.0 for k in volgorde}
    speelruimte = 99.0
    for t in np.arange(0, 360 + STAP / 2, STAP):
        hoek[aandrijver] = -t
        for k in volgorde[1:]:
            o = ouder[k]
            duwer = prep(zet(o, hoek[o]))
            raakt = lambda a: duwer.intersects(zet(k, a))
            zin = -1 if hoek[o] > 0 else 1
            a = hoek[k]
            if raakt(a):
                verst = STAP * z[aandrijver] / z[k] + 360 / z[k] / 2
                vrij = next((a + zin * s for s in np.linspace(0.2, verst, 60) if not raakt(a + zin * s)), None)
                if vrij is None:
                    fouten.append(f"wiel {k + 1} loopt vast na {t:.0f} graden")
                    vrij = a
                laag, hoog = a, vrij
                for _ in range(14):
                    m = (laag + hoog) / 2
                    if raakt(m): laag = m
                    else: hoog = m
                hoek[k] = hoog
            if t % 10 == 0:
                s = 0.0
                while s < 20 and not raakt(hoek[k] + zin * (s + 0.1)): s += 0.1
                speelruimte = min(speelruimte, s)
    if speelruimte < 0.5:
        fouten.append(f"tandwielen hebben op een punt nog maar {speelruimte:.1f} graad speling en klemmen")

    # Eindstand: letters los bekijken.
    reliëf = [doorsnede(w, H - 0.5) for w in wielen]
    # Hoe scheef staan rechte letterlijnen? Alleen letters met duidelijke rechte of liggende lijnen tellen mee.
    scheef = {}
    for k in volgorde[1:]:
        if reliëf[k] is None: continue
        r = rotate(reliëf[k], hoek[k], origin=tuple(mid[k][0])).simplify(0.01)
        p = [np.array(q.coords) for g in getattr(r, "geoms", [r]) for q in [g.exterior, *g.interiors]]
        d = np.concatenate([np.diff(q, axis=0) for q in p])
        lengte = np.hypot(*d.T)
        graad = (np.degrees(np.arctan2(d[:, 1], d[:, 0])) + 45) % 90 - 45
        recht = (np.abs(graad) < 12) & (lengte > 0.12 * np.ptp(np.concatenate(p)[:, 1]))
        if lengte[recht].sum() > 0.25 * lengte.sum():
            scheef[k + 1] = round(float(np.average(graad[recht], weights=lengte[recht])), 1)
    if any(abs(v) > 2 for v in scheef.values()):
        fouten.append(f"letters staan na een slag scheef: {scheef}")

    # Hoe ver kan elke letter in de eindstand nog los heen en weer? Dat telt op langs de rij.
    los = {aandrijver: 0.0}
    for k in volgorde[1:]:
        o, s = ouder[k], 0.0
        zin = -1 if hoek[o] > 0 else 1
        vast = prep(zet(o, hoek[o]))
        while s < 25 and not vast.intersects(zet(k, hoek[k] + zin * (s + 0.05))): s += 0.05
        los[k] = s + los[o] * z[o] / z[k]
    # Een gewone spuitmond van 0,4 mm kan niets dunner dan 0,4 mm neerleggen.
    kwijt = max(np.hypot(*np.array(v.exterior.coords).T).max() - np.hypot(*np.array(v.buffer(-0.2).buffer(0.2, quad_segs=16).exterior.coords).T).max() for v in kern)
    print(f"   letters scheef {list(scheef.values())} graad, laatste letter kan {max(los.values()):.0f} graad los bewegen, tandpunt te dun voor 0,4 mm: {kwijt:.2f} mm")
    if plaatje:
        import matplotlib; matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, assen = plt.subplots(2, 1, figsize=(11, 11))
        for as_, stand in zip(assen, ({k: 0 for k in hoek}, hoek)):
            L = doorsnede(lijst, midz)
            for g in getattr(L, "geoms", [L]):
                as_.fill(*g.exterior.xy, "#cde"); [as_.fill(*r.xy, "w") for r in g.interiors]
            for k in range(len(wielen)):
                as_.fill(*zet(k, stand[k]).exterior.xy, "#9cc")
                r = reliëf[k]
                if r is None: continue
                r = rotate(r, stand[k], origin=tuple(mid[k][0]))
                for g in getattr(r, "geoms", [r]):
                    as_.fill(*g.exterior.xy, "#123"); [as_.fill(*q.xy, "#9cc") for q in g.interiors]
            as_.set_aspect("equal"); as_.axis("off")
        fig.tight_layout(); fig.savefig(plaatje, dpi=70)
    print(f"{pad.split('/')[-1]}: {len(delen)} delen, tanden {z}, ruimte print {print_ruimte:.3f} / wiel in lijst {draai_ruimte:.3f} mm, "
          f"speling tanden {speelruimte:.1f} graad, los omhoog/omlaag {min(speling_z):.1f} tot {max(speling_z):.1f} mm, "
          f"lijst {len(delen) and lijst.extents.round(1).tolist()}, eindhoeken {[round(hoek.get(k, 0), 1) for k in range(len(wielen))]}")
    for f in dict.fromkeys(fouten):
        print("   FOUT", f)
    return bool(fouten)

if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:3]))
