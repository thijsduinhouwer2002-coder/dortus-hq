"""Pro 1.2.12 (melding Regisseur 29 nov), aangeroepen vanuit test_betaald: bij de knop Knee (figuurpreset) met as-bron
View direction is deel B het eind van het lid, ook als de cursor-Z naar het lijf wijst.

Regisseur zag op een Knight-STL zonder rig (Blender 5.3.0, echte muis) dat de schuif Bend na Knee en Elbow het hele
lijf om de knie draaide: deel B was het lijf, want de lidas volgde de cursor-Z (of de schatting uit de vorm) met een
toevallig teken. Nagespeeld op een draaivorm langs X: lijf straal 45 (x -150 tot -30), lid straal 15 (x -30 tot 90),
kijk van voren (+Y), cursor in het lid bij x = 30.
(a) cursor-Z naar het lijf (-X): scharnier geplaatst, deel B is het eind van het lid (kleiner, rechts van de knie);
(b) cursor-Z naar het eind (+X): zelfde uitslag, en de buigkant gelijk aan (a): de knie buigt naar dezelfde kant;
(c) Shift + rechtsklik (cursor op de voorkant van het lid, Z naar de kijker): deel B is het eind van het lid;
(d) Place hinge zelf (geen preset) met de cursor-Z naar het lijf: zoals de kern, deel B langs de cursor-Z (het lijf)."""
import math
import sys

import bmesh
import bpy
from mathutils import Euler, Vector

import figuren
from hulp_scharnier import cursor as _cursor

KIJK = Vector((0, 1, 0))
KNIE = Vector((30.0, 0.0, 0.0))
TERUG = [False]  # tot 25 dec True met Manifold: de verlies-controle viel hier terug op de oude snede met WARNING


class _Kijk:
    view_rotation = Euler((math.pi / 2, 0, 0)).to_quaternion()  # vooraanzicht: kijkt naar +Y, omhoog +Z


def _figuur():
    """Eén gesloten draaivorm om de X-as: lijf straal 45 (x -150 tot -30), lid straal 15 (x -30 tot 90)."""
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)
    figuren.mm_scene()
    inst = bpy.context.scene.click_joints
    inst.speling_mm = 0.2
    inst.as_bron = "KIJK"
    profiel = [(45.0, -150.0), (45.0, -30.0), (15.0, -30.0), (15.0, 90.0)]
    bm = bmesh.new()
    n = 96
    ringen = [[bm.verts.new((x, r * math.cos(2 * math.pi * k / n), r * math.sin(2 * math.pi * k / n))) for k in range(n)]
              for r, x in profiel]
    bm.faces.new(list(reversed(ringen[0])))
    bm.faces.new(ringen[-1])
    for a, b in zip(ringen, ringen[1:]):
        for k in range(n):
            bm.faces.new((a[k], a[(k + 1) % n], b[(k + 1) % n], b[k]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bmesh.ops.triangulate(bm, faces=bm.faces[:])
    me = bpy.data.meshes.new("lijf")
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new("lijf", me)
    bpy.context.scene.collection.objects.link(ob)
    figuren.maak_actief(ob)
    return ob


def _midden(ob):
    return sum((ob.matrix_world @ Vector(c) for c in ob.bound_box), Vector()) / 8.0


def _plaats(knop):
    try:
        if knop == "PRESET":
            return bpy.ops.click_joints.plaats_preset(deel="KNEE")
        return bpy.ops.click_joints.plaats_scharnier()
    except RuntimeError as fout:
        print(f"[cj-betaald] melding: {fout}")
        return {"CANCELLED"}


def _geval(stap, naam, punt, assen, knop="PRESET", b_eind=True):
    _figuur()
    _cursor(punt, *assen)
    uitslag = _plaats(knop)
    a, b = bpy.data.objects.get("lijf_A"), bpy.data.objects.get("lijf_B")
    ok = uitslag == {"FINISHED"} and a is not None and b is not None
    stap(f"knie {naam}: scharnier geplaatst", ok, f"{uitslag}")
    if not ok:
        return None
    eind = _midden(b).x > _midden(a).x and b.dimensions.x < a.dimensions.x
    wat = "deel B is het eind van het lid" if b_eind else "deel B langs de cursor-Z (het lijf), zoals de kern"
    stap(f"knie {naam}: {wat}", eind == b_eind,
         f"A {tuple(round(c) for c in a.dimensions)} midden x {round(_midden(a).x)}, "
         f"B {tuple(round(c) for c in b.dimensions)} midden x {round(_midden(b).x)}, as {tuple(round(c, 3) for c in b['cj_as'])}")
    # 1.2.12 (#505, keuring Daan #506): hier neemt de stop een rand van het dikke lijf mee (verlies.py), H lukt niet,
    # dus de oude snede, en die zegt dat met een WARNING. Alleen met Manifold; met Exact (4.2) geen controle.
    # 25 dec: sinds de kraag om de lus (een_lid._kraag_om_lus, PR 1276) lukt H hier wel. De verlies-controle vindt dan niets
    # weg en valt niet terug, dus de melding hoort er nu nooit te zijn. Strenger dan eerst, niet soepeler.
    terug = TERUG[0]
    stap(f"knie {naam}: melding zegt {'wel' if terug else 'niet'} dat de snede ver van het gewricht iets veranderde",
         ("away from the joint" in b.get("cj_melding", "")) == terug, f"{b.get('cj_melding')!r}, {b.get('cj_verlies')}")
    return Vector(b["cj_buigkant"]).normalized()


def toets(stap, eigen):
    gewricht = sys.modules[eigen + ".gewricht"]
    scharnier = sys.modules[eigen + ".betaald.scharnier"]  # haalt kijk_regio zelf binnen (from ..gewricht import)
    oud, oud_s = gewricht.kijk_regio, scharnier.kijk_regio
    gewricht.kijk_regio = scharnier.kijk_regio = lambda _context: _Kijk()
    try:
        naar_lijf = (Vector((0, -1, 0)), Vector((0, 0, 1)), Vector((-1, 0, 0)))  # Z naar -X, rechtshandig (X x Y = Z)
        naar_eind = (Vector((0, 1, 0)), Vector((0, 0, 1)), Vector((1, 0, 0)))
        buig_a = _geval(stap, "cursor-Z naar het lijf", KNIE, naar_lijf)
        buig_b = _geval(stap, "cursor-Z naar het eind", KNIE, naar_eind)
        if buig_a is not None and buig_b is not None:
            stap("knie: buigkant gelijk bij cursor-Z naar het lijf en naar het eind", (buig_a - buig_b).length < 1e-4,
                 f"{tuple(round(c, 3) for c in buig_a)} en {tuple(round(c, 3) for c in buig_b)}")
        hit = bpy.context.scene.ray_cast(bpy.context.evaluated_depsgraph_get(), Vector((30.0, -60.0, 0.37)), KIJK)
        huid = hit[1] if hit[0] else Vector((30.0, -15.0, 0.37))
        naar_kijker = (Vector((1, 0, 0)), Vector((0, 0, 1)), Vector((0, -1, 0)))
        _geval(stap, "na Shift-klik op de huid", huid, naar_kijker)
        _geval(stap, "Place hinge (geen preset), cursor-Z naar het lijf", KNIE, naar_lijf, knop="HINGE", b_eind=False)
    finally:
        gewricht.kijk_regio, scharnier.kijk_regio = oud, oud_s
