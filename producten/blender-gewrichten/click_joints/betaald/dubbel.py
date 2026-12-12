"""Pro 1.2.26 (R10): dubbele meshes (zelfde vorm op dezelfde plek) gaan niet mee in Make watertight.

Vondst recept-video 12 dec, GEZIEN op AvatarSample_D met Pro 1.2.25: een zichtbare kopie van de avatar op dezelfde rig
ging mee (gesloten.figuur_delen). Dan lagen de rokpanelen dubbel op elkaar, vrije_vellen_weg zag ze niet meer als vrij
vel, er kwam geen dikte (0 vellen, 374 snippers weg) en de rok viel weg: 37% van de rokpunten binnen 1,2 mm, zonder
de kopie 62%. Een dubbele mesh voegt niets toe aan de vorm. naden.dichte_kopie roept dubbel_weg aan.

De melding: `delen_tekst` omhult gesloten.delen_tekst. Keuring 2026-12-12-pro-1226 (M2): alleen de namen uit de
dichte_kopie van dit moment tellen, en ze worden bij het eerste gebruik gewist (`zet` en `pak`), zodat een oude stand
(vorige run, Ctrl+Z, Make figurine) nooit in een melding komt. Figure from rig rekent zijn tekst daarom pas na
dichte_kopie uit (rig.py)."""
import bpy
import numpy as np

from .. import gesloten as _g

_oud_tekst = [None]
_net = []  # namen die de laatste dichte_kopie oversloeg; leeg na het eerste gebruik


def vorm_sleutel(context, ob):
    """Wat een mesh zoals je hem ziet (modifiers en pose, in de wereld) kenmerkt: aantal punten, doos en zwaartepunt,
    afgerond op 0,001% van de grootte. Twee meshes met dezelfde sleutel liggen met dezelfde vorm op dezelfde plek."""
    from ..uit_elkaar import echte_matrix
    dg = context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    try:
        n = len(me.vertices)
        if n == 0:
            return None
        co = np.empty(n * 3)
        me.vertices.foreach_get("co", co)
    finally:
        bpy.data.meshes.remove(me)
    m = np.array(echte_matrix(ob))
    co = co.reshape(-1, 3) @ m[:3, :3].T + m[:3, 3]
    lo, hi = co.min(axis=0), co.max(axis=0)
    stap = max(float((hi - lo).max()), 1e-9) * 1e-5
    return (n,) + tuple(int(round(x / stap)) for x in np.concatenate([lo, hi, co.mean(axis=0)]))


def dubbel_weg(context, delen):
    """(houden, overgeslagen namen): delen zonder de meshes met dezelfde vorm op dezelfde plek als een eerder deel.
    Het eerste deel (de bron) blijft altijd; een lege mesh ook."""
    houden, weg, gezien = [], [], set()
    for o in delen:
        k = vorm_sleutel(context, o)
        if k is not None and k in gezien and houden:
            weg.append(o.name)
            continue
        if k is not None:
            gezien.add(k)
        houden.append(o)
    return houden, weg


def zet(namen):
    _net[:] = list(namen)


def pak():
    uit = list(_net)
    _net.clear()
    return uit


def lijst(namen):
    return f"{', '.join(namen[:3])}{' ...' if len(namen) > 3 else ''}"


def delen_tekst(mee, buiten):
    """Vervangt gesloten.delen_tekst: telt de zojuist overgeslagen dubbele meshes niet mee en noemt ze."""
    d = pak()
    namen = {o.name for o in mee}
    if not d or any(n not in namen for n in d):
        return _oud_tekst[0](mee, buiten)
    t = _oud_tekst[0]([o for o in mee if o.name not in d], buiten)
    deel = f"{len(d)} duplicate mesh{'es' if len(d) > 1 else ''} skipped ({lijst(d)})"
    return f"{t}, {deel}" if t else f"{mee[0].name}, {deel}"


def register():
    if _oud_tekst[0] is None:
        _oud_tekst[0] = _g.delen_tekst
        _g.delen_tekst = delen_tekst


def unregister():
    if _oud_tekst[0] is not None:
        if _g.delen_tekst is delen_tekst:
            _g.delen_tekst = _oud_tekst[0]
        _oud_tekst[0] = None
    _net.clear()
