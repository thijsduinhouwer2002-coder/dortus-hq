"""Click Bind: botten zoeken (vervormend, handen, links en rechts)."""
import numpy as np
from mathutils import Vector


def _vervormend(arm):
    return [b.name for b in arm.data.bones if b.use_deform]


def handen(arm):
    """Hand-botten: vervormende botten met minstens 3 kinderen die zelf een keten zijn (vingers)."""
    uit = []
    kant, _, _ = _kanten(arm, [b.name for b in arm.data.bones])
    zij = {b.name for b, k in zip(arm.data.bones, kant) if k}
    for b in arm.data.bones:
        if b.name not in zij:  # het hoofd heeft ook ketens (haar, ogen), maar zit in het midden
            continue
        ketens = [c for c in b.children if c.children]
        if len(ketens) >= 3 and not any(h in uit for h in b.parent_recursive):
            # niet de heup (benen, staart) of de borst (armen, nek): vingers zijn kort t.o.v. de rig
            # in wereldruimte: een rig met lokale Y omhoog en 90 graden op het object (Mixamo) telt hetzelfde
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


def _kanten(arm, botten):
    """Per bot: +1 links (x > midden), -1 rechts, 0 midden, in armature-ruimte. En de marge."""
    bs = arm.data.bones
    xs = [x for b in bs for x in (b.head_local.x, b.tail_local.x)]
    zs = [z for b in bs for z in (b.head_local.z, b.tail_local.z)]
    mid = 0.5 * (min(xs) + max(xs))
    marge = 0.01 * max(max(zs) - min(zs), max(xs) - min(xs))
    kant = np.zeros(len(botten), dtype=np.int8)
    for j, n in enumerate(botten):
        b = bs[n]
        lo, hi = min(b.head_local.x, b.tail_local.x) - mid, max(b.head_local.x, b.tail_local.x) - mid
        kant[j] = 1 if lo > marge else (-1 if hi < -marge else 0)
    return kant, mid, marge
