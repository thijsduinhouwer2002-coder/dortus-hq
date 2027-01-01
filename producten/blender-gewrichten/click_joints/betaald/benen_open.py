"""Zitten de benen aan elkaar vast (schoenen, broekspijpen), dan zet Figure from rig ze zelf een stukje open.

28 dec 2026: drie van de vier VRoid-voorbeeldfiguren staan met de voeten tegen elkaar. Make watertight maakt daar een
blok van, dus knieën en heupen vielen allemaal af (benen_vast.py). De uitweg stond al in het paneel: de dijen in Pose Mode
10 tot 15 graden naar buiten, de voeten terug, opnieuw Make watertight. Dat zijn zes stappen die een beginner niet vindt.
Hier doet de knop het zelf, met de kleinste hoek die de benen los maakt.

Alleen als het kan: het model is een dichte kopie waarvan de bronmeshes er nog zijn en aan de rig hangen, de kopie is
niet bewerkt, en de botten laten zich draaien (geen IK). Lukt geen enkele hoek, dan staat de rig weer zoals hij stond en
verandert er niets. Lukt het wel, dan blijft de rig zo staan: de delen en de botten horen bij elkaar. Ctrl+Z haalt alles
terug. Komt er daarna toch geen enkel gewricht, gaat er iets mis, of telt een andere ronde (rig_dicht.py), dan zet
`herstel` de rig en de dichte kopie terug: anders bleef de rig van de koper open staan zonder dat hij iets kreeg."""
import math

import bpy
from mathutils import Matrix, Vector

GRADEN = (10, 15, 20)  # per been; de eerste hoek waarbij de onderbenen los zijn telt
_oud = [None]  # (naam rig, {bot: matrix_basis}, naam oude kopie, naam nieuwe kopie) zolang herstel nog kan


def herstel(context):
    """De rig weer zoals voor open_benen, de nieuwe kopie weg en de oude in beeld. Geeft de oude kopie, of None als er
    niets te herstellen was."""
    stand, _oud[0] = _oud[0], None
    if stand is None:
        return None
    rig, botten, oude, nieuwe = stand
    arm = bpy.data.objects.get(rig)
    for naam, m in botten.items() if arm is not None else ():
        pb = arm.pose.bones.get(naam)
        if pb is not None:
            pb.matrix_basis = m
    for ob in [o for o in bpy.data.objects if o.name.startswith(nieuwe + "_joint_too_thin")]:
        data = ob.data  # rode rand van een geweigerde plek, op de stand die nu weg is
        bpy.data.objects.remove(ob)
        if isinstance(data, bpy.types.Mesh) and data.users == 0:
            bpy.data.meshes.remove(data)
    nieuw = bpy.data.objects.get(nieuwe)
    if nieuw is not None:
        data = nieuw.data
        bpy.data.objects.remove(nieuw)
        if data.users == 0:
            bpy.data.meshes.remove(data)
    mesh = bpy.data.objects.get(oude)
    if mesh is not None:
        mesh.hide_set(False)
    context.view_layer.update()
    return mesh


def klaar(net_gemaakt):
    """De open stand blijft. Een oude kopie die deze knop zelf maakte gaat nu weg; die van de gebruiker blijft verborgen."""
    stand, _oud[0] = _oud[0], None
    mesh = bpy.data.objects.get(stand[2]) if stand is not None and net_gemaakt else None
    if mesh is not None:
        data = mesh.data
        bpy.data.objects.remove(mesh)
        if data.users == 0:
            bpy.data.meshes.remove(data)


def _bronnen(arm, mesh):
    """De meshes waar de dichte kopie van gemaakt is, of [] als dat niet (meer) klopt."""
    from ..gesloten import rig_van
    if not mesh.get("cj_gesloten") or mesh.get("cj_deel") or mesh.get("cj_vlakken") != len(mesh.data.polygons):
        return []  # geen kopie, al gesneden, of door de gebruiker bewerkt
    namen = list(mesh.get("cj_delen", None) or [mesh.get("cj_bron", "")])
    bron = [bpy.data.objects.get(n) for n in namen]
    if any(o is None or o.type != "MESH" or rig_van(o) is not arm for o in bron):
        return []
    return bron


def _benen(arm):
    """[(dijbot, voetbot of None, heup, knie)] links en rechts in de wereld, of None zonder twee herkende benen."""
    from .rig import herken, knie_kanten, ouders_van
    kanten = knie_kanten((pb.name for pb in arm.pose.bones), ouders_van(arm))
    plek = {}
    for pb in arm.pose.bones:
        h = herken(pb.name, kanten)
        if h is not None and h[0] in ("HIP", "KNEE"):
            plek.setdefault((h[1].split()[0], h[0]), pb)
    uit, mw = [], arm.matrix_world
    for kant in ("Left", "Right"):
        dij, scheen = plek.get((kant, "HIP")), plek.get((kant, "KNEE"))
        if dij is None or scheen is None or scheen not in dij.children_recursive:
            return None
        voet = min(scheen.children, key=lambda c: (mw @ c.head).z, default=None)
        uit.append((dij, scheen, voet))
    return uit


