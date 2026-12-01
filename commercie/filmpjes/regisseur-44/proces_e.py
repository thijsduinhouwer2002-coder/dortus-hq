"""Opname hook-variant e (issue #704): proces8.py uit regisseur-30b, met verloop_e.py achter verloop8.py (eigen verloop_pro).
    blender --gpu-backend opengl -p 0 0 1080 1920 start.blend --python proces_e.py -- <map> <betaalde zip>"""
import os

_HIER_E = os.path.dirname(os.path.abspath(__file__))
_P8 = os.path.abspath(os.path.join(_HIER_E, "..", "regisseur-30b", "proces8.py"))
_bron = open(_P8, encoding="utf-8").read()
_oud = '+ open(os.path.join(HIER, "verloop8.py"), encoding="utf-8").read())'
assert _bron.count(_oud) == 1
_bron = _bron.replace(_oud, _oud[:-1] + ' + "\\n" + open(' + repr(os.path.join(_HIER_E, "verloop_e.py")) + ', encoding="utf-8").read())')
exec(compile(_bron, _P8, "exec"), {"__name__": "__main__", "__file__": _P8})  # noqa: S102 (eigen code uit de repo)
