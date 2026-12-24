"""Korte aanwijzingen in het paneel voor wie voor het eerst met een EIGEN model werkt (nachtproef 23 dec, Blender 5.3).

Vier avatars met rig en een handvol losse modellen liepen steeds op dezelfde plekken vast: het skelet of de startkubus is
gekozen in plaats van het lijf, het figuur is te klein, het model bestaat uit losse stukken, of het verkeerde deel is
gekozen bij het volgende gewricht. Hier staat alleen tekst: dit bestand meet en leest, het snijdt of verandert niets.
Elke regel is hooguit 34 tekens, want de zijbalk is standaard ongeveer 35 tekens breed."""
import bpy
import numpy as np
from mathutils import Vector

from . import gesloten
from .eigenschappen import eenheid_per_mm
from .schaal import KLEIN_MM, MAX_MM, buiten_bereik, maat_mm

AAN = [True]  # een andere build met een eigen route mag de aanwijzingen uitzetten
GOED_MM = 250.0  # vanaf ongeveer 25 cm werken de gewrichten het best (zo staat het ook in de handleiding)
DOEL_MM = 280.0


def _laag(context):
    return getattr(context, "view_layer", None) or bpy.context.view_layer  # paneeltoets geeft een nep-context


def bij_stap1(context, ob):
    """Hooguit één aanwijzing onder de regel "Mesh: ...", de dringendste eerst."""
    if not AAN[0]:
        return []
    return verkeerd_object(context, ob) or volgende(context, ob) or maat_regels(context, ob)


def verkeerd_object(context, ob):
    """Regels als niet het model zelf gekozen is, maar het skelet, een leeg ouderobject of de startkubus."""
    if ob is None:
        return []
    anders = any(o is not None and o is not ob and o.type == "MESH" and o.visible_get()
                 for o in _laag(context).objects)
    if not anders:
        return []
    if ob.type == "ARMATURE":
        return ["Skeleton selected, not the body.", "Click the body of your model."]
    if ob.type != "MESH":
        return ["This object has no mesh.", "Click the body of your model."]
    if ob.name == "Cube" and len(ob.data.vertices) == 8 and ob.visible_get():
        return ["This is the start cube.", "Press H to hide it,", "then click your model."]
    return []


def langste_zijde(delen, scene):
    """Langste zijde in mm van alle delen samen, zoals ze in de scene staan."""
    hoeken = np.array([tuple(o.matrix_world @ Vector(h)) for o in delen for h in o.bound_box])
    return float((hoeken.max(axis=0) - hoeken.min(axis=0)).max()) / eenheid_per_mm(scene)


def _schaal_regels(scene, mm):
    eenheid = float(f"{scene.unit_settings.scale_length * DOEL_MM / mm:.2g}")
    return ["Scene properties > Units:", f"Unit Scale {eenheid:g} makes it 28 cm."]


def maat_regels(context, ob):
    """Te groot of te klein, gemeten over het hele figuur. Alleen vóór de eerste snede: daarna verandert een andere
    Unit Scale ook de speling van de gewrichten die er al zijn."""
    if ob is None or ob.type != "MESH" or ob.get("cj_voorbeeld"):
        return []
    if any(o is not None and o.get("cj_deel") for o in context.scene.objects):
        return []
    scene = context.scene
    if buiten_bereik(ob, scene):
        return []  # dan staat de knop Convert to mm er al
    delen, _ = gesloten.figuur_delen(context, ob)
    mm = langste_zijde(delen, scene)
    if mm <= 0:
        return []
    if any(maat_mm(d, scene) > MAX_MM for d in delen):  # bij dat deel staat de knop Convert to mm
        return [f"Whole figure: {mm:.0f} mm, too big.", "Click its largest part,", "then click Convert to mm."]
    figuur = gesloten.rig_van(ob) is not None or "cj_voxel" in ob
    if mm < KLEIN_MM or (figuur and mm < GOED_MM):
        return [f"Longest side: {mm:.0f} mm", "Works best from about 25 cm."] + _schaal_regels(scene, mm)
    if mm > MAX_MM:  # elk deel past, samen te groot: Convert to mm verschijnt dan bij geen enkel deel
        return [f"Whole figure: {mm:.0f} mm, too big."] + _schaal_regels(scene, mm)
    return []


def volgende(context, ob):
    """Na het tweede gewricht: welk deel kies je voor het volgende? Bij het eerste paar geeft het paneel een eigen tip."""
    if ob is None or not ob.get("cj_deel"):
        return []
    zichtbaar = sum(1 for o in _laag(context).objects if o is not None and o.get("cj_deel") and o.visible_get())
    if zichtbaar < 3:
        return []
    uit = ["Next joint:"]
    if context.scene.click_joints.uit_elkaar:
        uit.append("Turn off Exploded view.")
    return uit + ["Click the part you want to cut,", "then set the 3D cursor on it."]


