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

from . import beweeg, cursor_lid, een_lid, kleur as kleuren, los_stuk, passing, schaal, uit_elkaar, vormen, zwaar
from .eigenschappen import eenheid_per_mm, zet_auto_diameter
from .gesloten import gespiegeld, is_gesloten, noot_in_elkaar, open_tekst

from .maat import KRAAG_WAND_MM, STEEL_KEGEL, TE_DUN, beste_maat, kies_auto, kraag_profielen, kraag_reik, steel, te_dicht  # maten: maat.py

# Exact-solver: Self Intersection uit. Afwijking van het ontwerp, gemeten 8 nov in 4.2.23 en 5.2.3:
# met use_self aan gaf dezelfde snede op de arm van 261K driehoeken open delen (zie ontwerp.md).
# De test meet beide standen elke run opnieuw (regel EXACT_ZELF in het log).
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


@contextlib.contextmanager
def in_echt(context, aan):
    """Zolang dit loopt rekenen cursor en kijkrichting terug van beeld naar echte plek (alleen als aan). Genest, zoals een
    figuurknop die Place joint aanroept: de buitenste telt."""
    oud = NAAR_ECHT[0]
    if aan and oud is None:
        NAAR_ECHT[0] = naar_echt(context, context.active_object)
    try:
        yield
    finally:
        NAAR_ECHT[0] = oud


def recht(richting):
    """Richting uit het beeld, meegedraaid naar de echte stand."""
    return richting if NAAR_ECHT[0] is None else (NAAR_ECHT[0].to_3x3() @ richting).normalized()


NIET_GESNEDEN = ("Nothing was cut: this Blender could not make the cut. Your model is unchanged. Try the newest Blender "
                 "from blender.org, not the version from your Linux distribution.")


def solver_naam():
    if FORCEER_SOLVER:
        return FORCEER_SOLVER
    solvers = {s.identifier for s in bpy.types.BooleanModifier.bl_rna.properties["solver"].enum_items}
    if bpy.app.version >= (4, 5, 0) and "MANIFOLD" in solvers and manifold_werkt():
        return "MANIFOLD"
    return "EXACT"


_manifold_goed = [None]  # uitslag van de proefsnede, één keer per sessie


def manifold_werkt():
    """Eén proefsnede: blok min blok hoort 14 punten te geven. Blender 5.0.1 uit de pakketbron van Ubuntu heeft
    Manifold wel in het menu, maar gebouwd zonder die bibliotheek: de modifier doet dan niets (8 punten) en Figure from
    rig eindigde na een kwartier zonder gewrichten (23 dec). Dan liever Exact."""
    if _manifold_goed[0] is None:
        try:
            a, b = [bpy.data.objects.new(n, bpy.data.meshes.new(n)) for n in ("cj_proef_a", "cj_proef_b")]
        except (AttributeError, RuntimeError):
            return True  # het paneel tekenen mag geen data maken; de eerste echte snede doet de proef
        for ob, plek in ((a, 0.0), (b, 0.5)):
            bm = bmesh.new()
            bmesh.ops.create_cube(bm, size=1.0)
            bmesh.ops.translate(bm, verts=bm.verts, vec=(plek, plek, plek))
            bm.to_mesh(ob.data)
            bm.free()
            bpy.context.scene.collection.objects.link(ob)
        m = a.modifiers.new("cj_proef", "BOOLEAN")
        m.operation, m.object, m.solver = "DIFFERENCE", b, "MANIFOLD"
        _manifold_goed[0] = len(a.evaluated_get(bpy.context.evaluated_depsgraph_get()).data.vertices) == 14
        for ob in (a, b):
            me = ob.data
            bpy.data.objects.remove(ob)
            bpy.data.meshes.remove(me)
    return _manifold_goed[0]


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
    """0.1.4 (#593): Shift + rechtsklik zet de cursor op de huid; daar is elk lid "Too thin here". Ligt het punt op de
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
    een_lid.voor_boolean(doel, gereedschap, actie)  # 0.1.1: wat de andere kant afhaalt alleen binnen het lid
    m = doel.modifiers.new(f"{actie}_{gereedschap.name}", "BOOLEAN")
    m.operation = actie
    m.object = gereedschap
    m.solver = solver
    if solver == "EXACT":
        m.use_self = EXACT_ZELF
        m.use_hole_tolerant = False
    gereedschap.hide_set(True)


def bak(ob, naam, collectie):
    zwaar.bewaak(ob)  # liever niet snijden dan een Blender die door een vol geheugen stopt
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    me.name = naam
    uit = bpy.data.objects.new(naam, me)
    collectie.objects.link(uit)
    een_lid.na_bak(naam, uit)  # 0.1.1: de kopie aan de kant van het lid eerst binnen het lid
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
        # Kom en nekgat eerst samen tot één gesloten snijvorm (les uit de bouwproef op 4.2).
        boolean(kom, gat, "UNION", solver)
        kom = bak(kom, "cj_snijvorm", hulp)
        kom.hide_set(True)
    b = bak(werk, "cj_b_bron", hulp)
    boolean(b, onder, "DIFFERENCE", solver)
    boolean(b, kom, "DIFFERENCE", solver)
    deel_b = bak(b, "cj_deel_b", hulp)
    return deel_a, deel_b


def klik_trechter(maat, tan, z_lip, z_top, z_bodem, frame, hulp):
    """Vorm smal (maat.KLIK): trechter van voor 14 dec, maar boven de plek waar hij KLIK * r breed is recht omhoog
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
    """Steel van de kogel (14 dec, eerste klantprint: de nek brak): recht met nek_r tot h0 onder het kogelmidden, dan
    een kegel van maat.STEEL_KEGEL graden tot onder_z (maat.steel). Eén draaivorm, zoals de trechter."""
    n, mz, onder = maat["nek_r"], maat["midden_z"], maat["onder_z"]
    h0, _, _ = steel(maat)
    z0 = mz - h0
    if z0 <= onder + 1e-6 * maat["r"]:
        return vormen.cilinder("cj_nek", n, onder, mz, frame, hulp)
    voet = n + (z0 - onder) * math.tan(math.radians(STEEL_KEGEL))
    return vormen.draai("cj_nek", [(0.0, onder), (voet, onder), (n, z0), (n, mz), (0.0, mz)], frame, hulp)


