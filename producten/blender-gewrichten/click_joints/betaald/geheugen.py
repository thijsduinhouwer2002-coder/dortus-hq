"""Geheugen van "Figure from rig" (1.2.41): een plek die al mislukte niet nog eens snijden.

2 jan 2027 (PossumEnjoyer van 100Avatars, 300 mm, GEZIEN): de knop begint soms opnieuw (krappere knieën, krappere ellebogen,
nek eerst) en sneed dan dezelfde mislukte plekken nog drie keer, samen meer dan een uur. Nu onthoudt hij per plek de reden.
Alleen mislukkingen; een plek die lukt wordt altijd echt gesneden.

Twee proeven zijn gelijk als alles gelijk is wat de snede ziet: de vorm van alle delen van het figuur (elk hoekpunt), de plek en
draaiing, de maten, de instellingen en de schakelaars van de modules. Voor een heup telt de vorm tot een derde van de hoogte
van het figuur: een elleboog verderop verandert niets aan een heup."""
import hashlib

import bpy
import numpy as np

AAN = [None]      # dict tijdens Figure from rig, anders None (de knoppen per gewricht merken er niets van)
LAATSTE = [None]  # de sleutel van de laatste proef
NA = [None]       # (soort, reden) als de laatste proef eerder wel sneed maar daarna door de keuring viel
KORTER = [0, 0]   # (overgeslagen, echt gesneden), voor het log
DEEL_HEUP = 1 / 3


def _vlaggen():
    from .. import een_lid
    from . import afstand, een_lid_diep, kogel_huid, scharnier, scharnier_vorm, verlies
    return [afstand.kk_uit, afstand.dicht_op, afstand.kraag_weg, afstand.klein_deel, een_lid_diep.ALTIJD_H, een_lid_diep.RIG,
            kogel_huid.MIDDEN, kogel_huid.PRESET, scharnier.DIEP_EXACT, scharnier.EIGEN_FRAME, scharnier_vorm.ACHTER_NU,
            scharnier_vorm.KORT_MM, verlies.STRENG, een_lid.HEEL_VLAK]


def _rond(x):
    return round(float(x), 5)


def _getallen(ob, naam):
    v = ob.get(naam)
    if v is None:
        return None
    return [_rond(x) for x in v] if hasattr(v, "__len__") else _rond(v)


def _punten(ob):
    me = ob.data
    co = np.empty(len(me.vertices) * 3, dtype=np.float32)
    me.vertices.foreach_get("co", co)
    m = np.array(ob.matrix_world, dtype=np.float64)
    return co.reshape(-1, 3) @ m[:3, :3].T + m[:3, 3]


def sleutel(context, *rest):
    """De sleutel van een proef op het actieve object met de 3D-cursor zoals hij nu staat."""
    from . import afstand
    bron, scene = context.active_object, context.scene
    fig = bron.get("cj_figuur")
    plek = np.array(scene.cursor.matrix, dtype=np.float64)
    h = hashlib.blake2b(digest_size=16)
    inst = scene.click_joints
    stand = [(p.identifier, repr(getattr(inst, p.identifier))) for p in inst.bl_rna.properties
             if p.type in {"BOOLEAN", "INT", "FLOAT", "ENUM", "STRING"} and not getattr(p, "is_array", False)]
    # Met Auto aan is de maat in beeld alleen de vorige uitkomst.
    if inst.kogel_auto:
        stand = [x for x in stand if x[0] != "kogel_mm"]
    h.update(repr((rest, [_rond(x) for x in plek.ravel()], stand, [repr(v[0]) for v in _vlaggen()],
                   scene.unit_settings.scale_length)).encode())
    delen = [o for o in scene.objects if o.type == "MESH" and o.visible_get() and (o is bron or o.get("cj_figuur") == fig)]
    punten = [(o, _punten(o)) for o in delen]
    straal = None
    if rest and rest[0] == "HIP":
        alles = [p for _o, p in punten if len(p)]
        straal = DEEL_HEUP * (max(p[:, 2].max() for p in alles) - min(p[:, 2].min() for p in alles))
    regels = []
    for o, p in punten:
        hier = (lambda q: True) if straal is None else (lambda q: np.linalg.norm(np.array(q) - plek[:3, 3]) < straal)
        gewrichten = sorted([_rond(x) for x in (*q, r, k)] for q, r, k in afstand.scharnieren(o) if hier(q))
        kogel = None
        if "cj_centrum" in o and hier(o["cj_centrum"]):
            kogel = [_getallen(o, n) for n in ("cj_centrum", "cj_as", "cj_naad_r", "cj_kogel_r")]
        if straal is not None:
            p = p[np.linalg.norm(p - plek[:3, 3], axis=1) < straal]
        if not len(p):
            continue
        # De volgorde van de punten mag verschillen na een snede verderop.
        q = np.round(p, 4)
        q = q[np.lexsort(q.T)]
        regels.append((o is bron, o.get("cj_soort", ""), o.get("cj_deel", ""), len(p), gewrichten, kogel,
                       hashlib.blake2b(q.tobytes(), digest_size=16).hexdigest()))
    h.update(repr(sorted(regels, key=repr)).encode())
    return h.digest()


def zoek(context, *rest):
    """De uitslag van dezelfde mislukte proef van eerder, of None (dan echt snijden en `bewaar` roepen)."""
    NA[0] = LAATSTE[0] = None
    if AAN[0] is None:
        return None
    LAATSTE[0] = sleutel(context, *rest)
    eerder = AAN[0].get(LAATSTE[0])
    if eerder is None:
        KORTER[1] += 1
        return None
    KORTER[0] += 1
    melding, mm, NA[0] = eerder
    inst = context.scene.click_joints
    if inst.kogel_auto and mm is not None:  # de maat die Auto koos
        from ..eigenschappen import zet_auto_diameter
        zet_auto_diameter(inst, mm)
    return False, melding, []


def bewaar(context, melding):
    if AAN[0] is not None and LAATSTE[0] is not None:
        inst = context.scene.click_joints
        AAN[0][LAATSTE[0]] = (melding, inst.kogel_mm if inst.kogel_auto else None, None)


def afgekeurd(soort, reden):
    """De laatste proef sneed wel, maar is teruggedraaid om deze reden."""
    if AAN[0] is not None and LAATSTE[0] is not None:
        AAN[0][LAATSTE[0]] = (reden, None, (soort, reden))


def begin():
    AAN[0], KORTER[:] = {}, [0, 0]


def klaar():
    if AAN[0] is not None:
        print(f"[cj-rig] tries: {KORTER[1]} cut, {KORTER[0]} known to fail and skipped", flush=True)
    AAN[0] = LAATSTE[0] = NA[0] = None
