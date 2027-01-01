"""Operator click_joints.plaats_scharnier ("Place hinge") en de knoppen in het paneel (alleen betaalde build).

Lidas L: de Z-as van de 3D-cursor (de snede staat daar dwars op, zoals bij as-bron Cursor van de kogel).
Scharnieras H (ontwerp betaald v1.1, invoer b): bij as-bron View direction de kijkrichting geprojecteerd
loodrecht op L; maakt die minder dan 30 graden met L, dan een melding en geen scharnier. Bij as-bron Cursor
de X-as van de cursor. Buigkant: omhoog op het scherm (bij Cursor de Y-as van de cursor).
De vorm zelf staat in scharnier_vorm.py, de beweegproef (eis 2) in scharnier_beweeg.py. Nog niet in deze ronde:
passingkleur. Exploded view (eis 6) via uit_elkaar.zet, te dichtbij via scharnier_vorm.te_dicht (alle scharnieren van het deel
en een kogel ernaast, zie afstand.py).
Klikneuzen (eis 3) en de maten van de zaagsnede (vorm punt 5) in scharnier_neus.py.
Flip bend (eigenschap flip_bend, ontwerp punt 4): keert H en de buigkant samen om, dus de stop en de
achterstop komen aan de andere kant van het lid; in het Redo-paneel snijdt omzetten het scharnier opnieuw."""
import math
import time

import bmesh
import bpy
from bpy.props import BoolProperty, EnumProperty, FloatVectorProperty, IntProperty
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

from ..eigenschappen import eenheid_per_mm
from ..gesloten import gespiegeld, is_gesloten
from .. import gewricht
from ..gewricht import in_echt, kijk_regio, meld, recht, ruim_op, solver_naam, verhuis
from ..uit_elkaar import echte_matrix
from .. import een_lid, uit_elkaar, zwaar
from . import afstand
from .. import cursor_lid
from . import snippers
from . import herstel
from . import een_lid_diep
from . import scharnier_beweeg as beweeg
from . import scharnier_kleur
from . import scharnier_neus as neus
from . import scharnier_om
from . import scharnier_buig
from . import scharnier_vorm as vorm
from . import scharnier_zwaai as zwaai
from . import verlies

# Run 28 koos voor Exact (4.2) de gratis bereid, omdat het diepe omhulsel daar het andere onderbeen kwijtraakte. Dat
# omhulsel sneed zichzelf (zie omhulsel.py). Proef 23 nov met de schone voxelvorm en het diepe omhulsel in 4.2 (run
# 45261862637, GEZIEN): geen gewricht erbij op de testset, dus de oude keuze blijft. True zet de proef aan.
DIEP_EXACT = [False]
# 14 dec (CI 4.2.23, toetsen_pro_verschoven): True tijdens de reddingspoging in het eigen frame van het scharnier.
EIGEN_FRAME = [False]


def _eigen_frame_opnieuw(op, context, solver):
    """Met Exact (4.2) en een snede in de wereld die mislukte (geen gesloten delen, overlap in rust of geen eindstop):
    dezelfde plek nog eens, nu gesneden in het eigen frame van het scharnier. Schuin in de wereld vallen vlakken van het
    gereedschap die precies samen moeten vallen door afronding net naast elkaar; staaf of cilinder verplaatst en
    gedraaid gaf zo "overlap before they move" of eindstop 150, een figuur 25 graden gedraaid vier keer "no watertight
    parts" (GEZIEN lokaal 4.2.23). Stil (verlies._Stil): alleen een geslaagde poging telt, met haar meldingen; anders
    None en gaat de aanroeper verder zoals voor 14 dec (zelfde melding en cj_weigering, dus Figure from rig kiest
    hetzelfde vervolg). Ook None met Manifold of als dit al de reddingspoging is."""
    if solver != "EXACT" or EIGEN_FRAME[0]:
        return None
    bron = context.active_object
    oud = bron.get("cj_weigering")
    stil = verlies._Stil(op)
    EIGEN_FRAME[0] = True
    try:
        uit = CLICK_JOINTS_OT_plaats_scharnier.execute(stil, context)
    finally:
        EIGEN_FRAME[0] = False
    if uit == {"FINISHED"}:
        for soort, tekst in stil.berichten:
            op.report(soort, tekst)
        return uit
    if oud is None:
        bron.pop("cj_weigering", None)
    else:
        bron["cj_weigering"] = oud
    return None

GRADEN_MIN, GRADEN_MAX = 30, 150  # vrije eindstop (Pro 1.1); buiten dit bereik geen getoetste vorm
STAND_KEUZES = [(str(n), f"{n}°", f"Bends up to {n}°") for n in vorm.STANDEN]


