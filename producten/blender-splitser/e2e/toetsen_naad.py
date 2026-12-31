"""Follow the shape (1.1.26): the free cut whose seam runs through a groove of the model. Runs alone:
    blender -b --factory-startup --python e2e/toetsen_naad.py -- <zip>
or from test_kern.py (alles).

The model has a known answer: a round body with a V groove around it that is tilted 12 degrees, while the cut plane lies
flat. An arm hangs from the upper half, 4 mm beside the body: it goes past the plane and must stay whole. Measured on the
meshes: the seam lies in the groove, both parts are watertight and green, the holes sit on the curved face at both sides,
the numbers are engraved, and nothing is lost."""
import importlib
import json
import math
import os
import sys

import bmesh
import bpy
import numpy as np
from mathutils import Matrix, Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import modellen  # noqa: E402
from hulp import boom, dicht, fouten, log, pen_objecten, stap, stukken  # noqa: E402
from toetsen_vrij import LAATSTE, knip  # noqa: E402

R, HOOG, MIDDEN, SCHUIN, DIEP = 20.0, 100.0, 50.0, math.radians(12.0), 2.5


def _vlak_z(x):
    return MIDDEN + math.tan(SCHUIN) * x


def lijf(rond=96, lagen=100, arm=True, hol=0.0, naam="Body", keer=1.0):
    """Body with the tilted groove. hol: wall in mm of a tube open at both ends; keer: Blender units per mm."""
    bm = bmesh.new()

    def ringen(straal, groef):
        uit = []
        for j in range(lagen + 1):
            z0 = HOOG * j / lagen
            ring = []
            for i in range(rond):
                h = 2 * math.pi * i / rond
                r = straal
                if groef:
                    r -= max(0.0, DIEP - abs(z0 - _vlak_z(straal * math.cos(h))))
                ring.append(bm.verts.new((r * math.cos(h) * keer, r * math.sin(h) * keer, z0 * keer)))
            uit.append(ring)
        return uit
    buiten = ringen(R, True)
    lijst = [(buiten, False)] + ([(ringen(R - hol, False), True)] if hol else [])
    for rr, om in lijst:
        for a, b in zip(rr, rr[1:]):
            for i in range(rond):
                k = (i + 1) % rond
                f = (a[i], a[k], b[k], b[i])
                bm.faces.new(f[::-1] if om else f)
    if hol:
        for kant, om in ((0, True), (-1, False)):
            for i in range(rond):
                k = (i + 1) % rond
                f = (buiten[kant][i], buiten[kant][k], lijst[1][0][kant][k], lijst[1][0][kant][i])
                bm.faces.new(f[::-1] if om else f)
    else:
        bm.faces.new(buiten[0][::-1])
        bm.faces.new(buiten[-1])
    ob = modellen._object(naam, bm)
    if arm:
        dingen = []
        for lo, hi in (((15, -5, 85), (34, 5, 95)), ((24, -5, 20), (34, 5, 94))):
            b2 = bmesh.new()
            bmesh.ops.create_cube(b2, size=1.0)
            for v in b2.verts:
                v.co = Vector([(lo[i] + (hi[i] - lo[i]) * (v.co[i] + 0.5)) * keer for i in range(3)])
            dingen.append(modellen._object("Arm", b2))
        for d in dingen:
            m = ob.modifiers.new("u", "BOOLEAN")
            m.operation, m.solver, m.object = "UNION", "EXACT", d
        dg = bpy.context.evaluated_depsgraph_get()
        me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
        ob.modifiers.clear()
        ob.data = me
        for d in dingen:
            bpy.data.objects.remove(d)
    return ob


def begin(reik=8.0, volg=True, **maak):
    """A new scene with the body as one piece, Follow the shape on. Returns (piece, settings)."""
    modellen.mm_scene()
    inst = bpy.context.scene.split_joints
    inst.printer, inst.speling_mm = "A1", 0.2
    inst.volg, inst.volg_mm = volg, reik
    keer = maak.get("keer", 1.0)
    if keer != 1.0:
        bpy.context.scene.unit_settings.system = "METRIC"
        bpy.context.scene.unit_settings.scale_length = 0.001 / keer
    modellen.actief(lijf(**maak))
    bpy.ops.split_joints.plan()
    bpy.ops.split_joints.split()
    return stukken()[0], inst


