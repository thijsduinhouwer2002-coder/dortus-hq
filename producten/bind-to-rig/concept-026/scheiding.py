"""E47: bewaakt dat Click Bind niet kiest in de houding waarin wij meten. Gebruikt door meet_026.py en test_drie.py."""
import math
import os
import sys

import numpy as np

HIER = os.path.dirname(os.path.abspath(__file__))
M27 = os.path.abspath(os.path.join(HIER, "..", "..", "..", "organisatie", "codex", "team", "rollen-2112", "m27-bindmeting-2312"))
MINSTENS = 25.0  # graden


def _maat():
    if M27 not in sys.path:
        sys.path.append(M27)
    import maat
    return maat


def graden(arm, botten, hoogte, fig, drie):
    """{keuzehouding / meetbot: graden verschil tussen de stand van dat bot in de keuzehouding en in de meethouding}."""
    from click_bind import posecontrole, skelet
    M_arm, arm = arm, skelet.beweegt_als(arm)  # de meethouding op het echte skelet, de keuzehouding zoals drie.py hem ziet
    mw = arm.matrix_world
    alle = list(M_arm.data.bones)
    kop = {b.name: np.array((mw @ b.head_local)[:]) for b in alle}
    staart = {b.name: np.array((mw @ b.tail_local)[:]) for b in alle}
    M = _maat().houding(kop, staart, {b.name: b.parent.name if b.parent else None for b in alle}, fig)
    meet, uit = [fig[k] for k in ("bovenarm", "dij", "knie")], {}
    for naam, eigen, _moet in drie.houdingen(arm, botten, hoogte):
        for bot, K in zip(meet, posecontrole._bot_matrices(arm, meet, eigen)):
            c = (np.trace(M[bot][:3, :3].T @ K[:3, :3]) - 1) / 2
            uit[f"{naam} / {bot}"] = round(math.degrees(math.acos(max(-1.0, min(1.0, c)))), 1)
    return uit