def kijk_en_omhoog(context, kijk=None, omhoog=None):
    """(kijkrichting, omhoog) in wereldcoordinaten, of None zonder 3D-weergave.

    Een meegegeven kijkrichting (eigenschap kijk_richting van de operator, lengte groter dan 0) gaat voor;
    zo kan de toets in Blender zonder venster de echte operator met een kijkrichting draaien."""
    if kijk is not None and Vector(kijk).length > 1e-9:
        om = Vector(omhoog) if omhoog is not None and Vector(omhoog).length > 1e-9 else None
        return recht(Vector(kijk).normalized()), None if om is None else recht(om)
    rv3d = kijk_regio(context)
    if rv3d is None:
        return None
    return (recht((rv3d.view_rotation @ Vector((0, 0, -1))).normalized()), recht(rv3d.view_rotation @ Vector((0, 1, 0))))


def lid_naar_buiten(punt, h, buig, lid, bm):
    """Pro 1.2.12 (melding Regisseur 29 nov): bij de knop van een figuurpreset (Knee, Elbow, Ankle) met as-bron View
    direction moet deel B het eind van het lid zijn (onderbeen, onderarm, voet), net als bij de kogel sinds 1.2.10.
    De lidas kwam uit de cursor-Z of uit lid_uit_vorm, met een toevallig teken; wees hij naar het lijf, dan werd deel
    B het hele lijf en draaide de schuif Bend het lijf om de knie. Hier: is de kant van +L groter (kant_maat), dan L
    en H samen omdraaien. De buigkant blijft dezelfde (het frame H, buigkant, L blijft rechtshandig), dus de knie buigt
    naar dezelfde kant; alleen welk deel A en welk deel B is wisselt. Geeft (H, buigkant, L, omgedraaid)."""
    if bm is None:
        return h, buig, lid, False
    plus, min_ = kant_maat(bm, punt, lid)
    if plus is None or plus <= min_:
        return h, buig, lid, False
    return -Vector(h), Vector(buig), -Vector(lid), True


def kant_maat(bm, punt, lid):
    """(oppervlak aan de kant van +L, oppervlak aan de kant van -L) van het stuk huid dat vanaf de doorsnede bij punt
    aan elkaar vastzit, of (None, None). Het vlak door punt loodrecht op L knipt de huid; de vlakken die het vlak
    kruisen en vastzitten aan het kruisende vlak het dichtst bij punt zijn de ring rond het lid. Vanaf die ring tellen
    we per kant het oppervlak van de vlakken die via randen aan elkaar vastzitten zonder het vlak te kruisen. Bij een
    knie is dat aan de ene kant onderbeen en voet, aan de andere kant al het andere (het andere been hangt via de
    heup aan het lijf). Het vlak knipt alleen: een ander lid dat het vlak ook kruist, zit niet aan deze ring vast."""
    import numpy as np
    n = len(bm.verts)
    if n == 0 or not bm.faces:
        return None, None
    bm.verts.ensure_lookup_table()
    bm.faces.ensure_lookup_table()
    co = np.empty((n, 3), dtype=np.float64)
    for i, v in enumerate(bm.verts):
        co[i] = v.co
    zijde = np.sign((co - np.array(punt)) @ np.array(Vector(lid).normalized()))
    zijde[zijde == 0] = 1.0
    P = Vector(punt)
    kruis = []
    for f in bm.faces:
        z = {zijde[v.index] for v in f.verts}
        if len(z) == 2:
            kruis.append(f)
    if not kruis:
        return None, None
    begin = min(kruis, key=lambda f: (f.calc_center_median() - P).length)
    ring, rij, gezien = [], [begin], {begin.index}
    while rij:  # de ring: kruisende vlakken die aan elkaar vastzitten
        f = rij.pop()
        ring.append(f)
        for e in f.edges:
            for g in e.link_faces:
                if g.index not in gezien and len({zijde[v.index] for v in g.verts}) == 2:
                    gezien.add(g.index)
                    rij.append(g)
    maat = {}
    for teken in (1.0, -1.0):
        rij, bekend, opp = [], set(), 0.0
        for f in ring:
            for e in f.edges:
                for g in e.link_faces:
                    if g.index not in bekend and all(zijde[v.index] == teken for v in g.verts):
                        bekend.add(g.index)
                        rij.append(g)
        while rij:
            f = rij.pop()
            opp += f.calc_area()
            for e in f.edges:
                for g in e.link_faces:
                    if g.index not in bekend and all(zijde[v.index] == teken for v in g.verts):
                        bekend.add(g.index)
                        rij.append(g)
        maat[teken] = opp
    return maat[1.0], maat[-1.0]


