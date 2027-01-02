"""Nek: een losse lok haar hoort bij het hoofd (1.2.41).

2 jan 2027 (KayKit Rogue 300 mm, GEZIEN): de naad van de nek loopt als een kegel om de hals en sneed twee puntjes haar van
75 en 110 mm3 los. Het hele gewricht ging dan niet door. Zo'n puntje hangt alleen aan het andere deel, dus het krijgt daar zijn
eigen stukje figuur terug: wat de naad ertussen weghaalde, binnen een doos om het puntje. Lukt dat niet, dan blijft de weigering.

betaald/__init__.py zet `ruim` om los_stuk.ruim heen; alleen tijdens de nek (een_lid.HEEL_VLAK)."""
import bmesh
import bpy
import numpy as np
from mathutils import Matrix, Vector

from .. import een_lid, los_stuk

MAX_DEEL = 0.0025          # samen hooguit dit deel van het figuur: een lok wel, een onderkaak niet (PossumEnjoyer, GEZIEN)
MAX_HAAR = 0.02            # wat onder de snede los raakt hoort bij het hoofd: dat mag groter
MAX_STUKKEN = 8
RANDEN_MM = (1.0, 3.0, 8.0, 14.0)  # de doos zoveel ruimer dan het stukje: een vlecht loopt schuin omhoog (Kringle, GEZIEN)
HOOG_MM = (2.0, 6.0, 12.0, 20.0, 30.0)  # en zoveel verder naar het andere deel: de naad is aan de buitenkant breder
WAND_MM = 1.0
RAAK_MM3 = 1.0             # zoveel moet het minstens in het andere deel steken
TERUG = [0]                # hoeveel stukjes de laatste snede terugzette

_oud = [None]


def _uit(ob, naam, hulp):
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    nieuw = bpy.data.objects.new(naam, me)
    hulp.objects.link(nieuw)
    return nieuw


def _bool(ob, ander, actie, hulp):
    from ..gewricht import solver_naam
    m = ob.modifiers.new("cj_vast", "BOOLEAN")
    m.operation, m.object, m.solver = actie, ander, solver_naam()
    try:
        return _uit(ob, "cj_vast", hulp)
    finally:
        ob.modifiers.remove(m)


def _weg(ob):
    me = ob.data
    bpy.data.objects.remove(ob)
    if me.users == 0:
        bpy.data.meshes.remove(me)


def _houd(ob, houden):
    """Houdt van de mesh alleen de hoekpunten waar `houden` waar is."""
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    bmesh.ops.delete(bm, geom=[v for v, h in zip(bm.verts, houden) if not h], context="VERTS")
    bm.to_mesh(ob.data)
    bm.free()


def _inhoud(ob):
    return sum(s[1] for s in los_stuk._stukken(ob.data)[0])


def _punten(ob):
    p = np.empty(len(ob.data.vertices) * 3)
    ob.data.vertices.foreach_get("co", p)
    return p.reshape(-1, 3)


def _doos(laag, hoog, hulp):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0, matrix=Matrix.Translation(Vector((laag + hoog) / 2))
                          @ Matrix.Diagonal(Vector((*(hoog - laag), 1.0))))
    me = bpy.data.meshes.new("cj_doos")
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new("cj_doos", me)
    hulp.objects.link(ob)
    return ob


