"""Schaalwaarschuwing: is het figuur kleiner dan 5 mm of groter dan 500 mm, dan klopt de eenheid
waarschijnlijk niet (bijvoorbeeld een STL in mm geladen in een scene in meters).

"Zet om naar mm" verandert de eenheidschaal van de scene, niet het figuur. Waarom: de vorm, de
plek en de andere objecten blijven precies zoals ze waren, alleen de betekenis van één eenheid
verandert (mm, cm of m). De export in mm volgt daarna vanzelf via eenheid_per_mm. Het figuur
schalen zou ook de cursor, modifiers en andere objecten uit verhouding brengen.

Een Mixamo-FBX staat in Blender op ware grootte, 1,65 m. In cm wordt dat 16,5 mm en dan is elk gewricht "Too thin here".
Daarom ook 0,1 (1 eenheid = 10 cm). Valt mm binnen 5 tot 500 mm, dan blijft het mm (een STL van 32 mm is 32 mm); anders
wint de grootste maat binnen 5 tot 500 mm: een mens van 1,65 m wordt 165 mm. De keuzes liggen een factor 10 uit elkaar, dus de grootste is minstens 50 mm."""
import bpy
from bpy.props import BoolProperty
from mathutils import Vector

from .eigenschappen import eenheid_per_mm

MIN_MM = 5.0
MAX_MM = 500.0
KLEIN_MM = 50.0  # kleiner: bij "Too thin" ook de maat noemen, want dan is meestal de eenheid de oorzaak
# (eenheidschaal, lengte-eenheid): 1 eenheid = 1 mm, 1 cm, 10 cm of 1 m. Bij 0,1 tonen we mm.
KEUZES = ((0.001, "MILLIMETERS"), (0.01, "CENTIMETERS"), (0.1, "MILLIMETERS"), (1.0, "METERS"))


# Met de hulp aan gaat de vraag over het hele figuur: een los been van 32 cm lijkt goed, maar hoort bij een figuur van 1,7 m.
VRAAG = ("Nothing was changed: your model is {0:.4g} mm in size. Click Convert to mm under 1 Place first. "
         "If {0:.4g} mm is right, click Keep {0:.4g} mm there.")
RAAKT = 0.05      # zo ver (deel van de langste zijde) mogen losse delen van een figuur uit elkaar staan
MAX_DELEN = 300   # meer meshes in beeld: dat is geen figuur maar een scene, dan telt alleen het gekozen object


def figuur_maat(context, ob):
    """Langste zijde, in Blender-eenheden, van ob met alle zichtbare delen die eraan vastzitten of op dezelfde rig zitten.
    Al gesneden delen en losse bouwvormen (een vloer, de startkubus) tellen niet mee."""
    from . import gewricht
    from .gesloten import rig_van

    def kader(o):
        hoeken = [o.matrix_world @ Vector(h) for h in o.bound_box]
        return [min(h[i] for h in hoeken) for i in range(3)], [max(h[i] for h in hoeken) for i in range(3)]

    alleen, rig = max(ob.dimensions), rig_van(ob)
    if ob.get("cj_deel"):
        return alleen
    rest = [o for o in context.view_layer.objects if o is not ob and gewricht.is_model(o) and not o.get("cj_deel")
            and o.name.split(".")[0] not in gewricht.BOUWVORMEN]
    if not rest or len(rest) > MAX_DELEN:
        return alleen
    rest = [(o, *kader(o)) for o in rest]
    laag, hoog = kader(ob)
    erbij, groei = False, True
    while groei:
        groei, over, marge = False, [], RAAKT * max(h - l for l, h in zip(laag, hoog))
        for o, a, b in rest:
            if (rig is not None and rig_van(o) is rig
                    or all(a[i] - marge <= hoog[i] and b[i] + marge >= laag[i] for i in range(3))):
                laag, hoog = [min(x) for x in zip(laag, a)], [max(x) for x in zip(hoog, b)]
                erbij = groei = True
            else:
                over.append((o, a, b))
        rest = over
    return max(alleen, *(h - l for l, h in zip(laag, hoog))) if erbij else alleen


def maat_mm(ob, scene):
    """Grootste afmeting van het object in millimeter (volgens de eenheidschaal van de scene)."""
    from . import gewricht
    return (figuur_maat(bpy.context, ob) if gewricht.EERSTE_HULP[0] else max(ob.dimensions)) / eenheid_per_mm(scene)


