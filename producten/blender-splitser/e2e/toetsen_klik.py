"""Split to fit (in_een_klik.py) and the rounded cut position (sj_plek_mm), called from test_kern.py; also alone:
blender -b --factory-startup --python e2e/toetsen_klik.py -- <zip>

Measured on the meshes, not on what the add-on says:
- one click on a bare box 500 x 150 x 120 mm gives the same pieces (count, size, volume within 0.5 mm3, holes
  per piece) and the same pins as Plan cuts plus Split by hand; the result line says "3 parts, all fit the bed";
- a second click with a piece active splits the same model again (no double pieces);
- another printer (A1, 256 mm) gives the count of a plan for that printer;
- a second model, selected, is split instead of the first one (keuring 24 nov, M1), and the first one is
  visible again (K5);
- the line "Cuts changed" shows only after a cut moved, and is gone after Split (K6); Split to fit then
  keeps the moved cut (K5), and after an open model the own model comes back, not the voxel copy (K2);
- an open Suzanne (not watertight) gets a watertight copy first, then all pieces are watertight and fit;
- a closed model with overlapping parts (Suzanne, Solidify 0.06, 420 mm) gives pieces in 4.2 and 5.3: in 4.2 the
  first split gives nothing (Exact), so Split to fit splits a watertight copy; a split that gives nothing names
  the reason and Make watertight, never "0 pieces, all fit" (#426);
- Export with a red piece (one cut too few, so it does not fit the bed) still writes every file and names the
  piece and the reason; all green gives no warning (#440);
- a model in mm in a meter scene is refused at once with a line that says what to do;
- sj_plek_mm reads and writes the cut position in mm (mm scene and meter scene)."""
import math
import os
import sys
import time
import traceback

import bpy
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import modellen  # noqa: E402
from hulp import SCHAAL, dicht, fouten, gaten, log, maat, past, pen_objecten, stap, stukken  # noqa: E402

A1MINI = (176.0, 176.0, 178.0)  # usable bed of the A1 mini after the 2 mm margin


def beschrijf():
    """Pieces as measured: sorted (size rounded to 0.1 mm, volume rounded, holes), and pins in total."""
    uit = []
    for o in sorted(stukken(), key=lambda o: o["sj_stuk"]):
        m = [round(x, 1) for x in maat(o)]
        uit.append((int(o["sj_stuk"]), m, round(float(o.get("sj_volume_mm3", 0.0))), len(gaten(o))))
    pins = sum(int(p["sj_pennen"]) for p in pen_objecten())
    return uit, pins


def doos_scene(printer="A1MINI"):
    s = modellen.mm_scene()
    s.split_joints.printer = printer
    s.split_joints.speling_mm = 0.2
    ob = modellen.doos(500.0, 150.0, 120.0)
    modellen.actief(ob)
    return s, ob


