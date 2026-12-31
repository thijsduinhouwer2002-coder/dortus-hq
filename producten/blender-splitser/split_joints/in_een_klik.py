"""Split to fit: one button that does Make watertight (only when needed), Plan cuts, Split (pins, holes,
numbers) and the check, with the printer and the clearance that are set (the saved one from the fit test
comes in through passingproef). The result is one line in the panel (scene.split_joints.uitslag)."""
import math

import bpy

from . import eigen_snedes, gesloten, snedes
from .eigenschappen import magneten, maat_mm, staven
from .vertaal import t


def _maak_actief(context, ob):
    ob.hide_set(False)
    for o in context.view_layer.objects:
        if o is not None:
            o.select_set(False)
    ob.select_set(True)
    context.view_layer.objects.active = ob


def _doe(op):
    """Runs one of our operators; an ERROR report raises in bpy.ops, that counts as not done."""
    try:
        return op() == {"FINISHED"}
    except RuntimeError as e:
        return str(e).strip()


def kies_model(context):
    """The selected model: the active mesh when it can be split (keuring 24 nov, M1: a second model in the
    scene was ignored), else the model of the cuts (a piece is active after a split)."""
    ob = context.active_object
    if ob is not None and ob.type == "MESH" and "sj_as" not in ob and not ob.get("sj_stuk") \
            and not ob.get("sj_pennen") and not ob.get("sj_passing") and not ob.get("sj_vrij"):
        return ob
    return snedes.model(context)


WATERDICHT_ACHTERVOEGSEL = "_watertight"  # name Make watertight gives the copy (gesloten.py)


def model_tekst(naam, n):
    """Panel line that names the model Split to fit will cut, like Cleave shows "TV_robot · 1,982,604 faces"
    (issue #69: the buyer sees what will be cut before the click)."""
    if naam.endswith(WATERDICHT_ACHTERVOEGSEL):  # keuring #74 K1: the suffix is internal, a buyer reads words
        naam = t("{} (closed)", naam[:-len(WATERDICHT_ACHTERVOEGSEL)])  # short: "(watertight copy)" was cut off at the default width
    return t("{}: {:,} faces", naam, n)


OPNIEUW = {"maat": "The size of the model changed, so your cuts were planned again",
           "bed": "With your cuts the parts would not fit the printer, so the cuts were planned again"}
GEEN_MODEL = "Click your model in the viewport"

# #529 kopersreis deel 3: a text, curve, surface or metaball is not a mesh, so Split to fit stayed grey and the
# panel said "Click your model in the viewport" while the buyer had just clicked it (a name sign, a logo).
OMZETBAAR = {"FONT": "text", "CURVE": "a curve", "SURFACE": "a surface", "META": "a metaball"}


def geen_mesh_tekst(context):
    """Short line that says the active object is not a mesh yet, or None."""
    ob = context.active_object
    if ob is None or ob.type not in OMZETBAAR:
        return None
    return t(f"This is {OMZETBAAR[ob.type]}, not a mesh")


ZWAAR_VLAKKEN = 1_000_000
# Seconds per million faces for Split to fit, from the speed test on the 1M face skull scan (e2e/snelheid.py):
# Manifold (4.5+) 44 s on GitHub (run 45349335526) and 42 s on 2 cores; Exact (4.2) 106 s on GitHub but
# 186 s on 2 cores (24 nov). The slowest measure counts, rounded up, so the panel never promises less.
SEC_PER_MILJOEN = {"MANIFOLD": 45, "EXACT": 190}


def schatting_tekst(n, solver):
    """Panel line for a model of n faces with this solver, or None below ZWAAR_VLAKKEN."""
    if n < ZWAAR_VLAKKEN:
        return None
    sec = SEC_PER_MILJOEN.get(solver, SEC_PER_MILJOEN["EXACT"]) * n / 1e6
    minuten = max(1, math.ceil(sec / 60))
    return t("{:.1f}M faces: Split takes about {} min", n / 1e6, minuten)


# Peak memory per million faces during Split to fit, Exact 9.2 GB at 3M (run 45367520845),
# Manifold 5.0 GB at 2M and 8.0 GB at 3M since Clean cuts (Blender 5.3, 29 dec; before that 4.7 GB at 3M).
# Rounded up. Warn from 8 GB: a laptop with 8 GB runs out.
GB_PER_MILJOEN = {"MANIFOLD": 2.7, "EXACT": 3.1}
GEHEUGEN_GRENS_GB = 8


def geheugen_tekst(n, solver):
    """Second panel line when Split to fit needs GEHEUGEN_GRENS_GB of memory or more, else None (Daan K, 24 nov)."""
    gb = GB_PER_MILJOEN.get(solver, GB_PER_MILJOEN["EXACT"]) * n / 1e6
    if gb < GEHEUGEN_GRENS_GB:
        return None
    return t("Needs about {} GB of memory", math.ceil(gb))


