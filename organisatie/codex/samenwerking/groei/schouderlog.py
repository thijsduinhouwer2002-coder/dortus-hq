"""Diagnose van de bestaande ridderB2a-proef. Alleen naar het lokale serielog.
https://docs.python.org/3/library/sys.html#sys._getframe
"""
import json
from pathlib import Path
import sys


def volg(rig):
    origineel = rig.dicht_bij_buur

    def met_log(melding, naam, bot_mm, andere_kogels, oorzaak):
        resultaat = origineel(melding, naam, bot_mm, andere_kogels, oorzaak)
        if naam in ("Left shoulder", "Right shoulder"):
            # De geverifieerde B2a-bron berekent deze drie waarden direct vóór de aanroep.
            lokaal = sys._getframe(1).f_locals
            bewijs = dict(naam=naam, kogels=len(andere_kogels), oorzaak=oorzaak,
                          specifiek=resultaat is not None, grens=lokaal["lengte"],
                          scharnieren=lokaal["punten"], rig=lokaal["plekken"])
            print("[cj-b2a] " + json.dumps(bewijs, allow_nan=False), flush=True)
        return resultaat

    rig.dicht_bij_buur = met_log


def start(pad):
    bron = pad.read_text(encoding="utf-8-sig")
    marker = "try:\n    r = bpy.ops.click_joints.figuur_uit_rig()"
    if bron.count(marker) != 1:
        raise ValueError("Onbekend startpunt ridderproef")
    # Installeer na het laden van de ZIP en vóór de operator. Bron en ZIP blijven intact.
    extra = 'volg(importlib.import_module("bl_ext.user_default.click_joints.betaald.rig"))\n'
    code = compile(bron.replace(marker, extra + marker), str(pad), "exec")
    exec(code, {"__name__": "__main__", "__file__": str(pad), "volg": volg})


if __name__ == "__main__":
    start(Path("commercie/filmpjes/studio/proef_figuur.py").resolve())
