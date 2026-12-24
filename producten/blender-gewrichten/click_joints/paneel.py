"""Zijbalk (N), tabblad Click Joints: drie genummerde stappen met elk één grote knop."""
import math

import bpy

from . import exporteer, gesloten, passing, schaal, wegwijs


# Plekken voor uitbreidingen (issue 70): elke functie krijgt (layout, context) en tekent op die plek in het paneel.
# Bij Cleave en Split 3D Print hoort elke knop bij zijn stap (lat kop Paneel). In deze versie blijven ze leeg.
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
    gemeten = ob.get("cj_buig_graden")  # beweegproef (ronde k): nooit meer dan de kleinste gemeten richting
    if gemeten:
        grens = min(grens, min(gemeten))
    return int(math.floor(min(stand, grens) + 1e-6))


def richting_graden(ob, k):
    """Getal op de gradenboog (Daan, beoordeling 3): de gemeten grens in richting k, op dezelfde manier als
    buig_graden (nooit meer dan stand en rekensom, naar beneden afgerond). None bij rood of zonder stand."""
    if buig_graden(ob) is None or ob.get("cj_passing") == "rood":
        return None
    gemeten = ob.get("cj_buig_graden")
    if not gemeten:
        return None
    g = min(float(ob["cj_hoek"]), float(ob["cj_grens_graden"]), float(gemeten[k % len(gemeten)]))
    return int(math.floor(g + 1e-6))


def buig_tekst(ob):
    """Regel "Bends ±N°" in stap 3, of None: niet bij rood en niet zonder stand (regel Daan: nooit meer graden
    dan berekend). Los van draw, zodat de achtergrondtest de tekst kan toetsen."""
    hoek = buig_graden(ob)
    if hoek is None or ob.get("cj_passing") == "rood":
        return None
    return f"Bends \u00b1{hoek}\u00b0"


GROOT_VLAKKEN = 150_000  # daarboven zegt het paneel vooraf dat een gewricht minuten kan duren


