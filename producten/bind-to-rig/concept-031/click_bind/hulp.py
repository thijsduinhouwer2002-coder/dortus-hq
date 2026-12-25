"""Click Bind: helper bones. Control bones with Deform on (IK targets, weapon sockets, a root on the floor) pull on
the skin during heat weighting, so they are left out. The panel lists them and lets you turn them back on."""
import re

import numpy as np

STUUR = re.compile(r"(?i:(^|[^a-z])(ik|ctrl|control|pole|target|mch)([^a-z]|$))|[a-z]IK|(?i:pole.?target)")
HOUDER = re.compile(r"(?i:^(?!.*eye).*(socket|slot|weapon|attach|holder))|(?i:(^|[^a-z])props?([^a-z]|$))|[a-z]Prop(?![a-z])")
VLOER = 0.1     # a parentless bone that starts in the lowest 10% of the rig counts as a root on the floor
BOVEN = 0.25    # ... if the body starts at least this share of the height above it, and other bones reach the floor (feet)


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
        elif b.parent is None and b.children and kop[2] < zlo + VLOER * h and \
                _staat_los(b, mw, kop[2], zlo, h):
            uit[b.name] = "root on the floor"
    if len(uit) >= len(vervormend) - 1:  # never skip (almost) everything
        return {}
    return uit


def _staat_los(b, mw, z, zlo, h):
    """Does the body hang above this bone and stand on its own feet? The first bone of a tentacle, a plant, a snake or a
    character that lies down carries skin itself."""
    kids = [c for c in b.children_recursive if c.use_deform]
    eerste = [c for c in kids if not any(p in kids for p in c.parent_recursive)]
    if not eerste or max((mw @ c.head_local).z for c in eerste) < z + BOVEN * h:
        return False
    return sum(min((mw @ c.head_local).z, (mw @ c.tail_local).z) < zlo + 2 * VLOER * h for c in kids) >= 2


def overslaan(arm):
    """Bones left out when binding: the list in the panel if it is filled, otherwise the default rules."""
    lijst = getattr(arm.data, "click_bind_hulp", None)
    if lijst is not None and len(lijst):
        return {i.name for i in lijst if i.skip and i.name in arm.data.bones and arm.data.bones[i.name].use_deform}
    return set(standaard(arm))


def houders(arm, namen):
    """The socket bones among namen: a prop may hang on them."""
    return {n for n in namen if HOUDER.search(n) and not STUUR.search(n) and not arm.data.bones[n].children}
