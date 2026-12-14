"""Click Cuts droombeelden (14 dec 2026): het echte Blender-venster met het tabblad Click Cuts, nu met de helm.

xvfb-run -s "-screen 0 2880x1620x24" blender --gpu-backend opengl <start.blend> --python paneel_helm.py -- \
    <click_cuts.zip> <modelmap SciFiHelmet> <uitmap>
Omgeving: HELMB_BRON=<deze map>; PN_PRINTER (A1MINI); de PN_*-knoppen van ../../cuts-galerij/bron/paneel.py.

Draait ../../cuts-galerij/bron/paneel.py ongewijzigd, alleen het paard is vervangen door de holle helm uit
helmmodel.py (Sci-Fi Helmet, Khronos glTF-Sample-Assets, CC0 1.0). Echte add-on uit de zip van main, echte knop
Split to fit, echte schermafbeelding. Niets aan het paneel is nagemaakt.
"""
import os

_d = os.environ["HELMB_BRON"]
exec(compile(open(os.path.join(_d, "helmmodel.py")).read(), "helmmodel.py", "exec"))  # noqa: S102


def laad_helm_pn():
    ob, dims, info = maak_helm(MODEL)  # noqa: F821  MODEL komt uit paneel.py
    meta["model_mm"] = [round(v, 1) for v in dims]  # noqa: F821
    meta["helm"] = info  # noqa: F821
    return ob


_src = open(os.path.join(_d, "../../cuts-galerij/bron/paneel.py")).read()
assert "ob = laad_paard()" in _src
_src = _src.replace("ob = laad_paard()", "ob = laad_helm_pn()")
exec(compile(_src, "paneel.py", "exec"))  # noqa: S102
