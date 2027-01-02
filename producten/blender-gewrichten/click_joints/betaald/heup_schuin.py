"""Heup op een kort, dik been: een schuine snede van het kruis naar de buitenkant van de heup (1.2.41).

2 jan 2027 (ronde 2 van de proef, GEZIEN): bij alle zes mislukte figuren ontbraken beide heupen. Onder het kruis is de dij dan
te kort voor een kogel of scharnier naast de knie, en erboven nam een rechte snede beide benen mee. Actiefiguren lossen dat op
met een schuin vlak door de lies: de kogel zit in het dikke stuk van de heup, ver van de knie. Het been draait om de schuine
as (zo gaat het naar voren en naar achteren) en buigt een paar graden. De kegel blijft zo klein als bij nek_taille.

Alleen als er geen kogel en geen scharnier paste. Lukt het niet, dan blijft de heup overgeslagen zoals altijd."""
import math

import bpy
from mathutils import Matrix, Vector

HOEK = (45.0, 35.0, 55.0)     # graden: hoe steil het vlak naar buiten omhoog loopt
KOGEL = (0.5, 0.42, 0.35)     # kogel als deel van de smalste breedte in het vlak
NAAST = 1.1                   # kogel hooguit zo breed, als deel van de afstand tot het midden tussen de benen
TE_BREED = 1.45               # het been hooguit zoveel breder dan de dij vlak boven de knie
SCHUIN = 6.0                  # graden schuinte van het been buiten de kegel, gerekend vanaf het midden
MIN_GRADEN = 4.0              # zoveel buigt hij minstens, in de ruimste richting
DRAAI = (20.0, 40.0)          # zover moet het been naar voren kunnen draaien zonder iets te raken: de eerste is de eis
BOTS_MM3 = 3.0                # hooguit zoveel in elkaar tijdens het draaien


def _kruis(bvh, x_mid, y, z0, z1, u):
    """Laagste punt op de middenlijn tussen de benen dat in het figuur ligt, of None."""
    from .rig import _binnen_bvh
    z = z0
    while z < z1:
        if any(_binnen_bvh(bvh, Vector((x_mid, y + d * u, z))) for d in (-6, 0, 6)):
            return z
        z += 0.5 * u
    return None


KORT = 1.8  # een dij korter dan zoveel keer zijn dikte is kort en dik


def kort_been(context, arm, pb, doel):
    """Is deze dij kort en dik (Wendigo: 1,3) in plaats van gewoon (Rocketbox: 2,4)? Ook waar als de benen aan elkaar zitten."""
    from .. import passing
    from . import rig
    mw = arm.matrix_world
    heup = mw @ pb.head
    knie = max((mw @ c.head for c in pb.children), key=lambda p: (p - heup).length, default=mw @ pb.tail)
    k = (knie - heup).to_track_quat("Z", "Y").to_matrix().to_4x4()
    k.translation = (heup + knie) / 2
    dik = passing.smalste_breedte(rig.bvh_van(doel, context.evaluated_depsgraph_get()), k)
    print(f"[cj-rig] thigh {(knie - heup).length:.1f} long, {dik or 0:.1f} thick", flush=True)
    return not dik or (knie - heup).length < KORT * dik


