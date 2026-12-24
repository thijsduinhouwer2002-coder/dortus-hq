# SPDX-License-Identifier: GPL-3.0-or-later
"""Where the zipper runs: a row of points on the model, each with its own frame.

A route is found by shooting rays at the outside of the model, so loose parts,
holes and inner shells do not matter: only what you can see counts.
"""

import math

import bmesh
import numpy as np
from mathutils import Vector

STEPS = 240          # points on a finished route
MIN_ROOM = 0.025     # below this value a place is not worth it, see room()


class RouteError(Exception):
    """No usable route. The text is shown to the user as it is."""


class Route:
    """Points p, travel direction t, outward normal n, side direction b (all Nx3), length s."""

    def __init__(self, p, n):
        self.p = p
        seg = np.linalg.norm(np.diff(p, axis=0), axis=1)
        self.s = np.concatenate([[0.0], np.cumsum(seg)])
        self.length = float(self.s[-1])
        self.fwd = unit(np.gradient(p, axis=0))       # exact direction, for tape and teeth
        # the sides move away along a calmer direction, so a bend does not bunch up
        pad = 60
        t = np.vstack([np.repeat(self.fwd[:1], pad, 0), self.fwd, np.repeat(self.fwd[-1:], pad, 0)])
        self.t = unit(smooth(t, 700)[pad:-pad])
        n = n - (n * self.t).sum(1)[:, None] * self.t
        self.n = unit(n)
        self.b = unit(np.cross(self.t, self.n))
        self.half = None      # usable half width of the opening per point
        self.curv = None      # sideways curvature per point (1/radius)


def unit(a):
    length = np.linalg.norm(a, axis=-1, keepdims=True)
    return a / np.maximum(length, 1e-12)


def smooth(a, rounds, closed=False):
    """Moving average over the first axis. The two ends stay where they are."""
    a = np.array(a, dtype=float)
    for _ in range(rounds):
        a[1:-1] = 0.25 * a[:-2] + 0.5 * a[1:-1] + 0.25 * a[2:]
    return a


def resample(p, count, extra=None):
    seg = np.linalg.norm(np.diff(p, axis=0), axis=1)
    s = np.concatenate([[0.0], np.cumsum(seg)])
    goal = np.linspace(0.0, s[-1], count)
    out = np.stack([np.interp(goal, s, p[:, k]) for k in range(3)], 1)
    if extra is None:
        return out
    return out, np.stack([np.interp(goal, s, extra[:, k]) for k in range(3)], 1)


def shoot(bvh, origin, direction, reach, part=None):
    hit, normal, i, _d = bvh.ray_cast(Vector(origin), Vector(direction), reach)
    if hit is None:
        return None
    normal = np.array(normal)
    if normal @ np.asarray(direction) > 0:      # inside-out face: turn it to the viewer
        normal = -normal
    return (np.array(hit), normal) if part is None else (np.array(hit), normal, part[i], i)


def runs_of(hits, jump, hop, fine):
    """Stretches of neighbouring hits without a big leap in depth, or a small one between loose parts.

    Every stretch with smaller leaps in it, such as the rim of a bowl, is also given in pieces.
    """
    def cut(most, least):
        out, run = [], []
        for h in hits:
            if h is None or (run and np.linalg.norm(h[0] - run[-1][0]) > (most if h[2] == run[-1][2] else least)):
                out.append(run)
                run = []
            if h is not None:
                run.append(h)
        return [x for x in out + [run] if len(x) >= 8]

    out = cut(jump, hop)
    sizes = {len(x) for x in out}
    pieces = [(x, 0.75) for x in cut(fine, 0.0) if len(x) not in sizes]
    return sorted([(x, 1.0) for x in out] + pieces, key=lambda x: len(x[0]), reverse=True)[:6]


VIEWS = {
    # name: (direction to look in, direction the slider travels)
    "FRONT": ((0, 1, 0), (0, 0, -1)),
    "BACK": ((0, -1, 0), (0, 0, -1)),
    "TOP": ((0, 0, -1), None),              # along the longest side
    "SIDE": ((-1, 0, 0), None),
    "RIGHT": ((-1, 0, 0), (0, 0, -1)),      # these two only for Automatic
    "LEFT": ((1, 0, 0), (0, 0, -1)),
}


