"""Pro 1.2.10, issue 410 (kopersreis Iris 28 nov): kogelpreset na Shift + rechtsklik, aangeroepen vanuit test_betaald.

Shift + rechtsklik zet de cursor op de huid met de Z-as naar de kijker. Eerst zei Shoulder daar "Too thin here for a
ball joint" op een arm van 36 mm. Nagespeeld op een staaf (straal 18 mm, lengte 100, lid langs wereld-X), kijk van
voren (+Y). De achtergrond heeft geen 3D-weergave, dus gewricht.kijk_regio geeft hier een vaste kijk terug.
(a) Shoulder, cursor op de voorkant bij x = 20: kogel geplaatst (twee delen, niet rood), as langs de staaf (< 3 graden),
    gericht naar het eind (+X, deel B is het lid), snijpunt in het midden (< 0,5 mm van de as);
(b) Hip op dezelfde manier: geplaatst;
(c) 1.2.11, issue 419: Shoulder met de cursor binnen de staaf en een vooraanzicht: punt blijft, as langs de staaf
    (eerst langs de kijkrichting, dwars door de arm: het hele figuur in een voor- en achterhelft), deel B het eind;
(c2) Place joint (geen preset) met de cursor binnen de staaf: punt en as zoals de kern (kijkrichting);
(c3) Shoulder binnen de staaf, maar je kijkt langs de staaf (+X): as blijft de kijkrichting;
(d) Neck (Daan M1 in #425): staand figuur (lijf, nek, hoofd uit één gesloten draaivorm), cursor op de voorkant van de
    nek: Good fit, as omhoog langs de nek, snijpunt in het midden van de nek, deel B is het hoofd."""
import math
import sys

import bmesh
import bpy
from mathutils import Euler, Vector

import figuren
from hulp_scharnier import cursor as _cursor

KIJK = Vector((0, 1, 0))


class _Kijk:
    view_rotation = Euler((math.pi / 2, 0, 0)).to_quaternion()  # vooraanzicht: kijkt naar +Y, omhoog +Z


def _staaf():
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)
    figuren.mm_scene()
    inst = bpy.context.scene.click_joints
    inst.speling_mm = 0.2
    inst.as_bron = "KIJK"
    inst.kogel_auto = True
    staaf = figuren.staaf("arm", 18.0, 100.0)
    figuren.maak_actief(staaf)
    return staaf