def buiten_bereik(ob, scene):
    if ob is None or ob.type != "MESH":
        return False
    from . import gewricht
    if gewricht.EERSTE_HULP[0] and (ob.get("cj_deel") or scene.get("cj_maat_goed") == f"{scene.unit_settings.scale_length:g}"):
        return False  # na een snede zou omzetten ook de speling veranderen; of de gebruiker koos zelf voor deze maat
    maat = maat_mm(ob, scene)
    return maat > 0 and (maat < MIN_MM or maat > MAX_MM)


def met_rig(ob):
    """Hangt de mesh aan een armature (Armature-modifier met object, of een armature als ouder)? Dan is het een figuur,
    geen losse STL in mm."""
    if any(m.type == "ARMATURE" and m.object is not None for m in ob.modifiers):
        return True
    p = ob.parent
    while p is not None:
        if p.type == "ARMATURE":
            return True
        p = p.parent
    return False


def beste_keuze(ob):
    """De eenheidschaal voor Convert to mm, of None. Valt 1 eenheid = 1 mm binnen 5 tot 500 mm, dan mm (een STL in mm
    in een scene in meters, ook van 5 tot 50 mm); anders de grootste maat binnen 5 tot 500 mm (Mixamo 1,65 m
    wordt 165 mm). Zonder die voorrang werd een STL van 32 mm cm, dus 320 mm.
    Een MakeHuman-FBX staat in Blender 17,48 m hoog (rig schaal 0,1); mm maakte er
    17,5 mm van en elk gewricht werd "Too thin". Een mesh aan een rig is een figuur: dan wint de grootste maat (174,8 mm)."""
    from . import gewricht
    eenheden = figuur_maat(bpy.context, ob) if gewricht.EERSTE_HULP[0] else max(ob.dimensions)
    goed = [(eenheden * schaal * 1000.0, schaal, eenheid) for schaal, eenheid in KEUZES
            if MIN_MM <= eenheden * schaal * 1000.0 <= MAX_MM]
    if not goed:
        return None
    mm = next((g for g in goed if g[1] == 0.001), None)
    if mm is not None and not met_rig(ob):
        return mm[1], mm[2]
    _, schaal, eenheid = max(goed)
    return schaal, eenheid


def klein_noot(ob, scene):
    """Extra zin bij "Too thin" als het hele figuur kleiner is dan KLEIN_MM, anders leeg."""
    if ob is None:
        return ""
    maat = maat_mm(ob, scene)
    if maat <= 0 or maat >= KLEIN_MM:
        return ""
    return (f" The whole mesh is only {maat:.3g} mm: if it should be bigger, set Unit Scale in Scene "
            "properties > Units (0.1 makes a 1.65 m figure 165 mm).")


class CLICK_JOINTS_OT_zet_om_mm(bpy.types.Operator):
    bl_idname = "click_joints.zet_om_mm"
    bl_label = "Convert to mm"
    bl_description = ("Set the scene unit scale so the mesh measures between 5 and 500 mm. "
                      "The mesh itself does not change")
    bl_options = {"REGISTER", "UNDO"}

    houd: BoolProperty(default=False, options={"HIDDEN", "SKIP_SAVE"})  # de knop Keep: niets omzetten, niet meer vragen

    @classmethod
    def description(cls, context, properties):
        return "Do not convert: joints are made at this size" if properties.houd else cls.bl_description

    @classmethod
    def poll(cls, context):
        return buiten_bereik(context.active_object, context.scene)

    def execute(self, context):
        from . import gewricht
        ob = context.active_object
        if gewricht.EERSTE_HULP[0] and self.houd:
            context.scene["cj_maat_goed"] = f"{context.scene.unit_settings.scale_length:g}"
            context.scene.pop("cj_melding", None)
            return {"FINISHED"}
        oud = maat_mm(ob, context.scene)
        keuze = beste_keuze(ob)
        if keuze is None:
            self.report({"WARNING"}, f"No unit (mm, cm or m) gives a size between 5 and 500 mm "
                                     f"(now {oud:.4g} mm). Scale the mesh yourself.")
            return {"CANCELLED"}
        us = context.scene.unit_settings
        us.system = "METRIC"
        us.scale_length, us.length_unit = keuze
        nieuw = maat_mm(ob, context.scene)
        context.scene["cj_schaal_omgezet"] = [oud, nieuw]
        self.report({"INFO"}, f"Unit scale {keuze[0]:g}: the mesh now measures {nieuw:.1f} mm "
                              f"(was {oud:.4g} mm)")
        return {"FINISHED"}


KLASSEN = (CLICK_JOINTS_OT_zet_om_mm,)
