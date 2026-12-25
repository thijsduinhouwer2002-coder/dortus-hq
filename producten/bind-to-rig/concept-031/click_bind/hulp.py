"""Click Bind: helper bones. Control bones with Deform on (IK targets, weapon sockets, a root on the floor) pull on
the skin during heat weighting, so they are left out. The panel lists them and lets you turn them back on."""
import re

import numpy as np

STUUR = re.compile(r"(?i:(^|[^a-z])(ik|ctrl|control|pole|target|mch)([^a-z]|$))|[a-z]IK|(?i:pole.?target)")
HOUDER = re.compile(r"(?i:^(?!.*eye).*(socket|slot|weapon|attach|holder))|(?i:(^|[^a-z])props?([^a-z]|$))|[a-z]Prop(?![a-z])")
VLOER = 0.1     # a parentless bone that starts in the lowest 10% of the rig counts as a root on the floor
BOVEN = 0.15    # ... if the body starts at least this share of the height above it, and other bones reach the floor (feet)


def standaard(arm):
    """{bone name: reason} for deforming bones that probably should not carry skin."""
    mw = arm.matrix_world
    vervormend = [b for b in arm.data.bones if b.use_deform]
    if len(vervormend) < 3:
        return {}
    zs = [(mw @ p).z for b in vervormend for p in (b.head_local, b.tail_local)]
    zlo, h = min(zs), max(max(zs) - min(zs), 1e-6)
    uit = {}
    for b in vervormend:
        kop = np.array((mw @ b.head_local)[:])
        if STUUR.search(b.name):
            uit[b.name] = "control name"
        elif HOUDER.search(b.name) and not b.children:
            uit[b.name] = "socket"
        elif b.name not in uit and not any(p.use_deform for p in b.parent_recursive) and kop[2] < zlo + VLOER * h:
            uit.update((n, "root on the floor") for n in _vloerbotten(b, mw, zlo, h))
    if len(uit) >= len(vervormend) - 1:  # never skip (almost) everything
        return {}
    return uit


def _vloerbotten(b, mw, zlo, h):
    """The bones on the floor from b up to the first one the body hangs above, such as Root > Global > Position > Hips.
    Empty if the body does not stand on its own feet: the first bone of a tentacle, a plant, a snake or a character that
    lies down carries skin itself."""
    pad, bot = [], b
    while True:
        pad.append(bot.name)
        kids = [c for c in bot.children_recursive if c.use_deform]
        eerste = [c for c in kids if not any(p in kids for p in c.parent_recursive)]
        if not eerste:
            return []
        grens = (mw @ bot.head_local).z + BOVEN * h
        if max((mw @ c.head_local).z for c in eerste) >= grens:
            break
        laag = [c for c in eerste if (mw @ c.head_local).z < zlo + VLOER * h]
        if not laag:
            if max((mw @ c.tail_local).z for c in eerste) < grens:
                return []
            break  # hips drawn as one long bone from just above the floor
        bot = max(laag, key=lambda c: len(c.children_recursive))
    voeten = sum(min((mw @ c.head_local).z, (mw @ c.tail_local).z) < zlo + 2 * VLOER * h for c in kids)
    return pad if voeten >= 2 else []


def overslaan(arm):
    """Bones left out when binding: the list in the panel if it is filled, otherwise the default rules."""
    lijst = getattr(arm.data, "click_bind_hulp", None)
    if lijst is not None and len(lijst):
        return {i.name for i in lijst if i.skip and i.name in arm.data.bones and arm.data.bones[i.name].use_deform}
    return set(standaard(arm))


def houders(arm, namen):
    """The socket bones among namen: a prop may hang on them."""
    return {n for n in namen if HOUDER.search(n) and not STUUR.search(n) and not arm.data.bones[n].children}
