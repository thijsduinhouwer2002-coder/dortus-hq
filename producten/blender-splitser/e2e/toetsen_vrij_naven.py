"""Cut piece (Draw cut, Add free cut) on a thin wall: the inner bosses must really be there. Runs alone:
    blender -b --factory-startup --python e2e/toetsen_vrij_naven.py -- <zip>
or from test_kern.py (alles).

Before 1.1.22 the free cut planned the bosses, cut the pin holes, but never added the bosses: holes beside the
wall and both parts red. Tube 60 mm across, 120 mm high, wall 2 and 3 mm, one part; then a free cut, straight
and turned 5 and 15 degrees, and a second free cut close above the bosses of the first. Measured on the meshes:
parts watertight and green, solid material all around every new hole, nothing outside the tube, old holes open,
pins match the hole pairs. With the box off: no pins and green, as before."""
import json
import math
import os
import sys

import bmesh
import bpy
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import modellen  # noqa: E402
from hulp import boom, dicht, fouten, log, pen_objecten, stap, stukken  # noqa: E402
from toetsen_vrij import LAATSTE, knip  # noqa: E402

R = 30.0


def buis(wand, hoog=120.0, n=96):
    bm = bmesh.new()
    ringen = [[bm.verts.new((r * math.cos(2 * math.pi * k / n), r * math.sin(2 * math.pi * k / n), z))
               for k in range(n)] for r in (R, R - wand) for z in (0.0, hoog)]
    ob_, ot, ib, it = ringen
    for k in range(n):
        j = (k + 1) % n
        for f in ((ob_[k], ob_[j], ot[j], ot[k]), (ib[k], it[k], it[j], ib[j]), (ot[k], ot[j], it[j], it[k]),
                  (ob_[k], ib[k], ib[j], ob_[j])):
            bm.faces.new(f)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return modellen._object(f"Tube {wand:g}", bm)


def vlak(stuk, z, hoek):
    """A free cut at height z of the piece itself (the exploded view may have moved it)."""
    modellen.actief(stuk)
    bpy.ops.split_joints.vrije_snede_erbij()
    s = bpy.context.view_layer.objects.active
    s.location = Vector((0.0, 0.0, z)) + Vector(stuk.delta_location)
    s.rotation_mode = "XYZ"
    s.rotation_euler = (math.radians(hoek), 0.0, 0.0)
    s.scale = (1.3, 1.3, 1.0)
    bpy.context.view_layer.update()
    return s


def materiaal(ob, g, kant):
    """Of 36 x 3 points 0.4 mm outside the hole wall: how many lie inside the part. kant +1 or -1 along n."""
    t, n, p = boom(ob), Vector(g["n"]).normalized(), Vector(g["p"])
    e1 = n.orthogonal().normalized()
    e2 = n.cross(e1)
    raak = 0
    for z in (0.25, 0.5, 0.75):
        for k in range(36):
            h = 2 * math.pi * k / 36
            q = p + n * (kant * z * g["diepte"]) + (e1 * math.cos(h) + e2 * math.sin(h)) * (g["r_gat"] + 0.4)
            co, no, _i, _d = t.find_nearest(q)
            raak += int(co is not None and (q - co).dot(no) < 0)
    return raak


def open_gat(ob, g, kant):
    """True when the axis of the hole is empty at three depths."""
    t, n, p = boom(ob), Vector(g["n"]).normalized(), Vector(g["p"])
    for z in (0.25, 0.5, 0.75):
        q = p + n * (kant * z * g["diepte"])
        co, no, _i, _d = t.find_nearest(q)
        if (q - co).dot(no) < 0:
            return False
    return True


def vrije_gaten(ob):
    return [g for g in json.loads(ob["sj_gaten"]) if g.get("vrij")]


def keur(naam, lijst, min_pen):
    paren = {}
    for o in lijst:
        nr = o["sj_stuk"]
        ok, slecht, _vol = dicht(o)
        stap(f"{naam} stuk {nr}: waterdicht", ok, f"slecht {slecht}, stappen {list(o.get('sj_fout_stappen', []))}")
        stap(f"{naam} stuk {nr}: groen", o.get("sj_status") == "groen", f"{o.get('sj_status')} wand {o.get('sj_wand_mm')}")
        r_max = max(math.hypot(v.co.x, v.co.y) for v in o.data.vertices)
        stap(f"{naam} stuk {nr}: niets buiten de buis", r_max <= R + 0.01, f"{r_max:.3f}")
        for g in vrije_gaten(o):
            kant = -g["teken"]  # teken 1 is the part below the cut (holes go down)
            m = materiaal(o, g, kant)
            stap(f"{naam} stuk {nr}: materiaal rondom het gat", m == 108, f"{m} van 108")
            stap(f"{naam} stuk {nr}: gat is open", open_gat(o, g, kant))
            paren.setdefault(tuple(round(x, 2) for x in g["p"]), []).append(nr)
    stap(f"{naam}: elk gat in twee stukken", all(len(w) == 2 for w in paren.values()), str(paren))
    stap(f"{naam}: minstens {min_pen} pen(nen)", len(paren) >= min_pen, f"{len(paren)}")
    pen = sum(int(p["sj_pennen"]) for p in pen_objecten())
    stap(f"{naam}: pennen gelijk aan gatenparen", pen == len(paren), f"{pen} pennen")
    stap(f"{naam}: aantal blokjes klopt", int(bpy.context.scene.get("sj_naven", 0)) == len(paren),
         str(bpy.context.scene.get("sj_naven")))


