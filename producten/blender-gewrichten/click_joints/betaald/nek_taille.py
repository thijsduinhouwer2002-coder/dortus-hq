"""De nek van een poppetje met een groot hoofd: snijden op het smalste punt onder de kin (1.2.41).

2 jan 2027 (Kringle van 100Avatars, Rogue en Skeleton Warrior van KayKit, 300 mm, GEZIEN op de plaatjes): de kogel ligt 1,4 keer
zijn straal voorbij de cursor, dus op zo'n figuur midden in het gezicht, en de bewegingsspleet liep als een brede kegel door tot
buiten het hoofd. Het gewricht klopte, maar de mond en de kin waren weg. Hier ligt het midden van de kogel in de taille tussen
romp en hoofd, loopt de kegel niet verder dan de hals zelf, en houdt het hoofd daarbuiten alleen een flauwe schuinte.

Alleen als het hoofd minstens HOOFD_DEEL van de lengte van het figuur breed is; een gewoon mens merkt er niets van. Lukt het
niet, dan zoekt Figure from rig verder zoals altijd."""
import math
from contextlib import contextmanager

import bpy
from mathutils import Vector

HOOFD_DEEL = 0.25             # breedte van het hoofd, als deel van de lengte van het figuur
SMALLER = 0.75                # de taille is hooguit dit deel van de breedte van het hoofd, in de smalle of de brede richting
DIKKER = 1.15                 # zoveel dikker wordt het boven de hals minstens
ZOEK = (-0.06, 0.14)          # zo ver onder en boven de kop van het nekbot, als deel van de lengte
HOOFD_HOOG = 0.25             # tot zo ver boven de taille telt het hoofd mee
KOGEL = (0.6, 0.52, 0.45, 0.4)  # kogel als deel van de smalste breedte in de taille
SCHUIN = (8.0, 12.0)          # graden: schuinte van de onderkant van het hoofd buiten de hals, gerekend vanaf het midden
GENOEG = 7.0                  # graden bewegen: dan hoeft het niet schuiner
HALS = 0.6                    # de kegel loopt hooguit zo ver, als deel van de smalste breedte van de taille
VRIJ_MM = 0.3                 # spleet tussen romp en hoofd buiten de hals
VERSCHUIF = 0.005             # beweegt het hoofd daar niet genoeg, dan dit deel van de lengte lager en hoger (een cape of kaak in de weg)
MIN_GRADEN = 5.0              # minder dan dit is geen nek die beweegt
TE_HOOG = 0.02                # ligt een gewone nekkogel verder dan dit deel van de lengte boven de taille, dan is het het gezicht
GRENS = [None]                # (midden van de taille, richting, lengte) van het figuur dat nu gesneden wordt

TE_DICHT = "too close to another joint"
KAAK = "a jaw or beard of the head stays on the body"
KAAK_DIEP = 0.1               # hangt dat stuk van het hoofd hooguit dit deel van de lengte onder de snede, dan eerst daaronder


def _ring(bvh, o, x, y, n=36):
    """Eerste treffers op de huid rondom o, in het vlak van x en y; None als er een mist."""
    from .. import passing
    uit = []
    for i in range(n):
        f = 2 * math.pi * i / n
        hit = passing.straal(bvh, o, (x * math.cos(f) + y * math.sin(f)).normalized())
        if hit[0] is None:
            return None
        uit.append(hit[0])
    return uit


def _dun(ring):
    """Hoe smal een doorsnede is: vooral de smalste kant. Armen of vlechten in het vlak maken hem alleen naar opzij breder."""
    d = [(a - b).length for a, b in zip(ring[:18], ring[18:])]
    return min(d) * math.sqrt(max(d))