def _hangt_aan(bron, botten):
    """Hangt minstens één bronmesh met zijn punten aan elk van deze botten (of iets eronder)? Anders beweegt er niets."""
    for bot in botten:
        namen = {bot.name} | {k.name for k in bot.children_recursive}
        if not any(namen & {g.name for g in o.vertex_groups} for o in bron):
            return False
    return True


def _draai(context, arm, pb, as_, hoek):
    """Draai een pose-bot om zijn kop, om een as in de wereld."""
    mw = arm.matrix_world
    p = mw @ pb.head
    m = Matrix.Translation(p) @ Matrix.Rotation(hoek, 4, as_) @ Matrix.Translation(-p) @ mw @ pb.matrix
    pb.matrix = mw.inverted() @ m
    context.view_layer.update()


def _zet_open(context, arm, benen, voor, graden):
    """Beide dijen naar buiten, voeten even ver terug. False als de botten niet meebewegen (IK, slot)."""
    mw = arm.matrix_world
    heupen = [mw @ dij.head for dij, _s, _v in benen]
    for i, (dij, scheen, voet) in enumerate(benen):
        buiten = heupen[i] - heupen[1 - i]
        been = (mw @ scheen.head) - heupen[i]
        # De kant op waarbij de knie verder van het andere been komt.
        teken = max((1, -1), key=lambda t: (Matrix.Rotation(math.radians(t), 3, voor) @ been).dot(buiten))
        hoek = math.radians(graden) * teken
        doel = heupen[i] + Matrix.Rotation(hoek, 3, voor) @ been
        _draai(context, arm, dij, voor, hoek)
        if ((mw @ scheen.head) - doel).length > 0.02 * been.length:
            return False
        if voet is not None:
            _draai(context, arm, voet, voor, -hoek)
    return True


KNIE_HOOG = 0.12  # deel van knie naar heup: op deze hoogte boven de knie moeten de benen los zijn (knie_ook)


def rest_vast(context, ob, benen):
    """Hangen de twee onderbenen nog aan elkaar als je het figuur KNIE_HOOG boven de knieën doorsnijdt?"""
    from .benen_vast import samen
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(context.evaluated_depsgraph_get()))
    try:
        me.transform(ob.matrix_world)
        z = max(b["knie"].z + KNIE_HOOG * (b["dij"] - b["knie"]).length for b in benen)
        return bool(samen(me, Matrix.Translation(Vector((0, 0, z))), 0.0, benen, bij_cursor=False))
    finally:
        bpy.data.meshes.remove(me)


def open_benen(context, arm, mesh, voor, nieuwe_kopie, knie_ook=False):
    """(mesh, graden): een nieuwe dichte kopie met de benen open, of (mesh, 0) als het niet hoeft of niet kan.
    voor: voorkant van de figuur in de wereld. nieuwe_kopie(bronnen): maakt de kopie zoals Make watertight, of None.
    knie_ook: ook als ze pas bij de knie vastzitten (benen_vast.knie_vast)."""
    from .benen_vast import knie_vast, schenen_vast

    def vast(ob):
        return bool(schenen_vast(context, arm, ob)) or knie_ook and knie_vast(context, arm, ob)
    _oud[0] = None
    bron = _bronnen(arm, mesh)
    benen = _benen(arm) if bron else None
    if benen is None or not _hangt_aan(bron, [b for dij, scheen, _v in benen for b in (dij, scheen)]):
        return mesh, 0
    if not vast(mesh):
        return mesh, 0
    voor = Vector((voor[0], voor[1], 0.0))
    if voor.length < 1e-6:
        return mesh, 0
    voor.normalize()
    botten = [b for been in benen for b in been if b is not None]
    oud = {b.name: b.matrix_basis.copy() for b in botten}
    verborgen = {o.name: o.hide_get() for o in bron}

    def terug():
        for b in botten:
            b.matrix_basis = oud[b.name]
        context.view_layer.update()

    gelukt = None
    try:
        for o in bron:  # een verborgen mesh volgt zijn rig niet in de depsgraph
            o.hide_set(False)
        # Staan de originelen in een uitgezette of verborgen collectie, dan volgen ze de rig ook niet en komt de kopie
        # in diezelfde collectie terecht (keuring 28 dec: foutmelding in plaats van 4 gewrichten). Dan niets doen.
        if not all(o.visible_get() for o in bron):
            return mesh, 0
        for graden in GRADEN:
            terug()
            if not _zet_open(context, arm, benen, voor, graden):
                break
            kopie = nieuwe_kopie(bron)
            if kopie is None:
                continue
            context.view_layer.update()
            if not vast(kopie):
                gelukt = kopie, graden
                break
            data = kopie.data
            bpy.data.objects.remove(kopie)
            bpy.data.meshes.remove(data)
    finally:
        if gelukt is None:
            terug()
        for o in bron:
            o.hide_set(verborgen[o.name])
        context.view_layer.update()
    if gelukt is None:
        return mesh, 0
    _oud[0] = arm.name, oud, mesh.name, gelukt[0].name
    print(f"[cj-rig] legs were joined: opened {gelukt[1]} degrees each", flush=True)
    return gelukt


def tekst(graden):
    return (f"Your model's legs were joined, so each leg was turned {graden}\u00b0 outward (Ctrl+Z to undo)" if graden else "")
