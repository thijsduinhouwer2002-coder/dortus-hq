"""Schouder en elleboog samen op een korte, dikke arm (1.2.40).

2 jan 2027, Mage van KayKit op 300 mm: de bovenarm is 27 mm lang en 25 mm dik. De afstandsregel tussen twee scharnieren
(scharnier_vorm.te_dicht) vroeg 35 mm, er was 32, dus de schouder bleef stijf. Die regel rekent met een bol waar de hele
buigruimte in past, maar die ligt aan één kant. Hier, als al het andere mislukte: de elleboog iets verder de onderarm in, de
schouder als scharnier waar de arm vrij uit de romp komt, en daarna bewijs met de echte vorm: de elleboog buigt nog net zo
ver en houdt zijn eindstop, de nek beweegt nog, en de schouder haalt minstens SCHOUDER_MIN. Anders alles terug."""
import bpy
from mathutils import Vector

# Deel van de onderarm voorbij de elleboog; verder zit hij op de pols. De tweede als het lid daar te dun is om het bot in te
# hebben (Skeleton Warrior van KayKit, GEZIEN).
ELLEBOOG_PLEKKEN = (0.8, 0.5)
ELLEBOOG_GRADEN = (90, 60)
SCHOUDER_PLEKKEN = (0.55, 0.65, 0.75, 0.85, 0.6, 0.7, 0.8, 0.95)  # deel van de bovenarm vanaf de schouder; eerst grof, dan ertussen
SCHOUDER_GRADEN = 60
WAND_MM = 3.0  # GOK: minstens zoveel arm tussen de twee knokkels, niet geprint


def _heel(vast, onderarm, nieuw, u):
    """Buigt het scharnier van `onderarm` na de schoudersnede nog net zo ver als tegen `vast` (het deel van ervoor)?"""
    import math
    from .scharnier_heel import _bij, grens, zelfde
    b = onderarm
    punt = Vector(b["cj_scharnier_punt"])
    bol = 1.5 * math.sqrt(2) * float(b["cj_breedte"]) + float(b["cj_naad_r"])
    as_ = Vector(b["cj_as"]).cross(Vector(b["cj_buigkant"])).normalized()
    if b["cj_deel"] == "A":
        as_ = -as_
    los, voor_, na_ = _bij(b, punt, bol), [_bij(vast, punt, bol)], [_bij(d, punt, bol) for d in nieuw]
    for richting, top in ((as_, float(b["cj_bereik_graden"])), (-as_, float(b.get("cj_achter_graden", 0.0)))):
        voor, na = grens(voor_, los, punt, richting, top), grens(na_, los, punt, richting, top)
        if not zelfde(voor, na):
            print(f"[cj-rig] hinge next to a hinge: {onderarm.get('cj_lid') or onderarm.name} bends to {na} instead of {voor}, undone", flush=True)
            return False
    return True


def buren_heel(context, fig, doel, nieuw, punt, ver, u):
    """Buigt elk ander scharnier van `doel` binnen `ver` van `punt` na de snede nog hetzelfde? (1.2.41, heup naast de knie)."""
    from . import afstand
    delen = _delen(nieuw)
    los = [b for b in context.scene.objects if b.type == "MESH" and b.visible_get() and b not in delen and b is not doel
           and b.get("cj_figuur") == fig and b.get("cj_soort") == "SCHARNIER" and "cj_scharnier_punt" in b]
    for p, _reik, _knokkel in afstand.scharnieren(doel):
        if (p - punt).length > ver:
            continue
        b = next((b for b in los if (Vector(b["cj_snijpunt"]) - p).length < 0.01 * u), None)
        if b is None or not _heel(doel, b, delen, u):
            return False
    return True


def _snij(context, doel, m, sleutel, naam, graden, herkomst):
    """Eén scharnier op m. (nieuwe delen of None, melding, wat er ervoor was)."""
    from . import figuur
    for o in [o for o in context.view_layer.objects if o is not None]:
        o.select_set(False)
    doel.select_set(True)
    context.view_layer.objects.active = doel
    cursor = context.scene.cursor
    cursor.rotation_mode = "QUATERNION"
    cursor.matrix = m
    voor = {o.name for o in bpy.data.objects}
    ok, melding, nieuw = figuur.plaats_gewricht(context, sleutel, naam, graden, herkomst, soort_over=("HINGE", 90))
    return (nieuw if ok else None), melding, voor


def _delen(nieuw):
    return [d for d in nieuw or [] if d.type == "MESH" and d.get("cj_deel") in ("A", "B")]