def assen(context, inst, kijk=None, omhoog=None, omdraaien=False, bvh=None, u=1.0, bm=None):
    """(punt, H, buigkant, L, as-bron, terugval, bijgesteld) of None als de kijkrichting te dicht bij de lidas ligt.

    Pro 1.2.7: met bvh en as-bron View direction eerst cursor_lid.bijstellen (Shift + rechtsklik: cursor op de
    huid, Z naar de kijker). bijgesteld is dan een korte uitleg voor de melding, anders een lege tekst.
    Pro 1.2.12: bm (de huid) alleen bij de knop van een figuurpreset, zie lid_naar_buiten."""
    cursor = context.scene.cursor
    m = cursor.matrix if gewricht.NAAR_ECHT[0] is None else gewricht.NAAR_ECHT[0] @ cursor.matrix
    lid = m.col[2].xyz.normalized()
    punt = m.to_translation()
    if inst.as_bron == "KIJK":
        ko = kijk_en_omhoog(context, kijk, omhoog)
        if ko is not None:
            wat = ""
            if bvh is not None:
                punt, lid, wat = cursor_lid.bijstellen(bvh, punt, lid, ko[0], u)
            uit = vorm.scharnier_assen(lid, kijk=ko[0], omhoog=ko[1], omdraaien=omdraaien)
            if uit is None:
                return None
            h, buig, lid = lid_naar_buiten(punt, *uit[:3], bm)[:3]
            return (punt, h, buig, lid) + ("KIJK", False, wat)
    uit = vorm.scharnier_assen(lid, cursor_x=m.col[0].xyz, cursor_y=m.col[1].xyz, omdraaien=omdraaien)
    return (punt,) + uit[:3] + ("CURSOR", inst.as_bron == "KIJK", "")


