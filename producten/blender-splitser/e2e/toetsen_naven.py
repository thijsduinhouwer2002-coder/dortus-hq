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
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import modellen  # noqa: E402
from hulp import SCHAAL, dicht, gat_maten, gaten, log, losse_brokken, maat, past, pen_objecten, pennen, stap, stukken  # noqa: E402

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


AX, AY, AZ = 115.0, 140.0, 150.0


def helm_heel(wand, neus=False):
    """neus: no slot for the eyes, but a sharp nose. A helmet that closes over the head: an egg of 230 x 280 x 300 mm, open at the neck, with a slot for the eyes.
    The flat cut lies where the wall leans inward. Until 1.1.23 its 4 joints got no pin at all."""
    def bol(naam, a, b, c):
        bm = bmesh.new()
        bmesh.ops.create_uvsphere(bm, u_segments=128, v_segments=64, radius=1.0)
        bm.transform(Matrix.Diagonal((a, b, c, 1.0)))
        for v in bm.verts:
            if neus and v.co.y < 0:
                v.co.y -= 60.0 * math.exp(-(v.co.x / 18.0) ** 2 - (v.co.z / 30.0) ** 2)
        return modellen._object(naam, bm)
    ob = bol(f"Full helmet {wand:g} mm", AX, AY, AZ)
    weg = [bol("in", AX - wand, AY - wand, AZ - wand), modellen.doos(400, 400, 60, "neck"), modellen.doos(170, 120, 45, "eyes")]
    weg[1].location = Vector((0.0, 0.0, -150.0)) / SCHAAL[0]
    weg[2].location = Vector((0.0, -130.0, 0.0)) / SCHAAL[0]
    if neus:
        bpy.data.objects.remove(weg.pop())
    for o in weg:
        m = ob.modifiers.new("b", "BOOLEAN")
        m.object, m.operation, m.solver = o, "DIFFERENCE", "EXACT"
    modellen.actief(ob)
    for m in list(ob.modifiers):
        bpy.ops.object.modifier_apply(modifier=m.name)
    for o in weg:
        bpy.data.objects.remove(o)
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


def toets_helm(wand, uitmap, maak=helm, assen=(R, R, R)):
    modellen.mm_scene()
    ob = maak(wand)
    naam = f"{'helm' if maak is helm else 'dichte helm'} {wand:g} mm"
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
        r_max = max(math.sqrt(sum((x * k / a) ** 2 for x, a in zip(v.co, assen))) for v in o.data.vertices)
        stap(f"{naam} stuk {nr}: niets buiten de buitenkant (boss binnen)", r_max <= 1.0 + 0.01 / R, f"r max {r_max:.5f}")
        stap(f"{naam} stuk {nr}: geen los brokje", max(len(losse_brokken(o)), 1) == 1)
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
    if maak is not helm:
        per_boss = {tuple(round(c, 3) for c in g["p"]): g["naaf"] for o, g in alle if g.get("naaf")}
        stap(f"{naam}: elk snijvlak heeft 2 pennen", all(n == 2 for _p, _q, n in per_vlak), str(per_vlak))
        stap(f"{naam}: blokjes met een voet op de hellende naad", sum(len(x) > 2 and bool(x[2]) for x in per_boss.values()) >= 4,
             str(list(per_boss.values())[:3]))
        return
    beeld(lijst, uitmap, f"naven_{wand:g}mm.png")
    # with the box off: as before 1.1.20, no pins on this helmet
    modellen.mm_scene()
    ob = helm(wand)
    lijst = splits(ob, naven=False)
    n = sum(len(gaten(o)) for o in lijst)
    stap(f"{naam}: zonder binnenblokjes geen pennen (zoals voor 1.1.20)", n == 0, f"{n} gaten")
    bpy.context.scene.split_joints.naven = True


def toets_neus(wand):
    """The inside of a nose is a hollow bend: a boss with a foot at both ends would hang loose at the cut (review of
    29 dec 2026). Measured on the model before the split: every foot is in the wall over its whole length."""
    modellen.mm_scene()
    ob = helm_heel(wand, neus=True)
    boom, k = BVHTree.FromObject(ob, bpy.context.evaluated_depsgraph_get()), SCHAAL[0]
    lijst = splits(ob)
    blokjes = {tuple(round(c, 3) for c in g["p"]): g for o in lijst for g in gaten(o) if g.get("naaf")}
    los = []
    for p, g in blokjes.items():
        rb, lb, *voet = g["naaf"]
        if not voet or not voet[0]:
            continue
        onder, boven = (Vector(v) for v in voet[0])
        kant = (onder + boven).normalized()
        for f in (0.1, 0.3, 0.5, 0.7, 0.9):
            q = Vector(p) + onder.lerp(boven, f) + kant * (rb - 0.05)
            q[g["as"]] += lb * (2.0 * f - 1.0)
            co, normaal, _i, _a = boom.find_nearest(q / k)
            if (q / k - co).dot(normaal) > 0:
                los.append((p, f))
    stap(f"helm met neus {wand:g} mm: geen blokje hangt los van de wand", len(blokjes) > 8 and not los, f"{len(blokjes)} blokjes, los {los}")
    stap(f"helm met neus {wand:g} mm: groen", all(o.get("sj_status") == "groen" for o in lijst))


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


def toets_plat_driehoekje():
    """Flower pot, 31 dec 2026: a triangle without width on the cut, right across a boss, gave "wall 0.0" and a red part.
    Two walls 5 mm to each side of the hole, one joined to the other by such a triangle; the wall must read 3 mm."""
    import importlib
    controle = importlib.import_module("bl_ext.user_default.click_cuts.controle")
    me = bpy.data.meshes.new("sj_plat")
    me.from_pydata([(-5, -9, -20), (-5, 9, -20), (-5, 9, 0), (-5, -9, 0), (5, -9, -20), (5, 9, -20), (5, 9, 0), (5, -9, 0),
                    (-5, 0, 0), (0, 0, 0), (5, 0, 0)], [], [(0, 1, 2, 3), (4, 5, 6, 7), (8, 9, 10)])
    ob = bpy.data.objects.new("sj_plat", me)
    gat = {"p": [0.0, 0.0, 0.0], "as": 2, "teken": 1, "snede": 0.0, "r_gat": 2.0, "diepte": 6.0}
    # the same triangle a hair under the cut (0.01 mm): not on the plane any more, still without width
    for z in (0.0, -0.01):
        for i in (8, 9, 10):
            me.vertices[i].co.z = z
        me.update()
        wand = controle.wand_rond_gaten(ob, [gat], 1.0)
        stap(f"naven: driehoekje zonder breedte op {z:g} mm telt niet als wand", abs(wand - 3.0) < 0.01, f"wand {wand:.3f}")
    # a real thin spot must still be seen: one wall moved to 0.5 mm from the hole
    for i in (4, 5, 6, 7):
        me.vertices[i].co.x = 2.5
    me.update()
    wand = controle.wand_rond_gaten(ob, [gat], 1.0)
    stap("naven: een echte dunne wand blijft zichtbaar", abs(wand - 0.5) < 0.01, f"wand {wand:.3f}")
    bpy.data.objects.remove(ob)
    bpy.data.meshes.remove(me)


def alles(uitmap):
    toets_plat_driehoekje()
    for wand in (3.0, 2.0):
        toets_helm(wand, uitmap)
    for wand in (2.0, 3.0, 4.0):
        toets_helm(wand, uitmap, helm_heel, (AX, AY, AZ))
        toets_neus(wand)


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