def probeer(context, arm, mesh, fig, schouderbot, elleboogbot, voorkant, naam, naam_elleboog, herkomst, ook_alleen=False):
    """Zet elleboog en schouder samen. Het figuur heeft op deze arm nog geen gewricht. Geeft
    [(doel, nieuwe delen, plek, bot, sleutel, naam)] voor elleboog en schouder, of None (dan staat alles terug).
    ook_alleen: lukt de schouder niet, houd dan de elleboog (die op zijn gewone plek niet lukte)."""
    from ..eigenschappen import eenheid_per_mm
    from . import geheugen, rig, scharnier_vorm
    u = eenheid_per_mm(context.scene)
    context.view_layer.update()

    def deel(punt):
        return rig.deel_met(context, [o for o in context.scene.objects if o.type == "MESH" and o.visible_get()
                                      and (o is mesh or o.get("cj_figuur") == fig)], punt)

    def goed(doel, nieuw, punt, lengte):
        bol = max(0.6 * lengte, 15 * u)
        return not (rig.los_door_snede(nieuw, doel) or rig.verloren_stuk(context, doel, nieuw, punt, bol) > rig.VERLOREN_MAX
                    or rig.ver_weg(doel, nieuw, u, punt, bol))

    me, ms = (rig.cursor_matrix(arm, b, 1) for b in (elleboogbot, schouderbot))
    le, ls = rig.bot_lengte(arm, elleboogbot), rig.bot_lengte(arm, schouderbot)
    as_s = ms.col[2].to_3d().normalized()
    # De arm opzij (T-houding): omlaag buigen, en lukt dat niet naar voren. Hangt hij al, dan alleen naar voren.
    kanten = [Vector((0, 0, -1)), voorkant] if abs(as_s.z) < 0.5 else [voorkant]
    begin = {o.name for o in bpy.data.objects}
    gezien = False
    for plek_e, graden in [(p, g) for p in ELLEBOOG_PLEKKEN for g in ELLEBOOG_GRADEN]:
        doel_e = deel(me.to_translation() + me.col[2].to_3d().normalized() * plek_e * le)
        if doel_e is None:
            print(f"[cj-rig] short arm: no limb {plek_e} past {naam_elleboog}", flush=True)
            continue
        if plek_e != ELLEBOOG_PLEKKEN[0] and gezien:
            break  # op de eerste plek zat het lid wel; dan is dit dezelfde zoektocht nog eens
        gezien = gezien or plek_e == ELLEBOOG_PLEKKEN[0]
        m = rig.scharnier_plekken(context, doel_e, rig.buig_naar(me, voorkant), le, (plek_e,))[-1][0]
        nieuw_e, melding, voor = _snij(context, doel_e, m, "ELBOW", naam_elleboog, graden, herkomst)
        if nieuw_e is None or not goed(doel_e, nieuw_e, m.to_translation(), le):
            print(f"[cj-rig] short arm, {naam_elleboog} up to {graden}: {melding}", flush=True)
            rig.draai_terug(context, doel_e, voor)
            continue
        for kant in kanten:
            for f in SCHOUDER_PLEKKEN:
                plek = ms.to_translation() + as_s * f * ls
                doel = deel(plek)
                onderarm = next((d for d in _delen(nieuw_e) if d is not doel), None)
                if doel is None or doel not in nieuw_e or onderarm is None or "cj_scharnier_punt" not in onderarm:
                    print(f"[cj-rig] short arm, {naam} at {f}: not in the part that ends at the elbow "
                          f"({doel.name if doel else None})", flush=True)
                    continue
                k = rig.buig_naar(ms, kant)
                k.col[3][:3] = plek
                scharnier_vorm.KORT_MM[0] = WAND_MM
                try:
                    nieuw, melding, voor = _snij(context, doel, k, "SHOULDER", naam, SCHOUDER_GRADEN, herkomst)
                finally:
                    scharnier_vorm.KORT_MM[0] = None
                if nieuw is None:
                    print(f"[cj-rig] short arm, {naam} at {f}: {melding}", flush=True)
                    rig.draai_terug(context, doel, voor)
                    continue
                bereik = rig.heup_bereik(nieuw) or 0.0
                if (bereik >= rig.SCHOUDER_MIN and goed(doel, nieuw, plek, ls) and _heel(doel, onderarm, _delen(nieuw), u)
                        and all(rig.kogel_heel(context, fig, b) for b in rig.kogels_van_figuur(context.scene, fig))):
                    print(f"[cj-rig] short arm: {naam} and {naam_elleboog} together, {bereik:.0f} and {graden}", flush=True)
                    return [(doel_e, nieuw_e, m.to_translation(), elleboogbot, "ELBOW", naam_elleboog),
                            (doel, nieuw, plek, schouderbot, "SHOULDER", naam)]
                print(f"[cj-rig] short arm, {naam} at {f}: undone, range {bereik:.0f}", flush=True)
                rig.draai_terug(context, doel, voor)
                geheugen.afgekeurd("fout", "cut, but undone")
        if ook_alleen:
            print(f"[cj-rig] short arm: only {naam_elleboog}, closer to the hand", flush=True)
            return [(doel_e, nieuw_e, m.to_translation(), elleboogbot, "ELBOW", naam_elleboog)]
        rig.draai_terug(context, doel_e, begin)
    return None