class CLICK_JOINTS_OT_plaats_scharnier(bpy.types.Operator):
    bl_idname = "click_joints.plaats_scharnier"
    bl_label = "Place hinge"
    bl_description = "Cut the mesh at the 3D cursor into two watertight parts with a hinge and an end stop"
    bl_options = {"REGISTER", "UNDO"}

    stand: EnumProperty(name="Bends up to", items=STAND_KEUZES, default=str(vorm.STAND_STANDAARD))
    flip_bend: BoolProperty(name="Flip bend", default=False,
                            description="Bend the other way: the end stop moves to the other side of the part")
    # Pro 1.1 (ontwerp-1.1.md, stap 2a): eindstop op een vrij getal, bijvoorbeeld uit Limit Rotation van een rig.
    # 0 = de knop (stand). Alleen voor "Figure from rig" en scripts, daarom verborgen.
    graden: IntProperty(default=0, min=0, max=180, options={"HIDDEN", "SKIP_SAVE"})
    # Leeg (0, 0, 0) = kijkrichting uit de 3D-weergave. Alleen voor scripts en de toets zonder venster.
    kijk_richting: FloatVectorProperty(size=3, default=(0.0, 0.0, 0.0), options={"HIDDEN", "SKIP_SAVE"})
    kijk_omhoog: FloatVectorProperty(size=3, default=(0.0, 0.0, 0.0), options={"HIDDEN", "SKIP_SAVE"})
    # 25 dec: via de knop (invoke) staat de cursor op het deel zoals het in beeld staat (Exploded view, Bend); scripts en
    # Figure from rig geven de echte plek. Voor 1.2.31 kwam een tweede scharnier ruim 20 mm naast de cursor, met Good fit.
    in_beeld: BoolProperty(default=False, options={"HIDDEN", "SKIP_SAVE"})

    @classmethod
    def poll(cls, context):
        return context.active_object is not None and context.active_object.type == "MESH"

    def invoke(self, context, _event):
        self.in_beeld = True
        return self.execute(context)

    def execute(self, context):
        with in_echt(context, getattr(self, "in_beeld", False)):
            return CLICK_JOINTS_OT_plaats_scharnier._plaats(self, context)  # self kan een verlies._Stil zijn

    def _plaats(self, context):
        t0 = time.perf_counter()
        bron = context.active_object
        inst = context.scene.click_joints
        dg = context.evaluated_depsgraph_get()
        ok, fout = is_gesloten(bron, dg)
        if not ok:
            meld(self, {"ERROR"}, f"The mesh {bron.name} is not watertight ({fout} edges without exactly "
                                   "2 faces). Click Make watertight first.")
            return {"CANCELLED"}
        u = eenheid_per_mm(context.scene)
        s = inst.speling_mm * u
        me = bpy.data.meshes.new_from_object(bron.evaluated_get(dg))
        me.transform(echte_matrix(bron))
        bm = bmesh.new()
        bm.from_mesh(me)
        if gespiegeld(bron):
            bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
            bm.to_mesh(me)
        bvh = BVHTree.FromBMesh(bm)
        from . import kogel_huid
        preset = kogel_huid.PRESET[0]  # 1.2.12: alleen de knop van een figuurpreset (lid_naar_buiten)
        uit = assen(context, inst, kijk=self.kijk_richting, omhoog=self.kijk_omhoog, omdraaien=self.flip_bend,
                    bvh=bvh, u=u, bm=bm if preset else None)
        bm.free()
        if uit is None:
            bpy.data.meshes.remove(me)
            meld(self, {"WARNING"}, vorm.KIJK_LANGS)
            return {"CANCELLED"}
        punt, h, buig, lid, as_bron, terugval, bijgesteld = uit
        # Controleur (d), punt 1: niet opnieuw snijden op dezelfde plek van een bestaand scharnier (bijvoorbeeld na
        # het omzetten van Flip bend in het paneel). Een tweede gewricht elders op het deel mag wel.
        # Kan-punt controleur (b): tegen alle scharnieren van het deel (afstand.scharnieren), niet alleen het laatste.
        oude = afstand.scharnieren(bron)
        oud_pas, oud_punt, oud_wand = bron.get("cj_passing"), bron.get("cj_snijpunt"), bron.get("cj_wand_mm")
        oud_punt = None if oud_punt is None else tuple(oud_punt)
        if any((Vector(punt) - p).length < 2.0 * k + 1e-9 for p, _r, k in oude):
            bpy.data.meshes.remove(me)
            meld(self, {"WARNING"}, "There is already a hinge here. Undo first, or use Flip bend in the "
                                     "Redo panel right after placing.")
            return {"CANCELLED"}
        if terugval:
            meld(self, {"WARNING"}, "No 3D viewport found for the view direction; the hinge axis now follows "
                                     "the X axis of the 3D cursor.")
        frame = vorm.frame_scharnier(punt, h, buig, lid)
        stand = int(self.stand)
        if self.graden:
            if not GRADEN_MIN <= self.graden <= GRADEN_MAX:
                bpy.data.meshes.remove(me)
                meld(self, {"WARNING"}, f"End stop {self.graden}°: pick {GRADEN_MIN}° to {GRADEN_MAX}°.")
                return {"CANCELLED"}
            stand = int(self.graden)
        gespiegeld_om = False
        maat, reden = vorm.maten(bvh, frame, s, stand, u)
        if maat is not None:
            # Eis 3: klikneus en rek, of Tight (dan geen scharnier); de sleuf nooit door de onderkant van A.
            reden = neus.maten_neus(maat, u, neus.zaag_diepte(bvh, frame, maat, u))
            maat = None if reden else maat
        if reden == neus.TIGHT_KORT and as_bron == "KIJK" and not preset:  # 8 dec: zie scharnier_om.py
            om = scharnier_om.gespiegeld(bvh, punt, h, buig, lid, s, stand, u)
            if om is not None:
                h, buig, lid, frame, maat = om
                gespiegeld_om = True
        buig_om = False
        ko = kijk_en_omhoog(context, self.kijk_richting, self.kijk_omhoog) if as_bron == "KIJK" else None
        if reden == neus.TIGHT_KORT and maat is None and ko is not None and not preset:  # 9 dec: scharnier_buig.py
            nu = scharnier_buig.opnieuw(bvh, punt, lid, ko[0], ko[1], self.flip_bend, s, stand, u,
                                        overslaan=scharnier_buig.OVERSLAAN[0])
            if nu:
                punt, h, buig, lid, frame, maat, gespiegeld_om = nu
                buig_om = True
            elif nu is False and scharnier_buig.OVERSLAAN[0]:  # geen volgende kandidaat na een overlap
                bpy.data.meshes.remove(me)
                meld(self, {"ERROR"}, f"The parts overlap before they move; the mesh is unchanged. {scharnier_buig.TIP}")
                return {"CANCELLED"}
            elif nu is False:
                reden = scharnier_buig.MELDING_BUIG
        if maat is None:
            bpy.data.meshes.remove(me)
            bron["cj_weigering"] = reden  # 1.1: Figure from rig zet de reden in "Skipped: ..."
            meld(self, {"WARNING"}, reden)
            return {"CANCELLED"}
        nodig = vorm.te_dicht(bron, punt, maat, u, bvh)  # 1.1: een scharnier op een ander lid telt niet  # eis 6: zelfde melding als bij de kogel
        if nodig is not None:
            bpy.data.meshes.remove(me)
            bron["cj_te_dicht_mm"] = nodig
            meld(self, {"WARNING"}, f"Too close to another joint (keep {nodig} mm apart).")
            return {"CANCELLED"}
        solver = solver_naam()
        # 1.1: met alleen de Exact-solver (Blender voor 4.5) gaf een tweede knie op hetzelfde deel soms open randen
        # (samenvallende vlakken met de eerste snede). Dan nog twee keer, het snijvlak een honderdste mm verschoven
        # langs het lid; dat verschil is niet te printen en niet te meten in het bereik.
        pogingen = (0.0, 0.013, -0.017) if solver == "EXACT" else (0.0,)
        me_bron = me
        # 14 dec (toetsen_pro_verschoven, CI 4.2.23): de Exact-solver snijdt in het eigen assenstelsel van het
        # scharnier (punt op de oorsprong, X = H, Y = buigkant, Z = lid), daarna terug naar de wereld. Schuin in de
        # wereld vallen de vlakken van het gereedschap die precies samen moeten vallen door afronding net naast
        # elkaar; dan gaf Exact open randen, een overlap bij 0 graden of geen eindstop (stop 150 in plaats van 115).
        # Manifold (4.5 en nieuwer) had daar geen last van en blijft in wereldcoordinaten.
        # Alleen als redding (EIGEN_FRAME): eerst snijdt Exact in de wereld zoals voor 14 dec. Altijd in het eigen frame
        # gaf op 4.2.23 andere delen, en de kogels daarna in heup en schouder open randen (toetsen_rig_armen op 90 mm:
        # 4 in plaats van 8 gewrichten, GEZIEN lokaal); zie _eigen_frame_opnieuw.
        lokaal = solver == "EXACT" and EIGEN_FRAME[0]
        me_snij = me_bron
        if lokaal:
            me_snij = me_bron.copy()
            me_snij.transform(frame.inverted())
        laatste = len(pogingen) - 1
        for i, eps in enumerate(pogingen):
            lok = lokaal
            frame_i = (Matrix.Translation(Vector(lid) * (eps * u)) @ frame) if eps else frame
            if lok:
                frame_i = Matrix.Translation((0.0, 0.0, eps * u)) if eps else Matrix.Identity(4)
            hulp = bpy.data.collections.new("cj_hulp")
            context.scene.collection.children.link(hulp)
            werk = bpy.data.objects.new("cj_werk", me_snij.copy())
            hulp.objects.link(werk)
            # 1.0.2: alleen het lid onder de cursor snijden, niet ook het andere been (proef Meshy-figuren 15 nov).
            # Run 28: met alleen Exact (4.2) de gratis bereid, het diepe omhulsel kostte daar het andere onderbeen.
            bereid = een_lid_diep.origineel() if solver == "EXACT" and not DIEP_EXACT[0] else een_lid.bereid
            ok_lid, melding = bereid(werk, frame_i, 0.0, 1.2 * vorm.reik(maat) + maat["s"], maat["s"], solver, hulp)
            if not ok_lid:
                ruim_op(hulp)
                bpy.data.meshes.remove(me_bron)
                if lokaal:  # 14 dec (keuring A7): ook de kopie in het eigen frame weg
                    bpy.data.meshes.remove(me_snij)
                bron["cj_weigering"] = melding
                meld(self, {"WARNING"}, melding)
                return {"CANCELLED"}
            try:
                deel_a, deel_b = vorm.snij(hulp, werk, frame_i, maat, solver)
                if snippers.actief():  # 1.1: dunne losse snippers van de snede met H weg
                    for d in (deel_a, deel_b):
                        d["cj_snippers"] = snippers.ruim_snippers(d, u)
                if solver == "EXACT":  # 1.2.3: randen met 4 vlakken splitsen en bijna samenvallende punten samenvoegen
                    herstel.na_exact((deel_a, deel_b), u)
                else:
                    herstel.herstel((deel_a, deel_b))
                if lok:  # 14 dec: terug uit het assenstelsel van het scharnier naar de wereld
                    for d in (deel_a, deel_b):
                        d.data.transform(frame)
                        d.data.update()
            except zwaar.TeZwaar as e:  # 29 dec: past niet in het geheugen, een andere poging ook niet
                ruim_op(hulp)
                bpy.data.meshes.remove(me_bron)
                if lokaal:
                    bpy.data.meshes.remove(me_snij)
                bron["cj_weigering"] = str(e)
                meld(self, {"WARNING"}, str(e))
                return {"CANCELLED"}
            except RuntimeError as e:  # controleur (d), punt 4: geen hulpobjecten achterlaten
                ruim_op(hulp)
                if i < laatste:
                    continue
                bpy.data.meshes.remove(me_bron)
                if lokaal:  # 14 dec (keuring A7): ook de kopie in het eigen frame weg
                    bpy.data.meshes.remove(me_snij)
                meld(self, {"ERROR"}, f"The cut failed ({e}); the mesh is unchanged.")
                return {"CANCELLED"}
            finally:
                een_lid.reset()
            uitslag = [is_gesloten(d.data) for d in (deel_a, deel_b)]
            los = los_stuk(deel_a, deel_b, me_bron, u) if all(ok for ok, _ in uitslag) else None
            if all(ok for ok, _ in uitslag) and los is None:
                break
            ruim_op(hulp)
            if los is not None and i == laatste:
                # 1.2.8 (issue 14, CI 4.2.23 op army_man): de Exact-boolean gaf een gesloten maar half gelukt
                # scharnier, voet los in deel B en geen eindstop. Nooit zo'n deel afleveren: weigeren met reden.
                bpy.data.meshes.remove(me_bron)
                if lokaal:  # 14 dec (keuring A7): ook de kopie in het eigen frame weg
                    bpy.data.meshes.remove(me_snij)
                bron["cj_weigering"] = (f"The cut left a loose piece (part A {los[0]}, part B {los[1]} pieces); "
                                        "the mesh is unchanged")
                meld(self, {"WARNING"}, bron["cj_weigering"] + ".")
                return {"CANCELLED"}
            if los is not None:
                continue
            if i == laatste:
                bpy.data.meshes.remove(me_bron)
                if lokaal:  # 14 dec (keuring A7): ook de kopie in het eigen frame weg
                    bpy.data.meshes.remove(me_snij)
                nu = _eigen_frame_opnieuw(self, context, solver)
                if nu is not None:
                    return nu
                meld(self, {"ERROR"}, "The cut gave no watertight parts (bad edges: part A "
                                       f"{uitslag[0][1]}, part B {uitslag[1][1]}); the mesh is unchanged.")
                return {"CANCELLED"}
        if lokaal:
            bpy.data.meshes.remove(me_snij)
        # 1.2.12 (melding Beeldmaker): verdween ver van het gewricht een stuk van het figuur (een scharnieras langs
        # het lijf zonder omhulsel H), dan opnieuw met H (een_lid_diep.ALTIJD_H, zoals het vangnet van rig.py).
        # Lukt dat niet, dan de snede zoals voor 1.2.12 (nooit slechter dan nu live). Zie verlies.py.
        verlies.BEREIK[0] = verlies.straal(maat, vorm.snede_reik(maat))
        if not verlies.ZONDER[0] and solver != "EXACT":
            weg = verlies.kwijt(deel_a, deel_b, me_bron, punt, verlies.BEREIK[0], u)
            if verlies.te_veel(*weg):
                if verlies.STRENG[0] is not None and not verlies.MET_H[0]:
                    r = max(verlies.STRENG[0], verlies.BEREIK[0])
                    verlies.VER[0] = verlies.te_veel(*verlies.kwijt(deel_a, deel_b, me_bron, punt, r, u))
                ruim_op(hulp)
                bpy.data.meshes.remove(me_bron)
                if verlies.MET_H[0]:  # ook met H een stuk kwijt: de aanroeper valt terug op de oude snede
                    return {"CANCELLED"}
                verlies.LAATST[0] = weg
                return verlies.opnieuw(self, context)
        bpy.data.meshes.remove(me_bron)
        if eps:
            # 14 dec (keuring A1): frame_i is met Exact een matrix in het eigen frame; hier het wereldframe met de schuif
            frame = Matrix.Translation(Vector(lid) * (eps * u)) @ frame
            punt = Vector(punt) + Vector(lid) * (eps * u)
        draaipunt = frame @ Vector((0, -maat["e"], 0))
        gegevens = {"cj_bron": bron.name, "cj_soort": "SCHARNIER", "cj_speling_mm": inst.speling_mm,
                    "cj_as": list(lid), "cj_scharnier_as": list(h), "cj_buigkant": list(buig),
                    "cj_scharnier_punt": list(draaipunt), "cj_snijpunt": list(punt), "cj_as_bron": as_bron,
                    "cj_as_terugval": terugval, "cj_knokkel_r": maat["r"], "cj_naad_r": maat["rn"],
                    "cj_tong_half": maat["tw"], "cj_breedte": maat["wx"], "cj_stand": maat["stand"], "cj_solver": solver,
                    "cj_wig_graden": round(math.degrees(maat["alfa"]), 3), "cj_theta_s": maat["theta_s"], "cj_t_vlak": maat["t_vlak"], "cj_gespiegeld": gespiegeld(bron),
                    "cj_flip_bend": bool(self.flip_bend), "cj_neus_h": maat["neus_h"],
                    "cj_neus_klik": maat["neus_klik"],
                    "cj_neus_voet": maat["neus_voet"], "cj_wang_t": maat["wang_t"], "cj_lip": maat["lip"],
                    "cj_rek": maat["rek"], "cj_zaag_diepte": maat.get("zaag_diepte", -1.0),
                    "cj_reik": vorm.snede_reik(maat), "cj_bijgesteld": bijgesteld}
        # Beweegproef om H (eis 2) op de delen in wereldcoordinaten, voor ze verhuizen.
        voor, achter = beweeg.bereik(deel_a, deel_b, draaipunt, h, buig, lid,
                                     1.5 * math.hypot(maat["wx"], maat["wy"]) + maat["rn"])
        if voor is None:
            ruim_op(hulp)
            if EIGEN_FRAME[0]:  # keuring 8cb796eeb R3: de redding probeert alleen deze plek, geen buigkandidaten
                return {"CANCELLED"}
            nu = _eigen_frame_opnieuw(self, context, solver)
            if nu is not None:
                return nu
            if buig_om and scharnier_buig.OVERSLAAN[0] < scharnier_buig.KANDIDATEN_MAX - 1:  # 9 dec, zie scharnier_buig
                scharnier_buig.OVERSLAAN[0] += 1
                try:
                    # keuring 9 dec: niet self.execute; in de tweede poging van verlies.py is self een verlies._Stil
                    return CLICK_JOINTS_OT_plaats_scharnier.execute(self, context)
                finally:
                    scharnier_buig.OVERSLAAN[0] -= 1
            tip = f" {scharnier_buig.TIP}" if as_bron == "KIJK" else ""  # 9 dec: scharnier_buig.py
            meld(self, {"ERROR"}, f"The parts overlap before they move; the mesh is unchanged.{tip}")
            return {"CANCELLED"}
        # 1.1 run 25: botst het vlees voor de stand, dan de zwaairuimte van B uit A halen (scharnier_zwaai.py).
        voor_oud = voor
        voor, achter, uitgesneden = zwaai.uitsnijden(deel_a, deel_b, draaipunt, h, buig, lid,
                                                     1.5 * math.hypot(maat["wx"], maat["wy"]) + maat["rn"],
                                                     maat["stand"], voor, achter, maat["rn"], s, u, solver, hulp)
        if vorm.ACHTER_NU[0] is not None and not beweeg.geen_stop(voor) and voor < maat["stand"] - zwaai.MARGE:
            # 1.2.21: knie met de as midden in het lid (scharnier_vorm.ACHTER_KNIE) haalt de stand niet en de
            # zwaai-uitsparing hielp niet. Gezien op de Rigify-metarig in 4.2.23 met eerst de ellebogen: de Exact-snede
            # van de uitsparing gaf een open rand, dus bleef A zoals het was en kwam de knie op 127 in plaats van 135.
            # Dan dezelfde knie opnieuw met de oude as (ACHTER); de delen zijn nog niet verhuisd, het figuur is heel.
            ruim_op(hulp)
            oud = vorm.ACHTER_NU[0]
            vorm.ACHTER_NU[0] = None
            vorm.TERUG[0] = True
            try:
                return CLICK_JOINTS_OT_plaats_scharnier.execute(self, context)
            finally:
                vorm.ACHTER_NU[0] = oud
        if beweeg.geen_stop(voor):  # 14 dec: geen eindstop; de delen zijn nog niet verhuisd, het figuur is heel
            if EIGEN_FRAME[0]:  # keuring 8cb796eeb R4: een redding zonder eindstop telt niet
                ruim_op(hulp)
                return {"CANCELLED"}
            nu = _eigen_frame_opnieuw(self, context, solver)
            if nu is not None:
                ruim_op(hulp)
                return nu
        if uitgesneden:
            gegevens["cj_zwaai_van"] = round(voor_oud, 2)
        gegevens["cj_bereik_graden"] = round(voor, 2)
        gegevens["cj_achter_graden"] = round(achter, 2)
        gegevens["cj_r_lip"] = maat["r_lip"]
        for deel, letter in ((deel_a, "A"), (deel_b, "B")):
            verhuis(deel, f"{bron.name}_{letter}", bron)
            deel["cj_deel"] = letter
        ruim_op(hulp)
        erft = afstand.verdeel(oude, deel_a, deel_b, lambda p: vorm.kant(frame, maat, p), u)
        gegevens["cj_duur_s"] = round(time.perf_counter() - t0, 3)
        for deel in (deel_a, deel_b):
            for k, v in gegevens.items():
                deel[k] = v
            # Daan 19 nov (film youtube-pro-1, 0:47): anders zegt "3 Fit and export" "No joint yet" naast een scharnier.
            # Een scharnier bestaat alleen bij Good fit (maten_neus weigert Tight), dus groen is waar. Zoals figuur.py.
            deel["cj_passing"] = "groen"
            # Daan en keurder 19 nov (A4): een eerder gewricht met Tight of Too thin blijft zichtbaar op het deel
            # waar het ligt. Groen gaat er niet overheen; zonder snijpunt van dat gewricht houden beide delen het.
            if oud_pas in ("oranje", "rood") and (oud_punt is None or vorm.kant(frame, maat, oud_punt) == deel["cj_deel"]):
                deel["cj_passing"] = oud_pas
                if oud_wand is not None:
                    deel["cj_wand_mm"] = oud_wand
            # Kan-punt controleur (b): elk deel erft de oude scharnieren aan zijn kant, plus dit nieuwe.
            lijst = erft[deel["cj_deel"]]
            # 1.2.15 (#881): elk deel draagt alleen de reik aan zijn eigen kant (scharnier_vorm.snede_reik_kant); A met
            # uitgesneden zwaairuimte houdt de volle reik.
            reik_hier = gegevens["cj_reik"] if (uitgesneden and deel["cj_deel"] == "A") else vorm.snede_reik_kant(maat, deel["cj_deel"])
            deel["cj_scharnieren"] = afstand.plat(lijst + [(Vector(punt), reik_hier, maat["r"])])
            uit_elkaar.zet(deel, inst.uit_elkaar)  # eis 6 (via de module: het omhulsel van betaald/__init__ telt mee): Exploded view schuift deel B langs L
        # Groene passingband langs de naad (Daan, Pro-winkelplaatjes punt 4): alleen weergave, export gelijk.
        scharnier_kleur.band(deel_a, deel_b, s, u, 1.5 * math.hypot(maat["wx"], maat["wy"]) + maat["rn"])
        bron.hide_set(True)
        for o in context.view_layer.objects:
            if o is not None:
                o.select_set(False)
        context.view_layer.objects.active = deel_a
        kop = "Hinge placed, bend flipped" if self.flip_bend else "Hinge placed"
        melding = f"{kop}. {beweeg.tekst(voor, maat['stand'])}."
        if gespiegeld_om:  # 1.2.19: scharnier_om.py
            melding = f"{melding} {scharnier_om.MELDING}"
        if buig_om:  # 1.2.20: scharnier_buig.py
            melding = f"{melding} {scharnier_buig.MELDING}"
        if beweeg.geen_stop(voor):
            melding = f"{kop}, but no end stop was found. Check the shape near the joint."
        terug = verlies.ZONDER[0]  # 1.2.12 (keuring Daan #506): de oude snede na een verlies, nooit stil
        if terug:
            melding = f"{melding} {verlies.MELD_TERUG}"
        for deel in (deel_a, deel_b):
            deel["cj_melding"] = melding
            if terug:
                deel["cj_verlies"] = list(verlies.LAATST[0])
        extra = f" Cursor on the surface: {bijgesteld}." if bijgesteld else ""  # 1.2.7, cursor_lid.py
        meld(self, {"WARNING"} if beweeg.geen_stop(voor) or terug else {"INFO"},
                    f"{melding}{extra} {gegevens['cj_duur_s']} s.")
        return {"FINISHED"}


