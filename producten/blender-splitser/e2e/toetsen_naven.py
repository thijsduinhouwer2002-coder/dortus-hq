"""Thin walls get pins in inner bosses (1.1.20). Runs alone:
    blender -b --factory-startup --python e2e/toetsen_naven.py -- <zip> <out dir>
or from test_kern.py (alles).

A helmet: half a sphere of 220 mm across, Solidify 3 mm inward (and a second one of 2 mm), split for an A1 mini
(176 x 176 x 178 mm after the margin). Before 1.1.20 every cut face got 0 pins (the band is too thin).
Measured on the meshes, not read from the add-on:
- every cut face with a neighbor (sj_buren) has at least 1 hole pair;
- every piece fits the bed, is watertight and green;
- every hole measured with rays: clearance 0.195 to 0.22 mm, in exactly two pieces;
- no point of any piece lies outside the sphere of 110 mm: the bosses never touch the outside;
- the result line says how many pins sit in inner bosses; with the box off there are 0 pins, as before.
Writes naven_<wand>mm.png: a cut face with its bosses (workbench), for the shop and for the eye."""
import importlib
import math
import os
import sys

import bmesh
import bpy
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import modellen  # noqa: E402
from hulp import SCHAAL, dicht, gat_maten, gaten, log, maat, past, pen_objecten, pennen, stap, stukken  # noqa: E402

BED = (176.0, 176.0, 178.0)
SPELING = 0.2
R = 110.0


def helm(wand):
    """Half a sphere, R mm, open at the bottom, Solidify wand mm toward the inside (outside stays R)."""
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=96, v_segments=48, radius=R)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -1e-6], context="VERTS")
    ob = modellen._object(f"Helmet {wand:g} mm", bm)
    m = ob.modifiers.new("dik", "SOLIDIFY")
    m.thickness = wand
    m.offset = -1.0
    m.use_even_offset = True
    modellen.actief(ob)
    bpy.ops.object.modifier_apply(modifier=m.name)
    return ob


def splits(ob, naven=True):
    inst = bpy.context.scene.split_joints
    inst.printer = "A1MINI"
    inst.speling_mm = SPELING
    inst.naven = naven
    modellen.actief(ob)
    bpy.ops.split_joints.plan()
    r = bpy.ops.split_joints.split()
    log(f"helm: split {r} in {bpy.context.scene.get('sj_duur_s')} s")
    return stukken()


def toets_helm(wand, uitmap):
    modellen.mm_scene()
    ob = helm(wand)
    naam = f"helm {wand:g} mm"
    lijst = splits(ob)
    scene = bpy.context.scene
    k = SCHAAL[0]
    log(f"{naam}: meldingen {scene.split_joints.meldingen!r}")
    stap(f"{naam}: meer dan 1 stuk", len(lijst) > 1, f"{len(lijst)} stukken")
    for o in lijst:
        nr = o["sj_stuk"]
        stap(f"{naam} stuk {nr}: past op het bed", past(maat(o), BED), str([round(v, 1) for v in maat(o)]))
        ok, slecht, vol = dicht(o)
        stap(f"{naam} stuk {nr}: waterdicht", ok, f"slechte randen {slecht}, volume {vol:.0f}")
        stap(f"{naam} stuk {nr}: status groen", o.get("sj_status") == "groen",
             f"{o.get('sj_status')}, wand {o.get('sj_wand_mm')}")
        # Exploded view moves the object, the mesh stays where it was cut: measure in mesh coordinates
        r_max = max((v.co * k).length for v in o.data.vertices)
        stap(f"{naam} stuk {nr}: niets buiten de buitenkant (boss binnen)", r_max <= R + 0.01, f"r max {r_max:.3f}")
    buren = [tuple(p) for p in __import__("json").loads(scene.get("sj_buren", "[]"))]
    per_vlak = []
    for p, q in buren:
        a = next(o for o in lijst if o["sj_stuk"] == p)
        n = sum(1 for g in gaten(a) if g.get("buur") == q)
        per_vlak.append((p, q, n))
        stap(f"{naam}: snijvlak {p}-{q} heeft minstens 1 pen", n >= 1, f"{n} pennen")
    log(f"{naam}: PENNEN PER SNIJVLAK {per_vlak}")
    alle = [(o, g) for o in lijst for g in gaten(o)]
    paren = {}
    for o, g in alle:
        straal, diepte = gat_maten(o, g)
        if straal is None:
            stap(f"{naam} stuk {o['sj_stuk']}: gat gevonden", False, str([round(c, 1) for c in g["p"]]))
            continue
        s = straal - g["pen_d"] / 2.0
        stap(f"{naam} stuk {o['sj_stuk']}: speling gat {s:.3f} mm", SPELING - 0.005 <= s <= SPELING + 0.02,
             f"gat r {straal:.3f}, diepte {diepte}, boss {g.get('naaf')}")
        paren.setdefault(tuple(round(c, 3) for c in g["p"]), []).append(o["sj_stuk"])
    for sleutel, w in paren.items():
        stap(f"{naam}: gat {sleutel} in twee stukken", len(w) == 2, str(w))
    pen_lijst = [p for po in pen_objecten() for p in pennen(po)]
    stap(f"{naam}: pennen gelijk aan de gatenparen", len(pen_lijst) == len(alle) // 2,
         f"{len(pen_lijst)} pennen, {len(alle) // 2} paren")
    n_naven = int(scene.get("sj_naven", 0))
    stap(f"{naam}: pennen in binnenblokjes", n_naven >= 1, str(n_naven))
    klik = importlib.import_module("bl_ext.user_default.click_cuts.in_een_klik")
    regel = klik.uitslag_tekst(scene)
    log(f"{naam}: UITSLAG {regel}")
    stap(f"{naam}: uitslag noemt de binnenblokjes", regel is not None and "in inner bosses" in regel[1], str(regel))
    beeld(lijst, uitmap, f"naven_{wand:g}mm.png")
    # with the box off: as before 1.1.20, no pins on this helmet
    modellen.mm_scene()
    ob = helm(wand)
    lijst = splits(ob, naven=False)
    n = sum(len(gaten(o)) for o in lijst)
    stap(f"{naam}: zonder binnenblokjes geen pennen (zoals voor 1.1.20)", n == 0, f"{n} gaten")
    bpy.context.scene.split_joints.naven = True


