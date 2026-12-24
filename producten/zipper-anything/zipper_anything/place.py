# SPDX-License-Identifier: GPL-3.0-or-later
"""Automatic place for the zipper: the biggest calm piece of skin you can see from one side.

From every side a coarse depth picture is made. Edges, creases, gaps and loose parts such as buttons
become obstacles, and a line is worth more when it is long and stays far away from all of them.
"""

import math

import numpy as np
from mathutils import Vector

from . import route as rt

CELLS = 84           # cells of a depth picture along its longest side
# azimuth in degrees from the front, and how much that side counts
SIDES = ((0, 1.0), (45, 0.62), (-45, 0.62), (90, 0.66), (-90, 0.64), (135, 0.4), (-135, 0.4), (180, 0.45))
TOP = 0.42
ANGLES = ((0, 1.0), (15, 0.9), (-15, 0.9), (32, 0.78), (-32, 0.78), (50, 0.72), (-50, 0.72), (70, 0.82), (-70, 0.82),
          (90, 0.92))
NAMED = {"FRONT": 0, "RIGHT": 90, "BACK": 180, "LEFT": -90, "SIDE": 90}
ENOUGH = 0.004       # a line that is worth less is not good enough
CLEAN = 0.93         # a line over creases counts this much


def directions(view, first):
    """(direction to look in, right, up, worth) per side."""
    start = NAMED.get(first, 0)
    if view == "AUTO":
        todo = [(start + a, w) for a, w in SIDES] + [(None, TOP)]
    elif view == "TOP":
        todo = [(None, 1.0)]
    else:
        todo = [(NAMED[view], 1.0)]
    for a, worth in todo:
        if a is None:
            yield np.array((0, 0, -1.0)), np.array((1.0, 0, 0)), np.array((0, 1.0, 0)), worth
        else:
            a = math.radians(a)
            out = np.array((math.sin(a), -math.cos(a), 0.0))
            yield -out, np.array((math.cos(a), math.sin(a), 0.0)), np.array((0, 0, 1.0)), worth


def picture(bvh, corners, look, right, up):
    """Depth, slope towards the viewer and hit or miss, on a grid with a rim of two empty cells."""
    x, y = corners @ right, corners @ up
    cell = max(np.ptp(x), np.ptp(y)) / CELLS
    nx, ny = int(np.ptp(x) / cell) + 5, int(np.ptp(y) / cell) + 5
    x0, y0 = (x.min() + x.max()) / 2 - (nx - 1) / 2 * cell, (y.min() + y.max()) / 2 - (ny - 1) / 2 * cell
    near = float((corners @ look).min()) - cell
    depth, face = np.full((ny, nx), np.nan), np.zeros((ny, nx))
    way, cast = Vector(look), bvh.ray_cast
    row = (x0 + np.arange(nx) * cell)[:, None] * right + look * near
    for j in range(ny):
        for i, o in enumerate((row + up * (y0 + j * cell)).tolist()):
            _hit, normal, _i, dist = cast(o, way)
            if dist is not None:
                depth[j, i], face[j, i] = dist, abs(normal.dot(way))
    return depth, face, cell, x0, y0, near


