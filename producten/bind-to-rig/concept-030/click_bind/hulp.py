"""Click Bind: helper bones. Control bones with Deform on (IK targets, weapon sockets, a root on the floor) pull on
the skin during heat weighting, so they are left out. The panel lists them and lets you turn them back on."""
import re

import numpy as np

STUUR = re.compile(r"(?i:(^|[^a-z])(ik|ctrl|control|pole|target|mch)([^a-z]|$))|[a-z]IK|(?i:pole.?target)")
HOUDER = re.compile(r"(?i)(socket|slot|prop|weapon|attach|holder)")
VLOER = 0.1     # a parentless bone that starts in the lowest 10% of the rig counts as a root on the floor

VLOERBOT = "root on the floor"


def standaard(arm):
    """{bone name: reason} for deforming bones that probably should not carry skin."""
    mw = arm.matrix_world
    vervormend = [b for b in arm.data.bones if b.use_deform]
    if len(vervormend) < 3:
        return {}
    zs = [(mw @ p).z for b in vervormend for p in (b.head_local, b.tail_local)]
    zlo, h = min(zs), max(max(zs) - min(zs), 1e-6)
    uit = {}
    for b in sorted(vervormend, key=lambda b: len(b.parent_recursive)):
        kop = np.array((mw @ b.head_local)[:])
        if STUUR.search(b.name):
            uit[b.name] = "control name"
        elif HOUDER.search(b.name) and not b.children:
            uit[b.name] = "socket"
        elif b.children and kop[2] < zlo + VLOER * h and (
                b.parent is None and any(c.use_deform for c in b.children_recursive) or
                # a root under a root: it must carry most of the rig, a foot with a toe does not count
                b.parent is not None and uit.get(b.parent.name) == VLOERBOT and
                2 * sum(c.use_deform for c in b.children_recursive) > len(vervormend)):
            uit[b.name] = VLOERBOT

    # an IK target hangs from the root and sits exactly on a joint of the real chain (the wrist, the ankle)
    def los(b):
        return not b.children and (b.parent is None or b.parent.name in uit)
    ketens = [np.array((mw @ b.head_local)[:]) for b in vervormend if b.name not in uit and not los(b)]
    for b in vervormend:
        if b.name not in uit and los(b) and ketens and \
                np.linalg.norm(np.array(ketens) - np.array((mw @ b.head_local)[:]), axis=1).min() < 1e-4 * h:
            uit[b.name] = "target on a joint"
    if len(uit) >= len(vervormend) - 1:  # never skip (almost) everything
        return {}
    return uit


def overslaan(arm):
    """Bones left out when binding: the list in the panel if it is filled, otherwise the default rules."""
    lijst = getattr(arm.data, "click_bind_hulp", None)
    if lijst is not None and len(lijst):
        return {i.name for i in lijst if i.skip and i.name in arm.data.bones and arm.data.bones[i.name].use_deform}
    return set(standaard(arm))