def turn_parts(mesh, part):
    """Turn loose parts that are inside out. Returns how many faces were turned."""
    n = len(mesh.polygons)
    centre, normal, area = np.empty(n * 3), np.empty(n * 3), np.empty(n)
    mesh.polygons.foreach_get("center", centre)
    mesh.polygons.foreach_get("normal", normal)
    mesh.polygons.foreach_get("area", area)
    centre, normal = centre.reshape(-1, 3), normal.reshape(-1, 3)
    _u, part = np.unique(part, return_inverse=True)
    part = part.reshape(-1)
    total = np.maximum(np.bincount(part, area), 1e-30)
    middle = np.stack([np.bincount(part, area * centre[:, k]) for k in range(3)], 1) / total[:, None]
    volume = np.bincount(part, ((centre - middle[part]) * normal).sum(1) * area) / 3
    from . import shell
    wrong = volume < -0.02 * total ** 1.5
    if wrong.any():
        # the inner wall of a hollow model looks inward, and that is right
        low, high = np.full((len(total), 3), np.inf), np.full((len(total), 3), -np.inf)
        np.minimum.at(low, part, centre)
        np.maximum.at(high, part, centre)
        good = np.nonzero(volume > 0.02 * total ** 1.5)[0]
        for i in np.nonzero(wrong)[0]:
            wrong[i] = not ((low[good] <= low[i]) & (high[good] >= high[i])).all(1).any()
    wrong = wrong[part]
    if wrong.any():
        bm = bmesh.new()
        bm.from_mesh(mesh)
        bm.faces.ensure_lookup_table()
        bmesh.ops.reverse_faces(bm, faces=[bm.faces[i] for i in np.nonzero(wrong)[0]])
        bm.to_mesh(mesh)
        bm.free()
        shell.turn_shading(mesh, wrong)
    return int(wrong.sum())


def islands(mesh):
    """Number of the loose part per face. Points on the same spot count as joined."""
    co = np.empty(len(mesh.vertices) * 3, np.float32)
    mesh.vertices.foreach_get("co", co)
    co = co.reshape(-1, 3)
    size = max(float(np.ptp(co, axis=0).max()), 1e-12)
    _u, spot = np.unique(np.round(co / (size * 1e-5)).astype(np.int64), axis=0, return_inverse=True)
    spot = spot.reshape(-1)
    edges = np.empty(len(mesh.edges) * 2, np.int32)
    mesh.edges.foreach_get("vertices", edges)
    edges = spot[edges.reshape(-1, 2)]
    label = np.arange(spot.max() + 1)
    while True:
        a, b = label[edges[:, 0]], label[edges[:, 1]]
        go = a != b
        if not go.any():
            break
        np.minimum.at(label, np.maximum(a[go], b[go]), np.minimum(a[go], b[go]))
        while True:
            up = label[label]
            if (up == label).all():
                break
            label = up
    first = np.empty(len(mesh.polygons), np.int32)
    mesh.polygons.foreach_get("loop_start", first)
    corner = np.empty(len(mesh.loops), np.int32)
    mesh.loops.foreach_get("vertex_index", corner)
    return label[spot[corner[first]]]