def beeld(lijst, uitmap, naam):
    """The cut face of one piece with its bosses, seen at an angle from inside the helmet (workbench)."""
    try:
        scene = bpy.context.scene
        k = SCHAAL[0]
        doel = next(((o, g) for o in lijst for g in gaten(o) if g.get("naaf") and g["teken"] == 1), None)
        if doel is None:
            return
        ob, g = doel
        scene.render.engine = "BLENDER_WORKBENCH"
        scene.render.resolution_x = scene.render.resolution_y = 1000
        scene.display.shading.light = "STUDIO"
        scene.display.shading.color_type = "OBJECT"
        scene.display.shading.show_cavity = True
        scene.display.shading.show_object_outline = True
        cam_data = bpy.data.cameras.new("naven_cam")
        cam_data.lens = 50.0
        cam = bpy.data.objects.new("naven_cam", cam_data)
        scene.collection.objects.link(cam)
        scene.camera = cam
        for o in scene.objects:
            o.hide_render = o is not ob
        n = Vector((0.0, 0.0, 0.0))
        n[g["as"]] = 1.0
        n = (ob.matrix_world.to_3x3() @ n).normalized()
        p = ob.matrix_world @ (Vector(g["p"]) / k)
        midden = ob.matrix_world @ (Vector((0.0, 0.0, 0.0)) / k)  # the helmet center: look from the inside
        naar_binnen = (midden - p)
        naar_binnen -= n * naar_binnen.dot(n)
        naar_binnen.normalize()
        cam.location = p + (n * 48.0 + naar_binnen * 40.0 + Vector((0, 0, -12.0))) / k
        cam.rotation_euler = (p - cam.location).to_track_quat("-Z", "Y").to_euler()
        scene.render.filepath = os.path.join(uitmap, naam)
        bpy.ops.render.render(write_still=True)
        log(f"naven: beeld {scene.render.filepath}")
    except Exception as e:  # a picture is for looking, not a test step
        log(f"naven: beeld niet gemaakt: {e!r}")


def alles(uitmap):
    for wand in (3.0, 2.0):
        toets_helm(wand, uitmap)


if __name__ == "__main__":
    import traceback
    from hulp import fouten
    args = sys.argv[sys.argv.index("--") + 1:]
    zip_pad, uitmap = args[0], args[1]
    os.makedirs(uitmap, exist_ok=True)
    try:
        bpy.ops.extensions.package_install_files(filepath=zip_pad, repo="user_default", enable_on_install=True)
        alles(uitmap)
    except Exception:
        traceback.print_exc()
        fouten.append("onverwachte fout")
    log(f"KLAAR {len(fouten)} FOUT {fouten}")
    sys.exit(1 if fouten else 0)