def taille(bvh, m, hoogte):
    """(midden, smalste breedte, straal) van de taille tussen romp en hoofd langs de as van m, of None."""
    from .. import passing
    from .rig import _binnen_bvh
    x, y, z = (m.col[i].to_3d().normalized() for i in range(3))
    kop, stap = m.to_translation(), 0.004 * hoogte
    ringen, o = [], None
    for i in range(int(ZOEK[0] * hoogte / stap), int((ZOEK[1] + HOOFD_HOOG) * hoogte / stap)):
        p = kop + z * (i * stap)
        ring = _ring(bvh, p, x, y) if _binnen_bvh(bvh, p) else None
        if ring is None:
            continue
        ringen.append((i * stap, _dun(ring), ring))

    def vol(ring):
        # Zit er een holte naast het midden (de mond van een schedel: Skeleton Rogue, GEZIEN), dan past daar geen kogel.
        o = sum(ring, Vector()) / len(ring)
        return bvh.find_nearest(o)[3] >= 0.36 * min((a - b).length for a, b in zip(ring[:18], ring[18:]))

    def boven(r):
        return [q for q in ringen if 0 <= q[0] - r[0] <= HOOFD_HOOG * hoogte]
    # Boven een hals wordt het weer dikker. Zonder die eis koos hij bij een lange snuit de schedel (Wendigo, GEZIEN): die
    # loopt naar boven toe alleen maar smaller, en de kaak en de oren bleven aan de romp.
    onder = [r for r in ringen if r[0] <= ZOEK[1] * hoogte and max(q[1] for q in boven(r)) >= DIKKER * r[1] and vol(r[2])]
    if not onder:
        return None
    # Niet de kleinste straal: met armen of vlechten in het vlak koos hij anders het midden van het hoofd
    # (Xmas 03 van 100Avatars, GEZIEN).
    smal = min(onder, key=lambda r: r[1])

    def breed(ring, welke):
        return welke((a - b).length for a, b in zip(ring[:18], ring[18:]))
    hoofd = [r[2] for r in boven(smal)]
    if (max(breed(r, max) for r in hoofd) < HOOFD_DEEL * hoogte  # de smalste kant: naast de hals kunnen armen in het vlak liggen
            or all(breed(smal[2], w) > SMALLER * max(breed(r, w) for r in hoofd) 
                   for w in ((min, max) if smal[0] >= 0 else (min,)))):  # onder het nekbot steken vaak armen uit
        return None
    o = sum(smal[2], Vector()) / len(smal[2])
    k = m.copy()
    k.col[3][:3] = o
    b = passing.smalste_breedte(bvh, k)
    ring = _ring(bvh, o, x, y)
    if not b or ring is None:
        return None
    return o, b, max((q - o).length for q in ring)