def los_stuk(deel_a, deel_b, me_bron, u):
    """1.2.8 (issue 14): None als de snede geen los stuk achterliet, anders (stukken A, stukken B).

    Een scharnier op een lid uit één stuk geeft precies twee stukken: A en B. Had de bron al losse onderdelen (een
    oog, een knoop), dan mag het totaal één hoger zijn dan in de bron. Eerst dezelfde opruimregel als Figure from
    rig (run 27): dunne kruimels van de boolean tellen niet, een voet of zool wel."""
    na, nb = zwaai.stukken(deel_a.data), zwaai.stukken(deel_b.data)
    if na == 1 and nb == 1:
        return None
    for d in (deel_a, deel_b):
        if zwaai.stukken(d.data) > 1:
            d["cj_snippers"] = d.get("cj_snippers", 0) + snippers.ruim_snippers(d, u)
    na, nb = zwaai.stukken(deel_a.data), zwaai.stukken(deel_b.data)
    if na == 1 and nb == 1:
        return None
    if na >= 1 and nb >= 1 and na + nb <= zwaai.stukken(me_bron) + 1:
        return None
    return (na, nb)


def teken_knop(layout, context):
    """In stap 2 onder Place joint (1.2.9: bij de andere gewrichten, niet los onder Export): drie standen als
    knoppen, dan Flip bend."""
    if context.active_object is None:
        return
    vak = layout.column(align=True)
    vak.label(text="Or a hinge that bends up to:")
    rij = vak.row(align=True)
    wm = context.window_manager
    flip = bool(getattr(wm, "cj_flip_bend", False))
    for n in vorm.STANDEN:
        op = rij.operator(CLICK_JOINTS_OT_plaats_scharnier.bl_idname, text=f"{n}°")
        op.stand = str(n)
        op.flip_bend = flip
    if hasattr(wm, "cj_flip_bend"):
        vak.prop(wm, "cj_flip_bend", toggle=True)


KLASSEN = (CLICK_JOINTS_OT_plaats_scharnier,)
