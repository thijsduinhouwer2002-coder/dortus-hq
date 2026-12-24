"""Zijbalk (N), tabblad Click Joints: drie genummerde stappen met elk één grote knop."""
import math
import os
import textwrap

import bpy

from . import exporteer, gesloten, gewricht, passing, schaal


# Plekken voor uitbreidingen: elke functie krijgt (layout, context) en tekent op die plek in het paneel.
# Elke knop hoort bij zijn stap. In deze versie blijven ze leeg.
BOVEN = []  # boven stap 1
STAP2 = []  # in stap 2 onder Clearance
STAP2_KEUS = []  # in stap 2 onder Place joint
STAP3 = []  # in stap 3 onder de passing


def teken(lijst, layout, context):
    """Tekent de uitbreidingen; een fout in één stuk mag het paneel niet leeg laten."""
    for f in lijst:
        try:
            f(layout, context)
        except Exception as e:  # noqa: BLE001
            print(f"Click Joints: panel part {getattr(f, '__name__', f)} failed ({e})")


def grote_knop(layout, idname, tekst, icoon):
    rij = layout.row()
    rij.scale_y = 1.6
    rij.operator(idname, text=tekst, icon=icoon)


def buig_graden(ob):
    """Hoek voor "Bends ±N°": de gekozen stand (30, 25 of 20), nooit meer dan de berekende grens, naar
    beneden afgerond op hele graden. None als er geen kogelgewricht met stand is."""
    stand, grens = ob.get("cj_hoek", -1), ob.get("cj_grens_graden", -1.0)
    if stand is None or stand <= 0 or grens is None or grens <= 0:
        return None
    gemeten = ob.get("cj_buig_graden")  # beweegproef: nooit meer dan de kleinste gemeten richting
    if gemeten:
        grens = min(grens, min(gemeten))
    return int(math.floor(min(stand, grens) + 1e-6))


def richting_graden(ob, k):
    """Getal op de gradenboog: de gemeten grens in richting k, op dezelfde manier als
    buig_graden (nooit meer dan stand en rekensom, naar beneden afgerond). None bij rood of zonder stand."""
    if buig_graden(ob) is None or ob.get("cj_passing") == "rood":
        return None
    gemeten = ob.get("cj_buig_graden")
    if not gemeten:
        return None
    g = min(float(ob["cj_hoek"]), float(ob["cj_grens_graden"]), float(gemeten[k % len(gemeten)]))
    return int(math.floor(g + 1e-6))


def buig_tekst(ob):
    """Regel "Bends ±N°" in stap 3, of None: niet bij rood en niet zonder stand (nooit meer graden
    dan berekend)."""
    hoek = buig_graden(ob)
    if hoek is None or ob.get("cj_passing") == "rood":
        return None
    return f"Bends \u00b1{hoek}\u00b0"


GROOT_VLAKKEN = 150_000  # daarboven zegt het paneel vooraf dat een gewricht minuten kan duren


def kogel_plek_tekst(inst, scene):
    """Waar het kogelmidden landt: zoveel mm voorbij de cursor langs de as (maat.maten, zonder het model te meten).
    Met Auto kiest Click Joints de maat pas bij Place joint; dan de verhouding (1,4 keer de straal = 0,7 keer de
    diameter, voor kleine kogels iets meer). Kort: de zijbalk is standaard zo'n 35 tekens breed."""
    from .eigenschappen import eenheid_per_mm
    from .maat import maten
    if inst.kogel_auto:
        return "Ball centre 0.7 x size past cursor"
    u = eenheid_per_mm(scene)
    return f"Ball centre {maten(inst, u)['midden_z'] / u:.0f} mm past cursor"


_HULP = """Save your work first. If File > New closes this help, press N in the 3D view and reopen Click Joints > First steps.
1. Choose File > New > General. Click the grey start cube and press H to hide it.
2. Choose File > Save As and save the file in a new folder. Your STL files will go into a folder click_joints next to it.
3. With the mouse over the 3D view, press N if the sidebar is hidden. Open the Click Joints tab and click Load sample character.
4. In the menu above the 3D view, choose View > Frame Selected, then View > Viewpoint > Front.
5. Hold Shift and right click on a knee, about a quarter of the way up the figure. Scroll down to Place joint and click it.
6. The body floats up to show the ball. The STL files do not change. Exploded view turns this off.
7. The lower leg is still the chosen part. Left-click the chest to choose the body instead.
8. Shift + right click on the other knee, where you see it now. Scroll down and click Place joint.
9. Scroll down and click Export STL. The folder click_joints now has three files: two lower legs and the rest of the figure.
Too close or too thin? Repeat steps 7 and 8. Always set the 3D cursor after you use Exploded view or Bend, not before.
Made a cut in the wrong place? Press Ctrl + Z immediately, then set the 3D cursor again. Do not undo a refused cut."""


