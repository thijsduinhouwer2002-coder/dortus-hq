"""Operator click_joints.plaats: snijdt het actieve figuur in twee gesloten delen met een gewricht.

Werkt op kopieën in wereldcoördinaten; het origineel blijft verborgen staan zodat het terug te halen is.
Booleans: Manifold-solver op Blender 4.5+, anders Exact. Het snijvlak ligt een fractie naast de
3D-cursor, want een snijvlak precies door bestaande punten gaf in 4.2 open randen.
"""
import contextlib
import math
import time

import bmesh
import bpy
from bpy.props import BoolProperty, FloatVectorProperty
from mathutils import Vector
from mathutils.bvhtree import BVHTree

from . import beweeg, cursor_lid, een_lid, kleur as kleuren, passing, schaal, uit_elkaar, vormen
from .eigenschappen import eenheid_per_mm, zet_auto_diameter
from .gesloten import gespiegeld, is_gesloten

from .maat import STEEL_KEGEL, TE_DUN, beste_maat, kies_auto, kraag_profielen, kraag_reik, steel, te_dicht  # maten: maat.py

# Exact-solver: Self Intersection uit. Met use_self aan gaf dezelfde snede op een arm van 261K driehoeken open delen
# (4.2.23 en 5.2.3).
EXACT_ZELF = False
# Alleen voor de test: een vaste solver ("EXACT" of "MANIFOLD") in plaats van de keuze per versie.
FORCEER_SOLVER = None
# Alleen tijdens Place joint via de knop: van beeld naar echte plek (Exploded view en Bend verschuiven deel B in beeld).
NAAR_ECHT = [None]


def naar_echt(context, ob):
    """Matrix van waar deel B in beeld staat naar waar het echt staat, of None als er niets verschoven is."""
    if ob.get("cj_deel") != "B":
        return None
    context.view_layer.update()
    return uit_elkaar.echte_matrix(ob) @ ob.matrix_world.inverted_safe()


def recht(richting):
    """Richting uit het beeld, meegedraaid naar de echte stand."""
    return richting if NAAR_ECHT[0] is None else (NAAR_ECHT[0].to_3x3() @ richting).normalized()


def solver_naam():
    if FORCEER_SOLVER:
        return FORCEER_SOLVER
    solvers = {s.identifier for s in bpy.types.BooleanModifier.bl_rna.properties["solver"].enum_items}
    if bpy.app.version >= (4, 5, 0) and "MANIFOLD" in solvers:
        return "MANIFOLD"
    return "EXACT"


def kijk_regio(context):
    """RegionView3D van de 3D-weergave waaruit de operator komt, of None.

    Vanuit de knop in de zijbalk is context.region_data leeg (de zijbalk heeft geen eigen
    3D-beeld); dan nemen we het hoofdbeeld van dezelfde 3D-weergave (space_data.region_3d)."""
    rv3d = getattr(context, "region_data", None)
    if rv3d is not None and hasattr(rv3d, "view_rotation"):
        return rv3d
    ruimte = getattr(context, "space_data", None)
    if ruimte is not None and ruimte.type == "VIEW_3D":
        return ruimte.region_3d
    return None


def kijkrichting(context, kijk=None):
    """Kijkrichting in wereldcoördinaten, of None zonder 3D-weergave. Een meegegeven kijk (eigenschap kijk_richting
    van de operator, lengte groter dan 0) gaat voor, zodat de toets in Blender zonder venster een kijker heeft."""
    if kijk is not None and Vector(kijk).length > 1e-9:
        return recht(Vector(kijk).normalized())
    rv3d = kijk_regio(context)
    if rv3d is None:
        return None
    return recht((rv3d.view_rotation @ Vector((0, 0, -1))).normalized())


def as_en_punt(context, inst, kijk=None):
    """(punt, as, bron van de as). Bron is "KIJK" of "CURSOR"; zonder 3D-weergave valt KIJK terug op CURSOR."""
    cursor = context.scene.cursor
    punt = cursor.location.copy() if NAAR_ECHT[0] is None else NAAR_ECHT[0] @ cursor.location
    if inst.as_bron == "KIJK":
        richting = kijkrichting(context, kijk)
        if richting is not None:
            return punt, richting, "KIJK"
    return punt, recht(cursor.matrix.col[2].xyz.normalized()), "CURSOR"


