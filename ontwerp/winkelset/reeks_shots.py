"""Zet één opname uit reeks.json om naar shots voor atelier.py. Draait BINNEN atelier.py, via EXTRA_SHOTS (zie opmaak.py --opdrachten).
Omgeving: REEKS=<naam uit "opnames">, RX en RY. Schrijft naast elke render <naam>.json: het vak van het figuur en de plek van elk gewricht,
zodat opmaak.py kan uitsnijden en labels vanzelf naar het echte gewricht wijzen."""
import json as _json, numpy as _np
_HIER = os.path.join(os.path.dirname(os.path.abspath(os.environ["REEKS_JSON"])), os.path.basename(os.environ["REEKS_JSON"])); _D = _json.load(open(_HIER, encoding="utf-8"))
_N = os.environ["REEKS"]; _O = _D["opnames"][_N]; _M = f"{os.environ.get('RX', '1920')}x{os.environ.get('RY', '1080')}"
_C = {**_D["cameras"][_O["camera"]], **_O.get("cameras", {}).get(_M, {}), **_O.get("wijk", {})}; _NAAM = _N if _M == _O["maten"][0] or os.environ.get("PROEF") else f"{_N}-{_M}"
_V = _D.get("voor", {}).get(_O["figuur"])
if _V and os.environ.get("VOOR", "+y") != _V: log(f"FOUT: VOOR moet {_V} zijn voor {_O['figuur']}, anders zie je de achterkant"); sys.exit(3)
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
        _t = 0 if _a is _b else (_i - _a[0]) / (_b[0] - _a[0]); _z = (_t * _t * (3 - 2 * _t) if _O.get("verloop") == "zacht" else 1 - (1 - _t) ** 3) if _a[1:3] != _b[1:3] else _t; _p, _q = _houding(_a[1]), _houding(_b[1])
        SHOTS[f"{_NAAM}/{_i + 1:04d}"] = _shot({k: _meng(_p.get(k, 0), _q.get(k, 0), _z) for k in {**_p, **_q}}, _a[2] + (_b[2] - _a[2]) * _z, _a[3] + (_b[3] - _a[3]) * _t, _a[4])
    if os.environ.get("ALLEEN"): SHOTS = {k: v for k, v in SHOTS.items() if k.split("/")[1] in [f"{int(x):04d}" for x in os.environ["ALLEEN"].split(",")]}  # proef: een paar beeldjes
elif not _O.get("bewaar"): SHOTS[_NAAM] = _shot(_houding(_C.get("houding", _O["houding"])), _O.get("uit", _C.get("uit", 0)), 0, _O.get("kleur", "eigen"))
os.environ["SHOTS"] = ",".join(SHOTS); os.environ.pop("KLEUR", None)

def _plek(d, bij): o = d if bij == "kind" else OUDER[d]; return P[o].matrix_world @ RUST[o].inverted() @ J[d]["p"]
def _onder(d): return [k for k in VOLG if k == d or OUDER.get(k) == d or OUDER.get(OUDER.get(k)) == d]
_zet_oud, _log_oud, _kleur_oud, _nu = zet, log, kleur, [None]
for _d in _O.get("geen_goud", []):   # dit gewricht houdt de kleur van het deel zelf, bv. een heup die onder de rok doorschijnt. De vorm blijft
    for _k in (_d, OUDER[_d]): GOUDVLAK[_k] = [g and ((RUST[_k] @ p.center) - J[_d]["p"]).length > 4 * J[_d]["r"] for g, p in zip(GOUDVLAK[_k], P[_k].data.polygons)]
def kleur(k):   # niet bij elk beeldje opnieuw kleuren
    if _nu[0] != k: _kleur_oud(k); _nu[0] = k
def zet(pose, uit=0.0, draai=0.0):
    r = _zet_oud(pose, uit, draai); los = pose.get("_los")
    for d, afst in (los or {}).items():   # één deel (met alles eronder) los trekken, voor de gratis versie
        if d in J:
            v = (sum((P[d].matrix_world @ Vector(c) for c in P[d].bound_box), Vector()) / 8 - _plek(d, "kind")).normalized() * afst
            for k in _onder(d): P[k].matrix_world = Matrix.Translation(v) @ P[k].matrix_world
    if pose.get("_doel") in J:            # dichtbij: het gewricht in het midden van het beeld zetten
        g = _plek(pose["_doel"], "ouder"); sx, sz = _O.get("schuif", (0, 0)); v = Vector((sx - g.x, 0, _C["zd"] - g.z + sz))   # schuif +x = naar links in beeld
        for k in VOLG: P[k].matrix_world = Matrix.Translation(v) @ P[k].matrix_world
    if _O.get("vloer") in J:              # standbeen: die voet blijft op de schijf, ook als de teen van het andere been even lager komt
        laag = min((P[_O["vloer"]].matrix_world @ Vector(q)).z for q in P[_O["vloer"]].bound_box)
        for k in VOLG: P[k].matrix_world = Matrix.Translation((0, 0, -laag)) @ P[k].matrix_world
    if _O.get("kantel") and uit:          # losse delen: bovenkant (met het gewricht) naar de camera, en weer op de schijf zetten
        for d in J:
            if d == "head": continue
            c = sum((P[d].matrix_world @ Vector(q) for q in P[d].bound_box), Vector()) / 8
            P[d].matrix_world = Matrix.Translation(c) @ Matrix.Rotation(math.radians(-_O["kantel"]), 4, "X") @ Matrix.Translation(-c) @ P[d].matrix_world
        bpy.context.view_layer.update(); laag = min((P[k].matrix_world @ Vector(q)).z for k in VOLG for q in P[k].bound_box)
        for k in VOLG: P[k].matrix_world = Matrix.Translation((0, 0, -laag)) @ P[k].matrix_world
    for k in VOLG: P[k].hide_render = bool(pose.get("_toon")) and k not in pose["_toon"]
    if _O.get("heel"):                    # het echte, ongesneden model op dezelfde plek; de losse delen gaan uit beeld
        _HEEL.matrix_world = P["torso"].matrix_world @ RUST["torso"].inverted()
        for k in VOLG: P[k].hide_render = True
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
    if _O.get("heel"): co = _np.empty(len(_HEEL.data.vertices) * 3); _HEEL.data.vertices.foreach_get("co", co); m = _np.array(_HEEL.matrix_world); alle = [co.reshape(-1, 3)[::5] @ m[:3, :3].T + m[:3, 3]]
    s = scherm(_np.concatenate(alle)); g = {}
    for d in J: g[d] = {b: [round(float(x), 4) for x in scherm(_np.array([_plek(d, b)]))[0]] for b in ("ouder", "kind")}
    _json.dump({"figuur": [round(float(x), 4) for x in (s[:, 0].min(), s[:, 1].min(), s[:, 0].max(), s[:, 1].max())], "gewrichten": g, "aantal": len(J)}, open(os.path.join(UIT, t[6:] + ".json"), "w"))

