"""Draw cut: the free cut plane from a line drawn on the screen. Pure numpy, tested in e2e/test_logica.py."""
import numpy as np


def vlak_uit_lijn(p1, p2, kijk, punten, marge=1.0, tri=None):
    """Free cut plane from a line drawn on the screen (issue #208, lesson Bool Tool in the lat).
    p1, p2: the ends of the line in 3D, kijk: the view direction, punten: N x 3 points of the piece, all in the
    same space and unit; marge: extra room around the rectangle in that unit.
    The plane holds the line and the view direction. Local X runs along the line (half width a = half the line
    plus marge), local Y along the view (the whole depth of the piece plus marge), local Z is the arrow: it
    points to the side whose part of the piece lies most inside the rectangle, the part that comes off (an arm
    end lies fully inside, the body around it does not); if both lie fully inside, the side that reaches less
    far from the plane. Returns (R 3x3 with columns X Y Z, origin, a, b) or None
    when the line is too short or runs along the view.
    tri: optional M x 3 triangles of punten. With them the depth is not the whole piece but the band of material
    the line lies on (issue #422, as EasySlice Print does): a line over the near leg does not reach through the
    far leg. See band()."""
    p1, p2 = np.asarray(p1, dtype=float), np.asarray(p2, dtype=float)
    k = np.asarray(kijk, dtype=float)
    if np.linalg.norm(k) < 1e-12:
        return None
    k = k / np.linalg.norm(k)
    t = (p2 - p1) - k * float(np.dot(p2 - p1, k))
    lengte = float(np.linalg.norm(t))
    if lengte < 1e-9:
        return None
    e1 = t / lengte
    e2 = k
    n = np.cross(e1, e2)
    o = (p1 + p2) / 2.0
    pts = np.asarray(punten, dtype=float).reshape(-1, 3)
    lok = (pts - o) @ np.column_stack((e1, e2, n))
    y0, y1 = float(lok[:, 1].min()), float(lok[:, 1].max())
    o = o + e2 * (y0 + y1) / 2.0
    lok[:, 1] -= (y0 + y1) / 2.0
    a = lengte / 2.0 + marge
    heel = (-(y1 - y0) / 2.0 - marge, (y1 - y0) / 2.0 + marge)
    banden = {1: heel, -1: heel}
    if tri is not None and len(tri):
        for kant in (1, -1):
            banden[kant] = band(lok, tri, a, kant, marge) or heel

    def deel_binnen(kant):
        lo, hi = banden[kant]
        op = (kant * lok[:, 2] > 0) & (lok[:, 1] >= lo) & (lok[:, 1] <= hi)
        if not op.any():
            return (0.0, 0.0)
        binnen = np.abs(lok[op, 0]) <= a
        return (round(float(binnen.mean()), 6), -float(np.abs(lok[op, 2]).max()))

    kant = -1 if deel_binnen(-1) > deel_binnen(1) else 1
    if kant == -1:
        e1, n = -e1, -n  # turn around Y: the arrow flips, the frame stays right-handed
    lo, hi = banden[kant]
    o = o + e2 * (lo + hi) / 2.0
    return np.column_stack((e1, e2, n)), o, a, (hi - lo) / 2.0


def band(lok, tri, a, kant, marge):
    """Depth range (lo, hi) along the view (local Y) of the material the line lies on, on one side of the plane
    (issue #422). lok: N x 3 points in the frame of the line (X along the line, Y the view, Z the normal),
    tri: M x 3, a: half width, kant: +1 or -1 for the side of the plane, marge: room in the unit of lok.
    The material the line lies on: the triangle crossing the plane inside the width that is nearest to the
    viewer (smallest Y). On the given side, every triangle inside the width gives its depth range; ranges that
    touch or lie closer than marge are one body. The band is the body of that nearest triangle, out to halfway
    into the empty gap before and after it (or marge when nothing lies there), so the sides of the cut box stay
    in empty space and the far leg is left alone. None when no triangle crosses the plane inside the width."""
    tri = np.asarray(tri, dtype=np.int64).reshape(-1, 3)
    t = lok[tri]
    x0, x1 = t[:, :, 0].min(axis=1), t[:, :, 0].max(axis=1)
    z0, z1 = t[:, :, 2].min(axis=1), t[:, :, 2].max(axis=1)
    y0, y1 = t[:, :, 1].min(axis=1), t[:, :, 1].max(axis=1)
    breed = (x1 >= -a) & (x0 <= a)
    door = breed & (z0 <= 0.0) & (z1 >= 0.0)
    if not door.any():
        return None
    voor = float(y0[door].min())
    kant_ = breed & ((kant * t[:, :, 2]) > 0).any(axis=1)
    kant_ |= door
    orde = np.argsort(y0[kant_])
    ys0, ys1 = y0[kant_][orde], y1[kant_][orde]
    lichamen = []  # merged depth ranges, front to back
    for p, q in zip(ys0, ys1):
        if lichamen and p <= lichamen[-1][1] + marge:
            lichamen[-1][1] = max(lichamen[-1][1], q)
        else:
            lichamen.append([float(p), float(q)])
    i = next((k for k, (p, q) in enumerate(lichamen) if p <= voor <= q), None)
    if i is None:
        return None
    p, q = lichamen[i]
    lo = (lichamen[i - 1][1] + p) / 2.0 if i > 0 else p - marge
    hi = (q + lichamen[i + 1][0]) / 2.0 if i + 1 < len(lichamen) else q + marge
    return lo, hi