def cursor_naar_lid(context, bvh, punt, richting, u, kijk=None):
    """Shift + rechtsklik zet de cursor op de huid; daar is elk lid "Too thin here". Ligt het punt op de
    huid, dan schuift het naar het midden van het lid, en wijst de as langs de kijkrichting, dan komt de lidas uit het
    figuur (cursor_lid.py). Een geschatte lidas wijst omhoog (wereld-Z), of langs +X als hij plat ligt, zodat
    dezelfde klik altijd hetzelfde deel A geeft. Geeft (punt, as, uitleg); uitleg leeg als er niets veranderde."""
    k = kijkrichting(context, kijk)
    nieuw_punt, nieuwe_as, wat = cursor_lid.bijstellen(bvh, punt, richting, k, u)
    if not wat:
        return punt, richting, ""
    if "axis" in wat:
        z = nieuwe_as.z if abs(nieuwe_as.z) > 0.2 else nieuwe_as.x
        if z < 0:
            nieuwe_as = -nieuwe_as
    return nieuw_punt, nieuwe_as.normalized(), wat


def boolean(doel, gereedschap, actie, solver):
    een_lid.voor_boolean(doel, gereedschap, actie)  # wat de andere kant afhaalt alleen binnen het lid
    m = doel.modifiers.new(f"{actie}_{gereedschap.name}", "BOOLEAN")
    m.operation = actie
    m.object = gereedschap
    m.solver = solver
    if solver == "EXACT":
        m.use_self = EXACT_ZELF
        m.use_hole_tolerant = False
    gereedschap.hide_set(True)


def bak(ob, naam, collectie):
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    me.name = naam
    uit = bpy.data.objects.new(naam, me)
    collectie.objects.link(uit)
    een_lid.na_bak(naam, uit)  # de kopie aan de kant van het lid eerst binnen het lid
    return uit


def ruim_op(collectie):
    for ob in list(collectie.objects):
        me = ob.data
        bpy.data.objects.remove(ob)
        if me is not None and me.users == 0:
            bpy.data.meshes.remove(me)
    bpy.data.collections.remove(collectie)


def snij(hulp, werk, frame, maat, soort, solver):
    """Maakt deel A (met kogel of pen) en deel B (met kom of gat) in de hulpcollectie."""
    groot = max(werk.dimensions) * 2 + 20 * maat["r"]
    s = maat["s"]
    if soort == "KOGEL" and "naad_r" in maat:
        return snij_kogel(hulp, werk, frame, maat, solver, groot)
    boven = vormen.doos("cj_boven", groot, maat["schuif"], groot, frame, hulp)
    onder = vormen.doos("cj_onder", groot, -groot, maat["schuif"], frame, hulp)
    if soort == "KOGEL":
        kogel = vormen.bol("cj_kogel", maat["r"], maat["midden_z"], frame, hulp)
        nek = vormen.cilinder("cj_nek", maat["nek_r"], maat["onder_z"], maat["midden_z"], frame, hulp)
        kom = vormen.bol("cj_kom", maat["r"] + s, maat["midden_z"], frame, hulp)
        gat = vormen.cilinder("cj_opening", maat["open_r"], maat["onder_z"], maat["midden_z"], frame, hulp)
        uitsteek = [kogel, nek]
    else:
        pen = vormen.cilinder("cj_pen", maat["r"], maat["onder_z"], maat["top_z"], frame, hulp)
        kom = vormen.cilinder("cj_gat", maat["r"] + s, maat["onder_z"] - s, maat["top_z"] + s, frame, hulp)
        gat = None
        uitsteek = [pen]
    a = bak(werk, "cj_a_bron", hulp)
    boolean(a, boven, "DIFFERENCE", solver)
    for vorm in uitsteek:
        boolean(a, vorm, "UNION", solver)
    deel_a = bak(a, "cj_deel_a", hulp)
    if gat is not None:
        # Kom en nekgat eerst samen tot één gesloten snijvorm (nodig in 4.2).
        boolean(kom, gat, "UNION", solver)
        kom = bak(kom, "cj_snijvorm", hulp)
        kom.hide_set(True)
    b = bak(werk, "cj_b_bron", hulp)
    boolean(b, onder, "DIFFERENCE", solver)
    boolean(b, kom, "DIFFERENCE", solver)
    deel_b = bak(b, "cj_deel_b", hulp)
    return deel_a, deel_b


def klik_trechter(maat, tan, z_lip, z_top, z_bodem, frame, hulp):
    """Vorm smal (maat.KLIK): trechter zoals bij een open rand van 0,85, maar boven de plek waar hij KLIK * r breed is recht omhoog
    (cilinder met de straal van de klikrand) tot net in de kom. Zo is de nauwste plek op weg naar binnen de klikrand
    en niet de trechterrand van 0,85. Eén draaivorm: kegel plus losse cilinder gaf in 4.2.23 open randen.
    Vorm dik (klikrand = begin van de trechter): None, dan de gewone kegel."""
    r, klik_r, open_r = maat["r"], maat.get("klik_r", 0.0), maat["open_r"]
    if klik_r <= open_r + 1e-9 * r:
        return None
    z_klik = z_lip - (klik_r - open_r) / tan                       # hier is de trechter zelf KLIK * r breed
    z_boven = max(maat["midden_z"] - maat["klik_d"] + 0.05 * r, z_top)  # binnen de kom (bol r + s is daar wijder)
    onder_r = open_r + (z_lip - z_bodem) * tan
    profiel = [(0.0, z_bodem), (onder_r, z_bodem), (klik_r, z_klik), (klik_r, z_boven), (0.0, z_boven)]
    return vormen.draai("cj_trechter", profiel, frame, hulp)