def calm(bvh, run, look, across, long, leap):
    """0.1 to 1: how smooth the line is and how much skin there is on both sides of it."""
    p = np.array([h[0] for h in run])
    depth = p @ look
    step = np.linalg.norm(np.diff(p, axis=0), axis=1).sum()
    jumps = np.abs(np.diff(depth))
    rough = jumps[jumps > 0.02 * long].sum() / max(step, 1e-12)
    apart = np.linalg.norm(np.diff(p, axis=0), axis=1) > max(leap * 0.4, 1.7 * step / len(run))
    gaps = sum(bool(far) and a[2] != b[2] for far, a, b in zip(apart, run, run[1:]))      # from one loose part to another
    good = count = 0
    for i in np.linspace(len(run) * 0.1, len(run) * 0.9 - 1, 7).astype(int):
        for side in (-0.12, -0.06, 0.06, 0.12):
            hit = shoot(bvh, p[i] + across * side * long - look * long, look, long * 2)
            count += 1
            # a line right beside a sharp edge has no skin to pull aside
            good += (hit is not None and abs(float((hit[0] - p[i]) @ look)) < 0.9 * abs(side) * long
                     and float(hit[1] @ run[i][1]) > 0.2)
    # down in a cup or between two walls nobody sees it
    along = np.cross(look, across)
    free = [shoot(bvh, p[i] - look * long * 0.02, unit(way - look), long * 20) is None
            for i in np.linspace(len(run) * 0.15, len(run) * 0.85 - 1, 5).astype(int)
            for way in (across, -across, along, -along)]
    if look[2] < -0.5 and sum(free) < 0.4 * len(free):
        gaps += 3
    return (0.05 + 0.95 * (good / count) ** 1.4) * max(0.0, 1.0 - 1.2 * rough) * 0.6 ** gaps


def scan(bvh, part, lo, hi, view, rows=161, middle=None):
    """Best straight line over the model as seen from one side: (hits, score).

    middle: where most of the model is, for a figure with something big on one side.
    """
    look, travel = VIEWS[view]
    look = np.array(look, float)
    size, mid = hi - lo, (hi + lo) / 2
    diag = float(np.linalg.norm(size))
    if travel is None:
        flat = [k for k in range(3) if abs(look[k]) < 0.5]
        axis = max(flat, key=lambda k: size[k])
        travel = np.zeros(3)
        travel[axis] = -1.0
    else:
        travel = np.array(travel, float)
        axis = 2
    across = np.abs(np.cross(look, travel))
    reach = float(size[axis])
    if middle is not None:
        aside = float((middle - mid) @ across)
        if abs(aside) > 0.06 * float(size @ across):
            mid = mid + across * aside
    best, best_score = [], 0.0
    # The middle first. Other columns only win when they are clearly longer.
    for off in (0.0, 0.12, -0.12, 0.24, -0.24, 0.34, -0.34):
        start = mid + across * (off * float(size @ across)) - look * diag
        hits = []
        for f in np.linspace(-0.5, 0.5, rows):
            hits.append(shoot(bvh, start + travel * f * reach, look, diag * 3, part))
        for run, worth in runs_of(hits, max(diag * 0.12, 8 * reach / rows), max(diag * 0.02, 2.5 * reach / rows),
                           max(diag * 0.014, 2.8 * reach / rows)):
            long = float(np.linalg.norm(run[-1][0] - run[0][0]))
            score = worth * long * (1.0 if off == 0 else 0.7 - abs(off)) * calm(bvh, run, look, across, long, diag * 0.03)
            if score > best_score:
                best, best_score = run, score
    return best, best_score / max(diag, 1e-9)


def bulk(mesh):
    """Middle of the surface, counted by area."""
    n = len(mesh.polygons)
    centre, area = np.empty(n * 3), np.empty(n)
    mesh.polygons.foreach_get("center", centre)
    mesh.polygons.foreach_get("area", area)
    return (centre.reshape(-1, 3) * area[:, None]).sum(0) / max(float(area.sum()), 1e-30)


def has_front(co, lo, hi):
    """False for a cube, a ball or a bottle: front and back look the same, so any side will do."""
    size = np.maximum(hi - lo, 1e-12)
    y = (co[:, 1] - (lo[1] + hi[1]) / 2) / size[1]
    return abs(float(y.mean())) > 0.012 or abs(float((y ** 3).mean())) > 0.004


# how much a side counts for Automatic: the front unless another side has clearly more room
WORTH = (("FRONT", 1.0), ("TOP", 0.38), ("SIDE", 0.36), ("RIGHT", 0.33), ("BACK", 0.2), ("LEFT", 0.25))


