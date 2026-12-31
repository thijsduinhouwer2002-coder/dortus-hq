"""Inner bosses for thin walls (helmets, armor, hollow shells of 2 to 6 mm).

A cut through a thin shell is a narrow band: no pin of 3 mm fits in it with the minimum wall around the hole.
There we put a small cylinder (boss) across the cut, against the INSIDE of the wall: it sinks part way into the
wall and stands out into the hollow, so the outside of the model is never touched. The pin hole goes in the
middle of the boss, in both pieces, with the same hole and pin as everywhere else.

Why a boss and not a lip along the wall: a lip has to follow the whole curved band and fails on every bend and
at the cell edges; a boss is one small closed cylinder per spot, its wall around the hole is known exactly, and
it uses the existing hole, pin plate, fit test and checks unchanged.

A wall that leans over (the top of a helmet): a straight boss would come out near the outside at one end and hang
loose at the other. There the boss gets a foot (voet): it stands a bit further into the hollow, and its wall side
widens towards the wall, so it touches over its whole length. The side with the pin hole stays straight.

The model gets the bosses by one Boolean Union before the cells are cut again (splitsen.py), so every piece
gets half a boss, cut by the same cell box as the rest of the piece: no extra faces in the cut plane."""
import math

import numpy as np
from mathutils import Vector

BOSS_WAND_MM = 1.6  # wall around the hole inside a boss, at least (more than Min. wall: a boss is small)
HUID_MM = 0.6  # the boss stays at least this far under the outside skin
MAX_NAVEN = 2  # per island: two keep the parts from turning, one gets a D-pin
MAX_VOET = 1.2  # a foot reaches at most this many boss radii: a wall that leans more is too flat for a boss
VAST_MM = 0.3  # a boss with a foot is at least this deep in the wall over its whole length
SPREIDING = 4.0  # bosses at least this many boss radii apart


def maten(opties, diepte):
    """(pin d, hole radius, boss radius, boss half length) in mm."""
    d = float(opties.get("min_d", 3.0))
    r_gat = d / 2.0 + opties["speling"]
    wand = max(opties["wand"], BOSS_WAND_MM)
    return d, r_gat, r_gat + wand, diepte + wand


def normaal_band(pu, pv, i, straal=8.0):
    """Direction (du, dv) across the band at point i: the smallest main direction of the band around it."""
    m = np.hypot(pu - pu[i], pv - pv[i]) <= straal
    if m.sum() < 3:
        return None
    pts = np.stack([pu[m], pv[m]], axis=1)
    pts = pts - pts.mean(axis=0)
    _w, vecs = np.linalg.eigh(pts.T @ pts)
    return float(vecs[0, 0]), float(vecs[1, 0])


def binnen(pl, q):
    co, normaal, _i, _a = pl.bvh.find_nearest(q)
    return co is not None and (q - co).dot(normaal) < 0


def binnenkant(pl, w3, g3):
    """Which way across the wall at w3 is the inside of the shell. A ray out of the wall on the inside crosses
    the hollow and hits the model again; on the outside it leaves the model. Returns (g_in, a_in, a_out, free)
    or None when that is not clear (both or neither side hits again)."""
    zijden = []
    for s in (g3, -g3):
        hit = pl.bvh.ray_cast(w3, s)
        if hit[0] is None:
            return None
        start = hit[0] + s * 0.02
        verder = pl.bvh.ray_cast(start, s)
        zijden.append((s, hit[3], verder[3] if verder[0] is not None else math.inf, waaier(pl, start, s)))
    (s1, a1, f1, h1), (s2, a2, f2, h2) = zijden
    # the inside sees the model in many directions (a dome seen from under its top: the walls all around),
    # the outside of a convex shell in (almost) none
    if h1 >= 0.3 and h2 <= 0.1 * h1 + 0.02:
        return s1, a1, a2, f1
    if h2 >= 0.3 and h1 <= 0.1 * h2 + 0.02:
        return s2, a2, a1, f2
    return None


