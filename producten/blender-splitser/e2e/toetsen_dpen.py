"""D-pin on a small face (issue #695, lat: "Pen draait"), called from test_kern.py.

A figure on an A1 mini (176 x 176 x 178 mm after the margin): torso 40 x 40 x 40 mm with an arm 12 x 12 mm
(144 mm2, under 36 x 5 x 5 = 900 mm2, so one pin), 250 mm long in total, made watertight: the cut goes through
the arm. Measured on the meshes, not read from the add-on:
- the arm face has one hole pair, a D-hole in both pieces: arc radius pin/2 + clearance, flat 0.35 x d +
  clearance from the axis, flat on the same side in both pieces (rays from the same axis in the same direction);
- the pin plate is "D-pins": one pin, radius d/2, flat 0.35 x d from its axis, so it fits one way only (the
  round side, d/2, is wider than the flat of the hole);
- a big face (the torso cut in two) keeps round pins;
- export writes dpins_5mm_x1.stl, the panel line says D-pins.
Writes dpen_vlak.png: the cut face of the arm, seen straight on (skill kijken)."""
import importlib
import os

import bmesh
import bpy
from mathutils import Vector

import modellen
from hulp import (SCHAAL, dicht, gat_maten, gat_vlak, gaten, log, maat, past, pen_objecten, pen_vormen, stap,
                  stukken)

BED = (176.0, 176.0, 178.0)
SPELING = 0.2
PEN = 5.0


def figuur():
    bm = bmesh.new()
    for mn, mx in (((-20, -20, 0), (20, 20, 40)), ((15, -6, 24), (230, 6, 36))):
        t = bmesh.new()
        bmesh.ops.create_cube(t, size=1.0)
        for v in t.verts:
            v.co = Vector((mx[i] if v.co[i] > 0 else mn[i]) for i in range(3))
        me = bpy.data.meshes.new("t")
        t.to_mesh(me)
        t.free()
        bm.from_mesh(me)
        bpy.data.meshes.remove(me)
    ob = modellen._object("Figure", bm)
    return modellen.waterdicht(ob, 0.5)


def splits(ob):
    inst = bpy.context.scene.split_joints
    inst.printer = "A1MINI"
    inst.speling_mm = SPELING
    inst.verbinder = "PIN"
    inst.pen_mm = PEN
    modellen.actief(ob)
    bpy.ops.split_joints.plan()
    r = bpy.ops.split_joints.split()
    log(f"dpen: split {r}, meldingen {inst.meldingen!r}")
    return stukken()


def toets_figuur(uitmap):
    lijst = splits(figuur())
    stap("dpen figuur: 2 stukken", len(lijst) == 2, f"{len(lijst)}")
    for ob in lijst:
        stap(f"dpen figuur stuk {ob['sj_stuk']}: waterdicht, past en groen",
             dicht(ob)[0] and past(maat(ob), BED) and ob.get("sj_status") == "groen",
             f"{ob.get('sj_status')}, wand {ob.get('sj_wand_mm')}")
    alle = [(ob, g) for ob in lijst for g in gaten(ob)]
    stap("dpen figuur: precies 1 gatenpaar (klein vlak, 1 pen)", len(alle) == 2, f"{len(alle)} gaten")
    richtingen = set()
    for ob, g in alle:
        stap(f"dpen figuur stuk {ob['sj_stuk']}: gat is een D-gat", g.get("vorm") == "D", str(g.get("vorm")))
        if g.get("vorm") != "D":
            continue
        straal, diepte = gat_maten(ob, g)
        vlak = gat_vlak(ob, g)
        doel_r, doel_v = PEN / 2.0 + SPELING, 0.35 * PEN + SPELING
        stap(f"dpen figuur stuk {ob['sj_stuk']}: ronde kant r {doel_r:.2f}",
             straal is not None and doel_r - 0.005 <= straal <= doel_r + 0.02, f"gemeten {straal}")
        stap(f"dpen figuur stuk {ob['sj_stuk']}: vlakke kant op {doel_v:.2f}",
             vlak is not None and doel_v - 0.005 <= vlak <= doel_v + 0.02, f"gemeten {vlak}")
        stap(f"dpen figuur stuk {ob['sj_stuk']}: gat diep genoeg", diepte is not None and diepte > 6.0, f"{diepte}")
        richtingen.add((tuple(round(c, 3) for c in g["p"]), g["vlak_as"]))
    stap("dpen figuur: vlakke kant in beide stukken op dezelfde plek en kant", len(richtingen) == 1, str(richtingen))
    platen = pen_objecten()
    stap("dpen figuur: een plaat D-pins", len(platen) == 1 and platen[0].get("sj_pen_vorm") == "D"
         and platen[0].name.startswith("D-pins"), str([o.name for o in platen]))
    vormen_ = [v for po in platen for v in pen_vormen(po)]
    stap("dpen figuur: 1 D-pen", len(vormen_) == 1, str(vormen_))
    for r, v in vormen_:
        stap("dpen figuur: pen r d/2, vlak 0,35 x d", abs(r - PEN / 2.0) < 0.01 and abs(v - 0.35 * PEN) < 0.01,
             f"r {r:.3f}, vlak {v:.3f}")
        # one way only: turned, the round side of the pin (d/2) meets the flat of the hole (0.35 d + clearance)
        stap("dpen figuur: pen past maar op een manier", r > 0.35 * PEN + SPELING + 0.3,
             f"pen r {r:.3f} tegen vlak gat {0.35 * PEN + SPELING:.3f}")
        stap("dpen figuur: speling op de vlakke kant gelijk aan rondom", abs((0.35 * PEN + SPELING) - v - SPELING) < 0.01)
    paneel = importlib.import_module("bl_ext.user_default.click_cuts.paneel")
    stap("dpen figuur: paneel kent D-pins", "D-pins of" in open(paneel.__file__).read())
    inst = bpy.context.scene.split_joints
    inst.formaat = "STL"
    inst.exportmap = os.path.join(uitmap, "dpen") + os.sep
    r = bpy.ops.split_joints.exporteer()
    bestanden = sorted(os.listdir(inst.exportmap)) if os.path.isdir(inst.exportmap) else []
    stap("dpen figuur: export schrijft dpins_5mm_x1.stl", r == {"FINISHED"} and "dpins_5mm_x1.stl" in bestanden,
         str(bestanden))
    beeld(lijst, alle, uitmap)