def steel_vorm(maat, frame, hulp):
    """Steel van de kogel: recht met nek_r tot h0 onder het kogelmidden, dan
    een kegel van maat.STEEL_KEGEL graden tot onder_z (maat.steel). Eén draaivorm, zoals de trechter."""
    n, mz, onder = maat["nek_r"], maat["midden_z"], maat["onder_z"]
    h0, _, _ = steel(maat)
    z0 = mz - h0
    if z0 <= onder + 1e-6 * maat["r"]:
        return vormen.cilinder("cj_nek", n, onder, mz, frame, hulp)
    voet = n + (z0 - onder) * math.tan(math.radians(STEEL_KEGEL))
    return vormen.draai("cj_nek", [(0.0, onder), (voet, onder), (n, z0), (n, mz), (0.0, mz)], frame, hulp)


def snij_kogel(hulp, werk, frame, maat, solver, groot):
    """Bolnaad om het kogelmidden, nek 0,40r, trechter onder de klikrand.

    Deel A = figuur zonder (alles boven het kogelmidden en de bol naad_r + s/2), plus kogel en nek.
    Deel B = figuur binnen (alles boven het kogelmidden of de bol naad_r - s/2), zonder kom en trechter.
    Zo zit er in rechte stand precies de speling s tussen A en B, en draait B om het kogelmidden vrij
    tot de nek tegen de klikrand komt."""
    s, mz, r = maat["s"], maat["midden_z"], maat["r"]
    vlak = mz + maat["schuif"]  # vlakke snede alleen nog buiten de bol, door het kogelmidden
    kraag = kraag_profielen(maat, groot)
    if kraag is None:
        boven = vormen.doos("cj_boven", groot, vlak, groot, frame, hulp)
        onder = vormen.doos("cj_onder", groot, -groot, vlak, frame, hulp)
        bol_a = vormen.bol("cj_naad_a", maat["naad_r"] + s / 2, mz, frame, hulp)
        bol_b = vormen.bol("cj_naad_b", maat["naad_r"] - s / 2, mz, frame, hulp)
    kogel = vormen.bol("cj_kogel", r, mz, frame, hulp)
    nek = steel_vorm(maat, frame, hulp)
    kom = vormen.bol("cj_kom", r + s, mz, frame, hulp)
    tan = math.tan(math.radians(maat["trechter_graden"]))
    z_lip = mz - maat["lip_d"]
    z_top = z_lip + 0.25 * r
    z_bodem = mz - maat["naad_r"] - s - 0.5 * r
    trechter = klik_trechter(maat, tan, z_lip, z_top, z_bodem, frame, hulp) or vormen.kegel(
        "cj_trechter", maat["open_r"] + (z_lip - z_bodem) * tan, maat["open_r"] - 0.25 * r * tan, z_bodem, z_top, frame,
        hulp)
    a = bak(werk, "cj_a_bron", hulp)
    if kraag is None:
        boolean(a, boven, "DIFFERENCE", solver)
        boolean(a, bol_a, "DIFFERENCE", solver)
    else:
        # Kraag-naad (maat.KRAAG_WAND_MM): één draaivorm per kant, kleine bol om de kom plus de kegelvormige spleet.
        boolean(a, vormen.draai("cj_naad_a", kraag[0], frame, hulp, vormen.SCHEEF), "DIFFERENCE", solver)
    boolean(a, kogel, "UNION", solver)
    boolean(a, nek, "UNION", solver)
    deel_a = bak(a, "cj_deel_a", hulp)
    # Snijvormen eerst los tot één gesloten vorm (nodig in 4.2).
    if kraag is None:
        boolean(onder, bol_b, "DIFFERENCE", solver)
        snij_b = bak(onder, "cj_snij_b", hulp)
    else:
        snij_b = vormen.draai("cj_snij_b", kraag[1], frame, hulp, vormen.SCHEEF)
    snij_b.hide_set(True)
    boolean(kom, trechter, "UNION", solver)
    kom = bak(kom, "cj_snijvorm", hulp)
    kom.hide_set(True)
    b = bak(werk, "cj_b_bron", hulp)
    boolean(b, snij_b, "DIFFERENCE", solver)
    boolean(b, kom, "DIFFERENCE", solver)
    deel_b = bak(b, "cj_deel_b", hulp)
    return deel_a, deel_b


