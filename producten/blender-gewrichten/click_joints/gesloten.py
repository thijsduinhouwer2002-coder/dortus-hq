"""Manifold-check (elke rand precies 2 vlakken) en Maak gesloten (voxel-remesh op een kopie)."""
import bmesh
import bpy
import numpy as np

from .eigenschappen import eenheid_per_mm
from .uit_elkaar import echte_matrix


def foute_randen(me):
    """Aantal randen dat niet precies 2 vlakken heeft (open of niet-manifold)."""
    if not me.edges:
        return 0
    idx = np.empty(len(me.loops), dtype=np.int32)
    me.loops.foreach_get("edge_index", idx)
    telling = np.bincount(idx, minlength=len(me.edges))
    return int(np.count_nonzero(telling != 2))


def volume(me):
    bm = bmesh.new()
    bm.from_mesh(me)
    v = bm.calc_volume(signed=True)
    bm.free()
    return v


def rig_van(ob):
    """De armature waar de mesh op zit: uit een Armature-modifier, anders de ouder; None zonder rig."""
    for mod in getattr(ob, "modifiers", []):
        if mod.type == "ARMATURE" and mod.object is not None:
            return mod.object
    p = getattr(ob, "parent", None)
    return p if p is not None and p.type == "ARMATURE" else None


def waarom_niet(ob):
    """Reden waarom een mesh niet mee kan in het figuur, of None als hij mee kan (zoals Sculpt Join, issue 675)."""
    if ob.data is None or len(ob.data.polygons) == 0:
        return "no faces"
    if ob.library is not None or ob.data.library is not None:
        return "linked from another file"
    return None


def figuur_delen(context, bron):
    """(mee, buiten) voor Make watertight en een figuur uit een rig (issue 675).

    Een personage is zelden één mesh: MPFB zet haar, ogen en elk kledingstuk als eigen mesh op de rig. Mee gaan de
    zichtbare meshes op dezelfde rig als de bron; zonder rig de geselecteerde meshes. De bron staat altijd eerst.
    buiten: [(naam, reden)] voor meshes die erbij horen maar niet mee kunnen. Delen die al gesneden zijn (cj_deel)
    of al een gesloten kopie zijn, tellen niet mee."""
    rig = rig_van(bron)
    mee, buiten = [bron], []
    laag = getattr(context, "view_layer", None) or bpy.context.view_layer  # paneeltoets geeft een nep-context
    for o in laag.objects:
        if o is None or o is bron or o.type != "MESH" or o.get("cj_deel") or o.get("cj_bron"):
            continue
        if rig is not None:
            hoort = rig_van(o) is rig and o.visible_get()
        else:
            hoort = o.select_get() and o.visible_get()
        if not hoort:
            continue
        reden = waarom_niet(o)
        if reden:
            buiten.append((o.name, reden))
        else:
            mee.append(o)
    return mee, buiten


def samen_mesh(context, delen, naar):
    """Eén nieuwe mesh met alle delen zoals je ze ziet (modifiers en pose toegepast), in de ruimte van matrix naar."""
    dg = context.evaluated_depsgraph_get()
    terug = naar.inverted()
    bm = bmesh.new()
    for o in delen:
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
        me.transform(terug @ echte_matrix(o))
        bm.from_mesh(me)  # voegt toe aan wat er al in bm staat
        bpy.data.meshes.remove(me)
    # Daan #745 moet 1 (echte MPFB-mens met pak, 1 dec): lichaam (mond, ogen) en kleren (hals, polsen, enkels) zijn
    # open. De voxel remesh maakte daar losse flarden van zonder knie erin (alle 9 gewrichten "joint outside the
    # mesh"). Eerst elk gat dichten: een pijp wordt een dichte buis om het been, de mond een vlak. Daarna één stuk.
    dicht_gaten(bm)
    uit = bpy.data.meshes.new("cj_samen")
    bm.to_mesh(uit)
    bm.free()
    return uit


def dicht_gaten(bm):
    """Elk gat (rand met maar één vlak) dichten met nieuwe driehoeken. Aantal gedichte randen."""
    gaten = [e for e in bm.edges if e.is_boundary]
    if gaten:
        vlakken = bmesh.ops.holes_fill(bm, edges=gaten, sides=0)["faces"]
        bmesh.ops.triangulate(bm, faces=vlakken)
    return len(gaten)