def _terug(werk, eigen, ander, stuk, lab, as_, u, hulp):
    """Zet `stuk` (los in `eigen`) vast aan `ander`, dat langs as_ verderop ligt. De nieuwe mesh van ander, of None."""
    richting = np.array(as_)
    ver, breed = max(HOOG_MM) * u, max(RANDEN_MM) * u
    heen = [min(0.0, c * ver) for c in as_], [max(0.0, c * ver) for c in as_]
    alles = _doos(stuk[3][0] - 1.5 * breed + heen[0], stuk[3][1] + 1.5 * breed + heen[1], hulp)
    rest = _uit(eigen, "cj_rest", hulp)
    _houd(rest, lab != stuk[0])
    # Eerst alleen de buurt van het stukje: de proeven hieronder gaan dan over een paar honderd punten.
    hier = [_bool(o, alles, "INTERSECT", hulp) for o in (werk, rest, ander)]
    _weg(alles)
    _weg(rest)
    hoofd = np.arange(3) == int(np.argmax(np.abs(richting)))  # de as van het figuur waar het gewricht het meest langs ligt
    teken = 1.0 if (richting * hoofd).sum() > 0 else -1.0
    eigen_p = _punten(hier[1])
    try:
        for rand in RANDEN_MM:
            for hoog in HOOG_MM:
                # Aan de kant van het eigen deel niet ruimer: daar ligt vaak een mouw of schouder tegen het stukje aan.
                laag = stuk[3][0] - rand * u * (richting <= 0.5) + np.minimum(0.0, richting * hoog * u)
                top = stuk[3][1] + rand * u * (richting >= -0.5) + np.maximum(0.0, richting * hoog * u)
                doos = _doos(laag, top, hulp)
                if rand > RANDEN_MM[0]:
                    # Ruimer dan het stukje pas boven het eigen deel (een mouw), anders smelten de twee delen samen.
                    bij_ = ((eigen_p > np.where(hoofd, -np.inf, laag)) & (eigen_p < np.where(hoofd, np.inf, top))).all(axis=1)
                    if bij_.any():
                        kop = (eigen_p[bij_] @ hoofd * teken).max() + WAND_MM * u
                        smal = _doos(np.where(hoofd, laag, stuk[3][0] - RANDEN_MM[0] * u),
                                     np.where(hoofd, top, stuk[3][1] + RANDEN_MM[0] * u), hulp)
                        _weg(doos)
                        if teken > 0:
                            laag = np.where(hoofd, np.maximum(laag, kop), laag)
                        else:
                            top = np.where(hoofd, np.minimum(top, -kop), top)
                        if (top - laag).min() <= 0:
                            doos = smal
                        else:
                            ruim_ = _doos(laag, top, hulp)
                            doos = _bool(smal, ruim_, "UNION", hulp)
                            _weg(smal)
                            _weg(ruim_)
                blok = _bool(hier[0], doos, "INTERSECT", hulp)
                _weg(doos)
                try:
                    st, lb = los_stuk._stukken(blok.data)
                    # Het brok waar het stukje in zit: zijn kader omvat dat van het stukje, en het is minstens even groot.
                    bij = [s for s in st if (s[3][0] <= stuk[3][0] + 1e-2 * u).all() and (s[3][1] >= stuk[3][1] - 1e-2 * u).all()
                           and s[1] >= 0.99 * stuk[1]]
                    if not bij:
                        continue
                    _houd(blok, lb == min(bij, key=lambda x: x[1])[0])
                    raakt = [_bool(blok, o, "INTERSECT", hulp) for o in hier[1:]]
                    eigen_mm3, ander_mm3 = (_inhoud(o) / u ** 3 for o in raakt)
                    for o in raakt:
                        _weg(o)
                    if eigen_mm3 > 1e-3:
                        break  # zo breed of hoog zit dit brok ook aan het eigen deel vast
                    if ander_mm3 < RAAK_MM3:
                        continue
                    samen = _bool(ander, blok, "UNION", hulp)
                    gelijk = len(los_stuk._stukken(samen.data)[0]) <= len(los_stuk._stukken(ander.data)[0])
                    me, samen.data = samen.data, bpy.data.meshes.new("leeg")
                    _weg(samen)
                    if gelijk:
                        return me
                    bpy.data.meshes.remove(me)
                finally:
                    _weg(blok)
        return None
    finally:
        for o in hier:
            _weg(o)


def ruim(werk, deel_a, deel_b, u):
    """los_stuk.ruim, en daarna bij de nek de losse stukjes terug aan het andere deel."""
    TERUG[0] = 0
    weg, los = _oud[0](werk, deel_a, deel_b, u)
    if not los or not een_lid.HEEL_VLAK[0] or len(los) > MAX_STUKKEN:
        return weg, los
    heel = _inhoud(werk)
    onder = [s[1] for s in los_stuk._stukken(deel_a.data)[0]]
    # Los onder de snede: haar dat langs de nek hangt en dus bij het hoofd hoort (een knot bij de Mage van KayKit, GEZIEN).
    haar = [v for v in los if any(abs(x / u ** 3 - v) <= 0.11 for x in onder)]
    if max(haar, default=0.0) * u ** 3 > MAX_HAAR * heel or (sum(los) - sum(haar)) * u ** 3 > MAX_DEEL * heel:
        return weg, los
    hulp = werk.users_collection[0]
    as_ = bpy.context.scene.cursor.matrix.col[2].to_3d().normalized()
    oud = deel_a.data.copy(), deel_b.data.copy()
    n = 0
    for volume in sorted(los):
        for eigen, ander in ((deel_a, deel_b), (deel_b, deel_a)):
            st, lab = los_stuk._stukken(eigen.data)
            stuk = next((s for s in st if abs(s[1] / u ** 3 - volume) <= 0.11), None)
            if stuk is None:
                continue
            me = _terug(werk, eigen, ander, stuk, lab, as_ if ander is deel_b else -as_, u, hulp)
            if me is not None:
                _houd(eigen, lab != stuk[0])
                leeg, ander.data = ander.data, me
                bpy.data.meshes.remove(leeg)
                n += 1
            break
    from ..gesloten import is_gesloten
    if n:
        weg2, nog = _oud[0](werk, deel_a, deel_b, u)
        if not nog and is_gesloten(deel_a.data)[0] and is_gesloten(deel_b.data)[0]:
            for me in oud:
                bpy.data.meshes.remove(me)
            TERUG[0] = n
            print(f"[cj] {n} loose bits at the neck stay on the side they hang from", flush=True)
            return weg + weg2, []
    for deel, me in zip((deel_a, deel_b), oud):
        leeg, deel.data = deel.data, me
        bpy.data.meshes.remove(leeg)
    return weg, los


def register():
    if _oud[0] is None:
        _oud[0], los_stuk.ruim = los_stuk.ruim, ruim


def unregister():
    if _oud[0] is not None and los_stuk.ruim is ruim:
        los_stuk.ruim = _oud[0]
    _oud[0] = None
