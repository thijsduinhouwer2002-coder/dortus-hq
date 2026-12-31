"""Settings of Click Cuts, stored per scene (scene.split_joints)."""
import bpy
from bpy.props import BoolProperty, EnumProperty, FloatProperty, PointerProperty, StringProperty

from . import passing, printers, verbinders


def _speling(inst, context):
    from . import passingproef
    passingproef.speling_gezet(inst.id_data)


def _onthouden(inst, context):
    from . import passingproef
    passingproef.pas_toe(context)


def _materiaal(inst, context):
    from . import passingproef
    passingproef.pas_toe(context, start=True)


def _uit_elkaar(inst, context):
    from . import uit_elkaar
    uit_elkaar.zet(context.scene)


def _kleur(inst, context):
    from . import kleuren
    kleuren.zet(inst.id_data)


def _volg(inst, context):
    from . import vrije_snede
    vrije_snede.ververs(context)


class SplitJointsInstellingen(bpy.types.PropertyGroup):
    printer: EnumProperty(name="Printer", description="Your printer. Split to fit cuts the model to fit its build volume",
                          items=printers.items(), default="A1", update=_onthouden)
    materiaal: EnumProperty(
        name="Material", description="Your filament or resin. Each material starts at its own clearance "
        "(Resin 0.10, PLA 0.20, PETG and ABS 0.25, TPU 0.30 mm) until you save a fit test. "
        "The clearance that fits is remembered per printer and material",
        items=passing.MATERIALEN, default="PLA", update=_materiaal)
    eigen_x: FloatProperty(name="X (mm)", description="Build width of your printer in millimeters",
                           default=200.0, min=20.0, max=2000.0, precision=0)
    eigen_y: FloatProperty(name="Y (mm)", description="Build depth of your printer in millimeters",
                           default=200.0, min=20.0, max=2000.0, precision=0)
    eigen_z: FloatProperty(name="Z (mm)", description="Build height of your printer in millimeters",
                           default=200.0, min=20.0, max=2000.0, precision=0)
    marge_mm: FloatProperty(
        name="Margin (mm)", description="Keep this much room free on every side of the bed",
        default=2.0, min=0.0, max=30.0, precision=1)
    schone_snedes: BoolProperty(
        name="Clean cuts", description="Move the planned cuts to a better spot where the bed leaves room: "
        "narrow places, short seams and as few loose chunks as possible. Off: cuts at equal distances", default=True)
    hele_delen: BoolProperty(
        name="One solid part per number", description="A cut can leave loose chunks, like the tip of an ear. On: such "
        "a chunk stays on its neighbor when they fit the bed together, or becomes a part with its own number and "
        "pins. Off: loose chunks in one cell share one number", default=True)
    volg: BoolProperty(
        name="Follow the shape", description="For Draw cut and Free cut. Off: the cut is flat. On: the seam looks for the "
        "grooves of the model near the cut, like the edge of a belt or a collar, so it shows less. One body part at a time",
        default=False, update=_volg)
    volg_mm: FloatProperty(
        name="Reach (mm)", description="How far the seam may go from the cut plane, to both sides. More reach finds grooves "
        "farther away, but the cut face gets steeper", default=8.0, min=2.0, max=40.0, step=100, precision=1, update=_volg)
    verbinder: EnumProperty(
        name="Joint", description="What holds the pieces together",
        items=(("PIN", "Pins", "Printed pins in holes on both sides of every cut. A face with room for one pin gets a D-pin (one flat side), so the part cannot spin around the pin"),
               ("MAGNET", "Magnets", "A hole for a disc magnet on both sides of every cut. Magnets are not included"),
               ("ROD", "Rods", "A hole on both sides of every cut for a rod you buy: metal rod, wooden dowel or carbon tube. Stronger than a printed pin for long props. Rods are not included")),
        default="PIN")
    magneet: EnumProperty(
        name="Magnet (mm)", description="Diameter x thickness of your disc magnets. The hole gets the clearance "
        "on the diameter and 0.3 mm extra depth for glue",
        items=[(k, f"{k} mm", f"Disc magnet {d:g} mm across, {t:g} mm thick") for k, d, t in verbinders.MAGNETEN],
        default="6x2")
    staaf_mm: FloatProperty(
        name="Rod diameter (mm)", description="Diameter of your rod or dowel. The hole gets the clearance on the "
        "diameter", default=6.0, min=2.0, max=20.0, step=50, precision=1)
    staaf_lengte_mm: FloatProperty(
        name="Rod length (mm)", description="Length of each rod. Each hole is half this deep plus 0.3 mm for glue",
        default=40.0, min=6.0, max=300.0, step=100, precision=0)
    pen_mm: FloatProperty(
        name="Pin diameter (mm)", description="Diameter of the pins. Holes get the clearance on top",
        default=5.0, min=2.0, max=20.0, step=50, precision=1)
    pen_auto: BoolProperty(
        name="Smaller pins on small faces", description="Use a smaller pin (down to 3 mm) where the default "
        "does not fit", default=True)
    naven: BoolProperty(
        name="Thin walls: add inner bosses", description="Where a wall is too thin for a pin (a helmet or armor "
        "shell of 2 or 3 mm), add a small boss on the inside of the wall at the cut, with the pin hole in it. "
        "Pins only, not magnets or rods. The outside stays as it is", default=True)
    pen_lengte_mm: FloatProperty(
        name="Pin length (mm)", description="Total length of a pin. Each hole is half this deep plus 0.3 mm",
        default=12.0, min=4.0, max=60.0, step=50, precision=1)
    speling_mm: FloatProperty(
        name="Clearance (mm)", description="Gap between pin and hole on every side, in millimeters. "
        "Magnet holes get this gap on the diameter (half on each side)",
        default=0.2, min=0.0, max=1.0, step=1, precision=2, update=_speling)
    wand_mm: FloatProperty(
        name="Min. wall (mm)", description="Keep at least this much material around every hole",
        default=1.2, min=0.4, max=10.0, step=10, precision=1)
    labels: BoolProperty(
        name="Engrave numbers", description="Engrave the piece number and its neighbor on every cut face, "
        "for example 3-5 on piece 3 where it meets piece 5", default=True)
    label_diepte_mm: FloatProperty(
        name="Depth (mm)", description="How deep the numbers go into the cut face",
        default=0.6, min=0.2, max=3.0, step=10, precision=1)
    voxel_mm: FloatProperty(
        name="Voxel (mm)", description="Voxel size for Make watertight in millimeters",
        default=1.0, min=0.05, max=10.0, step=10, precision=2)
    formaat: EnumProperty(
        name="Format", items=(("STL", "STL", "One binary STL file per piece, in millimeters"),
                              ("3MF", "3MF", "3MF in millimeters: one file with every piece laid out on beds, "
                                                       "or one file per piece")),
        default="STL")
    een_bestand: BoolProperty(
        name="One file, laid out on beds", description="Write one 3MF with every piece and pin plate laid out on "
        "the bed of your printer, with a next bed beside it when they do not all fit. Off: one 3MF per piece",
        default=True)
    leesmij: BoolProperty(
        name="Write README.txt", description="Write a README.txt next to the parts: which file is which part, "
        "glue order, pins or magnets, clearance and printer. Handy when you share or sell the parts",
        default=True)
    exportmap: StringProperty(
        name="Folder", description="Folder for the exported files. Empty: click_cuts folder next to the .blend",
        default="", subtype="DIR_PATH")
    plat: BoolProperty(
        name="Lay parts flat", description="Turn every piece so a cut face lies on the bed, only if it still fits "
        "the printer. Otherwise the piece keeps its own way up. Pins and fit test stay as they are", default=True)
    uit_elkaar: BoolProperty(
        name="Exploded view", description="Show the pieces a little apart, only in the viewport. "
        "The export uses the real position", default=True, update=_uit_elkaar)
    kleur: EnumProperty(
        name="Colors", items=(("PIECE", "Per piece", "Every piece its own color, neighbors never the same. Pins in gold. "
                               "Replaces materials on the pieces"),
                              ("CHECK", "Check", "Green fits, orange thin wall, red needs attention")),
        default="PIECE", update=_kleur)
    bron: StringProperty(name="Model", description="The model the cuts belong to", default="")
    uitslag: StringProperty(default="")  # error line of Split to fit; empty: the panel shows the pieces
    meer: BoolProperty(name="More settings", description="Printer margin, cuts, pins, fit test, check and export",
                       default=False)
    meldingen: StringProperty(default="")  # one message per line, from the last split