def waaier(pl, start, s):
    """Fraction of 25 rays in a cone of 70 degrees around s from start that hit the model."""
    hulp = Vector((1.0, 0.0, 0.0)) if abs(s.x) < 0.9 else Vector((0.0, 1.0, 0.0))
    e1 = s.cross(hulp).normalized()
    e2 = s.cross(e1)
    raak = int(pl.bvh.ray_cast(start, s)[0] is not None)
    for pool in (20.0, 45.0, 70.0):
        a = math.radians(pool)
        for k in range(8):
            b = 2 * math.pi * k / 8
            r = s * math.cos(a) + (e1 * math.cos(b) + e2 * math.sin(b)) * math.sin(a)
            raak += int(pl.bvh.ray_cast(start, r)[0] is not None)
    return raak / 25.0


def leunt(pl, q, n, g_in, rb, lb, ov):
    """For a wall that leans over: (axis point, foot at the - end, foot at the + end) of a boss that sinks ov into the
    wall at both ends, or None. The feet are lengths in mm, away from g_in. q: the axis of the straight boss."""
    extra = []
    for z in (-lb, lb):
        start = q + g_in * rb + n * (0.98 * z)
        hit = pl.bvh.ray_cast(start, -g_in)
        if hit[0] is None or binnen(pl, start):
            return None
        extra.append(hit[3] - 2.0 * rb + ov)  # how much further away the wall is here than at the cut
    naar_binnen = max(0.0, -min(extra))
    voeten = [e + naar_binnen for e in extra]
    if naar_binnen > MAX_VOET * rb or max(voeten) > MAX_VOET * rb:
        return None
    q = q + g_in * naar_binnen
    # the wall can be hollow in between (the bridge of a nose): there the foot would span the gap, loose at the cut
    for f in np.linspace(0.05, 0.95, 10):
        voet = voeten[0] + (voeten[1] - voeten[0]) * float(f)
        if not binnen(pl, q + n * (lb * (2.0 * float(f) - 1.0)) - g_in * (voet + rb - VAST_MM)):
            return None
    return q, voeten[0], voeten[1]


def past_boss(pl, q, n, g_in, rb, lb, voet=(0.0, 0.0)):
    """3D check: every point on and in the boss is inside the model or on the inner side of the wall, and
    points inside the wall keep HUID_MM to the outside skin. A point past the outside skin sees no model when
    it looks outward (-g_in)."""
    e1 = g_in.normalized()
    e2 = n.cross(e1)
    for z in np.linspace(-lb, lb, 7):
        s = voet[0] + (voet[1] - voet[0]) * (float(z) / lb + 1.0) / 2.0
        for r, s in ((rb, 0.0), (0.5 * rb, 0.0)) + (((rb, s),) if s else ()):
            for k in range(16):
                hoek = 2 * math.pi * k / 16
                p = q + n * float(z) + (e1 * math.cos(hoek) + e2 * math.sin(hoek)) * r - g_in * s
                hit = pl.bvh.ray_cast(p, -g_in)
                if hit[0] is None:
                    return False
                if binnen(pl, p) and hit[3] < HUID_MM:
                    return False
    return True