def verhuis(ob, naam, bron):
    for c in list(ob.users_collection):
        c.objects.unlink(ob)
    for c in bron.users_collection:
        c.objects.link(ob)
    ob.name = naam
    ob.data.name = naam


def markeer(ob, kleur, gegevens, maat=None, u=1.0):
    ob["cj_passing"] = kleur
    for k, v in gegevens.items():
        ob[k] = v
    if maat is None:
        kleuren.kleur_teken(ob, kleur)
    else:
        kleuren.kleur_deel(ob, kleur, gegevens["cj_snijpunt"], gegevens["cj_as"], maat["r"], maat["s"], u,
                           maat["midden_z"] - maat["schuif"] + maat["r"] + maat["s"])


_voortgang_diepte = [0]


# 0.1.16: hulp voor wie voor het eerst op de knoppen klikt. Aan in __init__.py. Uit = precies het gedrag van 0.1.15.
EERSTE_HULP = [False]
DUN = ("Nothing was cut: too thin here for a ball joint. Shift + right-click a thicker spot, then click Place joint. "
       "The red wire ball only marks this spot.")


STIL = [False]  # aan tijdens een knop die veel plekken na elkaar probeert


def meld(op, soort, tekst):
    """self.report, behalve als STIL aan staat: dan geen WARNING of INFO van elke tussenpoging in de statusbalk. Op de
    VRoid-voorbeeldavatar waren dat negen keer "Too close to another joint" en twee keer "This limb is joined ...",
    die een beginner als fouten leest; de knop die STIL aanzet geeft zelf één eindbericht. ERROR
    blijft: die wordt in bpy.ops een fout die de aanroeper leest. Hier staat STIL nooit aan."""
    if STIL[0] and "ERROR" not in soort:
        return
    if EERSTE_HULP[0] and "INFO" not in soort:
        # De statusbalk wist een reden na 5 seconden; het paneel laat hem staan zolang hij nog klopt (melding_bij).
        bpy.context.scene["cj_melding"] = [tekst, melding_bij(bpy.context)]
    op.report(soort, tekst)


BEZIG = [""]  # welke knop nu rekent; het paneel zegt dat onder die knop


@contextlib.contextmanager
def bezig(context, knop):
    """Tekent eerst in het paneel en de statusbalk dat er gerekend wordt. Tijdens het rekenen tekent Blender niets meer."""
    BEZIG[0] = knop
    werkblad = context.workspace
    try:
        if werkblad is not None:
            werkblad.status_text_set("Click Joints is working. Blender does not respond until it is done.")
            try:
                bpy.ops.wm.redraw_timer(type="DRAW_WIN_SWAP", iterations=1)
            except (AttributeError, RuntimeError, TypeError):
                pass  # dan alleen zonder deze melding
        yield
    finally:
        BEZIG[0] = ""
        if werkblad is not None:
            werkblad.status_text_set(None)


def net(ob):
    """Aantal punten, randen en vlakken. Verandert dat, dan is het net bewerkt en telt een oud oordeel niet meer."""
    return f"{len(ob.data.vertices)}/{len(ob.data.edges)}/{len(ob.data.polygons)}" if ob.type == "MESH" else ""


def melding_bij(context):
    """Waar een bewaarde reden bij hoort: het gekozen object, zijn net en de eenheid van de scene."""
    ob = context.active_object
    return "" if ob is None else f"{ob.name} {net(ob)} {context.scene.unit_settings.scale_length:g}"


def is_model(ob):
    """Een zichtbare mesh die je kunt snijden, dus niet het rode draadbolletje van een geweigerde plek."""
    return (ob is not None and ob.type == "MESH" and ob.visible_get()
            and not (ob.get("cj_passing") == "rood" and not ob.get("cj_deel")))


KUBUS = {(x, y, z) for x in (-1.0, 1.0) for y in (-1.0, 1.0) for z in (-1.0, 1.0)}
# Standaardnamen uit het menu Add > Mesh: wie zulke vormen erbij zet, bouwt zelf en dan kan de kubus bij het model horen.
BOUWVORMEN = ("Cube", "Sphere", "Icosphere", "Cylinder", "Cone", "Torus", "Plane", "Circle", "Grid", "Suzanne")