KLASSEN = (SplitJointsInstellingen,)


def _plek_scene(ob):
    scenes = ob.users_scene
    return scenes[0] if scenes else bpy.context.scene


def _plek_get(ob):
    """Position of a cut plane along its axis in mm (panel shows it rounded to 0.1 mm)."""
    if "sj_as" not in ob:
        return 0.0
    return ob.location[int(ob["sj_as"])] / eenheid_per_mm(_plek_scene(ob))


def _plek_set(ob, waarde):
    if "sj_as" in ob:
        ob.location[int(ob["sj_as"])] = waarde * eenheid_per_mm(_plek_scene(ob))


def _maat_get(ob):
    """Longest side of the model in mm, as it will be printed (#692, BedSplit step 2 in the lat). From the bound box
    and the scale itself, not ob.dimensions: that one only follows a new scale after the next update, so dragging
    the field would count the old size twice."""
    hoeken = [tuple(h) for h in ob.bound_box]
    schaal = [abs(ob.scale[i] * ob.delta_scale[i]) for i in range(3)]
    if ob.parent is not None:
        ouder = ob.parent.matrix_world.to_scale()
        schaal = [schaal[i] * abs(ouder[i]) for i in range(3)]
    lengtes = [(max(h[i] for h in hoeken) - min(h[i] for h in hoeken)) * schaal[i] for i in range(3)]
    return max(lengtes) / eenheid_per_mm(_plek_scene(ob))


