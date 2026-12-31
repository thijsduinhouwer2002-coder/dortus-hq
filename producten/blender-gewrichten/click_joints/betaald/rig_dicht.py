"""Pro 1.2.22 (11 dec, MakeHuman-mens van een betalende koper, Blender 5.2.5): Figure from rig op een dichte kopie
als de snede op de fijne mesh een stuk van het model verliest.

De koper exporteerde een MakeHuman-mens als FBX (13.378 vlakken, één gesloten stuk). Check mesh noemde hem
watertight, dus het paneel verborg Make watertight. Figure from rig gaf dan 7 gewrichten (MakeHuman-rig) en 0
(Mixamo-rig), elk overgeslagen gewricht met "the cut lost part of the model here"; na Make watertight 8 en 6 (GEZIEN,
logs bij Thijs). Een gesloten mesh is dus niet altijd een mesh die de snede heel laat (dunne vingers en tenen).

Daarom: geeft de eerste ronde minstens één "lost part" en was de mesh nog geen dichte kopie (Make watertight of de
samenvoeging van meerdere meshes, issue 675), dan draait alles van die ronde terug, komt er een dichte kopie zoals
Make watertight hem maakt (zelfde voxel, rig erop zonder vertex groups, origineel verborgen bewaard) en draait Figure
from rig nog eens. Geeft de kopie minder gewrichten dan de eerste ronde, dan gaat ook die terug en telt de eerste
ronde opnieuw (op de fijne mesh). Een mesh waar alles lukt merkt niets: geen extra tijd, geen remesh."""
import bpy

DICHT_TEKST = "on a watertight copy (cuts on the original mesh lost part of it)"


def _terug(context, bron, voor):
    """Alles weg wat na `voor` ontstond (delen, kopie), bron weer zichtbaar en zonder figuurgegevens."""
    from .benen_open import herstel
    from .rig import draai_terug
    herstel(context)  # stonden de benen open voor die ronde, dan ook de rig terug
    draai_terug(context, bron, voor)
    for sleutel in ("cj_figuur", "cj_rig_overgeslagen"):
        bron.pop(sleutel, None)
    for o in context.view_layer.objects:
        o.select_set(False)
    bron.select_set(True)
    context.view_layer.objects.active = bron


def _kopie(context, bron):
    """Dichte kopie zoals Make watertight (gesloten.py), actief en geselecteerd; None als dat niet lukt.

    Met de Exact-solver (Blender 4.2) hooguit MAX_VLAKKEN_EXACT vlakken, net als de samengevoegde kopie in
    dichte_kopie. GEZIEN 11 dec, CI 4.2.23 Linux (tak claude/blender-1222-ci2): de kopie van de MakeHuman-mens van
    300 mm kreeg bij voxel 0,5 mm 293.294 vlakken; de vijfde snede (bron 205.641 vlakken) gaf deel A met 2.029 in
    plaats van ±180.000 vertices (op Windows 4.2.23 wel goed), daarna alleen nog lege delen. Pakt de grovere kopie
    slechter uit, dan telt de fijne mesh weer (met_dichte_kopie)."""
    from ..eigenschappen import eenheid_per_mm
    from ..gesloten import MAX_VLAKKEN_EXACT, dichte_kopie, rig_van
    from ..gewricht import solver_naam
    voxel = context.scene.click_joints.voxel_mm * eenheid_per_mm(context.scene)
    kopie, _fout = dichte_kopie(context, [bron], voxel, bron.name + "_watertight")
    for _ in range(3):
        if kopie is None or solver_naam() != "EXACT" or len(kopie.data.polygons) <= MAX_VLAKKEN_EXACT:
            break
        voxel *= (len(kopie.data.polygons) / MAX_VLAKKEN_EXACT) ** 0.5 * 1.05
        me = kopie.data
        bpy.data.objects.remove(kopie)
        bpy.data.meshes.remove(me)
        kopie, _fout = dichte_kopie(context, [bron], voxel, bron.name + "_watertight")
    if kopie is None:
        return None
    rig = rig_van(bron)
    if rig is not None:
        kopie.modifiers.new("Armature", "ARMATURE").object = rig  # zonder vertex groups: blijft in deze pose
    kopie["cj_gesloten"] = True
    kopie["cj_bron"] = bron.name
    bron.hide_set(True)
    for o in context.view_layer.objects:
        o.select_set(False)
    kopie.select_set(True)
    context.view_layer.objects.active = kopie
    context.view_layer.update()
    return kopie


def met_dichte_kopie(op, context):
    """Figure from rig (op._uit_rig), en zo nodig een tweede ronde op een dichte kopie. Geeft de uitslag van de
    ronde die telt; op._uitslag is het bericht daarvan."""
    bron = context.active_object
    voor = {o.name for o in bpy.data.objects}
    uit = op._uit_rig(context)
    if (bron is None or bron.type != "MESH" or getattr(op, "_al_dicht", True)
            or not getattr(op, "_verloren", 0)):
        return uit
    eerste = op._gelukt
    print(f"[cj-rig] {op._verloren} joint(s) lost part of the fine mesh: again on a watertight copy", flush=True)
    _terug(context, bron, voor)
    kopie = _kopie(context, bron)
    op._eigen_kopie = kopie is not None
    if kopie is not None:
        uit = op._uit_rig(context)
        if op._gelukt >= eerste:
            niveau, tekst = op._uitslag
            # Direct achter het aantal, vóór een eventuele tweede zin (zoals "2 loose bits thinner than the voxel").
            kop, punt, rest = op._tekst.partition(". ")
            op._uitslag = (niveau, tekst.replace(op._tekst, f"{kop} {DICHT_TEKST}{punt}{rest}", 1))
            return uit
        print(f"[cj-rig] watertight copy gave {op._gelukt} joints, the fine mesh {eerste}: back to the fine mesh",
              flush=True)
        _terug(context, bron, voor)
    op._eigen_kopie = False
    op._al_dicht = True
    return op._uit_rig(context)
