"""Zet één opname uit reeks.json om naar shots voor atelier.py. Draait BINNEN atelier.py, via EXTRA_SHOTS (zie opmaak.py --opdrachten).
Omgeving: REEKS=<naam uit "opnames">, RX en RY. Schrijft naast elke render <naam>.json: het vak van het figuur en de plek van elk gewricht,
zodat opmaak.py kan uitsnijden en labels vanzelf naar het echte gewricht wijzen."""
import json as _json, numpy as _np
_HIER = os.path.join(os.path.dirname(os.path.abspath(os.environ["REEKS_JSON"])), os.path.basename(os.environ["REEKS_JSON"])); _D = _json.load(open(_HIER, encoding="utf-8"))
_N = os.environ["REEKS"]; _O = _D["opnames"][_N]; _M = f"{os.environ.get('RX', '1920')}x{os.environ.get('RY', '1080')}"
_C = {**_D["cameras"][_O["camera"]], **_O.get("cameras", {}).get(_M, {}), **_O.get("wijk", {})}; _NAAM = _N if _M == _O["maten"][0] else f"{_N}-{_M}"
def _houding(n): return dict(eval(_D["houdingen"][n]) if n in _D["houdingen"] else globals()[n])
def _meng(a, b, t):
    if isinstance(a, tuple) or isinstance(b, tuple):
        a, b = (x if isinstance(x, tuple) else (0, 0, float(x or 0)) for x in (a, b)); draai = (b[0] - a[0] + 180) % 360 - 180  # bovenarm langs de korte kant
        return (a[0] + draai * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t)
    return (a or 0) + ((b or 0) - (a or 0)) * t
_EXTRA = {"_doel": _O.get("doel"), "_toon": _O.get("toon"), "_los": _O.get("los")}
def _shot(pose, uit, draai, kleur): return ({**pose, **_EXTRA}, uit, _C["draai"] + draai, _C["afst"], _C["zc"], _C["zd"], _C["lens"], _C["f"], _C.get("mx", 0.5), kleur)
SHOTS = {}
if "sleutels" in _O:   # [beeldje, houding, uit elkaar, extra draai, kleur]; daartussen snel weg en zacht stil
    _S = _O["sleutels"]
    for _i in range(_S[-1][0] + 1):
        _a = max((s for s in _S if s[0] <= _i), key=lambda s: s[0]); _b = min((s for s in _S if s[0] >= _i), key=lambda s: s[0])
        _t = 0 if _a is _b else (_i - _a[0]) / (_b[0] - _a[0]); _z = 1 - (1 - _t) ** 3 if _a[1:3] != _b[1:3] else _t; _p, _q = _houding(_a[1]), _houding(_b[1])
        SHOTS[f"{_NAAM}/{_i + 1:04d}"] = _shot({k: _meng(_p.get(k, 0), _q.get(k, 0), _z) for k in {**_p, **_q}}, _a[2] + (_b[2] - _a[2]) * _z, _a[3] + (_b[3] - _a[3]) * _t, _a[4])
    if os.environ.get("ALLEEN"): SHOTS = {k: v for k, v in SHOTS.items() if k.split("/")[1] in [f"{int(x):04d}" for x in os.environ["ALLEEN"].split(",")]}  # proef: een paar beeldjes
else: SHOTS[_NAAM] = _shot(_houding(_O["houding"]), _O.get("uit", _C.get("uit", 0)), 0, _O.get("kleur", "eigen"))
os.environ["SHOTS"] = ",".join(SHOTS); os.environ.pop("KLEUR", None)

def _plek(d, bij): o = d if bij == "kind" else OUDER[d]; return P[o].matrix_world @ RUST[o].inverted() @ J[d]["p"]
def _onder(d): return [k for k in VOLG if k == d or OUDER.get(k) == d or OUDER.get(OUDER.get(k)) == d]
_zet_oud, _log_oud, _kleur_oud, _nu = zet, log, kleur, [None]
def kleur(k):   # niet bij elk beeldje opnieuw kleuren
    if _nu[0] != k: _kleur_oud(k); _nu[0] = k
def zet(pose, uit=0.0, draai=0.0):
    r = _zet_oud(pose, uit, draai); los = pose.get("_los")
    for d, afst in (los or {}).items():   # één deel (met alles eronder) los trekken, voor de gratis versie
        if d in J:
            v = (sum((P[d].matrix_world @ Vector(c) for c in P[d].bound_box), Vector()) / 8 - _plek(d, "kind")).normalized() * afst
            for k in _onder(d): P[k].matrix_world = Matrix.Translation(v) @ P[k].matrix_world
    if pose.get("_doel") in J:            # dichtbij: het gewricht in het midden van het beeld zetten
        g = _plek(pose["_doel"], "ouder"); v = Vector((-g.x, 0, _C["zd"] - g.z))
        for k in VOLG: P[k].matrix_world = Matrix.Translation(v) @ P[k].matrix_world
    for k in VOLG: P[k].hide_render = bool(pose.get("_toon")) and k not in pose["_toon"]
    bpy.context.view_layer.update(); return r
def log(t):
    _log_oud(t)
    if not t.startswith("beeld "): return
    pr = _np.array(cam.calc_matrix_camera(bpy.context.evaluated_depsgraph_get(), x=RX, y=RY) @ cam.matrix_world.inverted())
    def scherm(q): h = _np.c_[q, _np.ones(len(q))] @ pr.T; return _np.c_[(h[:, 0] / h[:, 3] + 1) / 2, (1 - h[:, 1] / h[:, 3]) / 2]
    alle = []
    for k in VOLG:
        if P[k].hide_render: continue
        co = _np.empty(len(P[k].data.vertices) * 3); P[k].data.vertices.foreach_get("co", co); m = _np.array(P[k].matrix_world); alle.append(co.reshape(-1, 3)[::5] @ m[:3, :3].T + m[:3, 3])
    s = scherm(_np.concatenate(alle)); g = {}
    for d in J: g[d] = {b: [round(float(x), 4) for x in scherm(_np.array([_plek(d, b)]))[0]] for b in ("ouder", "kind")}
    _json.dump({"figuur": [round(float(x), 4) for x in (s[:, 0].min(), s[:, 1].min(), s[:, 0].max(), s[:, 1].max())], "gewrichten": g, "aantal": len(J)}, open(os.path.join(UIT, t[6:] + ".json"), "w"))