def dicht_mesh(me):
    """dicht_gaten op een losse mesh, ter plekke. Een mesh zonder gaten blijft precies zoals hij was."""
    bm = bmesh.new()
    bm.from_mesh(me)
    if dicht_gaten(bm):
        bm.to_mesh(me)
    bm.free()


def maten(me):
    """Breedte, diepte en hoogte van de mesh in eigen coördinaten (numpy), of None zonder vlakken.
    Alleen punten van een vlak tellen (Daan #786 kan 2): een losse punt ver van het figuur valt bij de remesh weg
    en gaf anders een valse "much smaller"."""
    if not me.vertices or not me.loops:
        return None
    co = np.empty(len(me.vertices) * 3, dtype=np.float64)
    me.vertices.foreach_get("co", co)
    idx = np.empty(len(me.loops), dtype=np.int64)
    me.loops.foreach_get("vertex_index", idx)
    co = co.reshape(-1, 3)[np.unique(idx)]
    return co.max(axis=0) - co.min(axis=0)


# Regisseur 2 dec (0.1.4, GEZIEN ook op main 3 dec): een tekenpop van 220 mm met een gat van ±3 mm in de dij werd
# een klont van 1.208 vlakken, 108 x 27,5 x 215,5 mm (was 125,5 x 34,6 x 220), en toch "Watertight copy made".
# Een voxel remesh van een open mesh weet niet wat binnen is. Nu dichten we eerst de gaten; blijft de kopie toch
# zoveel kleiner dan het origineel, dan is er iets misgegaan en zeggen we dat, in plaats van stil een kapot figuur.
# Een voxel van 0,5 mm haalt van elke kant hooguit een voxel weg; 8% op een zijde is dus nooit gewoon afronden.
MIN_MAAT = 0.92


# Daan #745 moet 1, proef 1 dec (GEZIEN, 5.3.0): een MPFB-mens op ware grootte (1,7 m) met pak kreeg voxels van
# 0,5 mm, 3400 op de lengte; Blender liep vol (meer dan 4,5 GB) en werd na 22 s gedood, werk van de koper weg. Een
# figuur van 150 mm heeft er 300. Langste zijde hooguit zoveel voxels; anders wordt de voxel groter (en dat meldt de knop).
MAX_VOXELS = 600


def veilige_voxel(me, voxel):
    """De voxelmaat, zo nodig groter zodat de langste zijde van me niet meer dan MAX_VOXELS voxels krijgt."""
    if not me.vertices:
        return voxel
    co = np.empty(len(me.vertices) * 3, dtype=np.float64)
    me.vertices.foreach_get("co", co)
    co = co.reshape(-1, 3)
    lang = float((co.max(axis=0) - co.min(axis=0)).max())
    return max(voxel, lang / MAX_VOXELS)


# Daan #755 moet 1 (1 dec): ook met hooguit 600 voxels op de lengte liep een MPFB-mens van 1,7 m met pak in Blender
# 4.2 LTS vol (CI 14,5 GB; lokaal GEZIEN: remesh 337.684 vlakken, daarna de eerste snede tot het geheugen op was).
# Niet de remesh is te groot, maar wat erna komt: 4.2 heeft alleen de Exact-solver, en die booleans eten geheugen
# naar het aantal vlakken. Figuur van 150 mm: 80.186 vlakken, onder 1 GB. In 4.5+ (Manifold) liep 337.684 goed.
# Dus met de Exact-solver hooguit zoveel vlakken na de remesh; anders nog eens met een grotere voxel. Een brede pose
# of dik figuur heeft meer oppervlak en dus meer vlakken: die tellen zo vanzelf mee. Op elke machine hetzelfde.
# Alleen bij meer delen samen (kleren, haar): één mesh blijft precies zoals voor 675. Proef 1 dec (GEZIEN, 4.2.23):
# de studio-robot (één mesh, 220 mm) sneed in 4.2 wel goed, maar met de grens (107.964 vlakken, voxel 0,79 mm)
# gaf geen enkele snede meer gesloten delen. GOK waarom kleren zwaarder zijn: op ware grootte ligt het pak verder van
# het lichaam dan één voxel, dus blijven lichaam en pak als schillen in elkaar zitten.
MAX_VLAKKEN_EXACT = 120_000