def toets_groot():
    """A big face (box 300 x 60 x 60 mm, cut in two): 2 or more pins there, all round."""
    modellen.mm_scene()
    lijst = splits(modellen.doos(300.0, 60.0, 60.0))
    alle = [g for ob in lijst for g in gaten(ob)]
    stap("dpen groot vlak: meer dan 1 pen, allemaal rond", len(alle) >= 4 and all(g.get("vorm") != "D" for g in alle),
         f"{len(alle)} gaten, vormen {sorted({str(g.get('vorm')) for g in alle})}")
    stap("dpen groot vlak: geen D-pins", not any(o.get("sj_pen_vorm") == "D" for o in pen_objecten()))


def beeld(lijst, alle, uitmap):
    """Per piece the arm face with its D-hole, seen at a slight angle so the hole walls show (workbench, skill
    kijken): dpen_vlak_1.png and dpen_vlak_2.png. Plus the pin plate: dpen_pen.png."""
    try:
        scene = bpy.context.scene
        scene.render.engine = "BLENDER_WORKBENCH"
        scene.render.resolution_x = scene.render.resolution_y = 900
        scene.display.shading.light = "STUDIO"
        scene.display.shading.show_cavity = True
        scene.display.shading.show_object_outline = True
        cam_data = bpy.data.cameras.new("dpen_cam")
        cam_data.lens = 90.0
        cam = bpy.data.objects.new("dpen_cam", cam_data)
        scene.collection.objects.link(cam)
        scene.camera = cam
        k = SCHAAL[0]
        doelen = [(ob, g, f"dpen_vlak_{ob['sj_stuk']}.png") for ob, g in alle if g.get("vorm") == "D"]
        doelen += [(po, None, "dpen_pen.png") for po in pen_objecten()]
        for ob, g, naam in doelen:
            for o in scene.objects:
                o.hide_render = o is not ob
            if g is not None:
                n = Vector((0.0, 0.0, 0.0))
                n[g["as"]] = float(g["teken"])
                n = (ob.matrix_world.to_3x3() @ n).normalized()  # pieces may stand apart (Explode): mesh is local
                p = ob.matrix_world @ (Vector(g["p"]) / k)
            else:
                p = ob.matrix_world @ (sum((Vector(c) for c in ob.bound_box), Vector()) / 8.0)
                n = Vector((0.0, 0.0, 1.0))
            op = Vector((0.0, 0.0, 1.0)) if abs(n.z) < 0.9 else Vector((0.0, 1.0, 0.0))
            zij = n.cross(op)
            cam.location = p + (n * 55.0 + op * 14.0 + zij * 10.0) / k
            cam.rotation_euler = (p - cam.location).to_track_quat("-Z", "Y").to_euler()
            scene.render.filepath = os.path.join(uitmap, naam)
            bpy.ops.render.render(write_still=True)
            log(f"dpen: beeld {scene.render.filepath}")
    except Exception as e:  # a picture is for looking, not a test step
        log(f"dpen: beeld niet gemaakt: {e!r}")


def alles(uitmap):
    modellen.mm_scene()
    toets_figuur(uitmap)
    toets_groot()
