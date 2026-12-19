"""Koppel de echte ridderproef aan een nagebootste operator, zonder HP of Blender.
https://docs.python.org/3/library/unittest.mock.html#patch-dict
"""
from contextlib import redirect_stdout
from io import StringIO
import json
import os
from pathlib import Path
import sys
from types import SimpleNamespace as S
from unittest.mock import patch

from schouderlog import start


def toets(script):
    module = "bl_ext.user_default.click_joints.betaald."
    verwacht = []

    def melding(tekst, naam, mm, kogels, oorzaak):
        return "elleboog" if oorzaak and not kogels else None

    rig = S(dicht_bij_buur=melding)

    def operator():
        lengte = 37.0
        plekken = {"Left elbow": (65, 1, 176), "Right elbow": (-65, 1, 176)}
        for kant in ("Left", "Right"):
            naam = kant + " shoulder"
            for kogels in ([], [object()]):
                for oorzaak in (kant + " elbow", None):
                    punten = [plekken[oorzaak]] if oorzaak else []
                    args = ("afstand", naam, lengte, kogels, oorzaak)
                    antwoord = rig.dicht_bij_buur(*args)
                    if antwoord != melding(*args):
                        raise ValueError("Log verandert de melding")
                    verwacht.append(dict(naam=naam, kogels=len(kogels), oorzaak=oorzaak,
                                         specifiek=antwoord is not None, grens=lengte,
                                         scharnieren=punten, rig=plekken))
        return {"FINISHED"}

    modules = {
        "bpy": S(context=S(scene=S(click_joints=S(), objects=[])),
                 ops=S(click_joints=S(figuur_uit_rig=operator))),
        "figuur_laden": S(laad=lambda *a, **kw: (None, S(name="Test")),
                          actief=lambda o: None, log=lambda tekst: None),
        module + "rig": rig,
        module + "figuur": S(figuur_gewrichten=lambda *a: []),
    }
    log = StringIO()
    args = ["blender", "--", "test.zip", "Knight0.blend", "240", "Sword,Shield"]
    with patch.dict(sys.modules, modules), patch.object(sys, "argv", args), \
            patch.object(sys, "path", sys.path.copy()), patch.dict(os.environ, clear=True), \
            redirect_stdout(log):
        start(script)
    prefix = "[cj-b2a] "
    regels = [json.loads(r[len(prefix):]) for r in log.getvalue().splitlines() if r.startswith(prefix)]
    if len(regels) != 8 or regels != json.loads(json.dumps(verwacht)):
        raise ValueError("Ontbrekende of afwijkende schoudergegevens")
    print("OK: schouderlog met acht gesimuleerde meldingen")


if __name__ == "__main__":
    toets(Path(__file__).resolve().parents[4] / "commercie/filmpjes/studio/proef_figuur.py")