def kogel_plek_tekst(inst, scene):
    """Waar het kogelmidden landt: zoveel mm voorbij de cursor langs de as (maat.maten, zonder het model te meten).
    Met Auto kiest Click Joints de maat pas bij Place joint; dan de verhouding (1,4 keer de straal = 0,7 keer de
    diameter, voor kleine kogels iets meer). Kort: de zijbalk is standaard zo'n 35 tekens breed (lokaal schermbeeld)."""
    from .eigenschappen import eenheid_per_mm
    from .maat import maten
    if inst.kogel_auto:
        return "Ball centre 0.7 x size past cursor"
    u = eenheid_per_mm(scene)
    return f"Ball centre {maten(inst, u)['midden_z'] / u:.0f} mm past cursor"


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
        # 0.1.9 (stap 2 masterplan): bovenaan, zodat een nieuwe gebruiker zonder eigen model meteen iets ziet werken.
        layout.operator("click_joints.voorbeeld", icon="USER")
        if ob is not None and ob.get("cj_voorbeeld") and not any(o.get("cj_bron") == ob.name for o in context.scene.objects):
            tip = layout.box()
            tip.label(text="Next: Shift + right click on a knee,", icon="INFO")
            tip.label(text="then click Place joint below.", icon="BLANK1")

        stap = layout.box()
        stap.label(text="1  Place", icon="PIVOT_CURSOR")
        stap.label(text=f"Mesh: {ob.name if ob else 'select a mesh'}")
        wegwijs.teken(stap, wegwijs.bij_stap1(context, ob))
        if ob is not None and ob.type == "MESH" and not ob.get("cj_deel"):
            # Issue 675: zie je vóór de knop dat haar en kleren mee gaan (of waarom een deel buiten blijft).
            mee, buiten = gesloten.figuur_delen(context, ob)
            if len(mee) > 1:
                waar = "on this rig" if gesloten.rig_van(ob) is not None else "selected"
                stap.label(text=f"+ {len(mee) - 1} part{'s' if len(mee) > 2 else ''} {waar}, joined into one",
                           icon="LINKED")
            for naam, reden in buiten[:3]:
                stap.label(text=f"Left out: {naam} ({reden})", icon="BLANK1")
        if schaal.buiten_bereik(ob, context.scene):
            let = stap.box()
            let.alert = True
            let.label(text=f"Mesh is {schaal.maat_mm(ob, context.scene):.4g} mm in size", icon="ERROR")
            let.label(text="Expected 5 to 500 mm: is the unit right?")
            grote_knop(let, "click_joints.zet_om_mm", "Convert to mm", "DRIVER_DISTANCE")
        stap.label(text="Shift + right click sets the 3D cursor")
        stap.row(align=True).prop(inst, "as_bron", expand=True)
        if ob is not None and "cj_gesloten" in ob and not ob["cj_gesloten"]:
            stap.label(text="Mesh is not watertight", icon="ERROR")
            stap.prop(inst, "voxel_mm")
            grote_knop(stap, "click_joints.maak_gesloten", "Make watertight", "MOD_REMESH")
        else:
            grote_knop(stap, "click_joints.controleer", "Check mesh", "VIEWZOOM")
            los = wegwijs.stukken_regels(ob)
            if los:
                wegwijs.teken(stap, los)
                if "cj_voxel" not in ob:
                    stap.prop(inst, "voxel_mm")
                    grote_knop(stap, "click_joints.maak_gesloten", "Join into one", "MOD_REMESH")

        stap = layout.box()
        stap.label(text="2  Joint", icon="MESH_UVSPHERE")
        stap.row(align=True).prop(inst, "soort", expand=True)
        rij = stap.split(factor=0.75, align=True)  # breed genoeg voor "Diameter (mm)"
        rij.prop(inst, "kogel_mm")
        rij.prop(inst, "kogel_auto", toggle=True)
        stap.prop(inst, "speling_mm", slider=True)
        if inst.soort == "KOGEL":
            stap.prop(inst, "opening", slider=True)  # 14 dec: klikrand, te vinden met de Fit test: opening
            stap.prop(inst, "kraag")  # 14 dec: kraag-naad, korte steel (maat.KRAAG_WAND_MM)
            # Mixamo-proef 10 dec (punt 2): de koper verwachtte de kogel op de cursor; hij ligt een stuk verder langs de as.
            stap.label(text=kogel_plek_tekst(inst, context.scene), icon="INFO")
        if ob is not None and ob.type == "MESH" and len(ob.data.polygons) > GROOT_VLAKKEN:
            # Mixamo-proef 10 dec (punt 5): 234.000 vlakken gaf 60 tot 260 s per gewricht zonder dat je iets zag.
            stap.label(text=f"Large model: {len(ob.data.polygons):,} faces", icon="TIME")
            stap.label(text="Each joint can take minutes", icon="BLANK1")
        teken(STAP2, stap, context)
        grote_knop(stap, "click_joints.plaats", "Place joint", "MOD_BOOLEAN")
        teken(STAP2_KEUS, stap, context)
        stap.prop(inst, "uit_elkaar", icon="MOD_EXPLODE")

        stap = layout.box()
        stap.label(text="3  Fit and export", icon="EXPORT")
        kleur = ob.get("cj_passing") if ob else None
        if kleur:
            wegwijs.teken(stap, wegwijs.niet_gesneden(context, ob))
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
                blok.label(text="Direction")  # Daan, beoordeling 3 kan-punt 3: niet twee rijen graden zonder kop
                rij = blok.grid_flow(row_major=True, columns=4, even_columns=True, align=True)
                rij.prop(inst, "pose_richting", expand=True)
                blok.operator("click_joints.reset_pose", icon="LOOP_BACK")
        else:
            stap.label(text="No joint yet")
        teken(STAP3, stap, context)
        stap.prop(inst, "exportmap")
        tip = exporteer.hint(context.scene)
        if tip:
            stap.label(text=tip, icon="INFO")  # één korte regel (Daan, tussenreactie 2)
        rij = stap.row(align=True)
        rij.prop(inst, "formaat", expand=True)  # keuze STL of 3MF als twee knoppen (Daan, beoordeling 2)
        grote_knop(stap, "click_joints.exporteer", f"Export {inst.formaat}", "FILE_3D")
        wegwijs.teken(stap, wegwijs.na_export(context))


KLASSEN = (CLICK_JOINTS_PT_paneel,)
