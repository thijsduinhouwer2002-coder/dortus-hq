"""Extra cases from the keuring of 23 nov (M1, M2 and the small "kan" points), called from test_kern.py.
- doos: bare closed box 500 x 150 x 120 mm (8 vertices), no voxel: 3 pieces, pins, numbers, export.
- open: Suzanne as Blender makes her (not watertight), no voxel: Split refuses, no pieces.
- twee gekozen: two models selected: Plan cuts says the other one is not part of it.
- meter fout: the same box as an STL in mm lands in a scene in meters (500 m): Plan, Split and Make watertight
  refuse fast with a message; 300 cuts by hand: Split refuses on the cell limit and the panel check stays cheap;
  Convert to mm, then the normal split.
- meter echt: Suzanne of 0.33 m in a scene in meters: all checks of test_kern, measured in mm.
- schaal (#529): open Suzanne with an unapplied object scale (S 0.5, S Y 0.5) or mirrored (S X -1): Split to fit
  gives the same pieces, pins and volume as without, not a coarse lump.
- tekst (#529 deel 3): a 3D text is active: the panel line and the menu say it is text, not a mesh, instead of
  "Click your model"; after Object > Convert > Mesh, Split to fit gives pieces."""
import importlib
import time

import bpy

import modellen
from mathutils import Vector

from hulp import SCHAAL, log, pen_objecten, stap, stukken


def _module(naam):
    basis = next(a.module for a in bpy.context.preferences.addons if a.module.endswith("click_cuts"))
    return importlib.import_module(f"{basis}.{naam}")


def snede_objecten():
    col = bpy.data.collections.get("Click Cuts cut planes")
    return [o for o in col.objects if "sj_as" in o] if col else []


def doos(model):
    modellen.mm_scene()
    ob = modellen.doos(500.0, 150.0, 120.0)
    stap("doos: 8 hoekpunten, geen voxel", len(ob.data.vertices) == 8)
    lijst = model("doos", ob)
    stap("doos: 3 stukken", len(lijst) == 3, str(len(lijst)))


def open_model():
    modellen.mm_scene()
    ob = modellen.suzanne_open(300.0)
    modellen.actief(ob)
    bpy.ops.split_joints.plan()
    try:
        r = bpy.ops.split_joints.split()
    except RuntimeError as e:  # the operator reports an ERROR: in the background that is raised
        r = {"CANCELLED"}
        log(f"open: melding {str(e)[:160]!r}")
    stap("open model: Split weigert", r == {"CANCELLED"} and not stukken(), str(r))
    stap("open model: reden is niet waterdicht", str(bpy.context.scene.get("sj_geweigerd", "")).startswith("open:"),
         str(bpy.context.scene.get("sj_geweigerd")))


def twee_gekozen():
    modellen.mm_scene()
    a = modellen.doos(300.0, 100.0, 100.0, "Box A")
    b = modellen.doos(50.0, 50.0, 50.0, "Box B")
    b.location.x = 400.0
    modellen.actief(a)
    b.select_set(True)
    a.select_set(True)
    bpy.context.view_layer.objects.active = a
    bpy.ops.split_joints.plan()
    stap("twee gekozen: Plan meldt het andere object", bpy.context.scene.get("sj_andere_gekozen") == 1,
         str(bpy.context.scene.get("sj_andere_gekozen")))


def _probeer(op):
    try:
        return op()
    except RuntimeError as e:
        log(f"melding: {str(e)[:160]!r}")
        return {"CANCELLED"}


def meter_fout(model):
    modellen.meter_scene()
    ob = modellen.doos(500.0, 150.0, 120.0)  # an STL in mm read as meters: 500 m long
    modellen.actief(ob)
    schaal = _module("schaal")
    stap("meter fout: schaalwaarschuwing", schaal.buiten_bereik(ob, bpy.context.scene),
         f"{schaal.maat_mm(ob, bpy.context.scene):.0f} mm")
    t0 = time.time()
    r = _probeer(bpy.ops.split_joints.plan)
    stap("meter fout: Plan weigert snel", r == {"CANCELLED"} and not snede_objecten() and time.time() - t0 < 5.0,
         f"{r} in {time.time() - t0:.2f} s")
    r = _probeer(bpy.ops.split_joints.maak_gesloten)
    stap("meter fout: Make watertight weigert", r == {"CANCELLED"}, str(r))
    for _ in range(300):  # many cuts by hand, all through the middle
        bpy.ops.split_joints.snede_erbij(as_=0)
    modellen.actief(ob)
    snedes = _module("snedes")
    t0 = time.time()
    st = snedes.stand(bpy.context)
    st2 = snedes.stand(bpy.context)
    stap("meter fout: paneeltelling met 300 sneden snel en zonder cellen", st is not None and st[1] is None
         and st2 == st and time.time() - t0 < 1.0, f"{st} in {time.time() - t0:.3f} s")
    r = _probeer(bpy.ops.split_joints.split)
    stap("meter fout: Split weigert (schaal)", r == {"CANCELLED"} and not stukken(), str(r))
    r = bpy.ops.split_joints.zet_om_mm()
    us = bpy.context.scene.unit_settings
    stap("meter fout: Convert to mm", r == {"FINISHED"} and abs(us.scale_length - 0.001) < 1e-9, f"{r} {us.scale_length}")
    r = _probeer(bpy.ops.split_joints.split)
    stap("meter fout: Split weigert 301 cellen", r == {"CANCELLED"} and str(bpy.context.scene.get("sj_geweigerd", ""))
         .startswith("cellen:"), f"{r} {bpy.context.scene.get('sj_geweigerd')}")
    lijst = model("meter-omgezet", ob)  # plan again (removes the 300 cuts) and split normally
    stap("meter fout: na omzetten 3 stukken", len(lijst) == 3, str(len(lijst)))