def begin(wand, naven=True):
    modellen.mm_scene()
    inst = bpy.context.scene.split_joints
    inst.printer, inst.speling_mm, inst.naven, inst.verbinder = "A1MINI", 0.2, naven, "PIN"
    modellen.actief(buis(wand))
    bpy.ops.split_joints.plan()
    bpy.ops.split_joints.split()
    return stukken()


def helm_snede():
    """The usual case: a helmet split on the grid (bosses there already), then an extra cut in one part."""
    from toetsen_naven import helm, splits
    modellen.mm_scene()
    bpy.context.scene.split_joints.verbinder = "PIN"
    lijst = splits(helm(3.0))
    voor, naven = len(lijst), int(bpy.context.scene.get("sj_naven", 0))
    stuk = lijst[0]
    zs = [v.co.z for v in stuk.data.vertices]
    s = vlak(stuk, (min(zs) + max(zs)) / 2.0, 0.0)
    mid = sum((v.co for v in stuk.data.vertices), Vector()) / len(stuk.data.vertices)
    s.location = Vector((mid.x, mid.y, (min(zs) + max(zs)) / 2.0)) + Vector(stuk.delta_location)
    s.scale = (3.0, 3.0, 1.0)
    bpy.context.view_layer.update()
    r = knip()
    na = stukken()
    stap("dun vrij helm: snijden lukt", r == {"FINISHED"} and len(na) == voor + 1, f"{r} {LAATSTE[0]!r}")
    log(f"dun vrij helm: meldingen {bpy.context.scene.split_joints.meldingen!r}")
    nieuw = 0
    for o in na:
        stap(f"dun vrij helm stuk {o['sj_stuk']}: dicht en groen", dicht(o)[0] and o.get("sj_status") == "groen",
             f"{o.get('sj_status')} wand {o.get('sj_wand_mm')}")
        r_max = max(v.co.length for v in o.data.vertices)
        stap(f"dun vrij helm stuk {o['sj_stuk']}: niets buiten de helm", r_max <= 110.01, f"{r_max:.3f}")
        for g in vrije_gaten(o):
            m = materiaal(o, g, -g["teken"])
            stap(f"dun vrij helm stuk {o['sj_stuk']}: materiaal rondom het gat", m == 108, f"{m} van 108")
            stap(f"dun vrij helm stuk {o['sj_stuk']}: gat is open", open_gat(o, g, -g["teken"]))
            nieuw += 1
    stap("dun vrij helm: blokjes bij de teller", int(bpy.context.scene["sj_naven"]) == naven + nieuw // 2,
         f"{naven} + {nieuw // 2}, teller {bpy.context.scene['sj_naven']}")


def alles(uitmap=None):
    helm_snede()
    inst = None
    for wand in (2.0, 3.0):
        for hoek in (0.0, 5.0, 15.0):
            naam = f"dun vrij {wand:g} mm {hoek:g} gr"
            lijst = begin(wand)
            inst = bpy.context.scene.split_joints
            if not stap(f"{naam}: begint met 1 stuk", len(lijst) == 1, str(len(lijst))):
                continue
            vlak(lijst[0], 50.0, hoek)
            r = knip()
            stap(f"{naam}: snijden lukt", r == {"FINISHED"} and len(stukken()) == 2, f"{r} {LAATSTE[0]!r}")
            log(f"{naam}: meldingen {inst.meldingen!r}")
            keur(naam, stukken(), 0 if hoek > 10.0 else 1)  # steep: no room for a boss in this tube, a glue note
            # a second cut 11 mm above the first: its bosses must stay clear of the holes that are there
            boven = max(stukken(), key=lambda o: max(v.co.z for v in o.data.vertices))
            vlak(boven, 61.0 if hoek == 0.0 else 66.0, hoek)
            r = knip()
            stap(f"{naam}: tweede snede lukt", r == {"FINISHED"} and len(stukken()) == 3, f"{r} {LAATSTE[0]!r}")
            log(f"{naam}: meldingen na 2 {inst.meldingen!r}")
            keur(f"{naam} tweede", stukken(), 0 if hoek > 10.0 else 1)
    lijst = begin(3.0, naven=False)
    vlak(lijst[0], 50.0, 0.0)
    r = knip()
    stap("dun vrij, vinkje uit: twee groene stukken zonder gaten", r == {"FINISHED"} and len(stukken()) == 2 and
         all(o.get("sj_status") == "groen" and not vrije_gaten(o) for o in stukken()))
    bpy.context.scene.split_joints.naven = True


if __name__ == "__main__":
    import traceback
    args = sys.argv[sys.argv.index("--") + 1:]
    try:
        bpy.ops.extensions.package_install_files(filepath=args[0], repo="user_default", enable_on_install=True)
        alles()
    except Exception:
        traceback.print_exc()
        fouten.append("onverwachte fout")
    log(f"KLAAR {len(fouten)} FOUT {fouten}")
    sys.exit(1 if fouten else 0)