def _been(doel, start, as_, x_mid, kant, punt, u):
    """(laag, hoog, breedte van de dij) om het been voorbij het schuine vlak, aan de eigen kant van het midden. Zit het andere been of een jas
    eraan vast, dan de laagste hoogte daarvan (het echte kruis ligt dan lager), en zonder been None. Wat los van het been onder het vlak hangt (de staart van Possum) valt er zo buiten."""
    import bmesh
    import numpy as np
    from . import rig
    me = rig._echte_mesh(doel)
    bm = bmesh.new()
    bm.from_mesh(me)
    bpy.data.meshes.remove(me)
    mid = Vector((x_mid + kant * 0.15 * u, 0.0, 0.0))
    for co, no in ((start, as_), (mid, Vector((kant, 0.0, 0.0)))):
        bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], dist=1e-5 * u, plane_co=co, plane_no=no, clear_inner=True)
    if not bm.verts:
        bm.free()
        return None
    begin = min(bm.verts, key=lambda v: (v.co - punt).length_squared)
    gezien, rij = {begin}, [begin]
    while rij:
        for e in rij.pop().link_edges:
            for v in e.verts:
                if v not in gezien:
                    gezien.add(v)
                    rij.append(v)
    p = np.array([v.co for v in gezien])
    bm.free()
    raakt = abs(p[:, 0] - mid.x) < 0.02 * u
    if raakt.any():
        return float(p[raakt, 2].min())
    onder = p[p[:, 2] < p[:, 2].min() + 0.5 * max(start.z - p[:, 2].min(), 1.0 * u)]  # de dij zelf, vlak boven de knie
    return p.min(axis=0) - 0.5 * u, p.max(axis=0) + 0.5 * u, float(np.ptp(onder[:, 0]))


def _draai_vrij(delen, midden, as_, rest, u):
    """Hoeveel graden het been naar beide kanten om de schuine as draait zonder romp of ander deel te raken."""
    from ..uit_elkaar import echte_matrix
    from . import los_vast, rig
    a, b = (next(d for d in delen if d.get("cj_deel") == k) for k in "AB")
    hulp = bpy.context.scene.collection
    kopie = []

    def los(d):
        o = bpy.data.objects.new("cj_draai", rig._echte_mesh(d))
        hulp.objects.link(o)
        kopie.append(o)
        return o
    try:
        been, vast = los(b), [los(a), *(los(r) for r in rest)]
        c = Matrix.Translation(midden)

        def raakt(g):
            been.matrix_world = c @ Matrix.Rotation(math.radians(g), 4, as_) @ c.inverted()
            bpy.context.view_layer.update()
            uit = 0.0
            for v in vast:
                x = los_vast._bool(been, v, "INTERSECT", hulp)
                uit += abs(los_vast._inhoud(x)) / u ** 3
                los_vast._weg(x)
            return uit
        nul, goed = raakt(0.0), 0.0
        for g in DRAAI:
            if max(raakt(g), raakt(-g)) > nul + BOTS_MM3:
                break
            goed = g
        return goed
    finally:
        for o in kopie:
            los_vast._weg(o)