def meter_echt(model):
    modellen.mm_scene()
    mm = len(model("mm-suzanne", modellen.suzanne()))
    modellen.meter_scene()
    ob = modellen.suzanne(0.33)
    SCHAAL[0] = 1000.0
    try:
        lijst = model("meter-suzanne", ob)
        stap("meter echt: evenveel stukken als in de mm-scene", len(lijst) == mm > 1, f"{len(lijst)} / {mm}")
    finally:
        SCHAAL[0] = 1.0


def _volume(ob):
    import bmesh
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    bm.transform(ob.matrix_world)
    v = bm.calc_volume(signed=True)
    bm.free()
    return v


def _een_klik(schaal):
    modellen.mm_scene()
    ob = modellen.suzanne_open(300.0)
    for v in ob.data.vertices:  # the mesh grows by 1/scale, the object shrinks back: same size in the scene
        v.co = Vector(tuple(c / s for c, s in zip(v.co, schaal)))
    ob.scale = schaal
    bpy.context.view_layer.update()
    modellen.actief(ob)
    r = bpy.ops.split_joints.split_to_fit()
    lijst = stukken()
    return r, len(lijst), sum(_volume(o) for o in lijst), len(pen_objecten())


def schaal_niet_toegepast():
    basis = _een_klik((1.0, 1.0, 1.0))
    stap("schaal: basis zonder schaal heeft stukken en pennen", basis[1] >= 2 and basis[3] >= 1, str(basis))
    for naam, sc in (("S 0.5", (0.5, 0.5, 0.5)), ("S Y 0.5", (1.0, 0.5, 1.0)), ("S X -1", (-1.0, 1.0, 1.0))):
        r, n, vol, pen = _een_klik(sc)
        # pen plates: one per diameter and shape (round, and D-pins since #695), the same count as without scale
        stap(f"schaal {naam}: zelfde stukken, pennen en volume als zonder", n == basis[1] and pen == basis[3]
             and abs(vol - basis[2]) < 0.03 * abs(basis[2]), f"{r} {n} stukken, volume {vol:.0f} tegen {basis[2]:.0f}")


def tekst_geen_mesh():
    modellen.mm_scene()
    bpy.ops.object.text_add()
    t = bpy.context.active_object
    t.data.body = "SIGN"
    t.data.extrude = 0.08
    t.scale = (200.0, 200.0, 200.0)  # about 420 mm wide: needs more than one piece on a 256 mm bed
    bpy.context.view_layer.update()
    modellen.actief(t)
    regel = _module("in_een_klik").geen_mesh_tekst(bpy.context)
    stap("tekst: paneel zegt dat het tekst is", regel == "This is text, not a mesh", repr(regel))
    stap("tekst: Split to fit grijs", not bpy.ops.split_joints.split_to_fit.poll())
    bpy.ops.object.convert(target="MESH")
    ob = bpy.context.active_object
    stap("tekst: na Convert to mesh geen tekstregel meer", _module("in_een_klik").geen_mesh_tekst(bpy.context) is None)
    r = bpy.ops.split_joints.split_to_fit()
    lijst = stukken()
    stap("tekst: na Convert to mesh komen er stukken", r == {"FINISHED"} and len(lijst) >= 2,
         f"{r} {len(lijst)} stukken, {tuple(round(d) for d in ob.dimensions)} mm")


def alles(model, _uitmap):
    for naam, f in (("doos", lambda: doos(model)), ("open", open_model), ("twee gekozen", twee_gekozen),
                    ("meter fout", lambda: meter_fout(model)), ("meter echt", lambda: meter_echt(model)),
                    ("schaal", schaal_niet_toegepast), ("tekst", tekst_geen_mesh)):
        try:
            f()
        except Exception as e:
            import traceback
            traceback.print_exc()
            stap(f"{naam}: geen fout", False, repr(e)[:200])