def losse_stukken(me):
    """Aantal losse stukken (punten die via randen aan elkaar zitten), losse punten zonder rand niet meegeteld.
    De binnenwand van een hol model is geen los stuk, zie _holtes."""
    if not me.edges:
        return 0
    r = np.empty(len(me.edges) * 2, dtype=np.int64)
    me.edges.foreach_get("vertices", r)
    a, b = r[0::2], r[1::2]
    groep = np.arange(len(me.vertices))
    while True:  # elk punt neemt het laagste nummer van zijn buren over; daarna springen we door naar de wortel
        laagst = np.minimum(groep[a], groep[b])
        nieuw = groep.copy()
        np.minimum.at(nieuw, groep[a], laagst)
        np.minimum.at(nieuw, groep[b], laagst)
        while True:
            verder = nieuw[nieuw]
            if np.array_equal(verder, nieuw):
                break
            nieuw = verder
        if np.array_equal(nieuw, groep):
            break
        groep = nieuw
    stukken, nummer = np.unique(groep, return_inverse=True)
    met_rand = np.zeros(len(stukken), dtype=bool)
    met_rand[nummer[a]] = True
    return int(np.count_nonzero(met_rand & ~_holtes(me, nummer, len(stukken))))


def _holtes(me, nummer, n):
    """Per stuk: is het de binnenwand van een holte? Die staat binnenstebuiten ten opzichte van het grootste stuk (inhoud
    met het andere teken) en ligt binnen de doos van een stuk dat wel goed staat. Een los onderdeel met omgekeerde vlakken
    dat ergens anders ligt, blijft dus gewoon een stuk. Join into one zou een holte dichtgieten (keuring 24 dec)."""
    me.calc_loop_triangles()
    if n < 2 or not me.loop_triangles:
        return np.zeros(n, dtype=bool)
    v = np.empty(len(me.vertices) * 3)
    me.vertices.foreach_get("co", v)
    v = v.reshape(-1, 3)
    v -= v.mean(axis=0)
    t = np.empty(len(me.loop_triangles) * 3, dtype=np.int64)
    me.loop_triangles.foreach_get("vertices", t)
    t = t.reshape(-1, 3)
    inhoud = np.bincount(nummer[t[:, 0]], np.einsum("ij,ij->i", v[t[:, 0]], np.cross(v[t[:, 1]], v[t[:, 2]])), n)
    om = inhoud * inhoud[np.argmax(np.abs(inhoud))] < 0
    laag, hoog = np.full((n, 3), np.inf), np.full((n, 3), -np.inf)
    np.minimum.at(laag, nummer, v)
    np.maximum.at(hoog, nummer, v)
    goed = np.flatnonzero(~om)
    for i in np.flatnonzero(om):
        om[i] = np.any(np.all((laag[goed] < laag[i]) & (hoog[goed] > hoog[i]), axis=1))
    return om


def stukken_regels(ob):
    if not AAN[0] or ob is None or not ob.get("cj_gesloten") or ob.get("cj_stukken", 1) < 2:
        return []
    if ob.get("cj_deel"):  # al gesneden: opnieuw samenvoegen zou de speling van dat gewricht afronden
        return []
    if "cj_voxel" in ob:  # al samengevoegd: wat nu nog los is, raakt elkaar niet, dus nog eens helpt niet
        return [f"{ob['cj_stukken']} pieces do not touch.", "Show the original with Alt + H,",
                "move them together, then join it."]
    return [f"Made of {ob['cj_stukken']} separate pieces.", "Joints may fail until you join."]


def na_weigering(ob):
    """Na een geweigerde snede: tel de stukken alsnog, want veel mensen klikken Check mesh nooit aan. Bestaat een dicht
    model uit losse stukken, dan meet Place joint er maar één en is het overal "Too thin" (robot van 100 stukken, 24 dec).
    Geeft de melding, of "" als dit niet de reden kan zijn. Het paneel toont daarna vanzelf de knop Join into one."""
    if not AAN[0] or ob is None or ob.type != "MESH" or ob.get("cj_deel") or "cj_voxel" in ob:
        return ""
    if not gesloten.is_gesloten(ob)[0]:
        return ""
    ob["cj_gesloten"], ob["cj_stukken"] = True, losse_stukken(ob.data)
    if ob["cj_stukken"] < 2:
        return ""
    return f"Nothing was cut. This may be why: the model is made of {ob['cj_stukken']} separate pieces. Try Join into one."


def niet_gesneden(context, ob):
    """Na een geweigerde snede toont stap 3 nog de uitslag van het vorige gewricht; zeg dat erbij."""
    if ob is None or context.scene.get("cj_niet_gesneden") != ob.name or ob.get("cj_passing") == "rood":
        return []
    return ["Last try: nothing was cut.", "Below is your earlier joint."]


def na_export(context):
    if "cj_laatste_export" not in context.scene:
        return []
    return ["Print one joint first, to test", "the fit on your printer."]


def teken(layout, regels):
    if not AAN[0] or not regels:
        return
    kol = layout.box().column(align=True)
    for i, regel in enumerate(regels):
        kol.label(text=regel, icon="INFO" if i == 0 else "BLANK1")