# Codex 16 dec (GEZIEN in de gratis VRoid-kit, release printkit-d-30cm): gaten en spleten in pony en haar, twee gaten
# in de kraag en uitsparingen onder de strik. Oorzaak: VRoid-haar en kleren zijn plaatjes zonder dikte. Gaten dichten
# maakt er een dubbel plaatje van, en dat is dunner dan de voxel: de remesh laat het rafelen of wegvallen. Niet de
# grens van 600 voxels (de voxel bleef 0,5 mm, de standaard; met 1000 gaf de remesh hetzelfde beeld). Nu krijgt elke
# open mesh eerst een schil van 2 voxels dik naar binnen (Solidify, zoals bij Lotte #1112). Bij een
# dicht lichaam ligt die schil binnen de huid, dus de figuur wordt er niet dikker van. Een dichte mesh krijgt geen schil
# en blijft zoals hij was. Eigen proef 16 dec (5.3.0, AvatarSample_D 300 mm): 1 voxel liet nog twee gaten in de kraag,
# 2 voxels sloot pony, haar, kraag en strik; remesh 3,4 tot 3,6 s, zonder schil 3,1 tot 4,3 s (GEZIEN).
SCHIL_VOXELS = 2.0


def schil_erbij(context, basis, meshes, dikte):
    """Voegt aan mesh basis voor elke mesh in meshes een schil toe: elk vlak dikte naar binnen (tegen de normaal in).
    Ruimt meshes op. De schil komt van de open mesh zoals hij binnenkwam, niet van de gedichte: een schil van de
    gedichte mesh (dubbele plaatjes) liet op VRoid de spleten in het haar en de gaten in de kraag gewoon staan (eigen
    proef 16 dec). De Solidify-modifier met gewone dikte: bmesh.ops.solidify (even thickness) maakte op losse punten
    van VRoid pieken van tientallen mm (eigen proef 7 dec)."""
    bm = bmesh.new()
    bm.from_mesh(basis)
    for me in meshes:
        ob = bpy.data.objects.new("cj_schil_tmp", me)
        context.scene.collection.objects.link(ob)
        mod = ob.modifiers.new("cj_schil", "SOLIDIFY")
        mod.thickness, mod.offset, mod.use_even_offset, mod.use_rim = dikte, -1.0, False, True
        dg = context.evaluated_depsgraph_get()
        uit = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
        bpy.data.objects.remove(ob)
        bpy.data.meshes.remove(me)
        bm.from_mesh(uit)
        bpy.data.meshes.remove(uit)
    bm.to_mesh(basis)
    bm.free()


def _remesh(context, basis, naar, naam, voxel):
    """Nieuwe mesh: basis met een voxel remesh van deze maat, op de plek naar."""
    tijdelijk = bpy.data.objects.new(naam + "_cj_tmp", basis)
    context.scene.collection.objects.link(tijdelijk)
    tijdelijk.matrix_world = naar  # zonder Exploded view
    mod = tijdelijk.modifiers.new("cj_remesh", "REMESH")
    mod.mode = "VOXEL"
    mod.voxel_size = voxel
    dg = context.evaluated_depsgraph_get()  # opnieuw, want er is een object bij gekomen
    me = bpy.data.meshes.new_from_object(tijdelijk.evaluated_get(dg))
    bpy.data.objects.remove(tijdelijk)
    return me