def kies(pl, pu, pv, k, punt3, as_, ua, va, rect, dik, diepte, opties, labels, cellen):
    """Up to MAX_NAVEN bosses on one island of a thin cut face. pu, pv, k: grid points of the island and their
    clearance. Returns a list of (q, rb, lb, voet): the boss axis point in the cut plane (Vector, mm), its radius,
    half length and foot (None, or a vector in mm for the - and the + end). Each boss is added to pl as a hole (radius rb), so later faces keep their holes away."""
    d, r_gat, rb, lb = maten(opties, diepte)
    if len(k) == 0 or dik < lb + 0.5:
        return []
    n = Vector((0.0, 0.0, 0.0))
    n[as_] = 1.0
    kmax = float(k.max())
    kand = np.nonzero(k >= 0.35 * kmax)[0]
    if len(kand) == 0:
        return []
    # spread: start far from the middle of the island, then farthest from what we have
    mu, mv = float(pu.mean()), float(pv.mean())
    afstand = np.hypot(pu[kand] - mu, pv[kand] - mv)
    gekozen, voeten, geprobeerd, scheef = [], [], 0, False
    vrij = np.ones(len(kand), dtype=bool)
    while len(gekozen) < MAX_NAVEN:
        if not vrij.any() or geprobeerd >= 80:
            if scheef or opties.get("als_1121"):  # loose shells through each other: only what 1.1.21 did
                break
            scheef, geprobeerd = True, 0  # no place left for a straight boss: once more, now with a foot
            vrij[:] = True
            for q in gekozen:
                vrij &= np.hypot(pu[kand] - q[ua], pv[kand] - q[va]) >= SPREIDING * rb
            continue
        geprobeerd += 1
        a = np.where(vrij, afstand, -1.0)
        j = int(np.argmax(a))
        vrij[j] = False
        i = int(kand[j])
        uit = probeer(pl, pu, pv, i, punt3, n, ua, va, rect, rb, lb, labels, gekozen, cellen, opties, scheef)
        if uit is None:
            if scheef:  # look further along the wall, not 80 times at the same spot
                vrij &= np.hypot(pu[kand] - pu[i], pv[kand] - pv[i]) >= 0.5 * rb
            continue
        q, voet = uit
        gekozen.append(q)
        voeten.append(voet)
        pl.voeg_toe(q, as_, rb, lb, cellen)
        nieuw = np.hypot(pu[kand] - q[ua], pv[kand] - q[va])
        afstand = nieuw if len(gekozen) == 1 else np.minimum(afstand, nieuw)
        vrij &= nieuw >= SPREIDING * rb
    return [(q, rb, lb, voet) for q, voet in zip(gekozen, voeten)]


def probeer(pl, pu, pv, i, punt3, n, ua, va, rect, rb, lb, labels, gekozen, cellen, opties, scheef=False):
    """(axis point, foot or None) of the boss for band point i, or None. scheef: with a foot, for a leaning wall."""
    from .verbind_3d import segment_afstand
    g2 = normaal_band(pu, pv, i)
    if g2 is None:
        return None
    g3 = Vector((0.0, 0.0, 0.0))
    g3[ua], g3[va] = g2
    w3 = punt3(float(pu[i]), float(pv[i]))
    kant = binnenkant(pl, w3, g3)
    if kant is None:
        return None
    g_in, a_in, a_out, vrij_in = kant
    t = a_in + a_out
    ov = max(0.4, min(0.5 * t, t - 0.8))  # how deep the boss sinks into the wall
    if t - ov < HUID_MM:
        return None
    if vrij_in < 2.0 * rb - ov + 1.0:
        return None  # no room in the hollow (the other side of the shell is too close)
    q, voet = w3 + g_in * (a_in + rb - ov), (0.0, 0.0)
    if scheef:
        uit = leunt(pl, q, n, g_in, rb, lb, ov)
        if uit is None or vrij_in < 2.0 * rb - ov + 1.0 + (uit[0] - q).length:
            return None
        q, voet = uit[0], uit[1:]
    if any(c[ua] - rb < rect[0] + 0.5 or c[ua] + rb > rect[2] - 0.5 or
           c[va] - rb < rect[1] + 0.5 or c[va] + rb > rect[3] - 0.5 for c in (q, q - g_in * ((voet[0] + voet[1]) / 2.0))):
        return None  # the boss would reach into the next cell beside this face
    for lu, lv, lh, _r in labels:  # never under an engraved number
        if math.hypot(q[ua] - lu, q[va] - lv) < lh * 2.0 + rb + 1.0:
            return None
    for g in gekozen:
        if (q - g).length < SPREIDING * rb:
            return None
    a, b = q - n * lb, q + n * lb
    for ijk in cellen:
        for (p2, q2, r2) in pl.gaten.get(ijk, ()):
            if segment_afstand(a, b, p2, q2) < rb + r2 + opties["wand"]:
                return None
    for (p2, q2, r2) in opties.get("oude_gaten", ()):  # free cut: a boss never fills a hole the piece already has
        if segment_afstand(a, b, p2, q2) < rb + r2 + opties["wand"]:
            return None
    if not past_boss(pl, q, n, g_in, rb, lb, voet):
        return None
    return q, [list(g_in * -v) for v in voet] if scheef else None


