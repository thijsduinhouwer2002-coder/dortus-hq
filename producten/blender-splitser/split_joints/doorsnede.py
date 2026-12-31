"""Cross-section of a closed mesh with an axis plane, as a grid (numpy, no bpy).

snijlijnen: the line segments where the triangles cross the plane, in 2D (u, v) = the two other axes.
raster: which grid points lie inside the cross-section (even-odd rule along +u).
klaring: per inside point the distance to the nearest point outside (the edge of the cut face).
eilanden: separate pieces of the cut face (4-connected), each gets its own pins and label."""
import numpy as np

def assen(as_):
    """The two axes in the plane, in the order (u, v), so u x v points along +as_."""
    return (as_ + 1) % 3, (as_ + 2) % 3


def snijlijnen(punten, driehoeken, as_, pos):
    """Segments (K x 2 x 2) where the triangles cross the plane coordinate[as_] == pos."""
    v = np.asarray(punten, dtype=np.float64)
    f = np.asarray(driehoeken, dtype=np.int64).reshape(-1, 3)
    if len(f) == 0:
        return np.zeros((0, 2, 2))
    d = v[f, as_] - pos  # (M, 3)
    d = np.where(np.abs(d) < 1e-9, 1e-9, d)  # a point on the plane counts as just above it
    boven = d > 0
    n = boven.sum(axis=1)
    kruis = (n == 1) | (n == 2)
    f, d, boven = f[kruis], d[kruis], boven[kruis]
    if len(f) == 0:
        return np.zeros((0, 2, 2))
    # the odd vertex out: the one alone on its side
    alleen = np.where((boven.sum(axis=1) == 1)[:, None], boven, ~boven)
    k = np.argmax(alleen, axis=1)
    rij = np.arange(len(f))
    a = f[rij, k]
    b = f[rij, (k + 1) % 3]
    c = f[rij, (k + 2) % 3]
    da, db, dc = d[rij, k], d[rij, (k + 1) % 3], d[rij, (k + 2) % 3]
    u, w = assen(as_)
    pa, pb, pc = v[a][:, [u, w]], v[b][:, [u, w]], v[c][:, [u, w]]
    t1 = (da / (da - db))[:, None]
    t2 = (da / (da - dc))[:, None]
    p1 = pa + (pb - pa) * t1
    p2 = pa + (pc - pa) * t2
    return np.stack([p1, p2], axis=1)


def raster(segmenten, rect, h):
    """Grid over rect (umin, vmin, umax, vmax) with step h. Returns (us, vs, binnen[nv, nu])."""
    umin, vmin, umax, vmax = rect
    nu = max(1, int(np.floor((umax - umin) / h)))
    nv = max(1, int(np.floor((vmax - vmin) / h)))
    us = umin + (np.arange(nu) + 0.5) * (umax - umin) / nu
    vs = vmin + (np.arange(nv) + 0.5) * (vmax - vmin) / nv
    binnen = np.zeros((nv, nu), dtype=bool)
    if len(segmenten) == 0:
        return us, vs, binnen
    s = np.asarray(segmenten)
    u0, v0, u1, v1 = s[:, 0, 0], s[:, 0, 1], s[:, 1, 0], s[:, 1, 1]
    vlo, vhi = np.minimum(v0, v1), np.maximum(v0, v1)
    for j, vv in enumerate(vs):
        m = (vlo <= vv) & (vv < vhi)
        if not m.any():
            continue
        t = (vv - v0[m]) / (v1[m] - v0[m])
        uk = np.sort(u0[m] + (u1[m] - u0[m]) * t)
        rechts = len(uk) - np.searchsorted(uk, us, side="right")
        binnen[j] = (rechts % 2) == 1
    return us, vs, binnen