def snij_kogel(hulp, werk, frame, maat, solver, groot):
    """Vorm v0.3: bolnaad om het kogelmidden, nek 0,40r, trechter onder de klikrand.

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
    # Snijvormen eerst los tot één gesloten vorm (les uit de bouwproef op 4.2).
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


def snij_heel(hulp, werk, frame, maat, soort, solver, u):
    """Snijdt en kijkt of er niets van het figuur verdwenen is. Zo ja: opnieuw met Exact, en als dat ook misgaat met
    Self Intersection aan (veel trager, daarom niet altijd: vis in 4.2.0 van 1 tot 4 s naar 12 tot 20 s, GEZIEN). Geeft (deel A, deel B, solver, mm2 kwijt).
    Een poging die niet in het geheugen past, slaan we over. Was dat de enige uitweg, dan TeZwaar."""
    global EXACT_ZELF
    pogingen = [(solver, EXACT_ZELF)]
    if solver != "EXACT":
        pogingen.append(("EXACT", False))
    if not EXACT_ZELF:
        pogingen.append(("EXACT", True))
    voor, stand_zelf = {o.name for o in hulp.objects}, EXACT_ZELF
    beste, te_zwaar = None, None
    try:
        for methode, zelf in pogingen:
            for ob in [o for o in hulp.objects if o.name not in voor and (beste is None or o not in beste[:2])]:
                me = ob.data
                bpy.data.objects.remove(ob)
                if me is not None and me.users == 0:
                    bpy.data.meshes.remove(me)
            if beste is not None and een_lid.STAND.get("h") is not None:
                een_lid.STAND["solver"], een_lid.STAND["bronnen"] = methode, {}
            EXACT_ZELF = zelf
            try:
                deel_a, deel_b = snij(hulp, werk, frame, maat, soort, methode)
            except zwaar.TeZwaar as e:
                te_zwaar = e
                continue
            if len(deel_a.data.vertices) == len(deel_b.data.vertices) == len(werk.data.vertices):
                return deel_a, deel_b, methode, 0.0  # niets gesneden: daar heeft _plaats een eigen melding voor
            weg = los_stuk.kwijt(hulp, werk, deel_a, deel_b, u)
            dicht = all(is_gesloten(d.data)[0] for d in (deel_a, deel_b))
            if beste is None or (dicht and weg < beste[3]):
                beste = (deel_a, deel_b, methode, weg)
            if weg <= los_stuk.KWIJT_MM2:
                break
        if te_zwaar is not None and (beste is None or beste[3] > los_stuk.KWIJT_MM2):
            raise te_zwaar
        return beste
    finally:
        EXACT_ZELF = stand_zelf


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


STIL = [False]  # 11 dec (kopersreis, R1): aan tijdens een knop die veel plekken na elkaar probeert


def meld(op, soort, tekst):
    """self.report, behalve als STIL aan staat: dan geen WARNING of INFO van elke tussenpoging in de statusbalk. Op de
    VRoid-voorbeeldavatar waren dat negen keer "Too close to another joint" en twee keer "This limb is joined ..."
    (GEZIEN 11 dec), die een beginner als fouten leest; de knop die STIL aanzet geeft zelf één eindbericht. ERROR
    blijft: die wordt in bpy.ops een fout die de aanroeper leest. Hier staat STIL nooit aan."""
    if STIL[0] and "ERROR" not in soort:
        return
    op.report(soort, tekst)


def weiger(op, bron, tekst):
    """WARNING, en de reden op het object: de figuurknoppen (STIL) lezen hem daar en proberen de volgende plek."""
    bron["cj_weigering"] = tekst
    meld(op, {"WARNING"}, tekst)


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
        return context.active_object is not None and context.active_object.type == "MESH"

    def invoke(self, context, event):
        self.in_beeld = True
        return self.execute(context)

    def execute(self, context):
        with in_echt(context, getattr(self, "in_beeld", False)):
            return self._met_voortgang(context)

    def _met_voortgang(self, context):
        # Mixamo-proef 10 dec (punt 5): op 234.000 vlakken duurt Place joint minuten. Blender toont de voortgang als
        # getal op de muiswijzer (progress_begin); de stappen: model ingelezen, maat gekozen, gesneden, gemeten.
        with voortgang(context.window_manager, 4) as stap:
            return self._plaats(context, stap)

    def _plaats(self, context, stap):
        t0 = time.perf_counter()
        bron = context.active_object
        bron.pop("cj_weigering", None)
        inst = context.scene.click_joints
        dg = context.evaluated_depsgraph_get()
        ok, fout = is_gesloten(bron, dg)  # geëvalueerd: niet toegepaste modifiers tellen mee
        if not ok:
            bron["cj_gesloten"] = False  # dan staat de knop Make watertight ook echt in het paneel
            meld(self, {"ERROR"}, f"The mesh {bron.name} is not watertight ({open_tekst(bron.data, fout)}). "
                                   "Click Make watertight first." if bron.data.polygons else
                 f"The mesh {bron.name} has no faces. Select your figure.")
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
            # Nakeuring 4 (M2): Auto koos de kogel met de vorm van voor 14 dec; met de klikrand kan de wand krap
            # worden. Dan geen Good fit beloven.
            auto_noot = " Auto kept the ball size; the wall is tight here."
        stap(2)
        centrum = frame @ Vector((0, 0, maat["midden_z"]))
        # Mixamo-proef 10 dec (punt 2): zeg waar de kogel ligt, de koper verwachtte hem op de cursor. Schoof de cursor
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
            # Regel Daan (ronde j): de bolnaad mag niet in kom of trechter van een ander gewricht komen.
            ruim_op(hulp)
            bron["cj_te_dicht_mm"] = nodig
            meld(self, {"WARNING"}, f"Too close to another joint (keep {nodig} mm apart).")
            return {"CANCELLED"}
        if kleur == "rood":
            ruim_op(hulp)
            teken = vormen.bol(f"{bron.name}_joint_too_thin", maat["r"] + maat["s"], maat["midden_z"], frame,
                               bron.users_collection[0])
            markeer(teken, kleur, gegevens)
            teken.display_type = "WIRE"
            if inst.soort == "KOGEL":
                # Regel Daan (ronde j): haalt zelfs de stand 20 graden geen Good fit en is hij rood (Too thin),
                # dan niet snijden; Tight blijft Tight. Het rode draadteken blijft als plek-aanwijzing.
                meld(self, {"WARNING"}, TE_DUN + op_huid + plek + schaal.klein_noot(bron, context.scene) + noot_in_elkaar(bron))
            else:
                meld(self, {"WARNING"}, f"{passing.fit_tekst(kleur, wand)}. Nothing was cut; pick a thicker spot "
                                         "or a smaller diameter." + auto_noot + schaal.klein_noot(bron, context.scene) + noot_in_elkaar(bron))
            return {"FINISHED"}

        # 0.1.1: alleen het lid onder de cursor snijden, niet ook het andere been (proef Meshy-figuren 15 nov).
        vlak_z = maat["schuif"] + (maat["midden_z"] if inst.soort == "KOGEL" and "naad_r" in maat else 0.0)
        # Hoe ver kom, bolnaad en trechter van het snijvlak reiken (naar beide kanten), plus wat speling.
        if inst.soort == "KOGEL" and "naad_r" in maat:  # vlak door het kogelmidden; trechter reikt het verst
            diepte = maat["naad_r"] + 0.5 * maat["r"] + 2 * maat["s"] + abs(maat["schuif"])
            if "kraag_r" in maat:  # kegelvormige spleet: reikt kraag_r * tan(halve kraaghoek) van het vlak
                diepte = max(diepte, kraag_reik(maat) + 2 * maat["s"])
        else:  # vlak bij de cursor; kogel of pen steekt tot midden_z + r of top_z uit
            diepte = max(abs(maat["midden_z"]) + maat["r"], abs(maat.get("top_z", 0.0))) + 2 * maat["s"]
        een_lid.KRAAG[0] = maat
        if inst.soort == "KOGEL":
            een_lid.KOM[0] = (maat["midden_z"], min(maat.get("naad_r", math.inf), maat["r"] + maat["s"] + KRAAG_WAND_MM * u) + maat["s"])
        else:
            een_lid.KOM[0] = (vlak_z + 0.05 * maat["r"], maat["r"] + 2 * maat["s"], maat["top_z"] + 2 * maat["s"])
        try:
            ok_lid, melding = een_lid.bereid(werk, frame, vlak_z, diepte, maat["s"], solver, hulp)
        finally:
            een_lid.KOM[0] = een_lid.KRAAG[0] = None  # een ander soort gewricht roept bereid ook aan, zonder kom of kraag
        heel_vlak = False
        if not ok_lid and melding == een_lid.MELD_VAST and een_lid.HEEL_VLAK[0]:
            # 11 dec (R2): met HEEL_VLAK door het hele vlak, ook door het haar dat tegen de rug hangt (zie een_lid).
            een_lid.reset()
            ok_lid, melding, heel_vlak = True, None, True
        if not ok_lid:
            ruim_op(hulp)
            meld(self, {"WARNING"}, melding + noot_in_elkaar(bron))
            return {"CANCELLED"}
        if "kraag_r" in maat and maat["kraag_r"] > gegevens["cj_kraag_r"]:
            gegevens["cj_kraag_r"] = maat["kraag_r"]  # bereid maakte de spleet ruimer: nog eens langs te_dicht
            nodig = te_dicht(bron, centrum, richting, maat, u)
            if nodig is not None:
                een_lid.reset()
                ruim_op(hulp)
                meld(self, {"WARNING"}, f"Too close to another joint (keep {nodig} mm apart).")
                return {"CANCELLED"}
        try:
            deel_a, deel_b, gegevens["cj_solver"], weg = snij_heel(hulp, werk, frame, maat, inst.soort, solver, u)
        except zwaar.TeZwaar as e:
            ruim_op(hulp)
            weiger(self, bron, str(e))
            return {"CANCELLED"}
        finally:
            een_lid.reset()
        stap(3)
        uitslag = [is_gesloten(d.data) for d in (deel_a, deel_b)]
        if not all(ok for ok, _ in uitslag):
            ruim_op(hulp)
            meld(self, {"ERROR"}, "The cut gave no watertight parts (bad edges: part A "
                                   f"{uitslag[0][1]}, part B {uitslag[1][1]}); the mesh is unchanged.")
            return {"CANCELLED"}
        if len(deel_a.data.vertices) == len(deel_b.data.vertices) == len(werk.data.vertices):
            # 24 dec: de snijmethode deed niets, elk deel is nog het hele figuur. Nooit "Joint placed" zonder snede.
            ruim_op(hulp)
            meld(self, {"ERROR"}, NIET_GESNEDEN)
            return {"CANCELLED"}
        if weg > los_stuk.KWIJT_MM2:
            ruim_op(hulp)
            weiger(self, bron, los_stuk.MELD_KWIJT)
            return {"CANCELLED"}
        # 23 dec: gesloten is niet genoeg. Geen brokken los van het figuur en geen kogel die in deel B vastzit.
        _, los = los_stuk.ruim(werk, deel_a, deel_b, u)
        if los and not los_stuk.LATER[0]:
            ruim_op(hulp)
            weiger(self, bron, los_stuk.MELD_LOS)
            return {"CANCELLED"}
        for deel, letter in ((deel_a, "A"), (deel_b, "B")):
            verhuis(deel, f"{bron.name}_{letter}", bron)
            deel["cj_deel"] = letter
            if heel_vlak:
                deel["cj_heel_vlak"] = True
        bm = bmesh.new()
        bm.from_mesh(deel_b.data)
        bvh_b = BVHTree.FromBMesh(bm)
        bm.free()
        if (los_stuk.kogel_in_b(bvh_b, centrum, maat["r"], richting, u) if inst.soort == "KOGEL"
                else los_stuk.pen_in_b(bvh_b, frame, maat, vlak_z, u)):
            for d in (deel_a, deel_b):
                hulp.objects.link(d)
            ruim_op(hulp)
            weiger(self, bron, los_stuk.MELD_VAST if inst.soort == "KOGEL" else los_stuk.MELD_PEN)
            return {"CANCELLED"}
        if inst.soort == "KOGEL":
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
            # Beweegproef (ronde k): meet het bereik in 8 richtingen meteen na het plaatsen.
            beweeg.meet(deel_a, deel_b, u)
            if inst.pose_graden > 0:
                beweeg.zet_pose(context.scene)
        # Niets geselecteerd (punt 2 van Daan): zo staat de passingkleur nooit naast de oranje selectierand.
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