def vul_aan(pl, uitslag, us, vs, lab, kl, punt3, as_, rect, dik, diepte, opties, cellen, naam):
    """Bosses for the islands of one cut face that got no pin. A thin band often falls apart in many small
    islands on the grid, so all those islands count as one band: at most MAX_NAVEN bosses per face. The first
    empty island gets the bosses (as its pins); the notes of the other empty islands go."""
    from .vertaal import t as vt
    leeg = [e for e in uitslag if not e["pennen"]]
    if not leeg:
        return
    ua, va = (as_ + 1) % 3, (as_ + 2) % 3
    gu, gv = np.meshgrid(us, vs)
    m = np.isin(lab, [e["eiland"] for e in leeg])
    labels = [e["label"] for e in uitslag if e["label"]]
    naven = kies(pl, gu[m], gv[m], kl[m], punt3, as_, ua, va, rect, dik, diepte, opties, labels, cellen)
    if not naven:
        return
    d = maten(opties, diepte)[0]
    eerste = leeg[0]
    eerste["naven"] = naven
    eerste["pennen"] = [(float(q[ua]), float(q[va]), d) for q, *_ in naven]
    eerste["d_pen"] = len(naven) == 1
    eerste["melding"] = vt("{}: thin wall: {} pins in inner bosses", naam,
                           len(naven))
    for e in leeg[1:]:
        e["melding"] = None


INFO_SLEUTEL = ("pins in inner bosses", "1 pin in an inner boss")


def is_info(regel):
    """True for the line that says bosses were placed: good news, not a note that asks for something."""
    from .vertaal import t as vt
    return any(x in regel for x in INFO_SLEUTEL) or vt("{}: thin wall: {} pins in inner bosses").split("{}")[-1] in regel


def naven_uit(gaten):
    """Bosses from the planned holes (one per hole pair, from the + side): [(p, as, rb, lb, foot)]."""
    uit = []
    for lijst in gaten.values():
        for g in lijst:
            if g.get("naaf") and g.get("teken") == 1:
                uit.append((g["p"], g["as"], *g["naaf"]))
    return uit


def boss_bmesh(bm, p, as_, rb, lb, voet, u, helft=0):
    """Adds one boss to bm: a cylinder like the holes (vormen.gat_bmesh), or with a foot the hull around that cylinder
    and the same circles moved to the wall. helft: only the - (-1) or the + (1) half of its length."""
    import bmesh
    import bpy
    from . import vormen
    if voet is None:
        midden = [x + helft * lb / 2.0 * (a == as_) for a, x in enumerate(p)]
        vormen.gat_bmesh(bm, midden, as_, rb, lb / 2.0 if helft else lb, u)
        return
    ua, va = (as_ + 1) % 3, (as_ + 2) % 3
    tijdelijk = bmesh.new()
    for z in ((-lb, lb) if not helft else sorted((0.0, helft * lb))):
        f = (z / lb + 1.0) / 2.0
        for deel in (0.0, 1.0):
            schuif = [deel * (a + (b - a) * f) for a, b in zip(*voet)]
            if deel and max(abs(x) for x in schuif) < 0.01:
                continue
            for k in range(vormen.SEGMENTEN):
                hoek = 2 * math.pi * (k + 0.5) / vormen.SEGMENTEN
                c = [x + s for x, s in zip(p, schuif)]
                c[as_] += z
                c[ua] += math.cos(hoek) * rb / math.cos(math.pi / vormen.SEGMENTEN)
                c[va] += math.sin(hoek) * rb / math.cos(math.pi / vormen.SEGMENTEN)
                tijdelijk.verts.new([x * u for x in c])
    uit = bmesh.ops.convex_hull(tijdelijk, input=list(tijdelijk.verts))
    binnenin = {v for v in uit["geom_interior"] + uit["geom_unused"] if isinstance(v, bmesh.types.BMVert)}
    bmesh.ops.delete(tijdelijk, geom=[v for v in binnenin if not v.link_faces], context="VERTS")
    bmesh.ops.recalc_face_normals(tijdelijk, faces=list(tijdelijk.faces))
    me = bpy.data.meshes.new("sj_tmp")
    tijdelijk.to_mesh(me)
    tijdelijk.free()
    bm.from_mesh(me)
    bpy.data.meshes.remove(me)


