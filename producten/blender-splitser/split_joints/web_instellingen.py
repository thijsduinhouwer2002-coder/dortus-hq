"""Load web tool settings (dortus-hq#1094): the free split tool on dortus.com/tools/split/ puts a small
click_cuts_settings.json in its zip (printer, bed, margin, print size, clearance, pin size, parts).
This operator reads that file, or the zip itself, and fills the fields of Split to fit.

`lees` and `uit_zip` need no bpy, so test_logica.py can test them with plain Python."""
import json
import os
import zipfile

from . import printers

NAAM = "click_cuts_settings.json"


def _getal(d, sleutel, laag, hoog):
    w = d.get(sleutel)
    if isinstance(w, bool) or not isinstance(w, (int, float)):
        return None
    w = float(w)
    return w if laag <= w <= hoog else None


def lees(tekst):
    """Settings from the JSON text, checked. Returns a dict with only the fields that are valid
    (printer, bed, marge, maat, speling, pen, pen_lengte, delen), or raises ValueError with a line for the user."""
    try:
        d = json.loads(tekst)
    except (ValueError, TypeError):
        raise ValueError("This is not a web tool settings file")
    if not isinstance(d, dict) or d.get("format") != "click_cuts_settings":
        raise ValueError("This is not a web tool settings file")
    uit = {}
    bed = d.get("bed_mm")
    if isinstance(bed, list) and len(bed) == 3 and all(isinstance(v, (int, float)) and 20 <= v <= 2000 for v in bed):
        uit["bed"] = tuple(float(v) for v in bed)
    sleutel = d.get("printer")
    if isinstance(sleutel, str) and any(k == sleutel for k, _n, _m in printers.PRINTERS):
        uit["printer"] = sleutel
    elif "bed" in uit:
        uit["printer"] = printers.EIGEN
    for veld, sleutel, laag, hoog in (("marge", "margin_mm", 0, 30), ("maat", "size_mm", 0.1, 100000),
                                      ("speling", "clearance_mm", 0, 1), ("pen", "pin_mm", 2, 20),
                                      ("pen_lengte", "pin_length_mm", 4, 60)):
        w = _getal(d, sleutel, laag, hoog)
        if w is not None:
            uit[veld] = w
    delen = d.get("parts")
    if isinstance(delen, int) and not isinstance(delen, bool) and 0 < delen <= 1000:
        uit["delen"] = delen
    if "printer" not in uit and "speling" not in uit:
        raise ValueError("This settings file has no printer or clearance in it")
    return uit


def uit_bestand(pad):
    """JSON text from a .json file or from the click_cuts_settings.json inside a zip of the web tool."""
    if not os.path.isfile(pad):
        raise ValueError("File not found")
    if zipfile.is_zipfile(pad):
        with zipfile.ZipFile(pad) as z:
            namen = [n for n in z.namelist() if os.path.basename(n) == NAAM]
            if not namen:
                raise ValueError("No click_cuts_settings.json in this zip. Split again on dortus.com/tools/split/")
            return z.read(namen[0]).decode("utf-8", "replace")
    if os.path.getsize(pad) > 100000:
        raise ValueError("This is not a web tool settings file")
    with open(pad, encoding="utf-8", errors="replace") as f:
        return f.read()


def pas_toe(context, inst):
    """Fill the scene settings and the print size of the model. Returns the line for the report."""
    import bpy  # noqa: F401
    from . import in_een_klik
    from .vertaal import t
    scene = context.scene
    s = scene.split_joints
    if "printer" in inst:
        if inst["printer"] == printers.EIGEN:
            s.eigen_x, s.eigen_y, s.eigen_z = inst["bed"]
        s.printer = inst["printer"]  # first the printer: its update brings back a saved clearance
    if "marge" in inst:
        s.marge_mm = inst["marge"]
    s.verbinder = "PIN"
    if "pen" in inst:
        s.pen_mm = inst["pen"]
    if "pen_lengte" in inst:
        s.pen_lengte_mm = inst["pen_lengte"]
    if "speling" in inst:
        s.speling_mm = inst["speling"]  # after the printer, so the web tool clearance wins
    delen = inst.get("delen")
    if delen:
        scene["sj_web_delen"] = delen
    elif "sj_web_delen" in scene:
        del scene["sj_web_delen"]
    model = in_een_klik.kies_model(context)
    maat = ""
    if "maat" in inst and model is not None and model.type == "MESH":
        model.sj_maat_mm = inst["maat"]
        maat = t(", {} at {:.0f} mm", model.name, inst["maat"])
    naam = next((n for k, n, _m in printers.PRINTERS if k == s.printer), t("Custom size"))
    return t("Loaded: {}, {:.2f} mm clearance", naam, s.speling_mm) + maat


try:
    import bpy
    from bpy.props import StringProperty
    from bpy_extras.io_utils import ImportHelper

    class SJ_OT_laad_web(bpy.types.Operator, ImportHelper):
        bl_idname = "split_joints.laad_web"
        bl_label = "Load web tool settings"
        bl_description = ("Pick the zip (or click_cuts_settings.json) from the free split tool on dortus.com. "
                          "Fills in your printer, print size and clearance, so Split to fit starts where the web tool stopped")
        bl_options = {"REGISTER", "UNDO"}

        filename_ext = ".zip"
        filter_glob: StringProperty(default="*.zip;*.json", options={"HIDDEN"})

        def execute(self, context):
            try:
                inst = lees(uit_bestand(self.filepath))
            except (ValueError, OSError, zipfile.BadZipFile) as e:
                from .vertaal import t
                self.report({"ERROR"}, t(str(e)))
                return {"CANCELLED"}
            regel = pas_toe(context, inst)
            context.scene.split_joints.uitslag = ""  # an old red line no longer applies
            context.scene["sj_web_geladen"] = True
            self.report({"INFO"}, regel)
            return {"FINISHED"}

    KLASSEN = (SJ_OT_laad_web,)
except ImportError:  # plain Python in test_logica.py
    KLASSEN = ()