def herband(punten, tri, R, o, a, marge=1.0):
    """After Flip side on a drawn cut (issue #422): the band for the new arrow side (+Z of R), so the other part
    comes off whole and the box still stays out of what lies behind. Returns (new origin, new b) or None."""
    pts = np.asarray(punten, dtype=float).reshape(-1, 3)
    R = np.asarray(R, dtype=float)
    o = np.asarray(o, dtype=float)
    r = band((pts - o) @ R, tri, a, 1, marge)
    if r is None:
        return None
    lo, hi = r
    return o + R[:, 1] * (lo + hi) / 2.0, (hi - lo) / 2.0


def deel_eraf(punten, tri, R, o, a, b):
    """Which triangles of the piece come off with the free cut (keuring #212 M1: light them up before Cut piece).
    punten N x 3, tri M x 3 indices, (R, o, a, b) the frame of the cut in the same space and unit as punten.
    A triangle comes off when its middle lies on the arrow side (local Z > 0) and inside the rectangle, the same
    rule as the box the cut makes. Returns a bool array of length M."""
    pts = np.asarray(punten, dtype=float).reshape(-1, 3)
    tri = np.asarray(tri, dtype=np.int64).reshape(-1, 3)
    if len(tri) == 0:
        return np.zeros(0, dtype=bool)
    mid = pts[tri].mean(axis=1)
    lok = (mid - np.asarray(o, dtype=float)) @ np.asarray(R, dtype=float)
    return (lok[:, 2] > 0) & (np.abs(lok[:, 0]) <= a) & (np.abs(lok[:, 1]) <= b)


def omdraaien(R):
    """The frame turned half a turn around its local Y (Flip side): the arrow and X flip, Y stays, still
    right-handed. The rectangle stays where it is."""
    R = np.asarray(R, dtype=float)
    return np.column_stack((-R[:, 0], R[:, 1], -R[:, 2]))


def eraf_hoeken(punten, tri, R, o, a, b, mee=None):
    """Corners (K x 3 x 3) of the part that comes off, cut clean at the plane: triangles that cross the plane
    are clipped to the arrow side, so the light ends on the cut line and not in slivers past it.
    mee: optional N x 3 points that get the same clipping (the lifted points that are drawn); default punten."""
    pts = np.asarray(punten, dtype=float).reshape(-1, 3)
    mee = pts if mee is None else np.asarray(mee, dtype=float).reshape(-1, 3)
    tri = np.asarray(tri, dtype=np.int64).reshape(-1, 3)
    if len(tri) == 0:
        return np.zeros((0, 3, 3))
    R = np.asarray(R, dtype=float)
    lok = (pts - np.asarray(o, dtype=float)) @ R
    z = lok[tri][:, :, 2]
    mid = lok[tri].mean(axis=1)
    hoek = mee[tri]
    in_rect = (np.abs(mid[:, 0]) <= a) & (np.abs(mid[:, 1]) <= b)
    heel = in_rect & (z > 0).all(axis=1)
    uit = [hoek[heel]]
    half = in_rect & (z > 0).any(axis=1) & ~(z > 0).all(axis=1)
    stukjes = []
    for h, zz in zip(hoek[half], z[half]):
        poly = []
        for i in range(3):  # Sutherland-Hodgman against z >= 0
            j = (i + 1) % 3
            if zz[i] >= 0:
                poly.append(h[i])
            if (zz[i] >= 0) != (zz[j] >= 0):
                t = zz[i] / (zz[i] - zz[j])
                poly.append(h[i] + (h[j] - h[i]) * t)
        for k in range(1, len(poly) - 1):
            stukjes.append((poly[0], poly[k], poly[k + 1]))
    if stukjes:
        uit.append(np.array(stukjes))
    return np.concatenate(uit, axis=0) if uit else np.zeros((0, 3, 3))