def vlak(stuk, z=MIDDEN, half=22.0, keer=1.0, graden=0.0, x=0.0):
    modellen.actief(stuk)
    bpy.ops.split_joints.vrije_snede_erbij()
    s = bpy.context.view_layer.objects.active
    s.data.clear_geometry()
    h = half * keer
    s.data.from_pydata([(-h, -h, 0), (h, -h, 0), (h, h, 0), (-h, h, 0)], [], [(0, 1, 2, 3)])
    s.matrix_world = Matrix.Translation(Vector((x * keer, 0.0, z * keer)) + Vector(stuk.delta_location)) @ Matrix.Rotation(math.radians(graden), 4, "Y")
    bpy.context.view_layer.update()
    modellen.actief(s)
    return s


def punten(ob, keer=1.0):
    return np.array([tuple(v.co) for v in ob.data.vertices]) / keer


def rand(ob, keer=1.0):
    """The points of the skin right at the seam: on the body and on an edge between the skin and the cut face."""
    me = ob.data
    p = punten(ob, keer)
    bm = bmesh.new()
    bm.from_mesh(me)
    uit = set()
    for e in bm.edges:
        if len(e.link_faces) == 2:
            n = [f.normal for f in e.link_faces]
            if sorted((abs(n[0].z) > 0.8, abs(n[1].z) > 0.8)) == [False, True]:
                uit.update(v.index for v in e.verts)
    bm.free()
    q = p[sorted(uit)]
    r = np.hypot(q[:, 0], q[:, 1])
    return q[(r > R - DIEP - 1.0) & (r < R + 0.5) & (np.abs(q[:, 2] - MIDDEN) < 12.0)]


def controle(naam, a, b, v_voor, keer=1.0, gaten=True):
    for o in (a, b):
        ok, slecht, _v = dicht(o)
        stap(f"naad {naam} stuk {o['sj_stuk']}: waterdicht en groen", ok and o["sj_status"] == "groen",
             f"slecht {slecht}, {o['sj_status']}, wand {o['sj_wand_mm']}, stappen {list(o['sj_fout_stappen'])}")
    ga, gb = ([g for g in json.loads(o["sj_gaten"]) if g.get("vrij") and g["buur"] in (a["sj_stuk"], b["sj_stuk"])]
              for o in (a, b))  # only the holes of this seam
    weg = sum(math.pi * g["r_gat"] ** 2 * g["diepte"] for g in ga + gb)
    na = (dicht(a)[2] + dicht(b)[2]) / keer ** 3
    stap(f"naad {naam}: samen even groot (min gaten en nummers)", v_voor - weg - 200 < na < v_voor - 0.9 * weg,
         f"voor {v_voor:.0f}, na {na:.0f}, gaten {weg:.0f}")
    if gaten:
        stap(f"naad {naam}: gaten in beide delen, pennen erbij", len(ga) == len(gb) >= 1 and
             sum(int(p["sj_pennen"]) for p in pen_objecten()) == len(ga), f"{len(ga)} / {len(gb)}")
    for o, gs, kant in ((a, ga, -1.0), (b, gb, 1.0)):
        t = boom(o)
        for g in gs:
            n, p = Vector(g["n"]), Vector(g["p"])
            hit = t.ray_cast((p + n * kant * 0.05) * keer, n * kant)
            d = hit[3] / keer + 0.05 if hit[0] is not None else None
            stap(f"naad {naam} stuk {o['sj_stuk']}: gat begint op het gebogen vlak, {g['diepte']:.1f} mm diep",
                 d is not None and abs(d - g["diepte"]) < 0.08, f"gemeten {d}")
            # solid all around the hole, half way down
            e1 = n.orthogonal().normalized()
            e2 = n.cross(e1)
            raak = 0
            for k in range(24):
                h = 2 * math.pi * k / 24
                q = (p + n * kant * g["diepte"] * 0.6 + (e1 * math.cos(h) + e2 * math.sin(h)) * (g["r_gat"] + 0.5)) * keer
                c, nn, _i, _d = t.find_nearest(q)
                raak += (q - c).dot(nn) < 0
            stap(f"naad {naam} stuk {o['sj_stuk']}: rondom het gat zit materiaal", raak == 24, f"{raak} van 24")