def clearance(bad):
    """Distance in cells to the nearest obstacle."""
    far = np.where(bad, 0.0, 1e6)
    far = np.pad(far, 1, constant_values=0.0)
    for _ in range(max(far.shape) // 2 + 2):
        old = far.copy()
        for d, (a, b) in ((1.0, (0, 1)), (1.0, (1, 0)), (1.4142, (1, 1)), (1.4142, (1, -1)), (2.2361, (1, 2)),
                          (2.2361, (2, 1)), (2.2361, (1, -2)), (2.2361, (2, -1))):
            for s in (1, -1):
                np.minimum(far, np.roll(far, (s * a, s * b), (0, 1)) + d, out=far)
        if (far == old).all():
            break
    return far[1:-1, 1:-1]


def obstacles(depth, face, cell):
    """(hard, soft): holes and leaps in depth, and also creases and faces seen from aside."""
    hit = np.isfinite(depth)
    z = np.where(hit, depth, 1e9)
    leap, crease = np.zeros(z.shape), np.zeros(z.shape)
    for axis in (0, 1):
        a, b = np.roll(z, 1, axis), np.roll(z, -1, axis)
        bend = np.abs(a - 2 * z + b) / cell
        leap = np.maximum(leap, bend)
        crease = np.maximum(crease, bend)
    hard = ~hit | (leap > 2.2) | (face < 0.12)
    return hard, hard | (crease > 1.1) | (face < 0.3)


def lines(far, cell, tall, facing=False, upright=False):
    """Good straight stretches in one picture: (value, middle row and column, direction, from, to, half width)."""
    ny, nx = far.shape
    found = []
    mid = np.array((ny - 1, nx - 1)) / 2
    half = int(np.hypot(ny, nx) / 2)
    t = np.arange(-half, half + 1)
    for angle, worth in ANGLES:
        if facing:                                           # on a front or a back a zipper stands up
            worth *= 1 - 0.32 * abs(angle) / 90
        a = math.radians(angle)
        go = np.array((-math.cos(a), math.sin(a)))       # row, column: 0 goes down
        side = np.array((go[1], -go[0]))
        for off in range(-half, half + 1, 2):
            at = mid + side * off
            rows, cols = np.round(at[0] + go[0] * t).astype(int), np.round(at[1] + go[1] * t).astype(int)
            fine = (rows >= 0) & (rows < ny) & (cols >= 0) & (cols < nx)
            room = np.where(fine, far[np.clip(rows, 0, ny - 1), np.clip(cols, 0, nx - 1)], 0.0)
            most = room.max()
            if most < 1.5:
                continue
            for part in (0.25, 0.4, 0.55, 0.7, 0.85):
                need = most * part
                edge = np.diff(np.concatenate(([0], (room >= need).astype(int), [0])))
                for i, j in zip(np.nonzero(edge == 1)[0], np.nonzero(edge == -1)[0] - 1):
                    long = j - i
                    if long < 8:
                        continue
                    wide = min(0.2 * long, 0.5 * need)
                    middle = at + go * (t[i] + t[j]) / 2 - mid
                    value = long ** 0.65 * (wide * 5) ** 0.35 * worth
                    value *= 1 - 0.35 * abs(middle[1]) / (nx / 2)
                    high = middle[0] / (ny / 2)
                    if tall:                              # belly before face
                        low = (at[0] + min(go[0] * t[i], go[0] * t[j]) - mid[0]) / (ny / 2)
                        value *= max(0.2, 1 - 0.9 * max(0.0, high - 0.1) - 1.6 * max(0.0, -high - 0.06)
                                     - 0.5 * max(0.0, -low - 0.5))
                    elif facing or upright:               # an animal: the body before a leg
                        low = (at[0] + min(go[0] * t[i], go[0] * t[j]) - mid[0]) / (ny / 2)
                        value *= max(0.2, 1 - 0.8 * max(0.0, -high - 0.05) - 0.8 * max(0.0, -low - 0.45))
                    found.append((value * cell, tuple(at), tuple(go), t[i], t[j], need * cell))
    return found


def thin(bvh, route):
    """Part of the line without room behind it, such as a wing, an ear or a sheet."""
    few = 0
    spots = range(20, len(route.p) - 19, 20)
    for i in spots:
        half = float(route.half[i])
        hit = bvh.ray_cast(Vector(route.p[i] - route.n[i] * half * 0.03), Vector(-route.n[i]))
        few += hit[0] is not None and hit[3] < half * 0.5
    return few / len(spots)


def apart(found, count):
    """The best lines that are really different from each other."""
    out = []
    for x in sorted(found, key=lambda x: -x[0]):
        ends = np.array(x[1])[None] + np.array(x[2])[None] * np.array([[x[3]], [x[4]]])
        long = x[4] - x[3]
        if all(max(np.linalg.norm(ends - e, axis=1).max(), np.linalg.norm(ends[::-1] - e, axis=1).max()) > 0.3 * long
               and np.linalg.norm(ends - e, axis=1).max() > 0.3 * long for e in out):
            out.append(ends)
            yield x
        if len(out) >= count:
            break


def wobble(route):
    """How much the line goes in and out, such as over a nose and a neck, in radians. One even bend is fine."""
    fwd = route.fwd[::6]
    turn = (np.diff(fwd, axis=0) * route.n[::6][:-1]).sum(1)
    return float(np.minimum(turn[turn > 0].sum(), -turn[turn < 0].sum())) * 2


def rough(bvh, route):
    """How far the skin beside the line is from a smooth round shape, in half widths: folds, a face, a joint."""
    off = []
    for i in range(12, len(route.p) - 11, 18):
        half = float(route.half[i])
        d = np.linspace(-1.2, 1.2, 9)
        low = []
        for x in d:
            hit = bvh.ray_cast(Vector(route.p[i] + route.b[i] * x * half + route.n[i] * half), Vector(-route.n[i]), half * 3)
            low.append(half - hit[3] if hit[0] is not None else -2 * half)
        low = np.array(low) / half
        off.append(np.abs(low - np.polyval(np.polyfit(d, low, 2), d)).max())
    return float(np.mean(off))


def open_view(bvh, route, diag):
    """Part of the free sight on the line from around it: low between the legs or behind an arm."""
    seen = count = 0
    for i in range(30, len(route.p) - 29, 36):
        n, b, t = route.n[i], route.b[i], route.t[i]
        for way in (n, n + 0.8 * b, n - 0.8 * b, n + 0.8 * t, n - 0.8 * t):
            count += 1
            seen += bvh.ray_cast(Vector(route.p[i] + n * diag * 0.01), Vector(rt.unit(way)), diag)[0] is None
    return seen / count


def best(bvh, lo, hi, view, first, width=1.0, part=None, tell=False):
    """The best line as (points, normals), or None when no place is good enough."""
    size = hi - lo
    diag = float(np.linalg.norm(size))
    corners = np.array([(x, y, z) for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])])
    tall = size[2] > 1.15 * max(size[0], size[1]) * 0.8
    todo = []
    for look, right, up, worth in directions(view, first):
        depth, face, cell, x0, y0, near = picture(bvh, corners, look, right, up)
        hard, soft = obstacles(depth, face, cell)
        for bad, factor in ((soft, 1.0), (hard, CLEAN)):
            got = apart(lines(clearance(bad), cell, tall and up[2] > 0.5, up[2] > 0.5 and abs(look[0]) < 0.9, up[2] > 0.5), 7)
            todo += [(v * worth * factor / diag, at, go, i, j, w, look, right, up, cell, x0, y0, near)
                     for v, at, go, i, j, w in got]
    todo.sort(key=lambda x: -x[0])
    top, most = None, 0.0
    for v, at, go, i, j, _w, look, right, up, cell, x0, y0, near in todo[:60]:
        if v <= most:
            break
        p, n, own = [], [], []
        for t in np.linspace(i, j, 161):
            row, col = at[0] + go[0] * t, at[1] + go[1] * t
            hit = rt.shoot(bvh, right * (x0 + col * cell) + up * (y0 + row * cell) + look * near, look, diag * 3, part)
            if hit is not None:
                p.append(hit[0])
                n.append(hit[1])
                own.append(hit[2] if part is not None else 0)
        if len(p) < 120:
            continue
        p, n = np.array(p), np.array(n)
        try:
            route = rt.finish(bvh, p, n, lo, hi, 0.0, width)
        except rt.RouteError:
            continue
        # the calm line has to stay on the skin that was seen
        off = np.linalg.norm(route.p - rt.resample(p, len(route.p)), axis=1).max()
        v *= (1 - 0.5 * thin(bvh, route)) * (0.2 + 0.8 * open_view(bvh, route, diag)) * (0.6 if off > 0.06 * diag else 1.0)
        wob = wobble(route)
        v *= 1 - 0.72 * min(1.0, max(0.0, wob - 0.25) / 1.4)
        # nobody looks from below
        v *= 1 - min(0.8, 1.3 * max(0.0, -float(route.n[:, 2].mean()) - 0.15))
        v *= min(1.0, route.length / (0.28 * diag)) ** 0.6
        # from one loose part to the next there is a gap or a step
        other = 1 - max(own.count(k) for k in set(own)) / len(own)
        v *= 1.0 if other < 0.02 else 0.5
        v *= 1 - min(0.8, 3.0 * max(0.0, rough(bvh, route) - 0.01))
        # what comes out in the end has to be big enough to see
        v *= min(1.0, float(np.median(route.half)) / max(0.10 * route.length, 1e-12)) ** 0.5
        if tell:
            print("%.3f" % v, look.round(1), "from", round(_w / diag, 3), "long %.2f half %.3f wobble %.2f thin %.2f open %.2f off %.3f other %.2f rough %.2f" % (
                route.length / diag, float(np.median(route.half)) / diag, wob, thin(bvh, route), open_view(bvh, route, diag), off / diag, other, rough(bvh, route)))
        if v > most:
            half = route.half
            if abs(p[-1] - p[0])[2] < 0.5 * np.linalg.norm(p[-1] - p[0]) and half[:80].mean() < 0.7 * half[-80:].mean():
                p, n = p[::-1], n[::-1]                  # a lying zipper opens at its wide end
            top, most = (p, n), v
    return top if most >= ENOUGH else None