def zwaar_tekst(context):
    """One line for the panel when the selected model has a million faces or more, else None."""
    ob = kies_model(context)
    if ob is None or ob.type != "MESH":
        return None
    from .splitsen import solver_naam
    return schatting_tekst(len(ob.data.polygons), solver_naam())


def geheugen_regel(context):
    """The memory line for the selected model, or None."""
    ob = kies_model(context)
    if ob is None or ob.type != "MESH":
        return None
    from .splitsen import solver_naam
    return geheugen_tekst(len(ob.data.polygons), solver_naam())


def speling_bij_split(scene):
    """Clearance the pieces were cut with; older scenes without it give the clearance that is set."""
    return float(scene.get("sj_speling_bij_split", scene.split_joints.speling_mm))


def speling_anders(scene):
    """True when the clearance was changed after the last Split (for example by picking another material), so
    the panel can say: press Split to fit again (#227)."""
    return abs(speling_bij_split(scene) - scene.split_joints.speling_mm) > 0.0005  # typed 0.1234 is not a change (Daan #229 K1)


def maat_anders(scene, ob):
    """True when the model got another Print size after the last Split (#692), so the panel says: split again."""
    if ob is None or "sj_maat_bij_split" not in scene or scene.get("sj_gesneden_model") != ob.name:
        return False
    nu = maat_mm(ob)  # with the parent's scale, like the field (Daan #693 K1)
    return abs(nu - float(scene["sj_maat_bij_split"])) > max(0.01, nu * 1e-4)  # rounding to 0.001 mm is no change


def kwijt_model(scene):
    """The closed copy the parts were cut from, when making it lost shape (gesloten.kwijt), else None."""
    ob = bpy.data.objects.get(scene.get("sj_gesneden_model") or "")
    return ob if gesloten.kwijt_pct(ob) is not None else None


GEEN_VERBINDING = {"ROD": "No rod fits, try a shorter or thinner one", "MAGNET": "No magnet fits, try a smaller one"}


def uitslag_tekst(scene):
    """(main line, detail line, ok) from the pieces in the scene, or None when there are none."""
    stukken = [o for o in scene.objects if o.get("sj_stuk")]
    if not stukken:
        return None
    inst = scene.split_joints
    n = len(stukken)
    niet = [o for o in stukken if o.get("sj_status") != "groen"]
    pennen = sum(int(o["sj_pennen"]) for o in scene.objects if o.get("sj_pennen"))
    if not niet:
        hoofd = t("{} parts, all fit the bed", n) if n != 1 else t("1 part, it fits the bed")
    else:
        hoofd = t("{} parts, {} need attention", n, len(niet))  # "see step 4" is its own line in the panel (cut off)
    mag = magneten(scene)
    stv = staven(scene)
    if stv:
        detail = t(", ").join(t("{} rods {} mm", n, k) for k, n in sorted(stv.items()))
        detail += t(", {:.2f} mm clearance", speling_bij_split(scene))
    elif mag:
        detail = t(", ").join(t("{} magnets {} mm", n, k) for k, n in sorted(mag.items()))
        detail += t(", {:.2f} mm clearance", speling_bij_split(scene))
    elif inst.verbinder in GEEN_VERBINDING:  # rods or magnets chosen, and none of them fits
        detail = t(GEEN_VERBINDING[inst.verbinder])
    else:
        detail = t("{} pins, {:.2f} mm clearance", pennen, speling_bij_split(scene))
        naven = int(scene.get("sj_naven", 0))
        if naven:
            detail = t("{} pins ({} in inner bosses), {:.2f} mm clearance", pennen, naven, speling_bij_split(scene))
    return hoofd, detail, not niet


def noten_regel(meldingen, meer_open):
    """Line for the result box when Split left notes (glue this joint, ...) and More settings is closed, so the
    buyer knows they are there (keuring winkeltekst K1: the notes hid under the closed More settings)."""
    from .binnenblok import is_info
    n = len([r for r in (meldingen or "").split("\n") if r.strip() and not is_info(r)])
    if n == 0 or meer_open:
        return None
    return t("{} notes: see More settings" if n != 1 else "{} note: see More settings", n)


def stap_tekst(regel):
    """#901: a stored step ("1 hole closed, the model keeps its detail") in the language of Blender;
    English stays exactly as it was."""
    from .paneel import weg_regel
    heel = t(regel)
    if heel != regel:
        return heel
    delen = [weg_regel(d[0].upper() + d[1:]) for d in regel.split(", ")]
    if all(d == r[0].upper() + r[1:] for d, r in zip(delen, regel.split(", "))):
        return regel  # nothing translated: English
    return t(", ").join(delen)