def nummers(naam, a, b, vorm, diep):
    """The numbers are really cut into the curved face: points at the bottom of the number, diep under the face."""
    for o, kant in ((a, -1.0), (b, 1.0)):
        for lb in [lb for lb in json.loads(o["sj_labels"]) if lb.get("vrij") and lb["tekst"] in ("1-2", "2-1")]:
            q = punten(o) - np.array((0.0, 0.0, MIDDEN))
            p = np.array(lb["p"]) - (0.0, 0.0, MIDDEN)
            q = q[(np.abs(q[:, :2] - p[:2]) < max(lb["h"], lb["breed"])).all(axis=1)]
            z = (q[:, 2] - vorm.hoogte(q[:, 0], q[:, 1])) * kant
            n = int((np.abs(z - diep) < 0.12).sum())
            stap(f"naad {naam} stuk {o['sj_stuk']}: nummer {lb['tekst']} echt {diep:.1f} mm diep in het gebogen vlak", n >= 30, f"{n} punten op de bodem")


def verschoven():
    """Review of 31 dec 2026: on a piece that the exploded view has moved, the real seam must be the one shown."""
    vs = importlib.import_module("bl_ext.user_default.click_cuts.vrije_snede")
    stuk, inst = begin(volg=False, arm=False)
    vlak(stuk, z=15.0)
    knip()
    if not stap("naad verschoven: eerste rechte snede", len(stukken()) == 2):
        return
    stuk = max(stukken(), key=lambda o: o["sj_midden_mm"][2])
    stuk.delta_location.z += 5.0  # as far as on a bigger model
    los = Vector(stuk.delta_location).length
    stap("naad verschoven: het stuk staat echt ergens anders", los > 3.0, f"{los:.1f} mm")
    v = dicht(stuk)[2]
    inst.volg = True
    s = vlak(stuk)
    vorm, _w = vs.zoek_naad(stuk, s, 1.0, inst.volg_mm)
    lus = vorm.lus.copy()
    oud = [o for o in stukken() if o is not stuk]
    r = knip()
    if not stap("naad verschoven: snijden lukt", r == {"FINISHED"} and len(stukken()) == 3, f"{r} {LAATSTE[0][:90]}"):
        return
    boven = max(stukken(), key=lambda o: o["sj_midden_mm"][2])
    for o in [o for o in stukken() if o not in oud]:
        q = rand(o)
        stap(f"naad verschoven stuk {o['sj_stuk']}: naad in de groef", len(q) > 40 and np.abs(q[:, 2] - _vlak_z(q[:, 0])).max() < 1.3,
             f"hoogstens {np.abs(q[:, 2] - _vlak_z(q[:, 0])).max() if len(q) else -1:.2f} mm ernaast")
        d = np.sqrt(((q[:, None] - (lus + (0, 0, MIDDEN))[None]) ** 2).sum(axis=2)).min(axis=1)
        stap(f"naad verschoven stuk {o['sj_stuk']}: naad ligt op de voorbeeldlijn", d.max() < 1.3, f"hoogstens {d.max():.2f} mm")
    controle("verschoven", max((o for o in stukken() if o not in oud and o is not boven), key=lambda o: o["sj_stuk"]), boven, v, gaten=False)
    stap("naad verschoven: een regel over steun", "may need supports" in inst.meldingen, inst.meldingen[:120])