def voet_van(g):
    """The foot of the boss of this hole, or None."""
    return g["naaf"][2] if len(g["naaf"]) > 2 else None


def met_naven(ob, naven, u, hulp, solver, kader=None):
    """A baked copy of ob with every boss added (Boolean Union), or (None, bad edges) when the union is not
    watertight. Bosses are closed cylinders of 32 sides (vormen.gat_bmesh), like the holes. kader: the matrix of
    a free cut, when the bosses were planned in the frame of that cut."""
    import bmesh
    import bpy
    from .gesloten import foute_randen
    from .splitsen import bak, verschil
    bm = bmesh.new()
    for p, as_, rb, lb, *voet in naven:
        boss_bmesh(bm, p, as_, rb, lb, voet[0] if voet else None, u)
    me = bpy.data.meshes.new("sj_naven")
    bm.to_mesh(me)
    bm.free()
    gereedschap = bpy.data.objects.new("sj_naven", me)
    hulp.objects.link(gereedschap)
    if kader is not None:
        gereedschap.matrix_world = kader
    kopie = bak(ob, "sj_model_kopie", hulp)
    uit, _telling = verschil(kopie, gereedschap, solver, "sj_model_naven", hulp, u, actie="UNION")
    fout = foute_randen(uit.data)
    if fout:
        return None, fout
    return uit, 0


def plak_erbij(ruw, delen, gaten, u, hulp, solver):
    """Bosses on parts that are not one whole cell (brokken.py; delen: their keys): add this part's own half of
    each boss, up to the cut plane, to the raw part. Returns the number of bad edges (0: all good)."""
    import bmesh
    import bpy
    from .gesloten import foute_randen
    from .splitsen import verschil, weg
    for sleutel in delen:
        bm = bmesh.new()
        for g in gaten.get(sleutel, ()):
            if g.get("naaf"):
                boss_bmesh(bm, g["p"], g["as"], g["naaf"][0], g["naaf"][1], voet_van(g), u, helft=-g["teken"])
        if not bm.verts:
            bm.free()
            continue
        me = bpy.data.meshes.new("sj_naven")
        bm.to_mesh(me)
        bm.free()
        naaf = bpy.data.objects.new("sj_naven", me)
        hulp.objects.link(naaf)
        uit, _telling = verschil(ruw[sleutel], naaf, solver, "sj_ruw", hulp, u, actie="UNION")
        weg(naaf)
        fout = foute_randen(uit.data)
        if fout:
            return fout
        uit["sj_fout"] = [0, 0]
        weg(ruw[sleutel])
        ruw[sleutel] = uit
    return 0


def snij_opnieuw(model, ruw, cellen, gaten, n_ijk, u, hulp, solver):
    """Cut the cells that hold a boss again, now from the model with its bosses (same cell box as before)."""
    from .gesloten import foute_randen
    from .splitsen import bak, boolean, cel_doos, herstel, weg
    for ijk in [k for k in cellen if k in ruw and any(g.get("naaf") for g in gaten.get(k, ()))]:
        doos, kopie = cel_doos(ijk, cellen[ijk], n_ijk, u, hulp), bak(model, "sj_kopie", hulp)
        boolean(kopie, doos, "INTERSECT", solver)
        weg(ruw[ijk])
        ruw[ijk] = bak(kopie, "sj_ruw", hulp)
        ruw[ijk]["sj_fout"] = [foute_randen(ruw[ijk].data), herstel(ruw[ijk], u)]
        weg(kopie)
        weg(doos)