maat_mm = _maat_get  # the same measure for the panel line "Size changed" (Daan #693 K1)


def _maat_set(ob, waarde):
    """Scale the model evenly so its longest side is waarde mm. Object scale, not applied: Split to fit cuts a
    scaled model the same as any other (1.1.8, #529), and Ctrl+Z gives the old size back."""
    nu = _maat_get(ob)
    if nu <= 0.0 or waarde <= 0.0:
        return
    ob.scale = ob.scale * (waarde / nu)
    inst = _plek_scene(ob).split_joints
    if inst.uitslag.startswith("Wrong unit"):
        inst.uitslag = ""  # the red line of Split to fit is solved, like Convert to mm does (keuring C5)


def koppel():
    bpy.types.Scene.split_joints = PointerProperty(type=SplitJointsInstellingen)
    bpy.types.Object.sj_plek_mm = FloatProperty(
        name="Position", description="Where the cut lies along its axis, in mm (drag or type, G also works)",
        get=_plek_get, set=_plek_set, precision=1, step=10)
    bpy.types.Object.sj_maat_mm = FloatProperty(
        name="Print size", description="Longest side of the model in mm. Type the size you want to print, "
        "the model scales evenly to it. Then press Split to fit",
        get=_maat_get, set=_maat_set, min=0.1, max=1.0e9, soft_min=1.0, soft_max=100000.0, precision=0, step=100)


def ontkoppel():
    del bpy.types.Object.sj_maat_mm
    del bpy.types.Object.sj_plek_mm
    del bpy.types.Scene.split_joints


def verbind_opties(inst):
    """Options for verbind_3d.plan_alles from the settings: pins or magnets."""
    if inst.verbinder == "MAGNET":
        return verbinders.magneet_opties(inst.magneet, inst.speling_mm, inst.wand_mm)
    if inst.verbinder == "ROD":
        return verbinders.staaf_opties(inst.staaf_mm, inst.staaf_lengte_mm, inst.speling_mm, inst.wand_mm)
    return {"pen_d": inst.pen_mm, "speling": inst.speling_mm, "wand": inst.wand_mm, "auto": inst.pen_auto,
            "min_d": 3.0, "pen_lengte": inst.pen_lengte_mm, "naven": inst.naven}


def magneten(scene):
    """{size key: count} of the magnet holes in the pieces of the scene (one magnet per hole)."""
    import json
    tel = {}
    for o in scene.objects:
        if o.get("sj_stuk"):
            for g in json.loads(o.get("sj_gaten", "[]")):
                if g.get("soort") == "magneet":
                    tel[g["magneet"]] = tel.get(g["magneet"], 0) + 1
    return tel


def staven(scene):
    """{size key "6x40": count} of the rods in the pieces of the scene (one rod per pair of holes)."""
    import json
    tel = {}
    for o in scene.objects:
        if o.get("sj_stuk"):
            for g in json.loads(o.get("sj_gaten", "[]")):
                if g.get("soort") == "staaf":
                    tel[g["staaf"]] = tel.get(g["staaf"], 0) + 1
    return {k: n // 2 for k, n in tel.items()}


def eenheid_per_mm(scene):
    """Blender units per millimeter, from the unit scale of the scene."""
    return 1.0 / (scene.unit_settings.scale_length * 1000.0)


def bed(scene):
    """Usable build volume (x, y, z) in mm: preset or custom, minus the margin."""
    inst = scene.split_joints
    m = printers.maat(inst.printer, (inst.eigen_x, inst.eigen_y, inst.eigen_z))
    return printers.bruikbaar(m, inst.marge_mm)