def _nekfiguur():
    """Staand figuur langs Z als één gesloten draaivorm om de Z-as: lijf straal 30 (z -40 tot 30), nek straal 12
    (z 30 tot 50), hoofd een bol met straal 22 rond z = 68 (top op z = 90)."""
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)
    figuren.mm_scene()
    inst = bpy.context.scene.click_joints
    inst.speling_mm = 0.2
    inst.as_bron = "KIJK"
    inst.kogel_auto = True
    profiel = [(30.0, -40.0), (30.0, 30.0), (12.0, 30.0), (12.0, 45.0)]
    begin = math.asin((50.0 - 68.0) / 22.0)
    for i in range(25):
        a = begin + (math.radians(88.0) - begin) * i / 24
        profiel.append((22.0 * math.cos(a), 68.0 + 22.0 * math.sin(a)))
    bm = bmesh.new()
    n = 96
    ringen = [[bm.verts.new((r * math.cos(2 * math.pi * k / n), r * math.sin(2 * math.pi * k / n), z)) for k in range(n)]
              for r, z in profiel]
    bm.faces.new(list(reversed(ringen[0])))
    bm.faces.new(ringen[-1])
    for a, b in zip(ringen, ringen[1:]):
        for k in range(n):
            bm.faces.new((a[k], a[(k + 1) % n], b[(k + 1) % n], b[k]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bmesh.ops.triangulate(bm, faces=bm.faces[:])
    me = bpy.data.meshes.new("nek")
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new("nek", me)
    bpy.context.scene.collection.objects.link(ob)
    figuren.maak_actief(ob)
    return ob


def _midden(ob):
    return sum((ob.matrix_world @ Vector(c) for c in ob.bound_box), Vector()) / 8.0


def _nek(stap, naar_kijker):
    _nekfiguur()
    hit = bpy.context.scene.ray_cast(bpy.context.evaluated_depsgraph_get(), Vector((0.37, -60.0, 40.0)), KIJK)
    p = hit[1] if hit[0] else Vector((0.37, -12.0, 40.0))
    _cursor(p, *naar_kijker)
    uitslag = _preset("NECK")
    a, b = bpy.data.objects.get("nek_A"), bpy.data.objects.get("nek_B")
    ok = uitslag == {"FINISHED"} and a is not None and b is not None and b.get("cj_passing") == "groen"
    stap("kogel NECK na Shift-klik op de nek: geplaatst, Good fit", ok,
         f"{uitslag} punt {tuple(round(c, 2) for c in p)} passing {b.get('cj_passing') if b else None}")
    if not ok:
        return
    as_ = Vector(b["cj_as"]).normalized()
    sp = Vector(b["cj_snijpunt"])
    stap("kogel NECK: as omhoog langs de nek (< 3 graden van +Z)", math.degrees(math.acos(min(1.0, as_.z))) < 3.0,
         f"as {tuple(round(c, 3) for c in as_)}, bijgesteld '{b.get('cj_bijgesteld', '')}'")
    stap("kogel NECK: snijpunt in het midden van de nek (< 0.5 mm) en in de nek (z 30 tot 50)",
         math.hypot(sp.x, sp.y) < 0.5 and 30.0 < sp.z < 50.0, f"snijpunt {tuple(round(c, 2) for c in sp)}")
    stap("kogel NECK: deel B is het hoofd (boven, kleiner dan het lijf)",
         _midden(b).z > _midden(a).z and b.dimensions.z < a.dimensions.z,
         f"A {tuple(round(c) for c in a.dimensions)} B {tuple(round(c) for c in b.dimensions)}")


def _huidpunt(x):
    hit = bpy.context.scene.ray_cast(bpy.context.evaluated_depsgraph_get(), Vector((x, -60.0, 0.37)), KIJK)
    return hit[1] if hit[0] else Vector((x, -18.0, 0.37))


def _preset(deel):
    try:
        return bpy.ops.click_joints.plaats_preset(deel=deel)
    except RuntimeError as fout:
        print(f"[cj-betaald] melding: {fout}")
        return {"CANCELLED"}


def toets(stap, eigen):
    gewricht = sys.modules[eigen + ".gewricht"]
    oud = gewricht.kijk_regio
    gewricht.kijk_regio = lambda _context: _Kijk()
    naar_kijker = (Vector((1, 0, 0)), Vector((0, 0, 1)), Vector((0, -1, 0)))  # cursor-Z naar de kijker
    try:
        for deel in ("SHOULDER", "HIP"):
            _staaf()
            p = _huidpunt(20.0)
            _cursor(p, *naar_kijker)
            uitslag = _preset(deel)
            a, b = bpy.data.objects.get("arm_A"), bpy.data.objects.get("arm_B")
            ok = uitslag == {"FINISHED"} and a is not None and b is not None and b.get("cj_passing") != "rood"
            stap(f"kogel {deel} na Shift-klik op de huid: geplaatst", ok,
                 f"{uitslag} punt {tuple(round(c, 2) for c in p)} passing {b.get('cj_passing') if b else None}")
            if not ok:
                continue
            as_ = Vector(b["cj_as"]).normalized()
            hoek = math.degrees(math.acos(min(1.0, as_.x)))
            sp = Vector(b["cj_snijpunt"])
            stap(f"kogel {deel}: as langs het lid naar het eind (< 3 graden van +X)", hoek < 3.0,
                 f"as {tuple(round(c, 3) for c in as_)}, bijgesteld '{b.get('cj_bijgesteld', '')}'")
            stap(f"kogel {deel}: snijpunt in het midden van het lid (< 0.5 mm)", math.hypot(sp.y, sp.z) < 0.5,
                 f"snijpunt {tuple(round(c, 2) for c in sp)}")
            stap(f"kogel {deel}: deel B is het eind van het lid", b.dimensions.x < a.dimensions.x,
                 f"A {tuple(round(c) for c in a.dimensions)} B {tuple(round(c) for c in b.dimensions)}")
        binnen = Vector((20.0, -4.0, 3.0))
        # (c) issue 419: preset met de cursor binnen het lid, vooraanzicht
        _staaf()
        _cursor(binnen, *naar_kijker)
        uitslag = _preset("SHOULDER")
        a, b = bpy.data.objects.get("arm_A"), bpy.data.objects.get("arm_B")
        ok = uitslag == {"FINISHED"} and a is not None and b is not None and b.get("cj_passing") != "rood"
        stap("kogel SHOULDER met de cursor binnen het lid, vooraanzicht: geplaatst", ok,
             f"{uitslag} passing {b.get('cj_passing') if b else None}")
        if ok:
            as_ = Vector(b["cj_as"]).normalized()
            sp = Vector(b["cj_snijpunt"])
            stap("kogel SHOULDER binnen: as langs het lid naar het eind (< 3 graden van +X), punt blijft",
                 math.degrees(math.acos(min(1.0, as_.x))) < 3.0 and (sp - binnen).length < 0.1,
                 f"as {tuple(round(c, 3) for c in as_)} snijpunt {tuple(round(c, 2) for c in sp)} "
                 f"bijgesteld '{b.get('cj_bijgesteld', '')}'")
            stap("kogel SHOULDER binnen: geen voor- en achterhelft, deel B is het eind van het lid",
                 b.dimensions.x < a.dimensions.x and abs(b.dimensions.y - a.dimensions.y) < 1.0,
                 f"A {tuple(round(c) for c in a.dimensions)} B {tuple(round(c) for c in b.dimensions)}")
        # (c2) Place joint zelf: kern ongewijzigd
        _staaf()
        _cursor(binnen, *naar_kijker)
        uitslag = bpy.ops.click_joints.plaats()
        b = bpy.data.objects.get("arm_B") or next((o for o in bpy.data.objects if o.name.endswith("_joint_too_thin")), None)
        as_ = Vector(b["cj_as"]).normalized() if b is not None and "cj_as" in b else Vector()
        sp = Vector(b["cj_snijpunt"]) if b is not None and "cj_snijpunt" in b else Vector((1e9, 0, 0))
        stap("Place joint met de cursor binnen het lid: punt en as zoals de kern (kijkrichting)",
             b is not None and (as_ - KIJK).length < 1e-6 and (sp - binnen).length < 0.1 and not b.get("cj_bijgesteld"),
             f"{uitslag} as {tuple(round(c, 3) for c in as_)} snijpunt {tuple(round(c, 2) for c in sp)}")
        # (c3) preset binnen, maar je kijkt langs het lid: kijkrichting blijft
        langs = Vector((1, 0, 0))

        class _KijkLangs:
            view_rotation = langs.to_track_quat("-Z", "Y")

        gewricht.kijk_regio = lambda _context: _KijkLangs()
        _staaf()
        _cursor(binnen, Vector((0, -1, 0)), Vector((0, 0, 1)), Vector((-1, 0, 0)))  # cursor-Z naar de kijker
        uitslag = _preset("SHOULDER")
        b = bpy.data.objects.get("arm_B") or next((o for o in bpy.data.objects if o.name.endswith("_joint_too_thin")), None)
        as_ = Vector(b["cj_as"]).normalized() if b is not None and "cj_as" in b else Vector()
        stap("kogel SHOULDER binnen, je kijkt langs het lid: as blijft de kijkrichting",
             b is not None and (as_ - langs).length < 1e-6 and not b.get("cj_bijgesteld"),
             f"{uitslag} as {tuple(round(c, 3) for c in as_)}")
        gewricht.kijk_regio = lambda _context: _Kijk()
        _nek(stap, naar_kijker)
    finally:
        gewricht.kijk_regio = oud