def alles(uitmap=None):
    verschoven()
    vs = importlib.import_module("bl_ext.user_default.click_cuts.vrije_snede")
    naad = vs.naad
    # 1. the known answer
    stuk, inst = begin()
    v = dicht(stuk)[2]
    s = vlak(stuk)
    r = bpy.ops.split_joints.toon_naad()
    vorm = vs.naad_klaar(stuk, s)
    if not stap("naad: Show seam vindt een naad", r == {"FINISHED"} and vorm is not None, f"{r}"):
        return
    fout = np.abs(vorm.lus[:, 2] + MIDDEN - (MIDDEN + math.tan(SCHUIN) * vorm.lus[:, 0]))
    stap("naad: voorbeeldlijn ligt in de groef", fout.max() < 1.0, f"hoogstens {fout.max():.2f} mm ernaast")
    tris, _m = vs._eraf_wereld(stuk, s)
    lz = np.array([p for p in tris]) if tris else np.zeros((1, 3))
    stap("naad: het oplichtende deel is de bovenste helft met de arm", bool(tris) and lz[:, 2].max() > 99 and
         19 < lz[np.hypot(lz[:, 0], lz[:, 1]) > 26][:, 2].min() < 21 and lz[np.hypot(lz[:, 0], lz[:, 1]) < 21][:, 2].min() > 44,
         f"z {lz[:, 2].min():.1f} tot {lz[:, 2].max():.1f}")
    r = knip()
    lijst = stukken()
    if not stap("naad: snijden lukt", r == {"FINISHED"} and len(lijst) == 2, f"{r} {len(lijst)} {LAATSTE[0]}"):
        return
    a, b = lijst
    controle("groef", a, b, v)
    for o in (a, b):
        q = rand(o)
        f = np.abs(q[:, 2] - _vlak_z(q[:, 0]))
        stap(f"naad stuk {o['sj_stuk']}: de echte naad ligt in de groef", len(q) > 40 and f.max() < 1.3 and np.ptp(q[:, 2]) > 5.0,
             f"{len(q)} punten, hoogstens {f.max() if len(f) else -1:.2f} mm ernaast, hoogteverschil {np.ptp(q[:, 2]) if len(q) else 0:.1f}")
    pa, pb = punten(a), punten(b)
    stap("naad: de arm naast het lijf blijft heel, aan het bovenste deel", pb[pb[:, 0] > 23][:, 2].min() < 20.1 and pa[:, 0].max() < 21,
         f"arm vanaf z {pb[pb[:, 0] > 23][:, 2].min():.1f}, onderste deel tot x {pa[:, 0].max():.1f}")
    lab = [lb for o in (a, b) for lb in json.loads(o["sj_labels"]) if lb.get("vrij")]
    stap("naad: nummers op beide vlakken", sorted(lb["tekst"] for lb in lab) == ["1-2", "2-1"], f"{[lb['tekst'] for lb in lab]}")
    nummers("groef", a, b, vorm, inst.label_diepte_mm)
    # 2. a second cut in the lower part: the old holes stay where they are, and too close is refused
    g = [g for g in json.loads(a["sj_gaten"])]
    vlak(a, z=MIDDEN - 5.0)
    r = knip()
    stap("naad: tweede snede door een pengat geweigerd", r == {"CANCELLED"} and "pin hole" in LAATSTE[0], f"{r} {LAATSTE[0][:90]}")
    for o in [o for o in bpy.context.scene.objects if o.get("sj_vrij")]:
        bpy.data.objects.remove(o)
    vlak(a, z=22.0)
    r = knip()
    lijst = stukken()
    if stap("naad: tweede snede eronder lukt", r == {"FINISHED"} and len(lijst) == 3, f"{r} {LAATSTE[0][:90]}"):
        boven = max((o for o in lijst if o is not b), key=lambda o: o["sj_midden_mm"][2])
        zelfde = [h for h in json.loads(boven["sj_gaten"]) if any((Vector(h["p"]) - Vector(k["p"])).length < 1e-3 for k in g)]
        stap("naad: oude gaten horen bij het bovenste van de twee", len(zelfde) == len(g), f"{len(zelfde)} van {len(g)}")
        stap("naad: alle drie groen", all(o["sj_status"] == "groen" for o in lijst), f"{[o['sj_status'] for o in lijst]}")
    if uitmap:
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(uitmap, "naad.blend"))

    # 3. switched off: flat, as before
    stuk, inst = begin(volg=False, arm=False)
    vlak(stuk)
    r = knip()
    q = rand(stukken()[0])
    stap("naad uit: de snede blijft recht", r == {"FINISHED"} and len(q) and np.ptp(q[:, 2]) < 0.02, f"{r}, {np.ptp(q[:, 2]) if len(q) else -1:.3f}")

    # 4. Flip side: the lower half comes off, the seam stays in the groove
    stuk, inst = begin(arm=False)
    v = dicht(stuk)[2]
    vlak(stuk)
    bpy.ops.split_joints.vrije_snede_om()
    r = knip()
    if stap("naad Flip side: snijden lukt", r == {"FINISHED"} and len(stukken()) == 2, f"{r} {LAATSTE[0][:90]}"):
        a, b = stukken()
        stap("naad Flip side: het nieuwe deel is de onderkant", punten(b)[:, 2].min() < 0.1 and punten(a)[:, 2].max() > 99.9)
        q = rand(b)
        stap("naad Flip side: naad in de groef", len(q) > 40 and np.abs(q[:, 2] - _vlak_z(q[:, 0])).max() < 1.3)

    # 5. a scene in meters
    stuk, inst = begin(arm=False, keer=0.001)
    v = dicht(stuk)[2] / 1e-9
    vlak(stuk, keer=0.001)
    r = knip()
    if stap("naad in meters: snijden lukt", r == {"FINISHED"} and len(stukken()) == 2, f"{r} {LAATSTE[0][:90]}"):
        a, b = stukken()
        controle("meters", a, b, v, keer=0.001)

    # 6. a thin wall: no bosses on a curved face, so no pins, but closed parts and a note
    stuk, inst = begin(arm=False, hol=4.5)
    vlak(stuk)
    r = knip()
    if stap("naad dunne wand: snijden lukt", r == {"FINISHED"} and len(stukken()) == 2, f"{r} {LAATSTE[0][:90]}"):
        stap("naad dunne wand: beide delen dicht en groen", all(o["sj_status"] == "groen" for o in stukken()), f"{[(o['sj_status'], o['sj_foute_randen']) for o in stukken()]}")
        stap("naad dunne wand: een regel dat hier lijm nodig is", "Glue this joint" in inst.meldingen, inst.meldingen[:120])

    # 7. refused, the piece stays whole: a rectangle inside the body, and a plane beside it
    stuk, inst = begin(arm=False)
    vlak(stuk, half=12.0)
    r = knip()
    stap("naad: te kleine rechthoek geweigerd met reden", r == {"CANCELLED"} and len(stukken()) == 1 and "Follow the shape" in LAATSTE[0], f"{r} {LAATSTE[0][:120]}")
    for o in [o for o in bpy.context.scene.objects if o.get("sj_vrij")]:
        bpy.data.objects.remove(o)
    vlak(stuk, x=200.0)
    r = knip()
    stap("naad: vlak naast het stuk geweigerd", r == {"CANCELLED"} and len(stukken()) == 1, f"{r}")

    # 8. a model of a few big faces: the seam may run over a face, the cut works and stays closed
    modellen.mm_scene()
    inst = bpy.context.scene.split_joints
    inst.printer, inst.volg, inst.volg_mm = "A1", True, 6.0
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=40.0)
    modellen.actief(modellen._object("Cube", bm))
    bpy.ops.split_joints.plan()
    bpy.ops.split_joints.split()
    stuk = stukken()[0]
    v = dicht(stuk)[2]
    vlak(stuk, z=float(punten(stuk)[:, 2].mean()), half=25.0)
    r = knip()
    if stap("naad kubus: snijden lukt", r == {"FINISHED"} and len(stukken()) == 2, f"{r} {LAATSTE[0][:120]}"):
        controle("kubus", *stukken(), v)

    # 9. loose parts of the mathematics
    P = np.array([(0.0, 0, 0), (40, 0, 0), (0, 40, 0), (0, 0, 40)])
    T = np.array([(0, 2, 1), (0, 1, 3), (0, 3, 2), (1, 2, 3)])
    P2, T2 = naad.fijner(P, T, 3.0, 10.0, 50.0, 50.0)
    e, _w, tel = naad._uniek(naad._zijden(T2), len(P2))

    def inhoud(P, T):
        return float(np.einsum("ij,ij->i", P[T[:, 0]], np.cross(P[T[:, 1]], P[T[:, 2]])).sum() / 6.0)
    stap("naad fijner: dicht en dezelfde inhoud", (tel == 2).all() and abs(inhoud(P2, T2) - inhoud(P, T)) < 1e-6 and len(T2) > 100,
         f"{len(T2)} driehoeken, {inhoud(P2, T2):.3f}")
    inst.volg = False


if __name__ == "__main__":
    import traceback
    try:
        args = sys.argv[sys.argv.index("--") + 1:]
        bpy.ops.extensions.package_install_files(filepath=args[0], repo="user_default", enable_on_install=True)
        alles(args[1] if len(args) > 1 else None)
    except Exception:
        traceback.print_exc()
        fouten.append("onverwachte fout")
    log(f"KLAAR {len(fouten)} FOUT {fouten}")