def alles(uitmap=None):
    inst = bpy.context.scene.split_joints
    stap("klik: operator split_joints.split_to_fit bestaat", "split_to_fit" in dir(bpy.ops.split_joints))

    # heavy model line (speed test 24 nov): none for a light model, a line from the threshold on
    import importlib
    klik = importlib.import_module("bl_ext.user_default.click_cuts.in_een_klik")
    s, ob = doos_scene()
    stap("klik: geen zwaar-regel bij een lichte doos", klik.zwaar_tekst(bpy.context) is None)
    oud = klik.ZWAAR_VLAKKEN
    klik.ZWAAR_VLAKKEN = 6
    t = klik.zwaar_tekst(bpy.context)
    klik.ZWAAR_VLAKKEN = oud
    stap("klik: zwaar-regel vanaf de grens", bool(t) and "faces" in t and " min" in t, repr(t))
    klik.ZWAAR_VLAKKEN = oud
    # notes under the closed More settings get a line in the result box (keuring winkeltekst K1)
    stap("klik: noten-regel bij dicht vak", klik.noten_regel("a: Glue this joint\nb: Glue this joint", False)
         == "2 notes: see More settings", repr(klik.noten_regel("a\nb", False)))
    stap("klik: geen noten-regel als het vak open is of zonder noten", klik.noten_regel("a", True) is None
         and klik.noten_regel("", False) is None and klik.noten_regel("x", False) == "1 note: see More settings")
    # two parts that touch exactly on a line (4 faces on one edge, Exact in 4.2 on the 1M skull, ontwerp 14b):
    # the repair gives each part its own edge, the volume stays the same
    import bmesh
    spl = importlib.import_module("bl_ext.user_default.click_cuts.splitsen")
    ges = importlib.import_module("bl_ext.user_default.click_cuts.gesloten")
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=2.0)
    r2 = bmesh.ops.create_cube(bm, size=2.0)
    bmesh.ops.translate(bm, verts=r2["verts"], vec=(2.0, 2.0, 0.0))
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    me4 = bpy.data.meshes.new("sj_toets_vier")
    bm.to_mesh(me4)
    voor = (ges.foute_randen(me4), ges.volume(me4))
    gesplitst = spl.splits_vierkant(bm)
    bm.to_mesh(me4)
    bm.free()
    stap("klik: rand met 4 vlakken wordt 2 randen met 2 vlakken", voor[0] == 1 and gesplitst == 2
         and ges.foute_randen(me4) == 0 and abs(ges.volume(me4) - voor[1]) < 1e-6,
         repr((voor, gesplitst, ges.foute_randen(me4), ges.volume(me4))))
    bpy.data.meshes.remove(me4)
    # the estimate follows the measured times (run 45349335526 and 2 cores here): never less than measured, per solver
    for n, solver, verwacht in ((999_999, "MANIFOLD", None), (1_000_000, "MANIFOLD", "1.0M faces: Split takes about 1 min"),
                                (3_040_000, "MANIFOLD", "3.0M faces: Split takes about 3 min"),
                                (1_010_000, "EXACT", "1.0M faces: Split takes about 4 min"),
                                (3_040_000, "EXACT", "3.0M faces: Split takes about 10 min")):
        t = klik.schatting_tekst(n, solver)
        stap(f"klik: schatting {n} {solver}", t == verwacht, repr(t))
    # issue #69: the panel names the model before the click, like Cleave ("TV_robot · 1,982,604 faces")
    t = klik.model_tekst("Suzanne", 1982604)
    stap("klik: modelregel", t == "Suzanne: 1,982,604 faces", repr(t))
    t = klik.model_tekst("Suzanne_watertight", 34934)
    stap("klik: modelregel na watertight", t == "Suzanne (closed): 34,934 faces", repr(t))
    stap("klik: regel zonder model", klik.GEEN_MODEL == "Click your model in the viewport", repr(klik.GEEN_MODEL))
    # memory line: Exact 3M peaked at 9.2 GB (run 45367520845), Manifold 3M 8.0 GB (29 dec, 1.1.24; was 4.7); warn from 8 GB
    for n, solver, verwacht in ((3_040_000, "EXACT", "Needs about 10 GB of memory"), (2_000_000, "EXACT", None),
                                (3_040_000, "MANIFOLD", "Needs about 9 GB of memory"), (2_000_000, "MANIFOLD", None)):
        t = klik.geheugen_tekst(n, solver)
        stap(f"klik: geheugen {n} {solver}", t == verwacht, repr(t))

    # by hand: Plan cuts + Split
    s, ob = doos_scene()
    r1 = bpy.ops.split_joints.plan()
    snede = next(o for o in s.objects if "sj_as" in o)
    a = int(snede["sj_as"])
    stap("klik: plek in mm gelijk aan de plek", abs(snede.sj_plek_mm - snede.location[a]) < 1e-4,
         f"{snede.sj_plek_mm:.4f} {snede.location[a]:.4f}")
    r2 = bpy.ops.split_joints.split()
    hand, hand_pins = beschrijf()
    log(f"klik: met de hand {r1} {r2} {hand} pennen {hand_pins}")

    # one click
    s, ob = doos_scene()
    t0 = time.time()
    r = bpy.ops.split_joints.split_to_fit()
    duur = time.time() - t0
    klik, klik_pins = beschrijf()
    log(f"klik: een klik {r} in {duur:.1f} s {klik} pennen {klik_pins}")
    stap("klik: een klik lukt", r == {"FINISHED"}, f"{r}")
    stap("klik: zelfde stukken als Plan plus Split", len(hand) == 3 and [(n, m, g) for n, m, _v, g in klik] ==
         [(n, m, g) for n, m, _v, g in hand] and all(abs(x[2] - y[2]) <= 1 for x, y in zip(klik, hand)),
         f"{len(klik)} tegen {len(hand)}")
    stap("klik: zelfde pennen", klik_pins == hand_pins and klik_pins > 0, f"{klik_pins} tegen {hand_pins}")
    stap("klik: elk stuk past en is dicht", all(past(maat(o), A1MINI) and dicht(o)[0] for o in stukken()))
    from importlib import import_module
    basis = next(m.module for m in bpy.context.preferences.addons if m.module.endswith("click_cuts"))
    klikmod = import_module(basis + ".in_een_klik")
    uit = klikmod.uitslag_tekst(s)
    stap("klik: uitslag in een regel", uit is not None and uit[0] == "3 parts, all fit the bed" and inst.uitslag == "",
         f"{uit}")
    stap("klik: uitslag noemt pennen en speling", uit is not None and uit[1] == f"{klik_pins} pins, 0.20 mm clearance",
         f"{uit}")

    # #227: another material changes the clearance; the result box keeps naming what was cut and says so
    if "sj_speling_eigen" in s:
        del s["sj_speling_eigen"]  # like a buyer who never typed a clearance
    s.split_joints.materiaal = "RESIN"
    uit = klikmod.uitslag_tekst(s)
    stap("klik: na ander materiaal noemt de uitslag nog de gesneden 0,20", uit is not None and
         uit[1] == f"{klik_pins} pins, 0.20 mm clearance" and abs(s.split_joints.speling_mm - 0.1) < 1e-6,
         f"{uit} speling {s.split_joints.speling_mm:.2f}")
    stap("klik: speling anders gemeld", klikmod.speling_anders(s))
    s.split_joints.materiaal = "PLA"
    s.split_joints.speling_mm = 0.2  # (A1 mini + PLA has a saved 0.25 from the fit test toets)
    stap("klik: terug op 0,20 niets gemeld", not klikmod.speling_anders(s), f"{s.split_joints.speling_mm:.2f}")
    # Daan #229 K1: cut at a typed 0.1234 (stored rounded 0.123) is not a change
    bewaard_bij_split = s.get("sj_speling_bij_split")
    s["sj_speling_bij_split"] = round(0.1234, 3)
    s.split_joints.speling_mm = 0.1234
    stap("klik: getypte 0,1234 na split niet als wijziging gemeld", not klikmod.speling_anders(s),
         f"{s.split_joints.speling_mm} tegen {s['sj_speling_bij_split']}")
    s["sj_speling_bij_split"] = bewaard_bij_split
    s.split_joints.speling_mm = 0.2
    if "sj_speling_eigen" in s:
        del s["sj_speling_eigen"]

    # second click with a piece active: same model again, no double pieces
    modellen.actief(stukken()[0])
    r = bpy.ops.split_joints.split_to_fit()
    stap("klik: tweede klik met een stuk actief", r == {"FINISHED"} and len(stukken()) == 3, f"{r} {len(stukken())}")

    # another printer
    s.split_joints.printer = "A1"
    r = bpy.ops.split_joints.split_to_fit()
    n_plan = int(s["sj_plan"]["stukken"])
    stap("klik: andere printer volgt het plan", r == {"FINISHED"} and len(stukken()) == n_plan and n_plan == 2 and
         all(past(maat(o), (252.0, 252.0, 254.0)) for o in stukken()), f"{len(stukken())} plan {n_plan}")

    # a second model in the same scene, selected: that one is split (keuring 24 nov, M1)
    tweede = modellen.doos(400.0, 120.0, 100.0, naam="Second")
    tweede.location.x = 700.0
    modellen.actief(tweede)
    r = bpy.ops.split_joints.split_to_fit()
    n_plan = int(s["sj_plan"]["stukken"])
    xs = [o.matrix_world.translation.x for o in stukken()]
    stap("klik: tweede model gekozen wordt gesneden", r == {"FINISHED"} and s.split_joints.bron == "Second" and
         len(stukken()) == n_plan == 2 and all(past(maat(o), (252.0, 252.0, 254.0)) for o in stukken()),
         f"{r} bron {s.split_joints.bron} {len(stukken())} plan {n_plan}")
    stap("klik: tweede model, eerste doos blijft bestaan", bpy.data.objects.get("Box") is not None and
         max(maat(o)[0] for o in stukken()) <= 252.0, f"{xs}")
    doos = bpy.data.objects.get("Box")
    stap("klik: tweede model, eerste doos weer zichtbaar (K5)", doos is not None and doos.visible_get() and
         not bpy.data.objects["Second"].visible_get(), f"Box {doos.visible_get() if doos else None}")

    # the hint "Cuts changed" only after a moved cut (K6), gone again after Split
    sn = next(m for n, m in sys.modules.items() if n.endswith("click_cuts.snedes"))
    stap("klik: na de klik geen regel 'Cuts changed' (K6)", not sn.verschoven(s), s.get("sj_snedes_bij_split"))
    snede = sn.snede_objecten(s)[0]
    snede.sj_plek_mm = snede.sj_plek_mm + 5.0
    stap("klik: snede verschoven geeft de regel (K6)", sn.verschoven(s), s.get("sj_snedes_bij_split"))
    modellen.actief(bpy.data.objects["Second"])
    r = bpy.ops.split_joints.split()
    stap("klik: na Split weer geen regel (K6)", r == {"FINISHED"} and not sn.verschoven(s), f"{r}")
    # Split to fit after a moved cut keeps the cut (keuring oranje-k5-k6, K5)
    snede = sn.snede_objecten(s)[0]
    plek = snede.sj_plek_mm + 4.0
    snede.sj_plek_mm = plek
    snede.select_set(True)
    bpy.context.view_layer.objects.active = snede  # the cut plane is active, as after moving it by hand
    r = bpy.ops.split_joints.split_to_fit()
    snede = sn.snede_objecten(s)[0]
    stap("klik: Split to fit houdt een verschoven snede (K5)", r == {"FINISHED"} and abs(snede.sj_plek_mm - plek) < 0.05
         and "kept your moved cuts" in s.get("sj_klik_stappen", "") and not sn.verschoven(s),
         f"{r} plek {snede.sj_plek_mm:.1f} verwacht {plek:.1f} '{s.get('sj_klik_stappen')}'")

    # open model: watertight copy first
    s = modellen.mm_scene()
    s.split_joints.printer = "A1MINI"
    s.split_joints.voxel_mm = 1.5
    ob = modellen.suzanne_open(250.0)
    modellen.actief(ob)
    r = bpy.ops.split_joints.split_to_fit()
    st = stukken()
    kopie = bpy.data.objects.get(s.split_joints.bron)
    n_kopie = len(kopie.data.polygons) if kopie else -1
    print(f"[sj-e2e] open Suzanne: {s.get('sj_klik_stappen')}, kopie {n_kopie} vlakken", flush=True)
    stap("klik: open model krijgt eerst een dichte kopie", r == {"FINISHED"} and s.split_joints.bron.endswith("_watertight"),
         f"{r} {s.get('sj_klik_stappen')} {s.split_joints.bron}")
    # #569: only the holes are closed (Fill Mesh), no voxel: Suzanne keeps her 500 faces plus the filled holes
    stap("klik: open Suzanne dicht zonder voxel, minder dan 1.000 vlakken (#569)", 0 < n_kopie < 1000
         and "4 holes closed, the model keeps its detail" in s.get("sj_klik_stappen", "")
         and kopie.get("sj_dicht_weg", "").startswith("4 holes closed"), f"{n_kopie} vlakken, '{s.get('sj_klik_stappen')}'")
    stap("klik: open model, stukken dicht en passend", len(st) > 1 and
         all(dicht(o)[0] and past(maat(o), A1MINI) for o in st), f"{len(st)} stukken")
    # then a second model: the own open model comes back, the voxel copy stays hidden (keuring K2)
    naam_open, kopie = ob.name, bpy.data.objects.get(s.split_joints.bron)
    tweede = modellen.doos(200.0, 120.0, 100.0, naam="Second box")
    modellen.actief(tweede)
    r = bpy.ops.split_joints.split_to_fit()
    eigen = bpy.data.objects.get(naam_open)
    stap("klik: na open model komt het eigen model terug, niet de kopie (K2)", r == {"FINISHED"} and eigen is not None
         and eigen.visible_get() and kopie is not None and not kopie.visible_get(),
         f"{r} eigen {eigen.visible_get() if eigen else None} kopie {kopie.visible_get() if kopie else None}")

    # #569: a broken mesh (a hole plus an edge with 3 faces) cannot be filled: the voxel copy as before, in plain words
    s = modellen.mm_scene()
    s.split_joints.printer = "A1MINI"
    s.split_joints.voxel_mm = 1.5
    ob = modellen.doos_kapot(240.0, 120.0, 100.0)
    modellen.actief(ob)
    r = bpy.ops.split_joints.split_to_fit()
    st = stukken()
    stap("klik: kapotte mesh valt terug op de voxel (#569)", r == {"FINISHED"}
         and "closed copy made (voxel)" in s.get("sj_klik_stappen", "") and s.split_joints.bron.endswith("_watertight")
         and len(st) > 1 and all(dicht(o)[0] and past(maat(o), A1MINI) for o in st),
         f"{r} '{s.get('sj_klik_stappen')}' {len(st)} stukken")
    # #923: a helmet of one layer of faces became a skin of ~0.9 mm that Check called green. Now it gets a 2 mm wall
    # before the voxel copy: the shell of a dome (area 2 pi r2) must hold at least 1.6 mm on average.
    s = modellen.mm_scene()
    ob = modellen.koepel(60.0)
    nieuw = modellen.waterdicht(ob, 1.0)
    _co = importlib.import_module("bl_ext.user_default.click_cuts.controle")
    gemiddeld = _co.volume_mm3(nieuw, 1.0) / (2 * math.pi * 60.0 ** 2) if nieuw is not ob else -1.0
    stap("klik: open oppervlak (helm) krijgt een wand van 2 mm voor de voxel (#923)", nieuw is not ob and dicht(nieuw)[0]
         and nieuw.get("sj_dicht_weg", "").startswith("open surface made 2 mm thick") and 1.6 < gemiddeld < 2.8,
         f"{nieuw.name} '{nieuw.get('sj_dicht_weg')}' gemiddeld {gemiddeld:.2f} mm")
    # #923: a glTF/OBJ import splits the mesh at seams (same spot, every edge open): join them, no voxel, detail stays
    s = modellen.mm_scene()
    s.split_joints.printer = "A1MINI"
    ob = modellen.doos_naden(240.0, 120.0, 100.0)
    modellen.actief(ob)
    r = bpy.ops.split_joints.split_to_fit()
    st = stukken()
    kopie = bpy.data.objects.get(s.split_joints.bron)
    stap("klik: model met losse naden (glTF) wordt dicht zonder voxel (#923)", r == {"FINISHED"}
         and "seams joined, the model keeps its detail" in s.get("sj_klik_stappen", "") and kopie is not None
         and len(kopie.data.vertices) == 8 and len(st) > 1 and all(dicht(o)[0] and past(maat(o), A1MINI) for o in st),
         f"{r} '{s.get('sj_klik_stappen')}' {len(kopie.data.vertices) if kopie else -1} punten, {len(st)} stukken")
    # #935 M2: seams split on a model that is closed after joining them but still not watertight (an edge with 4
    # faces): open edges are counted after joining, so no 2 mm wall, the plain voxel copy as in 1.1.16
    s = modellen.mm_scene()
    ob = modellen.dozen_naden(80.0)
    nieuw = modellen.waterdicht(ob, 2.0)
    m = [round(x) for x in nieuw.dimensions] if nieuw is not ob else []
    stap("klik: gesloten model met naden en een rand met 4 vlakken krijgt geen wand (#935)", nieuw is not ob
         and dicht(nieuw)[0] and nieuw.get("sj_dicht_weg") == "closed copy made (voxel)" and max(m) <= 164,
         f"{nieuw.name} '{nieuw.get('sj_dicht_weg')}' maat {m}")
    # a closed model needs no holes filled: Make watertight goes straight to the voxel (the #426 ladder relies on it)
    s = modellen.mm_scene()
    s.split_joints.voxel_mm = 2.0
    ob = modellen.doos(120.0, 80.0, 60.0, naam="Closed box")
    nieuw = modellen.waterdicht(ob, 2.0)
    stap("klik: Make watertight op een gesloten model is de voxel (#569)", nieuw is not ob
         and nieuw.get("sj_dicht_weg") == "closed copy made (voxel)", f"{nieuw.name} '{nieuw.get('sj_dicht_weg')}'")

    # #426: a closed model with overlapping parts gave "No pieces came out" in 4.2 (Exact) and "0 pieces, all fit"
    s = modellen.mm_scene()
    s.split_joints.printer = "A1"
    s.split_joints.voxel_mm = 1.5
    ob = modellen.suzanne_overlap(420.0)
    stap("overlap: model is gesloten (zoals bij Iris)", dicht(ob)[0], str(dicht(ob)))
    modellen.actief(ob)
    melding = ""
    try:
        r = bpy.ops.split_joints.split_to_fit()
    except RuntimeError as e:
        melding = str(e)
        r = {"CANCELLED"}
    st = stukken()
    stap("overlap: Split to fit geeft stukken, dicht en passend (#426)", r == {"FINISHED"} and len(st) > 1
         and s.split_joints.uitslag == "" and all(dicht(o)[0] and past(maat(o), (252.0, 252.0, 254.0)) for o in st),
         f"{r} {len(st)} stukken '{s.split_joints.uitslag}' '{melding}' stappen '{s.get('sj_klik_stappen')}'")
    log(f"overlap: solver {st[0].get('sj_solver') if st else '-'}, stappen '{s.get('sj_klik_stappen')}'")
    # the plain Split on a model that gives nothing: a reason and a way out, never "0 pieces, all fit"
    _sp = importlib.import_module("bl_ext.user_default.click_cuts.splitsen")
    s = modellen.mm_scene()
    s.split_joints.printer = "A1"
    ob = modellen.doos(400.0, 150.0, 120.0, naam="Leeg")
    modellen.actief(ob)
    bpy.ops.split_joints.plan()
    oud_boolean = _sp.boolean
    _sp.boolean = lambda kopie, doos, actie, solver, zelf=False: kopie.data.clear_geometry()  # stands in for Exact giving nothing
    melding = ""
    try:
        r = bpy.ops.split_joints.split()
    except RuntimeError as e:
        melding = str(e)
        r = {"CANCELLED"}
    stap("overlap: Split zonder stukken noemt reden en uitweg (#426)", r == {"CANCELLED"} and "No pieces came out" in melding
         and "Make watertight" in melding and "all fit" not in melding and not stukken() and ob.visible_get()
         and s.get("sj_geweigerd") == "leeg", f"{r} '{melding}'")
    melding = ""
    try:
        r = bpy.ops.split_joints.split_to_fit()
    except RuntimeError as e:
        melding = str(e)
        r = {"CANCELLED"}
    regels = s.split_joints.uitslag.split("\n")
    stap("overlap: lukt ook de dichte kopie niet, dan zegt het paneel wat te doen (#426)", r == {"CANCELLED"}
         and regels[0] == "No pieces came out: parts of the model overlap" and "Make watertight" in regels[1]
         and "all fit" not in melding and not stukken(), f"{r} {regels} '{melding}'")
    _sp.boolean = oud_boolean

    # meter scene: refused at once, with a line
    s = modellen.meter_scene()
    ob = modellen.doos(500.0, 150.0, 120.0)
    modellen.actief(ob)
    t0 = time.time()
    melding = ""
    try:
        r = bpy.ops.split_joints.split_to_fit()
    except RuntimeError as e:  # an ERROR report raises in bpy.ops
        melding = str(e)
        log(f"klik: melding {e}")
        r = {"CANCELLED"}
    stap("klik: meters melding in gewone getallen (#386)", "Box is 500,000 mm (about 500 m)" in melding
         and "1,000 times too big: a mm model in a meter scene" in melding and "press Convert to mm" in melding
         and "e+" not in melding, f"'{melding}'")
    stap("klik: meters geweigerd met uitleg", r == {"CANCELLED"} and "Convert to mm" in s.split_joints.uitslag and
         time.time() - t0 < 5 and not stukken(), f"{r} '{s.split_joints.uitslag}'")
    r = bpy.ops.split_joints.zet_om_mm()
    stap("klik: Convert to mm wist de rode regel", r == {"FINISHED"} and s.split_joints.uitslag == "",
         f"{r} '{s.split_joints.uitslag}'")
    try:
        r = bpy.ops.split_joints.split_to_fit()
    except RuntimeError as e:
        log(f"klik: melding {e}")
        r = {"CANCELLED"}
    stap("klik: na Convert to mm snijdt hij wel", r == {"FINISHED"} and len(stukken()) >= 2, f"{r} {len(stukken())}")

    # #692: Print size (mm) next to the model, in a meter scene and in a mm scene
    ikl = importlib.import_module("bl_ext.user_default.click_cuts.in_een_klik")
    eig = importlib.import_module("bl_ext.user_default.click_cuts.eigenschappen")
    for scene_maker, naam in ((modellen.meter_scene, "m"), (modellen.mm_scene, "mm")):
        s = scene_maker()
        s.split_joints.printer = "A1MINI"
        SCHAAL[0] = 1000.0 if naam == "m" else 1.0  # maat() gives mm from the scene units
        ob = modellen.doos(500.0, 150.0, 120.0)
        modellen.actief(ob)
        if naam == "m":
            try:
                bpy.ops.split_joints.split_to_fit()
            except RuntimeError:
                pass
        ob.sj_maat_mm = 300.0
        ob.sj_maat_mm = 300.0  # twice without an update (dragging the field): must stay 300, not 180
        bpy.context.view_layer.update()
        echt = max(ob.dimensions) / eig.eenheid_per_mm(s)
        stap(f"maat: Print size 300 geeft 300 mm in een {naam}-scene", abs(echt - 300.0) < 0.01
             and abs(ob.sj_maat_mm - 300.0) < 0.01 and abs(ob.dimensions[1] / ob.dimensions[0] - 0.3) < 1e-6,
             f"{echt} {tuple(ob.dimensions)}")
        stap(f"maat: geen rode regel meer ({naam})", s.split_joints.uitslag == "", f"'{s.split_joints.uitslag}'")
        try:
            r = bpy.ops.split_joints.split_to_fit()
        except RuntimeError as e:
            log(f"maat: melding {e}")
            r = {"CANCELLED"}
        n1 = len(stukken())
        stap(f"maat: na Print size snijdt hij ({naam})", r == {"FINISHED"} and n1 >= 2
             and not ikl.maat_anders(s, ob), f"{r} {n1}")
        ob.sj_maat_mm = 600.0
        bpy.context.view_layer.update()
        stap(f"maat: nieuwe maat na split wordt gezien ({naam})", ikl.maat_anders(s, ob), f"{max(ob.dimensions)}")
        modellen.actief(ob)
        try:
            r = bpy.ops.split_joints.split_to_fit()
        except RuntimeError as e:
            log(f"maat: melding {e}")
            r = {"CANCELLED"}
        groot = max(max(maat(o)) for o in stukken()) if stukken() else 0.0
        stap(f"maat: opnieuw splitsen op 600 mm, alles past ({naam})", r == {"FINISHED"} and len(stukken()) > n1
             and groot <= max(A1MINI) + 0.05 and not ikl.maat_anders(s, ob), f"{r} {len(stukken())} {groot:.1f}")
    SCHAAL[0] = 1.0

    # Daan #693 K2: a mm model in a meter scene (1000 times too big) shows its real size, not a clamped 100000
    s = modellen.meter_scene()
    ob = modellen.doos(500.0, 150.0, 120.0)
    modellen.actief(ob)
    stap("maat: 1000 keer te groot toont 500000 mm", abs(ob.sj_maat_mm - 500000.0) < 1.0, f"{ob.sj_maat_mm}")

    # Daan #693 K1: FBX-like parent (empty, scale 0.01, X 90 degrees; child scale 100)
    s = modellen.mm_scene()
    s.split_joints.printer = "A1MINI"
    ouder = bpy.data.objects.new("FBX root", None)
    s.collection.objects.link(ouder)
    ouder.scale = (0.01, 0.01, 0.01)
    ouder.rotation_euler = (math.radians(90.0), 0.0, 0.0)
    ob = modellen.doos(500.0, 150.0, 120.0)
    ob.parent = ouder
    ob.scale = (100.0, 100.0, 100.0)
    bpy.context.view_layer.update()
    modellen.actief(ob)
    ob.sj_maat_mm = 300.0
    bpy.context.view_layer.update()
    hoeken = [ob.matrix_world @ Vector(h) for h in ob.bound_box]
    wereld = max(max(h[i] for h in hoeken) - min(h[i] for h in hoeken) for i in range(3))
    stap("maat: FBX-ouder, Print size 300 geeft 300 mm", abs(wereld - 300.0) < 0.01 and abs(ob.sj_maat_mm - 300.0) < 0.01,
         f"{wereld} {ob.sj_maat_mm}")
    try:
        r = bpy.ops.split_joints.split_to_fit()
    except RuntimeError as e:
        log(f"maat: melding {e}")
        r = {"CANCELLED"}
    def wereldmaat(o):
        hk = [o.matrix_world @ Vector(h) for h in o.bound_box]
        return [max(h[i] for h in hk) - min(h[i] for h in hk) for i in range(3)]
    groot = max(max(wereldmaat(o)) for o in stukken()) if stukken() else 0.0
    stap("maat: FBX-ouder, splitsen past op de A1 mini", r == {"FINISHED"} and len(stukken()) >= 2
         and groot <= max(A1MINI) + 0.05 and not ikl.maat_anders(s, ob), f"{r} {len(stukken())} {groot:.1f}")

    # #385: the default cube of a new scene (2 m) is too big but not 1000 times: name size and way out
    s = modellen.meter_scene()
    s.split_joints.printer = "A1"
    ob = modellen.doos(2.0, 2.0, 2.0, naam="Cube")
    modellen.actief(ob)
    melding = ""
    try:
        r = bpy.ops.split_joints.split_to_fit()
    except RuntimeError as e:
        melding = str(e)
        r = {"CANCELLED"}
    regels = s.split_joints.uitslag.split("\n")
    stap("klik: standaardkubus noemt maat en uitweg (#385)", r == {"CANCELLED"} and "Cube is 2,000 x 2,000 x 2,000 mm" in melding
         and "Scale it down (S)" in melding and regels[0] == "Too big: 2,000 x 2,000 x 2,000 mm"
         and regels[2:] == ["Scale it down (S)", "or pick a bigger printer"] and not stukken(), f"{r} '{melding}' {regels}")
    ob.scale = (0.2, 0.2, 0.2)
    try:
        r = bpy.ops.split_joints.split_to_fit()
    except RuntimeError as e:
        log(f"klik: melding {e}")
        r = {"CANCELLED"}
    stap("klik: standaardkubus op 0.2 snijdt wel (#385)", r == {"FINISHED"} and s.split_joints.uitslag == ""
         and len(stukken()) >= 2, f"{r} {len(stukken())} '{s.split_joints.uitslag}'")

    # #387: not saved yet, so Export parts writes to the temp folder; the main panel must say so
    _exp = importlib.import_module("bl_ext.user_default.click_cuts.exporteer")
    s.split_joints.exportmap = ""
    stap("klik: niet opgeslagen geeft de regel onder Export parts (#387)", _exp.niet_opgeslagen(s) == (not bpy.data.filepath),
         f"{_exp.niet_opgeslagen(s)} filepath '{bpy.data.filepath}'")
    s.split_joints.exportmap = ""
    stap("klik: nooit opgeslagen .blend geeft de temp-regel (#387)", _exp.niet_opgeslagen(s, blend="")
         and not _exp.niet_opgeslagen(s, blend="/tmp/a.blend"))
    s.split_joints.exportmap = "/tmp/cc_eigen_map/"
    stap("klik: eigen map geeft geen temp-regel (#387)", not _exp.niet_opgeslagen(s) and not _exp.niet_opgeslagen(s, blend=""))
    s.split_joints.exportmap = ""

    # #440: Export writes a red piece too, but says which one and why; all green gives no warning
    import tempfile
    s, ob = doos_scene()
    bpy.ops.split_joints.split_to_fit()
    s.split_joints.exportmap = tempfile.mkdtemp(prefix="cc_rood_") + os.sep
    r = bpy.ops.split_joints.exporteer()
    stap("rood: alles groen geeft geen waarschuwing bij Export (#440)", r == {"FINISHED"} and s.get("sj_export_rood") == ""
         and all(o.get("sj_status") == "groen" for o in stukken()), f"{r} '{s.get('sj_export_rood')}'")
    s, ob = doos_scene()
    bpy.ops.split_joints.plan()
    snedes = sorted((o for o in s.objects if "sj_as" in o), key=lambda o: o.name)
    bpy.ops.split_joints.snede_weg(naam=snedes[0].name)  # one cut too few: one piece no longer fits the bed
    bpy.ops.split_joints.split()
    rode = sorted(int(o["sj_stuk"]) for o in stukken() if o.get("sj_status") == "rood")
    s.split_joints.exportmap = tempfile.mkdtemp(prefix="cc_rood_") + os.sep
    r = bpy.ops.split_joints.exporteer()
    w = s.get("sj_export_rood", "")
    n_bestanden = len(s.get("sj_laatste_export", []))
    stap("rood: Export noemt het rode stuk met nummer en reden en schrijft toch (#440)", r == {"FINISHED"} and len(rode) == 1
         and w == f"Piece {rode[0]} needs attention: too big. Fix it or print at your own risk"
         and n_bestanden == len(stukken()) + len(pen_objecten()), f"{r} rood {rode} '{w}' {n_bestanden} bestanden")
    s.split_joints.exportmap = ""

    # position in mm in a meter scene
    s = modellen.meter_scene()
    ob = modellen.doos(0.5, 0.15, 0.12)
    modellen.actief(ob)
    bpy.ops.split_joints.plan()
    snede = next(o for o in s.objects if "sj_as" in o)
    a = int(snede["sj_as"])
    stap("klik: plek in mm in een meter-scene", abs(snede.sj_plek_mm - snede.location[a] * 1000.0) < 1e-3,
         f"{snede.sj_plek_mm:.3f} mm, {snede.location[a]:.6f} m")
    snede.sj_plek_mm = 12.3
    stap("klik: plek in mm zetten", abs(snede.location[a] - 0.0123) < 1e-7, f"{snede.location[a]:.7f}")
    SCHAAL[0] = 1.0
    if uitmap:
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(uitmap, "klik.blend"))


if __name__ == "__main__":
    try:
        args = sys.argv[sys.argv.index("--") + 1:]
        bpy.ops.extensions.package_install_files(filepath=args[0], repo="user_default", enable_on_install=True)
        alles(args[1] if len(args) > 1 else None)
    except Exception:
        traceback.print_exc()
        fouten.append("onverwachte fout")
    log(f"KLAAR {len(fouten)} FOUT {fouten}")
