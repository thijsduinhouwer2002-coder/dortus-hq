"""Click Bind: hulpbotten. Besturingsbotten met Deform aan (IK-doelen, wapenslots, een wortel op de vloer) trekken
bij heat weighting aan de huid. Codex (organisatie/codex/click-bind/hulpbotten.md) zag de grootste rek bij KayKit
van 11-17% naar 2-4% gaan door ze alleen al over te slaan. Deze botten doen niet mee aan het binden; de koper ziet
ze in het paneel en kan ze weer aanvinken."""
import re

import numpy as np

STUUR = re.compile(r"(?i:(^|[^a-z])(ik|ctrl|control|pole|target|mch)([^a-z]|$))|[a-z]IK|(?i:pole.?target)")
HOUDER = re.compile(r"(?i)(socket|slot|prop|weapon|attach|holder)")
VLOER = 0.1     # een wortelbot met kinderen dat in de onderste 10% van de rig begint: wortel op de vloer
VLOERKETEN = False  # M22-PROEF: ook de botten op de vloer onder die wortel (VRoid: Root > Global > Position)


def standaard(arm):
    """{botnaam: reden} voor vervormende botten die waarschijnlijk geen huid horen te dragen."""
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
                any(c.use_deform for c in b.children_recursive):
            uit[b.name] = "root on the floor"
    if VLOERKETEN:
        for w in [b for b in vervormend if uit.get(b.name) == "root on the floor"]:
            while w is not None:
                # alleen een bot dat meer dan de helft van de rig draagt: een voet die aan de wortel hangt blijft
                w = next((c for c in w.children if c.use_deform and c.name not in uit
                          and (mw @ c.head_local).z < zlo + VLOER * h
                          and sum(k.use_deform for k in c.children_recursive) > len(vervormend) / 2), None)
                if w is not None:
                    uit[w.name] = "root on the floor"
    if len(uit) >= len(vervormend) - 1:  # nooit (bijna) alles overslaan
        return {}
    return uit


def overslaan(arm):
    """De botten die bij het binden niet meedoen: de lijst in het paneel als de koper die heeft gevuld, anders de
    standaardregels."""
    lijst = getattr(arm.data, "click_bind_hulp", None)
    if lijst is not None and len(lijst):
        return {i.name for i in lijst if i.skip and i.name in arm.data.bones and arm.data.bones[i.name].use_deform}
    return set(standaard(arm))