class SPLIT_JOINTS_OT_split_to_fit(bpy.types.Operator):
    bl_idname = "split_joints.split_to_fit"
    bl_label = "Split to fit"
    bl_description = ("Cut the selected model into pieces that fit your printer, with pins, holes and numbers, "
                      "in one click (makes a watertight copy first when the model is open)")
    bl_options = {"REGISTER", "UNDO"}

    @classmethod
    def poll(cls, context):
        return kies_model(context) is not None

    def execute(self, context):
        scene = context.scene
        inst = scene.split_joints
        ob = kies_model(context)
        if ob is None:
            inst.uitslag = "Select the model first"
            self.report({"ERROR"}, inst.uitslag)
            return {"CANCELLED"}
        _maak_actief(context, ob)
        melding = snedes.te_groot_tekst(ob, scene)
        if melding:
            inst.uitslag = "Wrong unit? Type the Print size above\nor use Convert to mm in More settings"  # #692
            self.report({"ERROR"}, melding)
            return {"CANCELLED"}
        stappen = []
        # keuring K5 (oranje-k5-k6): cuts moved by hand on this same model are kept, not planned again
        # #692: after a new Print size the old cuts no longer fit the model, so they are planned again
        # Decided on the own model, before an open model gets its watertight copy (nakeuring 25 dec 2026)
        oordeel = eigen_snedes.oordeel(scene, ob)
        ok, _fout = gesloten.is_gesloten(ob)
        if not ok:
            if _doe(bpy.ops.split_joints.maak_gesloten) is not True:
                inst.uitslag = "The model is open and could not be made watertight. Try a larger voxel size"
                self.report({"ERROR"}, inst.uitslag)
                return {"CANCELLED"}
            stappen.append(scene.get("sj_dicht_weg") or "closed copy made (voxel)")  # #569: which way it went
            ob = context.active_object
        if oordeel == "houd":
            inst.bron = ob.name  # the kept cuts belong to what is split now (the own model or its closed copy)
            stappen.append("kept your moved cuts")
        else:
            if oordeel:
                stappen.append(OPNIEUW[oordeel])
            scene.pop("sj_te_veel", None)
            gelukt = _doe(bpy.ops.split_joints.plan)
            if gelukt is not True:
                te_veel = scene.get("sj_te_veel")
                if te_veel:  # #385: name the size and the way out, not only "No plan"
                    inst.uitslag = te_veel
                    self.report({"ERROR"}, gelukt.replace("Error: ", "") if gelukt else te_veel.replace("\n", ". "))
                else:
                    inst.uitslag = "No plan: check the unit or pick a bigger printer"
                    self.report({"ERROR"}, inst.uitslag)
                return {"CANCELLED"}
        scene["sj_geweigerd"] = ""
        gelukt = _doe(bpy.ops.split_joints.split)
        if gelukt is not True and scene.get("sj_geweigerd") == "leeg" and not ob.name.endswith(WATERDICHT_ACHTERVOEGSEL):
            # #426: nothing came out of a closed model (parts overlap, Exact in 4.2 to 4.4). Like an open model:
            # split a watertight copy with the same cuts (MoldForge staged_build: try the next way yourself).
            _maak_actief(context, ob)
            if _doe(bpy.ops.split_joints.maak_gesloten) is True:
                ob = context.active_object
                inst.bron = ob.name  # the cuts now belong to the copy
                stappen.append("parts of the model overlapped, so Click Cuts split a watertight copy")
                gelukt = _doe(bpy.ops.split_joints.split)
        if gelukt is not True and scene.get("sj_geweigerd") == "leeg":
            inst.uitslag = "No pieces came out: parts of the model overlap\nClick Make watertight (More settings)\nthen Split to fit again"
            self.report({"ERROR"}, "No pieces came out: parts of the model overlap. "
                                   "Click Make watertight (More settings), then Split to fit again")
            return {"CANCELLED"}
        if gelukt is not True:
            inst.uitslag = t("Split did not work: {}", gelukt.replace("Error: ", "") if gelukt else t("see the info log"))
            self.report({"ERROR"}, inst.uitslag)
            return {"CANCELLED"}
        uit = uitslag_tekst(scene)
        if uit is None:
            inst.uitslag = "No pieces came out"
            self.report({"ERROR"}, inst.uitslag)
            return {"CANCELLED"}
        hoofd, detail, goed = uit
        inst.uitslag = ""  # the panel shows the live result of the pieces
        scene["sj_klik_stappen"] = ", ".join(stappen)
        overlap = [s for s in stappen if s.startswith("parts of the model overlapped")]
        dicht = [s for s in stappen if s.endswith(("keeps its detail", "(voxel)"))]  # #569: which way it went
        opnieuw = OPNIEUW.get(oordeel)
        gezegd = [opnieuw] if opnieuw else overlap or dicht
        if opnieuw:  # also in the notes, the report line is gone after a moment
            inst.meldingen = "\n".join(r for r in (t(opnieuw), inst.meldingen) if r)
        voor = t("{}. ", stap_tekst(gezegd[0][0].upper() + gezegd[0][1:])) if gezegd else ""  # MoldForge: say what you changed
        model = kwijt_model(scene)
        if model is not None:  # first in the line: this is what the buyer must see before printing
            voor = t("{}. ", gesloten.kwijt_zin(model))
            goed = False
        self.report({"INFO"} if goed else {"WARNING"}, t("{}{}. {}", voor, hoofd, detail))
        return {"FINISHED"}


KLASSEN = (SPLIT_JOINTS_OT_split_to_fit,)
