"""Click Bind: botten zoeken (vervormend, handen, links en rechts)."""
import numpy as np
from mathutils import Vector


def _vervormend(arm):
    return [b.name for b in arm.data.bones if b.use_deform]


def wild(arm):
    return _wild_data(arm.data)


def _wild_data(data):
    """Rig met botten die veel langer zijn dan het figuur (Mixamo-glTF met de standaardimport van Blender: alle
    botten 10 tot 28 m recht omhoog bij een figuur van 1,8 m). Dan zegt de staart niets over de richting."""
    bs = [b for b in data.bones if b.use_deform] or list(data.bones)
    if len(bs) < 3:
        return False
    span = max(max(b.head_local[i] for b in bs) - min(b.head_local[i] for b in bs) for i in range(3))
    lengtes = sorted((b.tail_local - b.head_local).length for b in bs)
    return span > 0 and lengtes[len(lengtes) // 2] > 0.25 * span


def staart(b, wild_=None):
    """De staart zoals het figuur hem bedoelt, in armature-ruimte. Gewoon de staart, behalve bij een wilde rig:
    dan de kop van het kind dat de lijn van ouder naar bot het best voortzet (bovenarm: onderarm; borst: nek),
    of zonder kind een half ouderstuk verder."""
    if wild_ is None:
        wild_ = _wild_data(b.id_data)
    if not wild_:
        return b.tail_local
    richting = (b.head_local - b.parent.head_local) if b.parent else Vector((0, 0, 1))
    if richting.length < 1e-9:
        richting = Vector((0, 0, 1))
    richting = richting.normalized()
    kids = [c for c in b.children if (c.head_local - b.head_local).length > 1e-6]
    if kids:
        c = max(kids, key=lambda c: (c.head_local - b.head_local).normalized().dot(richting))
        return c.head_local.copy()
    if b.parent is not None and (b.head_local - b.parent.head_local).length > 1e-6:
        return b.head_local + 0.5 * (b.head_local - b.parent.head_local)
    return b.head_local + Vector((0, 0, 0.05))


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
            zs = [(mw @ p).z for x in arm.data.bones for p in (x.head_local, staart(x))]
            if lengte < 0.2 * (max(zs) - min(zs)):
                uit.append(b)
    return uit


def _hand_bol(arm, hand):
    mw = arm.matrix_world
    pts = [mw @ hand.head_local] + [mw @ staart(c) for c in hand.children_recursive] + [mw @ staart(hand)]
    c = sum(pts, Vector()) / len(pts)
    r = max((p - c).length for p in pts) * 1.15
    return c, r


def _kanten(arm, botten):
    """Per bot: +1 links (x > midden), -1 rechts, 0 midden, in armature-ruimte. En de marge."""
    bs = arm.data.bones
    xs = [x for b in bs for x in (b.head_local.x, staart(b).x)]
    zs = [z for b in bs for z in (b.head_local.z, staart(b).z)]
    mid = 0.5 * (min(xs) + max(xs))
    marge = 0.01 * max(max(zs) - min(zs), max(xs) - min(xs))
    kant = np.zeros(len(botten), dtype=np.int8)
    for j, n in enumerate(botten):
        b = bs[n]
        t = staart(b)
        lo, hi = min(b.head_local.x, t.x) - mid, max(b.head_local.x, t.x) - mid
        kant[j] = 1 if lo > marge else (-1 if hi < -marge else 0)
    return kant, mid, marge