def _wig(midden, as_, R, schuin, u, hulp, n=96):
    """De ruimte die de flauwe schuinte buiten de hals weghaalt, als ring; onderaan een halve mm de romp in."""
    import bmesh
    from mathutils import Matrix
    ver, t = 2000 * u, math.tan(math.radians(schuin))
    onder = -(VRIJ_MM / 2 + 0.5) * u
    profiel = [(R, onder), (ver, onder), (ver, VRIJ_MM * u / 2 + ver * t), (R, VRIJ_MM * u / 2 + R * t)]
    m = Matrix.Translation(midden) @ as_.to_track_quat("Z", "Y").to_matrix().to_4x4()
    bm = bmesh.new()
    ringen = [[bm.verts.new(m @ Vector((x * math.cos(2 * math.pi * i / n), x * math.sin(2 * math.pi * i / n), z)))
               for x, z in profiel] for i in range(n)]
    for i in range(n):
        a, b = ringen[i], ringen[(i + 1) % n]
        for j in range(4):
            bm.faces.new((a[j], b[j], b[(j + 1) % 4], a[(j + 1) % 4]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new("cj_wig")
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new("cj_wig", me)
    hulp.objects.link(ob)
    return ob


def _armen_heel(werk, deel_a, u, midden, as_, R, schuin):
    """Wat in de schuinte lag maar niet aan het hoofd vastzit (een arm of schouder die hoger komt dan de taille) hoort bij de
    romp: dat gaat terug. Zonder dit was de arm van de Skeleton Warrior 4,5 mm vlakker (2 jan, GEZIEN)."""
    import numpy as np
    from .. import los_stuk
    from . import los_vast
    hulp = werk.users_collection[0]
    wig = _wig(midden, as_, R, schuin, u, hulp)
    blok = los_vast._bool(werk, wig, "INTERSECT", hulp)
    los_vast._weg(wig)
    try:
        stukken, lab = los_stuk._stukken(blok.data)
        if not stukken:
            return 0
        p = los_vast._punten(blok) - np.array(midden)
        z = p @ np.array(as_)
        ver = np.linalg.norm(p - z[:, None] * np.array(as_), axis=1)
        boven = z > VRIJ_MM * u / 2 + ver * math.tan(math.radians(schuin)) - 0.05 * u  # loopt door in het hoofd
        uitsteek = z > 0.05 * u  # anders is het de romp onder de snede, daar ging niets weg
        terug = [s[0] for s in stukken if not boven[lab == s[0]].any() and uitsteek[lab == s[0]].any()]
        if not terug:
            return 0
        los_vast._houd(blok, np.isin(lab, terug))
        samen = los_vast._bool(deel_a, blok, "UNION", hulp)
        goed = len(los_stuk._stukken(samen.data)[0]) <= len(los_stuk._stukken(deel_a.data)[0])
        if goed:
            leeg, deel_a.data, samen.data = deel_a.data, samen.data, bpy.data.meshes.new("leeg")
            bpy.data.meshes.remove(leeg)
        los_vast._weg(samen)
        return len(terug) if goed else 0
    finally:
        los_vast._weg(blok)


def door_gezicht(context, naam, delen):
    """Vond `probeer` een taille, maar lukte de snede daar niet, dan mag de gewone zoektocht niet hoger uitkomen: dan zijn
    mond en kin weg zonder dat de knop iets meldt (Rogue, Skeleton Warrior en Kringle, ronde 2, GEZIEN)."""
    c = delen[0].get("cj_centrum")
    if GRENS[0] is None or c is None or naam.split()[-1].lower() != "neck":
        return False
    midden, as_, hoogte = GRENS[0]
    return (Vector(c) - midden).dot(as_) > TE_HOOG * hoogte


@contextmanager
def _smalle_kraag(u, schuin, gezien, midden, as_, breed, doos=None):
    """Tijdens de snede: de kegel tot de rand van de hals, daarbuiten een vlakke romp en een flauw schuin hoofd."""
    from .. import een_lid, gewricht, los_stuk
    from . import los_vast
    bereid, profielen, ruim = een_lid.bereid, gewricht.kraag_profielen, los_stuk.ruim
    dichtbij = gewricht.te_dicht

    def te_dicht(bron, centrum, richting, maat, u_):
        # Voor de snede is kraag_r nog de verste huid in het vlak (een cape, de buik): "keep 159 mm apart" (Possum, GEZIEN).
        if "kraag_r" in maat:
            maat = {**maat, "kraag_r": max(maat["naad_r"], min(maat["kraag_r"], HALS * breed if doos is None else 0.0))}
        return dichtbij(bron, centrum, richting, maat, u_)

    def smal(werk, frame, vlak_z, diepte, marge, solver, hulp):
        maat = een_lid.KRAAG[0]
        if maat is None or "kraag_r" not in maat:
            return False, "no room for a ball in this neck"
        maat["kraag_r"] = maat["naad_r"]  # bereid maakt hem weer zo breed als de hals
        if doos is None:
            uit = bereid(werk, frame, vlak_z, diepte, marge, solver, hulp)
            if not uit[0] and uit[1] == een_lid.MELD_DICHT:
                # Schouders of een cape vlak naast de hals (Skeleton Warrior, GEZIEN). Door het hele vlak mag hier: wat niet
                # aan het hoofd vastzit, zet _armen_heel terug, en een los stuk blijft een weigering.
                een_lid.reset()
                uit = True, None
        else:  # heup_schuin.py: alleen de eigen helft van het figuur, een_lid zag het andere been als "te dicht"
            een_lid.reset()
            een_lid.STAND.update(h=los_vast._doos(*doos, hulp), kant="B", solver=solver, bronnen={})
            uit = True, None
        # Zit er een cape of schouder in het vlak, dan meet bereid die mee: de kegel sneed bij de Skeleton Warrior 12 mm
        # uit de schouders, tot 52 mm van het midden (GEZIEN). De hals zelf is genoeg, daarbuiten is het vlak.
        maat["kraag_r"] = max(maat["naad_r"], min(maat["kraag_r"], HALS * breed))
        gezien.append(maat["kraag_r"])
        return uit

    def vlak(maat, groot, n_boog=24):
        uit = profielen(maat, groot, n_boog)
        if uit is None:
            return None
        weg_a, weg_b = uit
        v, R = maat["midden_z"] + maat["schuif"], maat["kraag_r"]
        a = [(r, z if abs(z - v) > 1e-9 or r < R - 1e-9 else v - VRIJ_MM * u / 2) for r, z in weg_a]
        b = [(r, z if abs(z - v) > 1e-9 or r < R - 1e-9 else
              v + VRIJ_MM * u / 2 + r * math.tan(math.radians(schuin))) for r, z in weg_b]
        return a, b

    def heel(werk, deel_a, deel_b, u_):
        if doos is not None:
            p = los_vast._punten(deel_b)
            if min(abs(p - doos[0]).min(), abs(p - doos[1]).min()) < 0.02 * u:
                return 0, [999.0]  # het been loopt door tot aan de doos: dan zit het nog ergens aan vast
        n = _armen_heel(werk, deel_a, u, midden, as_, gezien[-1], schuin) if gezien else 0
        if n:
            print(f"[cj-rig] narrow collar: {n} raised parts of the body kept whole", flush=True)
        return ruim(werk, deel_a, deel_b, u_)
    een_lid.bereid, gewricht.kraag_profielen, los_stuk.ruim, gewricht.te_dicht = smal, vlak, heel, te_dicht
    try:
        yield
    finally:
        een_lid.bereid, gewricht.kraag_profielen, los_stuk.ruim, gewricht.te_dicht = bereid, profielen, ruim, dichtbij


def probeer(context, arm, doel, m, naam, herkomst):
    """(ok, matrix, nieuwe delen) voor de nek van een figuur met een groot hoofd; (False, TE_DICHT, None) als er alleen een
    eerder gewricht in de weg zit."""
    from .. import gesloten
    from ..eigenschappen import eenheid_per_mm
    from . import afstand, figuur, geheugen, nek_kaak, rig
    u = eenheid_per_mm(context.scene)
    # Van het hele figuur: zijn de benen er al af, dan zocht hij anders in kleinere stappen op andere plekken (Bitmoji, GEZIEN).
    heel = bpy.data.objects.get(doel.get("cj_figuur") or "")
    hoogte = max(doel.dimensions if heel is None else heel.dimensions)
    vorm = taille(rig.bvh_van(doel, context.evaluated_depsgraph_get()), m, hoogte)
    GRENS[0] = None
    if vorm is None:
        return False, None, None
    midden, breed, straal = vorm
    as_ = m.col[2].to_3d().normalized()
    GRENS[0] = midden.copy(), as_.copy(), hoogte
    print(f"[cj-rig] {naam}: big head, waist {breed / u:.0f} mm wide, {(midden - m.to_translation()).dot(as_) / u:.1f} mm "
          "past the bone", flush=True)
    inst = context.scene.click_joints
    oud = inst.kogel_auto, inst.kogel_mm, afstand.kraag_weg[0]
    cursor = context.scene.cursor

    hoofdhuid, kaak = nek_kaak.huid(context, arm), []

    def snij(mm, schuin, hoger=0.0):
        """(nieuwe delen of None, graden, matrix, wat er ervoor was, reden)."""
        inst.kogel_mm = mm
        afstand.kraag_weg[0] = True
        k = m.copy()
        hart = midden + as_ * hoger
        k.col[3][:3] = hart - as_ * (1.4 * mm / 2 * u)
        for o in [o for o in context.view_layer.objects if o is not None]:
            o.select_set(False)
        doel.select_set(True)
        context.view_layer.objects.active = doel
        cursor.rotation_mode = "QUATERNION"
        cursor.matrix = k
        voor, gezien = {o.name for o in bpy.data.objects}, []
        with _smalle_kraag(u, schuin, gezien, hart, as_, breed):
            ok, melding, nieuw = figuur.plaats_gewricht(context, "NECK", naam, 0, herkomst, waar=("waist", schuin, round(hoger / u, 2)))
        if not ok:
            return None, 0.0, k, voor, melding
        delen = [d for d in nieuw or [] if d.type == "MESH" and d.get("cj_deel") in ("A", "B")]
        fout = None
        if not delen or rig.kogel_vast(nieuw):
            fout = "blocked"
        elif not all(gesloten.is_gesloten(d.data)[0] for d in delen):
            fout = "open edges"
        elif rig.verloren_stuk(context, doel, nieuw, k.to_translation(), max(straal, 15 * u)) > rig.VERLOREN_MAX:
            fout = "lost part of the model"
        elif rig.wig_weg(context, doel, nieuw):
            fout = "lost a wedge"
        elif rig.steel_te_dun(nieuw, u):
            fout = "neck of the ball too thin"
        else:
            fout = rig.kogel_fout(context, arm, naam, nieuw, doel)
        if not fout:
            deel = {d["cj_deel"]: d for d in delen}
            if not kaak:
                kaak.extend(nek_kaak.op_romp(hoofdhuid, deel["A"], hart, as_, gezien[-1], u))
                fout = KAAK if kaak else None
            elif not nek_kaak.mee(kaak, deel["B"], u):
                fout = KAAK
        if fout:
            rig.draai_terug(context, doel, voor)
            geheugen.afgekeurd("fout", fout)
            return None, 0.0, k, voor, fout
        for d in delen:
            d["cj_kraag_r"] = gezien[-1]  # de echte breedte, voor de afstand tot schouders en ellebogen
        return nieuw, rig.kogel_graden(nieuw), k, voor, None

    onder_kaak = False
    beste, te_dicht = None, False  # (graden, mm, schuin, hoger)
    try:
        hoogtes = [q * VERSCHUIF * hoogte for q in (0, -1, 1, 2, 3)]  # hoger tot net onder de kin (Bitmoji, GEZIEN)
        while hoogtes:
            hoger = hoogtes.pop(0)
            for deel in KOGEL:
                mm = round(2 * deel * breed / u) / 2
                for schuin in SCHUIN:
                    nieuw, graden, k, voor, reden = snij(mm, schuin, hoger)
                    print(f"[cj-rig] {naam}, waist {hoger / u:+.1f}, ball {mm} mm, chin {schuin:.0f} deg: "
                          f"{f'moves {graden:.0f}' if nieuw is not None else reden or 'nothing was cut'}", flush=True)
                    te_dicht = te_dicht or "too close" in (reden or "")
                    if nieuw is None and reden != "blocked":
                        break  # een schuiner hoofd helpt daar niet tegen
                    if nieuw is not None and graden >= GENOEG:
                        return True, k, nieuw
                    if nieuw is not None:
                        rig.draai_terug(context, doel, voor)
                        if beste is None or graden > beste[0] + 1:
                            beste = graden, mm, schuin, hoger
                        if graden < MIN_GRADEN - 1:
                            break
                if te_dicht or nieuw is not None or reden in ("blocked", KAAK):
                    break  # een kleinere kogel beweegt daar ook niet verder
            if te_dicht:
                break
            if kaak and not onder_kaak:
                # Hoger blijft hij ook zitten; net onder de kaak is de enige plek waar hij met het hoofd meegaat.
                hoogtes = [h for h in nek_kaak.hoogtes(kaak, midden, as_, SCHUIN[0], u) if h > -KAAK_DIEP * hoogte]
                onder_kaak, beste = True, None
        if beste is not None and beste[0] >= MIN_GRADEN:
            nieuw, _graden, k, _voor, _reden = snij(*beste[1:])
            if nieuw is not None:
                return True, k, nieuw
        afstand.kraag_weg[0] = oud[2]
        return False, TE_DICHT if te_dicht else None, None
    finally:
        inst.kogel_mm = oud[1]
        inst.kogel_auto = oud[0]