def probeer(context, arm, pb, mesh, fig, naam, herkomst):
    """(ok, matrix, nieuwe delen) voor een heup met een schuine snede."""
    from .. import gesloten, passing
    from ..eigenschappen import eenheid_per_mm
    from ..gewricht import solver_naam
    from . import afstand, figuur, geheugen, korte_arm, nek_taille, rig
    from .heup_lijm import beide_dijen
    if solver_naam() != "MANIFOLD" or not pb.children:
        return False, None, None
    u, mw = eenheid_per_mm(context.scene), arm.matrix_world
    heup = mw @ pb.head
    knie = min((mw @ c.head for c in pb.children), key=lambda v: v.z)
    lengte = (heup - knie).length
    ander = next((mw @ q.head for q in arm.pose.bones if q != pb and q.parent == pb.parent
                  and abs((mw @ q.head).z - heup.z) < 0.2 * lengte
                  and abs((mw @ q.head).x - heup.x) > 2 * u), None)
    if heup.z - knie.z < 0.7 * lengte or lengte < 5 * u or ander is None:
        return False, None, None  # alleen een staand figuur met twee benen
    x_mid = (heup.x + ander.x) / 2
    kant = 1.0 if heup.x > x_mid else -1.0
    alle = [o for o in context.scene.objects if o.type == "MESH" and o.visible_get() and (o is mesh or o.get("cj_figuur") == fig)]
    doel = rig.deel_met(context, alle, heup.lerp(knie, 0.25))
    if doel is None:
        return False, None, None
    rig.benen_los(context, doel, arm, pb, u)  # dijen die elkaar raken: eerst een spleet, anders schuurt het been
    context.view_layer.update()
    bvh = rig.bvh_van(doel, context.evaluated_depsgraph_get())
    kruis = _kruis(bvh, x_mid, heup.y, knie.z + 2 * u, heup.z + 0.5 * lengte, u)
    if kruis is None:
        print(f"[cj-rig] {naam}, slanted: no crotch between the legs", flush=True)
        return False, None, None
    for _ in range(4):  # het kruis kan naar voren of achteren lager liggen dan recht onder de heup
        t, top = math.radians(HOEK[0]), Vector((x_mid, heup.y, kruis - 1.0 * u))
        b = _been(doel, top, Vector((kant * math.sin(t), 0.0, -math.cos(t))), x_mid, kant, heup.lerp(knie, 0.6), u)
        if not isinstance(b, float):
            break
        kruis = b - 0.5 * u
    if b is None or isinstance(b, float) or kruis < knie.z + 3 * u:
        print(f"[cj-rig] {naam}, slanted: the legs are joined down to the knees", flush=True)
        return False, None, None
    inst, cursor = context.scene.click_joints, context.scene.cursor
    oud = inst.kogel_auto, inst.kogel_mm, afstand.kraag_weg[0]

    def snij(mm, hoek):
        """(nieuwe delen of None, matrix, wat er ervoor was, reden)."""
        t = math.radians(hoek)
        as_ = Vector((kant * math.sin(t), 0.0, -math.cos(t)))  # naar het been
        start = Vector((x_mid, heup.y, kruis - 1.0 * u))
        d = (knie - heup).normalized()
        o = heup + d * ((start - heup).dot(as_) / d.dot(as_))  # waar het dijbot door het vlak gaat
        x = Vector((0.0, 1.0, 0.0))
        y = as_.cross(x)
        k = Matrix((x, y, as_)).transposed().to_4x4()
        for _ in range(3):  # naar het midden van de doorsnede
            ring = nek_taille._ring(bvh, o, x, y) if rig._binnen_bvh(bvh, o) else None
            if ring is None:
                return None, None, None, None, "no limb in this plane"
            o = sum(ring, Vector()) / len(ring)
        k.col[3][:3] = o
        breed = passing.smalste_breedte(bvh, k)
        if not breed:
            return None, None, None, None, "no limb in this plane"
        # Twee kogels naast elkaar: elk blijft in zijn eigen helft, anders past de tweede heup niet meer.
        inst.kogel_mm = max(4.0, math.floor(2 * min(mm * breed, NAAST * abs(o.x - x_mid)) / u) / 2)
        k.col[3][:3] = o - as_ * (1.4 * inst.kogel_mm / 2 * u)
        afstand.kraag_weg[0] = afstand.dicht_op[0] = True
        for q in [q for q in context.view_layer.objects if q is not None]:
            q.select_set(False)
        doel.select_set(True)
        context.view_layer.objects.active = doel
        cursor.rotation_mode, cursor.matrix = "QUATERNION", k
        voor, gezien, eigen = {q.name for q in bpy.data.objects}, [], _been(doel, start, as_, x_mid, kant, o.lerp(knie, 0.3), u)
        if eigen is None or isinstance(eigen, float):
            return None, k, voor, "", "both legs"
        *eigen, dij = eigen
        been = max(breed, eigen[1][0] - eigen[0][0])
        maat = f"ball {inst.kogel_mm:.1f} in {breed / u:.0f} mm, leg {been / u:.0f}, thigh {dij / u:.0f}"
        if been > TE_BREED * dij:
            # Rogue (GEZIEN): de dij zit half in een jas, dan nam het been een hoek van de buik met een tasje mee.
            return None, k, voor, maat, "the leg would take a piece of the body along"
        eigen[1][2] = heup.z + 1.2 * lengte  # boven het vlak moet de kom er ook in passen
        try:
            with nek_taille._smalle_kraag(u, SCHUIN, gezien, o, as_, breed, eigen):
                ok, melding, nieuw = figuur.plaats_gewricht(context, "HIP", naam, 0, herkomst, waar=("slant", hoek))
        finally:
            afstand.dicht_op[0] = False
        if not ok:
            return None, k, voor, maat, melding or "nothing was cut"
        delen = [q for q in nieuw or [] if q.type == "MESH" and q.get("cj_deel") in ("A", "B")]
        fout = None
        # Naar binnen zit het andere been er soms tegenaan (Kringle: 1 graad, GEZIEN). Dat hoort zo; naar voren telt.
        buigt = max((g for q in delen for g in q.get("cj_buig_graden", [])), default=0.0)
        if len(delen) != 2:
            fout = "blocked"
        elif not all(gesloten.is_gesloten(q.data)[0] for q in delen):
            fout = "open edges"
        elif buigt < MIN_GRADEN:
            fout = f"bends only {buigt:.0f}"
        elif beide_dijen(context, arm, delen) is not None:
            fout = "both legs"
        elif rig.verloren_stuk(context, doel, nieuw, o, max(0.6 * lengte, 15 * u)) > rig.VERLOREN_MAX:
            fout = "lost part of the model"
        elif rig.wig_weg(context, doel, nieuw):
            fout = "lost a wedge"
        elif rig.steel_te_dun(nieuw, u):
            fout = "neck of the ball too thin"
        elif not korte_arm.buren_heel(context, fig, doel, nieuw, o, 1.5 * lengte, u):
            fout = "the knee would lose range"
        elif not all(rig.kogel_heel(context, fig, q) for q in rig.kogels_van_figuur(context.scene, fig) if q not in delen):
            fout = "another ball would lose range"
        else:
            fout = rig.kogel_fout(context, arm, naam, nieuw, doel)
        if not fout:
            rest = [q for q in context.scene.objects if q.type == "MESH" and q.visible_get() and q.get("cj_figuur") == fig
                    and q not in delen and q is not doel and not _onder(q, knie, heup, x_mid, kant)]
            graden = _draai_vrij(delen, o, as_, rest, u)
            if graden < DRAAI[0]:
                fout = "the leg cannot turn forward"
            else:
                maat += f", bends {rig.kogel_graden(nieuw):.0f} to {buigt:.0f}, turns {graden:.0f}"
        if fout:
            rig.draai_terug(context, doel, voor)
            geheugen.afgekeurd("fout", fout)
            return None, k, voor, maat, fout
        for q in delen:
            q["cj_kraag_r"] = float(q["cj_naad_r"])  # elke snede blijft in zijn eigen helft; kogel_heel bewijst de andere heup
        return nieuw, k, voor, maat, None

    try:
        for hoek in HOEK:
            for deel in KOGEL:
                nieuw, k, _voor, maat, reden = snij(deel, hoek)
                print(f"[cj-rig] {naam}, slanted {hoek:.0f} deg, {maat}: {reden or 'ok'}", flush=True)
                if nieuw is not None:
                    return True, k, nieuw
                if reden in ("no limb in this plane", "both legs", "lost a wedge", "the leg would take a piece of the body along"):
                    break  # een kleinere kogel helpt daar niet
        return False, None, None
    finally:
        inst.kogel_mm, inst.kogel_auto, afstand.kraag_weg[0] = oud[1], oud[0], oud[2]


def _onder(ob, knie, heup, x_mid, kant):
    """Is dit deel het onderbeen of de voet van ditzelfde been? Dat draait met de dij mee."""
    from ..uit_elkaar import echte_matrix
    m = echte_matrix(ob)
    p = [m @ Vector(c) for c in ob.bound_box]
    return sum((q.x - x_mid) * kant for q in p) > 0 and max(q.z for q in p) < heup.z and min(q.z for q in p) < knie.z