def widest(route):
    """The stretch (from, to: 0 to 1) that leaves out a narrow neck or tail at the ends of a line."""
    N = len(route.p)
    marks = np.linspace(0, N - 1, 25).astype(int)
    half = route.half[marks]
    best, most = (0.0, 1.0), 0.0
    for i in range(len(marks)):
        for j in range(i + 8, len(marks)):
            inside = half[i:j + 1]
            low = float(np.sort(inside)[len(inside) // 8])
            value = (route.s[marks[j]] - route.s[marks[i]]) * low ** 0.8
            if value > most * (1.0 if i or j < len(marks) - 1 else 0.7):
                best, most = (marks[i] / (N - 1), marks[j] / (N - 1)), value
    return best


def room(bvh, run, score, lo, hi):
    """The best stretch of a line and what it is worth: long, smooth and wide."""
    p, n = np.array([h[0] for h in run]), np.array([h[1] for h in run])
    diag = float(np.linalg.norm(hi - lo))
    try:
        route = finish(bvh, p, n, lo, hi)
    except RouteError:
        return p, n, 0.0
    a, b = widest(route)
    if (a, b) != (0.0, 1.0):
        s = np.concatenate([[0.0], np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))])
        first, last = np.searchsorted(s, [(0.05 + 0.9 * a) * s[-1], (0.05 + 0.9 * b) * s[-1]])
        if last - first >= 8:
            p, n = p[first:last + 1], n[first:last + 1]
            score *= (b - a) ** 0.5
    half = route.half[int(a * (STEPS - 1)):int(b * (STEPS - 1)) + 1]
    if abs(p[-1] - p[0])[2] < 0.5 * np.linalg.norm(p[-1] - p[0]) and half[:80].mean() < 0.7 * half[-80:].mean():
        p, n = p[::-1], n[::-1]                       # a lying zipper opens at its wide end
    wide = float(np.median(half)) / diag
    return p, n, score * min(1.0, wide / 0.07)


def from_view(bvh, part, lo, hi, view, first="FRONT", middle=None, least=1.0):
    """Points and normals of the line. least: how much better than the minimum an automatic place has to be."""
    if view != "AUTO":
        run, score = scan(bvh, part, lo, hi, view, middle=middle)
        if len(run) < 8:
            raise RouteError("No room for a zipper on this side. Pick another side or draw your own line")
        return room(bvh, run, score, lo, hi)[:2]
    best, most = None, 0.0
    for other, worth in WORTH:
        if other == "FRONT":
            other = first
        elif other == first:
            continue
        run, score = scan(bvh, part, lo, hi, other, middle=middle)
        if len(run) < 8:
            continue
        p, n, value = room(bvh, run, score, lo, hi)
        if value * worth > most:
            best, most = (p, n), value * worth
    if best is None or most < MIN_ROOM * least:
        raise RouteError("This model is too thin or has too many small parts to place a zipper by itself. "
                         "Use Draw Zipper and draw a line on its widest part")
    return best


def on_surface(bvh, p, n, lift):
    """Put points back on the outside after smoothing."""
    out = p.copy()
    for i in range(len(p)):
        hit = shoot(bvh, p[i] + n[i] * lift, -n[i], lift * 2)
        if hit is not None:
            out[i] = hit[0]
    return out