def startkubus(context, ob):
    """De onveranderde kubus van een nieuw bestand (2 x 2 x 2, op de oorsprong), met een ander model erin of erdoorheen.
    Bij twijfel False, dus gewoon een model: iemands eigen romp kan ook nog "Cube" heten."""
    if (ob is None or ob.name != "Cube" or ob.type != "MESH" or len(ob.data.vertices) != 8
            or len(ob.modifiers) or len(ob.constraints) or ob.parent is not None or len(ob.children)
            or {tuple(round(c, 4) for c in ob.matrix_world @ v.co) for v in ob.data.vertices} != KUBUS):
        return False
    verf = [s.material for s in ob.material_slots if s.material is not None]
    if any(not m.name.startswith("Material") for m in verf):
        return False
    erdoor = False
    for o in context.view_layer.objects:
        if o is None or o is ob or o.type != "MESH":
            continue
        if any(getattr(m, "object", None) is ob for m in o.modifiers) or any(s.material in verf for s in o.material_slots):
            return False
        if is_model(o) and o.name.split(".")[0] not in BOUWVORMEN:
            hoeken = [o.matrix_world @ Vector(h) for h in o.bound_box]
            if all(min(h[i] for h in hoeken) < 1 and max(h[i] for h in hoeken) > -1 for i in range(3)):
                erdoor = True
    return erdoor


def onder_cursor(context):
    """De zichtbare mesh waar de 3D-cursor in beeld op ligt, of None. Het gekozen object gaat voor als het ook raakt."""
    dg, punt = context.evaluated_depsgraph_get(), context.scene.cursor.location
    marge = cursor_lid.RAND_MM * eenheid_per_mm(context.scene)
    beste = None
    for ob in context.view_layer.objects:
        if not is_model(ob) or not len(ob.data.polygons):
            continue
        m = ob.matrix_world
        try:
            raak, p, _, _ = ob.closest_point_on_mesh(m.inverted_safe() @ punt, depsgraph=dg)
        except RuntimeError:  # geen net om op te meten
            continue
        if not raak:
            continue
        d = (m @ p - punt).length
        if d <= max(marge, 1e-3 * max(ob.dimensions)):
            if ob is context.active_object:
                return ob
            if beste is None or d < beste[0]:
                beste = (d, ob)
    return beste[1] if beste else None


@contextlib.contextmanager
def voortgang(wm, stappen):
    """Voortgang als getal op de muiswijzer (Blender progress_begin) tijdens een lange berekening. Geeft stap(i).
    Genest (een figuurknop die Place joint per gewricht aanroept) telt alleen de buitenste, anders zette de
    binnenste progress_end de voortgang van het hele figuur uit."""
    eigen = _voortgang_diepte[0] == 0
    _voortgang_diepte[0] += 1
    if eigen:
        wm.progress_begin(0, stappen)
    try:
        yield (lambda i: wm.progress_update(i)) if eigen else (lambda i: None)
    finally:
        _voortgang_diepte[0] -= 1
        if eigen:
            wm.progress_end()