def eerste_paar(context, ob):
    """Alleen het eerste zichtbare paar uit dezelfde bron, zonder verborgen vervolg."""
    if ob is None or not ob.get("cj_deel") or not ob.get("cj_bron"):
        return None
    bron = context.scene.objects.get(ob["cj_bron"])
    if bron is None or bron.get("cj_deel"):
        return None
    paar = []
    for deel in context.scene.objects:
        if deel is not None and deel.get("cj_deel"):
            paar.append(deel)
            if len(paar) > 2:
                return None
    if len(paar) != 2 or ob not in paar or {o["cj_deel"] for o in paar} != {"A", "B"}:
        return None
    if any(o.get("cj_bron") != bron.name or not o.visible_get() for o in paar):
        return None
    return bron


def wacht_op_voorbeeld(context, ob):
    """Bij het kiezen of verbergen van de kubus is het voorbeeld niet meer actief."""
    if ob is None or ob.type != "MESH" or ob.get("cj_voorbeeld") or ob.get("cj_deel"):
        return False
    for obj in context.view_layer.objects:
        if obj is not None and obj.get("cj_voorbeeld") and obj.visible_get():
            if not any(o is not None and o.get("cj_bron") == obj.name for o in context.scene.objects):
                # Ook als het verborgen is, telt alleen een object dat om het voorbeeld heen stond, niet elk eigen model.
                # Vergelijk in de lokale ruimte van het actieve object, ook bij rotatie.
                from mathutils import Vector
                omzetting = ob.matrix_world.inverted_safe() @ obj.matrix_world
                grenzen = [(min(as_), max(as_)) for as_ in zip(*ob.bound_box)]
                if all(all(lo <= x <= hi for x, (lo, hi) in zip(omzetting @ Vector(p), grenzen))
                       for p in obj.bound_box):
                    return True
    return False


def tekens(context):
    """Hoeveel tekens er op een regel van de zijbalk passen."""
    return max(15, min(55, int(context.region.width / context.preferences.system.ui_scale / 7) - 6))


def waarom(layout, context):
    """De reden van de laatste weigering, zolang het object waar hij over ging nog gekozen en niet veranderd is."""
    tekst, bij = context.scene.get("cj_melding") or ("", "")
    if tekst and bij == gewricht.melding_bij(context):
        regels(layout.box(), context, tekst, "ERROR")


def toon_bezig(layout, context, knop):
    """Onder de knop die nu rekent: Blender staat dan stil, en zonder uitleg lijkt dat een vastloper."""
    if gewricht.BEZIG[0] == knop:
        regels(layout, context, "Working. This can take minutes. Blender does not respond until it is done.", "TIME")


def regels(layout, context, tekst, icoon):
    """Lange tekst op regels die in de zijbalk passen."""
    kolom = layout.column(align=True)
    breedte = tekens(context) if context.region is not None else 34  # zonder venster is er geen zijbalk
    for i, regel in enumerate(textwrap.wrap(tekst, width=breedte, break_on_hyphens=False)):
        kolom.label(text=regel, icon=icoon if i == 0 else "BLANK1", translate=False)


def oefenhulp(layout, context):
    kop, inhoud = layout.panel("click_joints_sample_help", default_closed=True)
    kop.label(text="First steps: two knees")
    if inhoud is None:
        return
    breedte = tekens(context)
    for stap in _HULP.splitlines():
        kolom = inhoud.column(align=True)
        for regel in textwrap.wrap(stap, width=breedte, break_on_hyphens=False):
            kolom.label(text=regel, translate=False)