def klaring(us, vs, binnen):
    """Distance (mm) from each inside grid point to the nearest outside grid point, minus half a step.
    Outside the grid counts as outside. 0 for points outside. First per column, then per row over the columns
    (exact, and about five times faster than comparing with every point of the edge)."""
    nv, nu = binnen.shape
    hu = (us[1] - us[0]) if nu > 1 else 1.0
    hv = (vs[1] - vs[0]) if nv > 1 else 1.0
    pad = np.zeros((nv + 2, nu + 2), dtype=bool)
    pad[1:-1, 1:-1] = binnen
    rij = np.arange(nv + 2)[:, None]
    boven = np.maximum.accumulate(np.where(pad, 0, rij), axis=0)             # nearest outside row at or above
    onder = np.minimum.accumulate(np.where(pad, nv + 1, rij)[::-1], axis=0)[::-1]
    g2 = (np.minimum(rij - boven, onder - rij) * hv) ** 2
    kol = np.arange(nu + 2)
    d2 = ((kol[:, None] - kol[None, :]) * hu) ** 2
    uit = np.zeros((nv, nu))
    for i in np.nonzero(binnen.any(axis=1))[0]:
        j = np.nonzero(binnen[i])[0]
        uit[i, j] = np.sqrt((d2[j + 1] + g2[i + 1][None, :]).min(axis=1))
    uit[binnen] = np.maximum(uit[binnen] - 0.5 * max(hu, hv), 0.0)
    return uit


def klaring_1121(us, vs, binnen):
    """The same distances, with the last digits of 1.1.21. Those differ from klaring, and decide
    between two equally good spots for a number. For models that must come out exactly as in 1.1.21 (huid.py)."""
    nv, nu = binnen.shape
    hu = (us[1] - us[0]) if nu > 1 else 1.0
    hv = (vs[1] - vs[0]) if nv > 1 else 1.0
    pad = np.zeros((nv + 2, nu + 2), dtype=bool)
    pad[1:-1, 1:-1] = binnen
    buur = np.zeros_like(pad)
    buur[1:, :] |= pad[:-1, :]
    buur[:-1, :] |= pad[1:, :]
    buur[:, 1:] |= pad[:, :-1]
    buur[:, :-1] |= pad[:, 1:]
    ri, rj = np.nonzero(buur & ~pad)  # outside points next to an inside point
    uit = np.zeros((nv, nu))
    if not binnen.any() or len(ri) == 0:
        return uit
    # du2 + dv2 is smallest where dv2 is smallest within one column, also in the last digit, so one distance per column
    # is enough. That gives exactly the numbers of 1.1.21, without comparing with every point of the edge.
    volgorde = np.argsort(rj, kind="stable")
    ri, rj = ri[volgorde], rj[volgorde]
    kol, begin = np.unique(rj, return_index=True)
    rijen = np.nonzero(binnen.any(axis=1))[0]
    dv = vs[rijen][:, None] - (vs[0] + (ri - 1) * hv)[None, :]
    dv2 = np.minimum.reduceat(dv * dv, begin, axis=1)
    du = us[:, None] - (us[0] + (kol - 1) * hu)[None, :]
    du2 = du * du
    for k, i in enumerate(rijen):
        j = np.nonzero(binnen[i])[0]
        uit[i, j] = np.maximum(np.sqrt((du2[j] + dv2[k]).min(axis=1)) - 0.5 * max(hu, hv), 0.0)
    return uit


def samen(n, a, b):
    """Component label per node (the lowest node number in it) for the links a-b."""
    lab = np.arange(n)
    while len(a):
        la, lb = lab[a], lab[b]
        anders = la != lb
        if not anders.any():
            break
        a, b, la, lb = a[anders], b[anders], la[anders], lb[anders]
        np.minimum.at(lab, np.maximum(la, lb), np.minimum(la, lb))
        while True:
            nieuw = lab[lab]
            if np.array_equal(nieuw, lab):
                break
            lab = nieuw
    return lab


def eilanden(binnen):
    """Label (nv, nu) int array: 0 outside, 1..n per separate piece of the cut face. Returns (labels, n)."""
    nr = np.arange(binnen.size).reshape(binnen.shape)
    naast, onder = binnen[:, :-1] & binnen[:, 1:], binnen[:-1] & binnen[1:]
    a = np.concatenate([nr[:, :-1][naast], nr[:-1][onder]])
    b = np.concatenate([nr[:, 1:][naast], nr[1:][onder]])
    lab = np.zeros(binnen.shape, dtype=np.int32)
    eerste, wie = np.unique(samen(binnen.size, a, b)[binnen.ravel()], return_inverse=True)
    lab[binnen] = wie.reshape(-1) + 1
    return lab, len(eerste)
