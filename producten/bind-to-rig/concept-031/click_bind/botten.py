"""Click Bind: find bones (deforming, hands, left and right)."""
import numpy as np
from mathutils import Vector


def _vervormend(arm):
    return [b.name for b in arm.data.bones if b.use_deform]


def handen(arm):
    """Hand bones: deforming bones with at least 3 children that are chains themselves (fingers)."""
    uit = []
    kant, _, _ = _kanten(arm, [b.name for b in arm.data.bones])
    zij = {b.name for b, k in zip(arm.data.bones, kant) if k}
    for b in arm.data.bones:
        if b.name not in zij:  # the head can have chains too (hair, eyes), but sits in the middle
            continue
        ketens = [c for c in b.children if c.children]
        if len(ketens) >= 3 and not any(h in uit for h in b.parent_recursive):
            # skip hips (legs, tail) and chest (arms, neck): fingers are short compared to the rig.
            # measured in world space, so a rotated armature object gives the same result
            mw = arm.matrix_world
            lengte = max((mw @ c.head_local - mw @ b.head_local).length for c in b.children_recursive)
            zs = [(mw @ p).z for x in arm.data.bones for p in (x.head_local, x.tail_local)]
            if lengte < 0.2 * (max(zs) - min(zs)):
                uit.append(b)
    return uit


def _hand_bol(arm, hand):
    mw = arm.matrix_world
    pts = [mw @ hand.head_local] + [mw @ c.tail_local for c in hand.children_recursive] + [mw @ hand.tail_local]
    c = sum(pts, Vector()) / len(pts)
    r = max((p - c).length for p in pts) * 1.15
    return c, r


def _midden(bs, maat):
    """The x around which most bones have a mirrored twin. A sword or prop bone on one side does not move it. None if the
    rig has too few pairs."""
    bs = [b for b in bs if b.use_deform] if len(bs) > 1500 else list(bs)
    K = np.array([b.head_local[:] for b in bs])
    diep = np.array([len(b.parent_recursive) for b in bs])  # twins hang equally deep in the rig, so an arm has none in itself
    tol = 0.01 * maat
    x, rest = K[:, 0], K[:, 1:]
    mids = []
    for i in range(len(K)):  # pairs at the same depth and height, clearly apart
        j = np.flatnonzero((np.abs(rest[i + 1:] - rest[i]) < tol).all(axis=1) & (np.abs(x[i + 1:] - x[i]) > 4 * tol)
                           & (diep[i + 1:] == diep[i])) + i + 1
        mids.append((x[i] + x[j]) / 2)
    mids = np.concatenate(mids) if mids else np.zeros(0)
    if len(mids) < 3:
        return None
    mids.sort()
    tel = np.searchsorted(mids, mids + tol) - np.arange(len(mids))
    i = int(tel.argmax())
    return float(np.median(mids[i:i + tel[i]])) if tel[i] >= 3 else None


def _kanten(arm, botten):
    """Per bone: +1 left (x > middle), -1 right, 0 middle, in armature space. Also the middle and the margin."""
    bs = arm.data.bones
    xs = [x for b in bs if b.use_deform for x in (b.head_local.x, b.tail_local.x)]
    xs = xs or [x for b in bs for x in (b.head_local.x, b.tail_local.x)]
    zs = [z for b in bs for z in (b.head_local.z, b.tail_local.z)]
    mid = _midden(bs, max(max(zs) - min(zs), max(xs) - min(xs)))
    if mid is None:
        mid = 0.5 * (min(xs) + max(xs))
    marge = 0.01 * max(max(zs) - min(zs), max(xs) - min(xs))
    kant = np.zeros(len(botten), dtype=np.int8)
    for j, n in enumerate(botten):
        b = bs[n]
        lo, hi = min(b.head_local.x, b.tail_local.x) - mid, max(b.head_local.x, b.tail_local.x) - mid
        kant[j] = 1 if lo > marge else (-1 if hi < -marge else 0)
    return kant, mid, marge