def dichte_kopie(context, delen, voxel, naam):
    """Gesloten kopie van alle delen samen: één voxel remesh, op de plek van het eerste deel. (object, foute randen);
    object is None als het niet gesloten werd. De kopie staat in de collecties van het eerste deel."""
    bron = delen[0]
    naar = echte_matrix(bron)
    if len(delen) == 1:
        dg = context.evaluated_depsgraph_get()
        basis = bpy.data.meshes.new_from_object(bron.evaluated_get(dg))  # met de modifiers van het figuur
        open_delen = [basis.copy()] if not is_gesloten(basis)[0] else []  # vóór het dichten, voor de schil
        dicht_mesh(basis)  # een STL van een modelsite heeft vaak een gaatje (zie MIN_MAAT)
    else:
        basis = samen_mesh(context, delen, naar)
        open_delen = []
        dg = context.evaluated_depsgraph_get()
        terug = naar.inverted()
        for o in delen:
            m = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
            if is_gesloten(m)[0]:
                bpy.data.meshes.remove(m)
                continue
            m.transform(terug @ echte_matrix(o))
            open_delen.append(m)
    # #1182: de remesh rekent in de eigen eenheden van het object. Een Mixamo-FBX staat onder een rig met schaal 0,01,
    # dus zonder deze deling werd de voxel 100 keer te fijn (en de melding "Voxel raised to" 100 keer te groot).
    schaal_obj = max(abs(x) for x in naar.to_scale()) or 1.0
    voxel = veilige_voxel(basis, voxel / schaal_obj)
    if open_delen:
        schil_erbij(context, basis, open_delen, SCHIL_VOXELS * voxel)
    me = _remesh(context, basis, naar, bron.name, voxel)
    from .gewricht import solver_naam  # hier, want gewricht importeert gesloten
    # Daan #758 kan 1: hooguit 3 keer, want één grotere voxel komt niet altijd onder de grens.
    for _ in range(3):
        if not (len(delen) > 1 and solver_naam() == "EXACT" and len(me.polygons) > MAX_VLAKKEN_EXACT):
            break
        # Vlakken gaan met 1 / voxel²; 5% extra zodat het meestal in één keer onder de grens komt.
        voxel *= (len(me.polygons) / MAX_VLAKKEN_EXACT) ** 0.5 * 1.05
        bpy.data.meshes.remove(me)
        me = _remesh(context, basis, naar, bron.name, voxel)
    voor, na = maten(basis), maten(me)
    bpy.data.meshes.remove(basis)
    me.name = naam
    ok, fout = is_gesloten(me)
    if not ok:
        bpy.data.meshes.remove(me)
        # 0 foute randen en toch niet gesloten: leeg of binnenstebuiten, dus ook een deel kwijt (proef 3 dec,
        # arm met gat zonder dichten: eerst "0 bad edges. Try a larger voxel size", wat niet helpt).
        return None, (fout if fout else "kleiner")
    if voor is not None and (na is None or np.any(na < voor * MIN_MAAT - 2 * voxel)):
        bpy.data.meshes.remove(me)
        return None, "kleiner"
    kopie = bpy.data.objects.new(naam, me)
    for c in bron.users_collection:
        c.objects.link(kopie)
    kopie.matrix_world = naar
    kopie["cj_voxel"] = voxel * schaal_obj  # in scene-eenheden; wat echt gebruikt is (kan groter zijn dan de keuze, zie veilige_voxel)
    kopie["cj_vlakken"] = len(me.polygons)  # na de remesh, vóór het snijden (MAX_VLAKKEN_EXACT)
    return kopie, 0


def fout_tekst(fout):
    """Uitleg bij een mislukte dichte_kopie: fout is een aantal foute randen of "kleiner"."""
    if fout == "kleiner":
        # Daan #786 moet 1: Fill Holes staat standaard op Sides 4, en dunne delen vallen weg onder de voxel.
        return ("the copy came out much smaller than your model, so part of it was lost. Your model was not "
                "changed. Parts thinner than the voxel size get lost: try a smaller voxel size. For large holes: "
                "Edit Mode, select all, Mesh > Clean Up > Fill Holes, set Sides to 0, then try again.")
    return f"{fout} bad edges. Try a larger voxel size."


def delen_tekst(mee, buiten):
    """Korte regel voor het paneel en de melding, zoals "Body + 3 parts on this rig"."""
    if len(mee) < 2 and not buiten:
        return ""
    t = f"{mee[0].name} + {len(mee) - 1} part{'s' if len(mee) != 2 else ''}"
    if buiten:
        t += f", {len(buiten)} left out ({'; '.join(f'{n}: {r}' for n, r in buiten[:3])})"
    return t


def gespiegeld(ob):
    """True als het object een negatieve schaal heeft (een oneven aantal assen gespiegeld)."""
    return ob.matrix_world.to_3x3().determinant() < 0