class CLICK_JOINTS_PT_paneel(bpy.types.Panel):
    bl_label = "Click Joints"
    bl_idname = "CLICK_JOINTS_PT_paneel"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Click Joints"

    def draw(self, context):
        inst = context.scene.click_joints
        ob = context.active_object
        layout = self.layout
        teken(BOVEN, layout, context)
        # Bovenaan, zodat een nieuwe gebruiker zonder eigen model meteen iets ziet werken.
        layout.operator("click_joints.voorbeeld", icon="USER")
        oefenhulp(layout, context)
        # Na H geeft Blender geen active_object meer, maar de kubus is in de laag nog wel het actieve object.
        voor = ob if ob is not None else context.view_layer.objects.active
        bron = eerste_paar(context, ob)
        if bron is not None:
            tip = layout.box()
            if bron.get("cj_voorbeeld"):
                tip.label(text="To cut a knee next,")
                tip.label(text="click the chest.")
            else:
                tip.label(text="Click the part to cut next.")
            tip.label(text="Then set the 3D cursor.")   # ook na een weigering: de cursor van voor Exploded view of Bend telt niet meer
        elif ob is not None and ob.get("cj_voorbeeld") and not any(o.get("cj_bron") == ob.name for o in context.scene.objects):
            tip = layout.box()
            tip.label(text="Shift + right-click a knee,")
            tip.label(text="then click Place joint.")
            tip.label(text="Can't see the sample?")
            tip.label(text="Select the object in front,")
            tip.label(text="press H, then select the sample.")
        elif wacht_op_voorbeeld(context, voor):
            tip = layout.box()
            if voor.visible_get():
                tip.label(text="Is this blocking the sample?")
                tip.label(text="Press H only if it is.")
                tip.label(text="Select the sample to continue.")
            else:  # naast de weggehaalde kubus is het voorbeeld maar een paar beeldpunten hoog: kies het in de lijst
                tip.label(text="Click Sample character in the")
                tip.label(text="list at the top right. Then")
                tip.label(text="choose View > Frame Selected.")

        stap = layout.box()
        stap.label(text="1  Place", icon="PIVOT_CURSOR")
        stap.label(text=f"Mesh: {ob.name if ob else 'select a mesh'}")
        mee = []
        if ob is not None and ob.type == "MESH" and not ob.get("cj_deel"):
            # Zo zie je vóór de knop dat haar en kleren mee gaan (of waarom een deel buiten blijft).
            mee, buiten = gesloten.figuur_delen(context, ob)
            if len(mee) > 1:
                waar = "on this rig" if gesloten.rig_van(ob) is not None else "selected"
                klaar = "" if gewricht.EERSTE_HULP[0] else ", joined into one"
                stap.label(text=f"+ {len(mee) - 1} part{'s' if len(mee) > 2 else ''} {waar}{klaar}",
                           icon="LINKED")
            for naam, reden in buiten[:3]:
                stap.label(text=f"Left out: {naam} ({reden})", icon="BLANK1")
                if reden == "start cube":
                    stap.label(text="Part of your model? Rename it.", icon="BLANK1")
        if schaal.buiten_bereik(ob, context.scene):
            let = stap.box()
            let.alert = True
            let.label(text=f"{'Model' if gewricht.EERSTE_HULP[0] else 'Mesh'} is {schaal.maat_mm(ob, context.scene):.4g} mm in size", icon="ERROR")
            let.label(text="Expected 5 to 500 mm: is the unit right?")
            grote_knop(let, "click_joints.zet_om_mm", "Convert to mm", "DRIVER_DISTANCE")
            if gewricht.EERSTE_HULP[0]:
                let.operator("click_joints.zet_om_mm", text=f"Keep {schaal.maat_mm(ob, context.scene):.4g} mm").houd = True
        stap.label(text="Shift + right click sets the 3D cursor")
        stap.row(align=True).prop(inst, "as_bron", expand=True)
        is_open = ob is not None and "cj_gesloten" in ob and not ob["cj_gesloten"]
        if gewricht.EERSTE_HULP[0] and is_open and ob.get("cj_net") != gewricht.net(ob):
            is_open = False  # het net is daarna bewerkt: niets meer beweren, Check mesh kijkt opnieuw
        if is_open:
            stap.label(text="Mesh is not watertight", icon="ERROR")
            stap.prop(inst, "voxel_mm")
            grote_knop(stap, "click_joints.maak_gesloten", "Make watertight", "MOD_REMESH")
        elif gewricht.EERSTE_HULP[0] and len(mee) > 1:  # Check mesh kijkt maar naar een deel, en dan kwam deze knop nooit
            stap.prop(inst, "voxel_mm")
            grote_knop(stap, "click_joints.maak_gesloten", f"Join {len(mee)} parts into one", "MOD_REMESH")
        else:
            grote_knop(stap, "click_joints.controleer", "Check mesh", "VIEWZOOM")
        if gewricht.EERSTE_HULP[0]:
            toon_bezig(stap, context, "maak_gesloten")
        if gewricht.EERSTE_HULP[0] and (is_open or len(mee) > 1):
            if len(mee) > 1:
                regels(stap, context, "Makes one copy, can take minutes. Save first. Your parts stay, hidden.", "INFO")
            stap.operator("click_joints.controleer", text="Check mesh", icon="VIEWZOOM")

        stap = layout.box()
        stap.label(text="2  Joint", icon="MESH_UVSPHERE")
        stap.row(align=True).prop(inst, "soort", expand=True)
        rij = stap.split(factor=0.75, align=True)  # breed genoeg voor "Diameter (mm)"
        rij.prop(inst, "kogel_mm")
        rij.prop(inst, "kogel_auto", toggle=True)
        stap.prop(inst, "speling_mm", slider=True)
        if inst.soort == "KOGEL":
            stap.prop(inst, "opening", slider=True)  # klikrand
            stap.prop(inst, "kraag")  # kraag-naad, korte steel (maat.KRAAG_WAND_MM)
            # Je verwacht de kogel op de cursor; hij ligt een stuk verder langs de as.
            stap.label(text=kogel_plek_tekst(inst, context.scene), icon="INFO")
        if ob is not None and ob.type == "MESH" and len(ob.data.polygons) > GROOT_VLAKKEN:
            # 234.000 vlakken kost 60 tot 260 s per gewricht zonder dat je iets zag.
            stap.label(text=f"Large model: {len(ob.data.polygons):,} faces", icon="TIME")
            stap.label(text="Each joint can take minutes", icon="BLANK1")
        teken(STAP2, stap, context)
        grote_knop(stap, "click_joints.plaats", "Place joint", "MOD_BOOLEAN")
        if gewricht.EERSTE_HULP[0]:
            toon_bezig(stap, context, "plaats")
            waarom(stap, context)
        teken(STAP2_KEUS, stap, context)
        stap.prop(inst, "uit_elkaar", icon="MOD_EXPLODE")

        stap = layout.box()
        stap.label(text="3  Fit and export", icon="EXPORT")
        kleur = ob.get("cj_passing") if ob else None
        if kleur:
            hoofd, _, reden = passing.fit_tekst(kleur, ob.get("cj_wand_mm", -1.0)).partition(" (")
            stap.label(text=hoofd, icon=passing.ICONEN[kleur])
            buig = buig_tekst(ob)
            if buig:
                stap.label(text=buig, icon="BLANK1")
            if reden:  # op een eigen regel, anders kapt Blender de tekst af
                stap.label(text=reden.rstrip(")").capitalize(), icon="BLANK1")
            if ob.get("cj_wand_mm", -1.0) >= 0 and not reden:  # bij Tight staat de wand al in de reden
                stap.label(text=f"Wall: {ob['cj_wand_mm']:.2f} mm", icon="BLANK1")
            if "cj_speling_gemeten_mm" in ob:
                stap.label(text=f"Clearance: {ob['cj_speling_gemeten_mm']:.2f} mm (measured)", icon="BLANK1")
            if ob.get("cj_buig_graden") and kleur != "rood":
                blok = stap.column(align=True)
                blok.prop(inst, "toon_bereik", icon="LIGHT_SPOT")
                blok.prop(inst, "pose_graden", slider=True)
                blok.label(text="Direction")  # niet twee rijen graden zonder kop
                rij = blok.grid_flow(row_major=True, columns=4, even_columns=True, align=True)
                rij.prop(inst, "pose_richting", expand=True)
                blok.operator("click_joints.reset_pose", icon="LOOP_BACK")
        else:
            stap.label(text="No joint yet")
        teken(STAP3, stap, context)
        stap.prop(inst, "exportmap")
        tip = exporteer.hint(context.scene)
        if tip:
            stap.label(text=tip, icon="INFO")  # één korte regel
        rij = stap.row(align=True)
        rij.prop(inst, "formaat", expand=True)  # keuze STL of 3MF als twee knoppen
        grote_knop(stap, "click_joints.exporteer", f"Export {inst.formaat}", "FILE_3D")
        laatste = context.scene.get("cj_laatste_export")
        if gewricht.EERSTE_HULP[0] and laatste:
            stap.operator("wm.path_open", text="Open export folder", icon="FILE_FOLDER").filepath = os.path.dirname(laatste[0])
            stap.label(text="Print at 100%. Scaling", icon="INFO")
            stap.label(text="changes the gap in the joint.", icon="BLANK1")


KLASSEN = (CLICK_JOINTS_PT_paneel,)
