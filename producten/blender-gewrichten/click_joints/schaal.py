"""Schaalwaarschuwing: is het figuur kleiner dan 5 mm of groter dan 500 mm, dan klopt de eenheid
waarschijnlijk niet (bijvoorbeeld een STL in mm geladen in een scene in meters).

"Zet om naar mm" verandert de eenheidschaal van de scene, niet het figuur. Waarom: de vorm, de
plek en de andere objecten blijven precies zoals ze waren, alleen de betekenis van één eenheid
verandert (mm, cm of m). De export in mm volgt daarna vanzelf via eenheid_per_mm. Het figuur
schalen zou ook de cursor, modifiers en andere objecten uit verhouding brengen.

#1182 (8 dec, Mixamo-koper): een Mixamo-FBX staat in Blender op ware grootte, 1,65 m. De oude volgorde (mm, m, cm)
koos cm: 16,5 mm, en dan gaf elk gewricht, ook de nek, "Too thin here". Nu ook 0,1 (1 eenheid = 10 cm). Valt mm binnen 5 tot 500 mm,
dan blijft het mm (keuring 9 dec: anders werd een STL van 32 mm 320 mm); anders wint de grootste maat binnen 5 tot 500 mm: een mens van 1,65 m wordt 165 mm, waar nek, knie en elleboog Good fit geven
(GEZIEN 5.3.0, e2e/toetsen_schaal.py). De keuzes liggen een factor 10 uit elkaar, dus de grootste is minstens 50 mm."""
import bpy
import numpy as np

from .eigenschappen import eenheid_per_mm

MIN_MM = 5.0
MAX_MM = 500.0
KLEIN_MM = 50.0  # kleiner: bij "Too thin" ook de maat noemen, want dan is meestal de eenheid de oorzaak (#1182)
# (eenheidschaal, lengte-eenheid): 1 eenheid = 1 mm, 1 cm, 10 cm of 1 m. Bij 0,1 tonen we mm.
KEUZES = ((0.001, "MILLIMETERS"), (0.01, "CENTIMETERS"), (0.1, "MILLIMETERS"), (1.0, "METERS"))


def grootste(ob):
    """Grootste afmeting in Blender-eenheden, zonder losse punten. Eén verdwaald punt (rommel uit een ander programma)
    telt mee in ob.dimensions: een figuur van 150 mm werd zo "3354 mm" en Convert to mm maakte hem 10 keer te klein."""
    from .gesloten import maten
    me = ob.data
    zonder = maten(me)
    if zonder is None:
        return max(ob.dimensions)
    co = np.empty(len(me.vertices) * 3, dtype=np.float64)
    me.vertices.foreach_get("co", co)
    co = co.reshape(-1, 3)
    alles = co.max(axis=0) - co.min(axis=0)
    return max(d * (z / a if a > 0 else 1.0) for d, z, a in zip(ob.dimensions, zonder, alles))


def buiten(maat):
    return maat > 0 and (maat < MIN_MM or maat > MAX_MM)


_LAATST = {}  # sleutel van het laatste figuur met een vreemde maat: grootste(ob)


def maat_mm(ob, scene):
    """Grootste afmeting van het object in millimeter (volgens de eenheidschaal van de scene)."""
    u = eenheid_per_mm(scene)
    maat = max(ob.dimensions) / u
    if not buiten(maat) or ob.type != "MESH":
        return maat
    # Het paneel vraagt dit bij elke tekening. De punten nalopen duurt op een groot figuur merkbaar lang, dus alleen
    # opnieuw als het figuur veranderd is.
    me = ob.data
    sleutel = (ob.name, me.name, len(me.vertices), len(me.edges), len(me.polygons), tuple(ob.dimensions))
    if sleutel not in _LAATST:
        _LAATST.clear()
        _LAATST[sleutel] = grootste(ob)
    return _LAATST[sleutel] / u


def buiten_bereik(ob, scene):
    if ob is None or ob.type != "MESH":
        return False
    return buiten(maat_mm(ob, scene))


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
    in een scene in meters, ook van 5 tot 50 mm); anders de grootste maat binnen 5 tot 500 mm (#1182, Mixamo 1,65 m
    wordt 165 mm). Keuring 9 dec, moet 1: zonder die voorrang werd een STL van 32 mm cm, dus 320 mm.
    0.1.10 (R12, MakeHuman-FBX van een koper, 12 dec): die staat in Blender 17,48 m hoog (rig schaal 0,1); mm maakte er
    17,5 mm van en elk gewricht werd "Too thin". Een mesh aan een rig is een figuur: dan wint de grootste maat (174,8 mm)."""
    eenheden = grootste(ob)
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
    """Extra zin bij "Too thin" als het hele figuur kleiner is dan KLEIN_MM, anders leeg (#1182)."""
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

    @classmethod
    def poll(cls, context):
        return buiten_bereik(context.active_object, context.scene)

    def execute(self, context):
        ob = context.active_object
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