def is_gesloten(bron, depsgraph=None):
    """(gesloten, foute randen) van een mesh of van een object.

    Bij een object telt de geëvalueerde mesh, dus met alle niet toegepaste modifiers. Het volume
    rekenen we in de eigen coördinaten van het object: een negatieve schaal (spiegeling) keert in
    wereldcoördinaten de normalen om, maar het object is daar niet minder gesloten door."""
    if not isinstance(bron, bpy.types.Object):
        fout = foute_randen(bron)
        return fout == 0 and len(bron.polygons) > 0 and volume(bron) > 0, fout
    dg = depsgraph or bpy.context.evaluated_depsgraph_get()
    ob_e = bron.evaluated_get(dg)
    me = ob_e.to_mesh()
    try:
        fout = foute_randen(me)
        return fout == 0 and len(me.polygons) > 0 and volume(me) > 0, fout
    finally:
        ob_e.to_mesh_clear()


class CLICK_JOINTS_OT_controleer(bpy.types.Operator):
    bl_idname = "click_joints.controleer"
    bl_label = "Check mesh"
    bl_description = "Check if the mesh is watertight (every edge has exactly 2 faces)"

    @classmethod
    def poll(cls, context):
        return context.active_object is not None and context.active_object.type == "MESH"

    def execute(self, context):
        ob = context.active_object
        ok, fout = is_gesloten(ob)
        ob["cj_gesloten"] = ok
        if ok:
            from .wegwijs import losse_stukken  # hier, want wegwijs importeert gesloten
            ob["cj_stukken"] = losse_stukken(ob.data)
            self.report({"INFO"}, f"{ob.name} is watertight")
        else:
            self.report({"WARNING"}, f"{ob.name} is not watertight: {fout} edges without exactly 2 faces. "
                                     "Use Make watertight.")
        return {"FINISHED"}


class CLICK_JOINTS_OT_maak_gesloten(bpy.types.Operator):
    bl_idname = "click_joints.maak_gesloten"
    bl_label = "Make watertight"
    bl_description = "Make a watertight copy with a voxel remesh. The original is kept, hidden"
    bl_options = {"REGISTER", "UNDO"}

    @classmethod
    def poll(cls, context):
        return context.active_object is not None and context.active_object.type == "MESH"

    def execute(self, context):
        bron = context.active_object
        inst = context.scene.click_joints
        # Issue 675: haar, kleren en ogen op dezelfde rig (of de andere geselecteerde meshes) gaan mee in één dichte
        # mesh. Eén mesh: precies zoals voor 675.
        mee, buiten = figuur_delen(context, bron)
        kopie, fout = dichte_kopie(context, mee, inst.voxel_mm * eenheid_per_mm(context.scene), bron.name + "_watertight")
        if kopie is None:
            self.report({"ERROR"}, "Make watertight failed: " + fout_tekst(fout))
            return {"CANCELLED"}
        me = kopie.data
        rig = rig_van(bron)
        if rig is not None:
            # Zelfde rig erop zonder vertex groups: de kopie blijft in deze pose staan en een figuur uit de rig
            # vindt de botten nog.
            kopie.modifiers.new("Armature", "ARMATURE").object = rig
        if len(mee) > 1:
            kopie["cj_delen"] = [o.name for o in mee]
        kopie["cj_gesloten"] = True
        kopie["cj_bron"] = bron.name
        for o in mee:
            o.hide_set(True)
        context.view_layer.update()
        for o in context.view_layer.objects:
            if o is not None:
                o.select_set(False)
        kopie.select_set(True)
        context.view_layer.objects.active = kopie
        samen = delen_tekst(mee, buiten)
        gekozen = inst.voxel_mm * eenheid_per_mm(context.scene)
        groter = kopie["cj_voxel"] > gekozen * 1.001
        self.report({"INFO"}, f"Watertight copy {kopie.name} made ({len(me.polygons)} faces)"
                              + (f" from {samen}" if samen else "")
                              + (f". Voxel raised to {kopie['cj_voxel'] / eenheid_per_mm(context.scene):.2f} mm "
                                 "so this large model fits in memory" if groter else ""))
        return {"FINISHED"}


KLASSEN = (CLICK_JOINTS_OT_controleer, CLICK_JOINTS_OT_maak_gesloten)