class CLICK_JOINTS_OT_plaats(bpy.types.Operator):
    bl_idname = "click_joints.plaats"
    bl_label = "Place joint"
    bl_description = "Cut the mesh at the 3D cursor into two watertight parts with a joint"
    bl_options = {"REGISTER", "UNDO"}

    # Alleen voor de toets zonder venster: een kijkrichting in plaats van de 3D-weergave (0, 0, 0 = de weergave).
    kijk_richting: FloatVectorProperty(size=3, default=(0.0, 0.0, 0.0), options={"HIDDEN", "SKIP_SAVE"})
    # Aan via de knop (invoke): de gebruiker zette de cursor op het deel zoals het in beeld staat. Scripts geven de echte plek.
    in_beeld: BoolProperty(default=False, options={"HIDDEN", "SKIP_SAVE"})

    @classmethod
    def poll(cls, context):
        return (context.active_object is not None and context.active_object.type == "MESH"
                or EERSTE_HULP[0] and context.mode == "OBJECT" and any(is_model(o) for o in context.view_layer.objects))

    def invoke(self, context, event):
        self.in_beeld = True
        if EERSTE_HULP[0]:
            with bezig(context, "plaats"):
                return self.execute(context)
        return self.execute(context)

    def _wijs_aan(self, context):
        """Kiest het deel waar de cursor op ligt, ook als het skelet, het gezicht of een ander deel gekozen is.
        False als er niets te snijden is; de reden is dan gemeld."""
        if context.mode != "OBJECT":
            return True
        raak = onder_cursor(context)
        doel = raak if raak is not None else context.active_object
        if not is_model(doel):
            meld(self, {"WARNING"}, "Shift + right-click the spot on your model first, then click Place joint.")
            return False
        if startkubus(context, doel):
            meld(self, {"WARNING"}, "The start cube is in the way. Click the cube and press H to hide it. Then Shift + "
                                     "right-click the spot on your model and click Place joint.")
            return False
        if doel is not context.active_object:
            if not doel.select_get():  # samen gekozen delen blijven samen gekozen, voor Make watertight
                for o in context.view_layer.objects:
                    if o is not None:
                        o.select_set(o is doel)
            context.view_layer.objects.active = doel
        if schaal.buiten_bereik(doel, context.scene):
            meld(self, {"WARNING"}, schaal.VRAAG.format(schaal.maat_mm(doel, context.scene)))
            return False
        return True

    def execute(self, context):
        if EERSTE_HULP[0]:
            context.scene.pop("cj_melding", None)
            if context.area is not None:
                context.area.tag_redraw()
            if self.in_beeld and not self._wijs_aan(context):
                return {"CANCELLED"}
        NAAR_ECHT[0] = naar_echt(context, context.active_object) if self.in_beeld else None
        try:
            return self._met_voortgang(context)
        finally:
            NAAR_ECHT[0] = None

    def _met_voortgang(self, context):
        # Op 234.000 vlakken duurt Place joint minuten. Blender toont de voortgang als
        # getal op de muiswijzer (progress_begin); de stappen: model ingelezen, maat gekozen, gesneden, gemeten.
        with voortgang(context.window_manager, 4) as stap:
            return self._plaats(context, stap)

    def _plaats(self, context, stap):
        t0 = time.perf_counter()
        bron = context.active_object
        inst = context.scene.click_joints
        dg = context.evaluated_depsgraph_get()
        ok, fout = is_gesloten(bron, dg)  # geëvalueerd: niet toegepaste modifiers tellen mee
        if EERSTE_HULP[0] and (not ok or "cj_gesloten" in bron):
            # Open: dan staat de knop uit de melding hieronder ook in het paneel. Inmiddels dicht: dan verdwijnt hij weer.
            bron["cj_gesloten"], bron["cj_net"] = ok, net(bron)
        if not ok:
            meld(self, {"ERROR"}, f"{bron.name} has open or bad edges ({fout}), so it cannot be cut yet. Click Make "
                                   "watertight under 1 Place. Then Shift + right-click the spot again and click Place joint."
                                   if EERSTE_HULP[0] else f"The mesh {bron.name} is not watertight ({fout} edges without exactly "
                                   "2 faces). Click Make watertight first.")
            return {"CANCELLED"}
        u = eenheid_per_mm(context.scene)
        punt, richting, as_bron = as_en_punt(context, inst, self.kijk_richting)
        terugval = inst.as_bron == "KIJK" and as_bron != "KIJK"
        if terugval:
            meld(self, {"WARNING"}, "No 3D viewport found for the view direction; the axis now follows the "
                                     "Z axis of the 3D cursor. Click Place joint in the 3D viewport.")
        solver = solver_naam()

        hulp = bpy.data.collections.new("cj_hulp")
        context.scene.collection.children.link(hulp)
        me = bpy.data.meshes.new_from_object(bron.evaluated_get(dg))
        me.transform(uit_elkaar.echte_matrix(bron))  # zonder Exploded view, anders bakt die in
        werk = bpy.data.objects.new("cj_werk", me)
        hulp.objects.link(werk)
        bm = bmesh.new()
        bm.from_mesh(me)
        if gespiegeld(bron):
            # Negatieve schaal keert de vlakken om bij het omrekenen naar wereldcoördinaten:
            # draai ze terug, anders wijzen de normalen naar binnen en gaan passing en Booleans mis.
            bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
            bm.to_mesh(me)
        bvh = BVHTree.FromBMesh(bm)
        bm.free()
        stap(1)
        cursor_punt = punt.copy()
        if EERSTE_HULP[0] and self.in_beeld and as_bron == "KIJK" and not (
                cursor_lid.op_huid(bvh, punt, u) or passing.binnen(bvh, punt)):
            ruim_op(hulp)
            meld(self, {"WARNING"}, "Nothing was cut: the 3D cursor is not on your model. Shift + right-click the spot "
                                     "where you want the joint, then click Place joint.")
            return {"CANCELLED"}
        punt, richting, bijgesteld = cursor_naar_lid(context, bvh, punt, richting, u, self.kijk_richting)
        op_huid = f" Cursor was on the surface: {bijgesteld}." if bijgesteld else ""
        frame = vormen.frame_voor(punt, richting)
        breedte = passing.smalste_breedte(bvh, frame)
        keuze, auto_noot = "", ""
        if inst.kogel_auto and breedte is not None:
            d, keuze = kies_auto(inst, u, bvh, frame, breedte / u)
            zet_auto_diameter(inst, d)
            if keuze != "goed":
                auto_noot = f" Auto: no size gives a good fit here (mesh {breedte / u:.1f} mm thick at the cut)."
        elif inst.kogel_auto:
            # Auto vond geen breedte (cursor buiten het figuur of open snede): oude maat blijft, wel melden.
            auto_noot = f" Auto found no width at the cut, kept {inst.kogel_mm:.1f} mm."
        maat, kleur, wand, uitleg = beste_maat(inst, u, bvh, frame)
        if keuze == "goed" and kleur == "oranje":
            # Auto koos de kogel met de smalle vorm (dik="oud" in maat.py); met de klikrand kan de wand krap
            # worden. Dan geen Good fit beloven.
            auto_noot = " Auto kept the ball size; the wall is tight here."
        stap(2)
        centrum = frame @ Vector((0, 0, maat["midden_z"]))
        # Zeg waar de kogel ligt, want je verwacht hem op de cursor. Schoof de cursor
        # van de huid naar het midden van het lid, dan de rechte afstand (niet langs de as), anders het paneelgetal.
        if inst.soort != "KOGEL":
            plek = ""
        elif bijgesteld:
            plek = f" Ball centre {(centrum - cursor_punt).length / u:.0f} mm from the cursor."
        else:
            plek = f" Ball centre {maat['midden_z'] / u:.0f} mm past the cursor, along the axis."
        gegevens = {"cj_bron": bron.name, "cj_gespiegeld": gespiegeld(bron), "cj_soort": inst.soort, "cj_speling_mm": inst.speling_mm,
                    "cj_wand_mm": round(wand, 3), "cj_centrum": list(centrum), "cj_as": list(richting), "cj_as_bron": as_bron,
                    "cj_as_terugval": terugval, "cj_snijpunt": list(frame @ Vector((0, 0, maat["schuif"]))),
                    "cj_kogel_r": maat["r"], "cj_open_r": maat["open_r"], "cj_nek_r": maat["nek_r"],
                    "cj_klik_r": maat.get("klik_r", -1.0), "cj_klik_d": maat.get("klik_d", -1.0),
                    "cj_naad_r": maat.get("naad_r", -1.0), "cj_lip_d": maat.get("lip_d", -1.0),
                    "cj_kraag_r": maat.get("kraag_r", -1.0), "cj_kraag_graden": round(maat.get("kraag_graden", -1.0), 3),
                    "cj_kraag_a_graden": round(maat.get("kraag_a_graden", -1.0), 3),
                    "cj_kraag_b_graden": round(maat.get("kraag_b_graden", -1.0), 3),
                    "cj_kraag_rand_mm": round(maat.get("kraag_rand", -1.0) / u, 3) if "kraag_rand" in maat else -1.0,
                    "cj_grens_graden": round(maat.get("grens_graden", -1.0), 2), "cj_solver": solver,
                    "cj_hoek": maat.get("hoek", -1), "cj_kogel_auto": inst.kogel_auto, "cj_auto_keuze": keuze, "cj_breedte_mm": round(breedte / u, 3) if breedte else -1.0,
                    "cj_bijgesteld": bijgesteld, "cj_pogingen": maat.get("pogingen", "")}
        if inst.soort == "KOGEL" and "lip_d" in maat:
            _, voet_r, vrij = steel(maat)
            gegevens["cj_steel_voet_r"], gegevens["cj_vrije_steel_mm"] = voet_r, round(vrij / u, 3) if vrij >= 0 else -1.0

        nodig = te_dicht(bron, centrum, richting, maat, u)  # ook bij rood: te dicht is dan de echte reden
        if nodig is not None:
            # De bolnaad mag niet in kom of trechter van een ander gewricht komen.
            ruim_op(hulp)
            bron["cj_te_dicht_mm"] = nodig
            meld(self, {"WARNING"}, f"Too close to another joint. Shift + right-click a spot farther away (keep {nodig} mm "
                                     "between joints), then click Place joint."
                                     if EERSTE_HULP[0] else f"Too close to another joint (keep {nodig} mm apart).")
            return {"CANCELLED"}
        if kleur == "rood":
            ruim_op(hulp)
            teken = vormen.bol(f"{bron.name}_joint_too_thin", maat["r"] + maat["s"], maat["midden_z"], frame,
                               bron.users_collection[0])
            markeer(teken, kleur, gegevens)
            teken.display_type = "WIRE"
            if inst.soort == "KOGEL":
                # Haalt zelfs de stand 20 graden geen Good fit en is hij rood (Too thin),
                # dan niet snijden; Tight blijft Tight. Het rode draadteken blijft als plek-aanwijzing.
                meld(self, {"WARNING"}, (DUN if EERSTE_HULP[0] else TE_DUN + op_huid + plek) + schaal.klein_noot(bron, context.scene))
            else:
                meld(self, {"WARNING"}, f"{passing.fit_tekst(kleur, wand)}. Nothing was cut; pick a thicker spot "
                                         "or a smaller diameter." + auto_noot + schaal.klein_noot(bron, context.scene))
            return {"FINISHED"}

        # Alleen het lid onder de cursor snijden, niet ook het andere been.
        vlak_z = maat["schuif"] + (maat["midden_z"] if inst.soort == "KOGEL" and "naad_r" in maat else 0.0)
        # Hoe ver kom, bolnaad en trechter van het snijvlak reiken (naar beide kanten), plus wat speling.
        if inst.soort == "KOGEL" and "naad_r" in maat:  # vlak door het kogelmidden; trechter reikt het verst
            diepte = maat["naad_r"] + 0.5 * maat["r"] + 2 * maat["s"] + abs(maat["schuif"])
            if "kraag_r" in maat:  # kegelvormige spleet: reikt kraag_r * tan(halve kraaghoek) van het vlak
                diepte = max(diepte, kraag_reik(maat) + 2 * maat["s"])
        else:  # vlak bij de cursor; kogel of pen steekt tot midden_z + r of top_z uit
            diepte = max(abs(maat["midden_z"]) + maat["r"], abs(maat.get("top_z", 0.0))) + 2 * maat["s"]
        ok_lid, melding = een_lid.bereid(werk, frame, vlak_z, diepte, maat["s"], solver, hulp)
        heel_vlak = False
        if not ok_lid and melding == een_lid.MELD_VAST and een_lid.HEEL_VLAK[0]:
            # Met HEEL_VLAK door het hele vlak, ook door het haar dat tegen de rug hangt (zie een_lid).
            een_lid.reset()
            ok_lid, melding, heel_vlak = True, None, True
        if not ok_lid:
            ruim_op(hulp)
            meld(self, {"WARNING"}, melding)
            return {"CANCELLED"}
        try:
            deel_a, deel_b = snij(hulp, werk, frame, maat, inst.soort, solver)
        finally:
            een_lid.reset()
        stap(3)
        uitslag = [is_gesloten(d.data) for d in (deel_a, deel_b)]
        if not all(ok for ok, _ in uitslag):
            ruim_op(hulp)
            meld(self, {"ERROR"}, "The cut did not work here. Your model is unchanged. Set the 3D cursor a little farther "
                                   "along the limb and click Place joint again."
                                   if EERSTE_HULP[0] else "The cut gave no watertight parts (bad edges: part A "
                                   f"{uitslag[0][1]}, part B {uitslag[1][1]}); the mesh is unchanged.")
            return {"CANCELLED"}
        for deel, letter in ((deel_a, "A"), (deel_b, "B")):
            verhuis(deel, f"{bron.name}_{letter}", bron)
            deel["cj_deel"] = letter
            if heel_vlak:
                deel["cj_heel_vlak"] = True
        if inst.soort == "KOGEL":
            bm = bmesh.new()
            bm.from_mesh(deel_b.data)
            bvh_b = BVHTree.FromBMesh(bm)
            bm.free()
            afst = passing.meet_speling(deel_a, bvh_b, centrum, maat["r"], richting, 1e-3 * maat["r"])
            if afst:
                gegevens["cj_speling_gemeten_mm"] = round(sum(afst) / len(afst) / u, 4)
        ruim_op(hulp)
        gegevens["cj_duur_s"] = round(time.perf_counter() - t0, 3)
        for deel in (deel_a, deel_b):
            markeer(deel, kleur, gegevens, maat, u)
            uit_elkaar.zet(deel, inst.uit_elkaar)
        bron.hide_set(True)
        context.view_layer.update()
        if inst.soort == "KOGEL":
            # Beweegproef: meet het bereik in 8 richtingen meteen na het plaatsen.
            beweeg.meet(deel_a, deel_b, u)
            if inst.pose_graden > 0:
                beweeg.zet_pose(context.scene)
        # Niets geselecteerd: zo staat de passingkleur nooit naast de oranje selectierand.
        # Deel A blijft actief (zonder selectie geen rand), zodat het paneel de passing blijft tonen.
        # Export en Exploded view zoeken de delen op cj_deel, niet op selectie.
        for o in context.view_layer.objects:
            if o is not None:
                o.select_set(False)
        context.view_layer.objects.active = deel_a
        extra = " (axis along the cursor: no 3D viewport)" if terugval else ""
        meld(self, {"INFO"}, f"Joint placed. {passing.fit_tekst(kleur, wand)}. {gegevens['cj_duur_s']} s{extra}.{auto_noot}{op_huid}{plek}")
        return {"FINISHED"}


KLASSEN = (CLICK_JOINTS_OT_plaats,)