def up_to_edge(bvh, p, n, diag):
    """Lengthen the start of a line over the surface until the cloth stops, if that is close by."""
    k = max(2, len(p) // 12)
    step = diag * 0.004
    most = 0.12 * float(np.linalg.norm(np.diff(p, axis=0), axis=1).sum())
    go = unit(p[0] - p[k])
    more, spot, nn = [], p[0], unit(n[:k].mean(0))
    for _ in range(int(most / step)):
        hit = shoot(bvh, spot + go * step + nn * diag * 0.02, -nn, diag * 0.04)
        if hit is None:
            break                                      # this is the edge
        spot = hit[0]
        more.append(spot)
        go = unit(go - (go @ hit[1]) * hit[1])
    else:
        return p, n                                    # no edge nearby, keep the line as drawn
    if not more:
        return p, n
    return np.vstack([more[::-1], p]), np.vstack([np.repeat(nn[None], len(more), 0), n])


def finish(bvh, p, n, lo, hi, trim=0.05, width=1.0, open_top=False):
    """Even, smooth route with a frame, a usable width and a sideways curvature."""
    diag = float(np.linalg.norm(hi - lo))
    p, n = resample(np.asarray(p, float), STEPS, np.asarray(n, float))
    if trim:
        a = int(round(STEPS * trim))
        first = 0 if open_top else a
        p, n = resample(p[first:STEPS - a], STEPS, n[first:STEPS - a])
    if open_top:
        p, n = up_to_edge(bvh, p, n, diag)
        p, n = resample(p, STEPS, n)
    n = unit(smooth(unit(n), 260))
    for _ in range(3):
        p = on_surface(bvh, smooth(p, 60), n, diag * 0.05)
    p = smooth(p, 60)
    p = resample(p, STEPS)
    route = Route(p, n)
    if route.length < diag * 0.02:
        raise RouteError("That line is too short for a zipper")
    measure(bvh, route, lo, hi, width)
    return route


def measure(bvh, route, lo, hi, width):
    """How far the model reaches sideways and how round it is there."""
    diag = float(np.linalg.norm(hi - lo))
    N = len(route.p)
    pick = np.linspace(0, N - 1, 60).astype(int)
    fracs = np.linspace(0.02, 1.0, 34)
    span = min(route.length * 0.9, diag * 0.5)
    halves, curvs = [], []
    for i in pick:
        p, b, nn = route.p[i], route.b[i], route.n[i]
        ends, drops = [], []
        for sign in (1.0, -1.0):
            last, prev = 0.0, 0.0
            for f in fracs:
                a = f * span
                hit = shoot(bvh, p + sign * b * a + nn * diag * 0.25, -nn, diag * 0.8)
                if hit is None:
                    break
                drop = float((p - hit[0]) @ nn)
                if abs(drop - prev) > max(3.5 * span / len(fracs), 0.02 * diag):
                    break
                last, prev = a, drop
                drops.append((a, drop))
            ends.append(last)
        half = max(min(ends), 0.35 * max(ends), diag * 0.004)
        halves.append(half)
        near = [(a, d) for a, d in drops if a <= half * 0.8] or drops[:2]
        if near:
            a = np.array([x[0] for x in near])
            d = np.array([x[1] for x in near])
            # circle through the route point: 2 d r = a^2 + d^2
            q = a * a + d * d
            curvs.append(float((2 * d * q).sum() / max((q * q).sum(), 1e-30)))
        else:
            curvs.append(0.0)
    halves = np.array(halves)
    kern = 3
    halves = np.array([np.median(halves[max(0, i - kern):i + kern + 1]) for i in range(len(halves))])
    curvs = np.array([np.median(curvs[max(0, i - kern):i + kern + 1]) for i in range(len(curvs))])
    halves, curvs = smooth(halves, 14), smooth(curvs, 14)
    s = route.s
    full = np.interp(s, s[pick], halves)
    curv = np.interp(s, s[pick], curvs)
    cap = min(route.length * 0.20, float(np.median(halves)) * 0.5) * width
    half = np.minimum(cap, full * 0.5 * max(width, 1.0))
    # in a sharp bend the two sides have less room
    bend = np.abs(smooth((np.gradient(route.fwd, axis=0) * route.b).sum(1), 60)) / (route.length / (N - 1))
    half = np.minimum(half, 0.8 / np.maximum(bend, 1e-9))
    route.half = smooth(half, 90)
    limit = 1.15 / np.maximum(route.half, 1e-9)       # never tighter than about 65 degrees
    route.curv = np.clip(curv, -0.35 * limit, limit)
    small = 1.0 / (diag * 40)                          # flat is a very large circle
    route.curv = np.where(np.abs(route.curv) < small, small, route.curv)


def nearest(route, co, chunk=20000):
    """For every point: place along the route (index as float) of the nearest route point."""
    p = route.p
    a, ab = p[:-1], np.diff(p, axis=0)
    ab2 = np.maximum((ab * ab).sum(1), 1e-30)
    place = np.empty(len(co))
    dist = np.empty(len(co))
    far2 = np.inf if route.half is None else (6 * float(np.max(route.half))) ** 2
    for k in range(0, len(co), chunk):
        c = co[k:k + chunk]
        d2 = ((c[:, None, :] - p[None, ::4, :]) ** 2).sum(2)         # rough
        j = d2.argmin(1) * 4
        best = np.full(len(c), np.inf)
        where = np.zeros(len(c))
        rough = d2[np.arange(len(c)), j // 4]
        best[:], where[:] = rough, np.minimum(j, len(p) - 1)
        close = np.nonzero(rough < far2)[0]                           # the rest of the model does not move
        c, j, top, spot = c[close], j[close], np.full(len(close), np.inf), np.zeros(len(close))
        for off in range(-5, 5):                                      # exact, nearby
            i = np.clip(j + off, 0, len(a) - 1)
            f = np.clip(((c - a[i]) * ab[i]).sum(1) / ab2[i], 0, 1)
            q = a[i] + ab[i] * f[:, None]
            d = ((c - q) ** 2).sum(1)
            hit = d < top
            top[hit], spot[hit] = d[hit], (i + f)[hit]
        best[close], where[close] = top, spot
        place[k:k + chunk], dist[k:k + chunk] = where, np.sqrt(best)
    return place, dist


def at(array, place):
    i = np.clip(place.astype(int), 0, len(array) - 2)
    f = place - i
    if array.ndim > 1:
        f = f[:, None]
    return array[i] * (1 - f) + array[i + 1] * f


def field(route, co):
    """Position of points in zipper terms.

    Returns a dict: s along the zipper, d signed distance sideways measured over
    the round surface, u the same in units of the reach, h height above it.
    """
    place, dist = nearest(route, co)
    p, t, n = at(route.p, place), unit(at(route.t, place)), at(route.n, place)
    n = unit(n - (n * t).sum(1)[:, None] * t)
    b = np.cross(t, n)
    curv = at(route.curv, place)
    curv = np.where(np.abs(curv) < 1e-9, 1e-9, curv)
    r = 1.0 / curv
    c = p - n * r[:, None]
    half = at(route.half, place)
    v = co - c
    x, y = (v * b).sum(1), (v * n).sum(1)
    along = (v * t).sum(1)
    sgn = np.sign(r)
    angle = np.arctan2(x * sgn, y * sgn)          # 0 on the zipper itself
    radial = np.hypot(x, y)
    return {
        "place": place, "dist": dist, "s": at(route.s, place), "along": along,
        "p": p, "t": t, "n": n, "b": b, "fwd": at(route.fwd, place), "c": c, "r": r, "half": half,
        "d": angle * r, "h": (radial - np.abs(r)) * sgn,
    }


def stretch_start(route, extra):
    """Let the zipper run off the top edge, for a jacket or a bag that opens fully."""
    p = np.vstack([route.p[:1] - route.t[:1] * extra, route.p])
    new = Route(p, np.vstack([route.n[:1], route.n]))
    new.half = np.concatenate([route.half[:1], route.half])
    new.curv = np.concatenate([route.curv[:1], route.curv])
    return new


def free_line(p, n, size, width, smooth_rounds=4):
    """Route for a zipper on its own along any line, without a model under it."""
    p, n = resample(np.asarray(p, float), STEPS, np.asarray(n, float))
    p = smooth(p, smooth_rounds)
    route = Route(p, unit(smooth(unit(n), 20)))
    if route.length < 1e-9:
        raise RouteError("That line is too short for a zipper")
    route.half = np.full(len(p), min(size * 3.2, route.length * 0.2) * width)
    route.curv = np.full(len(p), 1.0 / (route.length * 40))
    return route


def carried_normals(p, first):
    """A sideways direction that does not twist along the line."""
    t = unit(np.gradient(p, axis=0))
    n = np.asarray(first, float)
    out = []
    for i in range(len(p)):
        n = n - (n @ t[i]) * t[i]
        if np.linalg.norm(n) < 1e-6:
            n = np.cross(t[i], (0.31, 0.52, 0.79))
        n = n / np.linalg.norm(n)
        out.append(n)
    return np.array(out)