# ---------- alleen als de opname erom vraagt: andere opnames blijven gelijk ----------
def _verf(m, h, gloed=None):
    b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (*lin3(h), 1)
    if gloed is not None: b.inputs["Emission Color"].default_value = (*lin3(h), 1); b.inputs["Emission Strength"].default_value = gloed
if _O.get("plankkleur"): _verf(GRIJS, _O["plankkleur"])
if _O.get("heel"):   # BRON = het figuur van vóór Figure from rig, dat Pro verborgen laat staan. In rust, één egale kleur, geen naden
    if not BRON: log("FOUT: geen ongesneden figuur in deze blend"); sys.exit(3)
    _me = BRON.data.copy(); _me.transform(BRON.matrix_world); _me.materials.clear(); _me.materials.append(mat("heel", _O["heel"], 0.42, 0, 0, 0.05))
    _me.polygons.foreach_set("material_index", [0] * len(_me.polygons)); _me.polygons.foreach_set("use_smooth", [True] * len(_me.polygons)); _me.set_sharp_from_angle(angle=math.radians(38)); _me.update()
    _HEEL = bpy.data.objects.new("heel", _me); sc.collection.objects.link(_HEEL); _log_oud(f"heel figuur uit {BRON.name}: {len(_me.polygons)} vlakken")
if _O.get("koel"):   # dichtbij kleurt de warme plankstrip de hele achtergrond bruin
    _verf(WARM, "#5B7FB8", 0.5)
    for _l in [o for o in sc.objects if o.type == "LIGHT" and o.name.startswith("plank")]: _l.data.color = (0.62, 0.77, 1); _l.data.energy *= 0.5
def _standbeeld(pose, kl, uit=0.0):
    """Het figuur in deze houding als losse, vaste kopie rond (0, 0, 0), met eigen kleuren en gezicht."""
    _nu[0] = None; kleur(kl); _zet_oud(_houding(pose), uit, 0); dg = bpy.context.evaluated_depsgraph_get(); uitslag = []
    for o in [P[k] for k in VOLG] + [g for g in GEZICHT if not g.hide_render]:
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg); me.transform(o.matrix_world); uitslag.append(bpy.data.objects.new("gast_" + o.name, me))
    return uitslag
def _popbestand(n): return os.path.join(_D["figuren_map"], n + ".blend")
if _O.get("bewaar"):   # geen render: het figuur als standbeeld bewaren, zodat een ander figuur het als gast kan ophalen
    _c = bpy.data.collections.new("POP")
    for _o in _standbeeld(_O["houding"], _O.get("kleur", "eigen"), _O.get("uit", 0)): _c.objects.link(_o)
    bpy.data.libraries.write(_popbestand(_N), {_c}, path_remap="ABSOLUTE", fake_user=True, compress=True); _log_oud(f"bewaard {_popbestand(_N)}")
for _i, _g in enumerate(_O.get("gasten", [])):   # tweede figuur in dezelfde kamer, op een eigen schijf
    if _g.get("pop") and os.path.exists(_popbestand(_g["pop"])):
        with bpy.data.libraries.load(_popbestand(_g["pop"]), link=False) as (_van, _naar): _naar.collections = ["POP"]
        _os = list(_naar.collections[0].objects); _log_oud(f"gast {_g['pop']}: {len(_os)} delen")
    else: _os = _standbeeld(_g["houding"], _g.get("kleur", "eigen")); _log_oud(f"gast: hetzelfde figuur in {_g['houding']}")
    _w = Matrix.Translation((_g["x"], _g["y"], _g["z"])) @ Matrix.Rotation(math.radians(_g.get("draai", 0)), 4, "Z") @ Matrix.Scale(_g.get("schaal", 1), 4)
    _kring = bpy.data.collections.new(f"gast{_i}"); sc.collection.children.link(_kring)
    for _o in _os: _kring.objects.link(_o); _o.matrix_world = _w @ _o.matrix_world
    schijf(_g["x"], _g["y"], (_g["z"] - 0.022) / 2, _g.get("schijf", 0.09), _g["z"] + 0.022, SOKKEL, 0.002)
    lamp(f"gastlamp{_i}", (_g["x"] - 0.25, _g["y"] + 0.62, 0.50), (_g["x"], _g["y"], _g["z"] + 0.16), 0.25, 0.25, _g.get("licht", 4.5) * F, (1, 0.93, 0.85)).light_linking.receiver_collection = _kring
if _O.get("gasten"): _nu[0] = None
