"""Toets (14 dec, kan-punt K3 van keuring 2026-12-14-verschoven-straal): Pro op een lid of figuur dat NIET op de
wereldoorsprong staat, maar verplaatst en gedraaid.

Gratis 0.1.12 repareerde "Too thin" bij een staaf naast de oorsprong (passing.straal). Pro heeft eigen ray_cast-aanroepen
(betaald/rig.py, scharnier_vorm.py, scharnier_neus.py, scharnier_boog.py) die daar niet door gaan. Deze toets eist dat
Place hinge en Figure from rig verplaatst en gedraaid hetzelfde geven als op de oorsprong:
- Place hinge (stand 115) op een staaf (straal 5, 128 punten) en op de standaardcilinder van Blender (32 punten,
  straal 6): op de oorsprong, als object verplaatst plus gedraaid, en als meshdata verplaatst plus gedraaid. Elke plek:
  FINISHED, twee gesloten delen, Good fit, en knokkelstraal, wighoek en gemeten eindstop gelijk aan de oorsprong.
- Figure from rig op de pop van toetsen_rig (twee benen, rig met dij en scheen): op de oorsprong, verplaatst, en
  verplaatst plus gedraaid om Z (de pop blijft rechtop). Zelfde gewrichten (naam, soort, herkomst) en eindstop.
Gebruik los: blender -b --factory-startup --python e2e/toetsen_pro_verschoven.py -- <betaalde zip>
In de suite: test_betaald.py roept toets(stap, eigen) aan."""
import math
import os
import sys

import bpy
from mathutils import Matrix, Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import figuren  # noqa: E402
from hulp_scharnier import cursor as _cursor  # noqa: E402

# Verplaatst en gedraaid om drie assen: geen coördinaat blijft 0, geen as blijft langs een wereldas.
M_SCHUIN = (Matrix.Translation((37.0, -24.0, 15.0)) @ Matrix.Rotation(math.radians(35), 4, "Z")
            @ Matrix.Rotation(math.radians(-20), 4, "X") @ Matrix.Rotation(math.radians(10), 4, "Y"))
# Een figuur blijft rechtop: verplaatst, en verplaatst plus gedraaid om Z.
M_FIG = (("verplaatst", Matrix.Translation((41.0, -26.0, 13.0))),
         ("verplaatst en gedraaid", Matrix.Translation((41.0, -26.0, 13.0)) @ Matrix.Rotation(math.radians(25), 4, "Z")))
TOL_MM = 0.02
TOL_GRADEN = 0.5
# Kogel (heup): het bereik is het kleinste van 8 richtingen loodrecht op de as, en die richtingen hangen aan
# as.orthogonal() in wereldruimte (uit_elkaar.richtingen, kern). Draait het figuur 25 graden om Z, dan meet de kern
# 8 andere richtingen op dezelfde heup; het paneel rondt dan naar beneden af op hele graden. GEZIEN 14 dec, 5.3.0:
# Left hip 9 op de oorsprong, 10 gedraaid. Dat is geen straal die mist (dan valt het gewricht weg of wordt het
# Too thin), dus voor een kogel 2 graden ruimte; een scharnier houdt TOL_GRADEN.
TOL_KOGEL_GEDRAAID = 2.0


def _leeg():
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)
    figuren.mm_scene()


def _lid(soort):
    """Lid langs X met het midden op de oorsprong."""
    if soort == "staaf":
        return figuren.staaf("vlid", 5.0)
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=6, depth=40, location=(0, 0, 0),
                                        rotation=(0, math.pi / 2, 0))
    ob = bpy.context.active_object
    ob.name = "vlid"
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
    return ob


def _scharnier(stap, eigen, soort, plek):
    _leeg()
    inst = bpy.context.scene.click_joints
    inst.speling_mm, inst.as_bron, inst.uit_elkaar = 0.2, "CURSOR", False
    ob = _lid(soort)
    m = Matrix.Identity(4) if plek == "oorsprong" else M_SCHUIN
    if plek == "meshdata":
        ob.data.transform(M_SCHUIN)
    elif plek == "object":
        ob.matrix_world = M_SCHUIN
    figuren.maak_actief(ob)
    rot = m.to_3x3()
    _cursor(m.to_translation(), rot @ Vector((0, 1, 0)), rot @ Vector((0, 0, 1)), rot @ Vector((1, 0, 0)))
    try:
        uitslag = bpy.ops.click_joints.plaats_scharnier(stand="115")
    except RuntimeError as e:
        uitslag = f"fout {e}"
    a, b = bpy.data.objects.get("vlid_A"), bpy.data.objects.get("vlid_B")
    label = f"Place hinge {soort}, {plek}"
    if uitslag != {"FINISHED"} or a is None or b is None:
        print(f"[cj-betaald] VERSCHOVEN {label}: {uitslag}", flush=True)
        stap(f"{label}: geplaatst", False, str(uitslag))
        return None
    gesloten = sys.modules[eigen + ".gesloten"]
    pas = [o.get("cj_passing") for o in (a, b)]
    uit = {"r": float(b.get("cj_knokkel_r", -1)), "wig": float(b.get("cj_wig_graden", -1)),
           "stop": float(b.get("cj_bereik_graden", -1))}
    print(f"[cj-betaald] VERSCHOVEN {label}: passing {pas} R {uit['r']:.4f} wig {uit['wig']:.3f} "
          f"stop {uit['stop']:.2f}", flush=True)
    stap(f"{label}: geplaatst, twee gesloten delen, Good fit",
         gesloten.is_gesloten(a)[0] and gesloten.is_gesloten(b)[0] and pas == ["groen", "groen"], str(pas))
    return uit


def toets_scharnier(stap, eigen):
    for soort in ("staaf", "cilinder"):
        basis = _scharnier(stap, eigen, soort, "oorsprong")
        for plek in ("object", "meshdata"):
            uit = _scharnier(stap, eigen, soort, plek)
            if basis is None or uit is None:
                stap(f"Place hinge {soort}, {plek}: maten gelijk aan de oorsprong", False, "niet te vergelijken")
                continue
            ok = (abs(uit["r"] - basis["r"]) <= TOL_MM and abs(uit["wig"] - basis["wig"]) <= TOL_GRADEN
                  and abs(uit["stop"] - basis["stop"]) <= TOL_GRADEN)
            stap(f"Place hinge {soort}, {plek}: maten gelijk aan de oorsprong", ok, f"oorsprong {basis} hier {uit}")


def _figuur(eigen, m):
    import toetsen_rig
    _leeg()
    inst = bpy.context.scene.click_joints
    inst.speling_mm, inst.as_bron, inst.uit_elkaar, inst.kogel_auto = 0.2, "CURSOR", False, True
    mesh = toetsen_rig.figuur()
    arm = toetsen_rig.rig(mesh)
    mesh.matrix_world = m
    arm.matrix_world = m
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    mesh.select_set(True)
    bpy.context.view_layer.objects.active = mesh
    bpy.context.view_layer.update()
    try:
        r = bpy.ops.click_joints.figuur_uit_rig()
    except RuntimeError as e:
        r = f"fout {e}"
    fig = sys.modules[eigen + ".betaald.figuur"]
    alle = fig.figuur_gewrichten(bpy.context.scene.objects, "pop")
    delen = [o for o in bpy.context.scene.objects if o.get("cj_figuur") == "pop" and o.get("cj_deel")]
    overgeslagen = delen[0].get("cj_rig_overgeslagen", "") if delen else ""
    return r, {x["naam"]: (x["soort"], x["herkomst"], x["graden"]) for x in alle}, overgeslagen


def toets_figuur(stap, eigen):
    r0, basis, over0 = _figuur(eigen, Matrix.Identity(4))
    print(f"[cj-betaald] VERSCHOVEN Figure from rig oorsprong: {r0} {basis} overgeslagen '{over0}'", flush=True)
    stap("Figure from rig op de oorsprong: knieën geplaatst", r0 == {"FINISHED"} and "Left knee" in basis, str(basis))
    for label, m in M_FIG:
        r, uit, over = _figuur(eigen, m)
        print(f"[cj-betaald] VERSCHOVEN Figure from rig {label}: {r} {uit} overgeslagen '{over}'", flush=True)
        def tol(n):
            return TOL_KOGEL_GEDRAAID if basis[n][0] == "BALL" and "gedraaid" in label else TOL_GRADEN
        gelijk = r == r0 and set(uit) == set(basis) and all(
            uit[n][:2] == basis[n][:2] and (uit[n][2] is None) == (basis[n][2] is None)
            and (uit[n][2] is None or abs(uit[n][2] - basis[n][2]) <= tol(n)) for n in basis)
        stap(f"Figure from rig {label}: zelfde gewrichten en eindstop als op de oorsprong", gelijk,
             f"oorsprong {basis} hier {uit}")


def toets_poging2(stap, eigen):
    """Keuring 2026-12-14-pro-exact-eigen-frame (A1): met Exact (4.2) snijdt scharnier.py in het eigen frame. Slaagt
    pas poging 2 (snijvlak 0,013 mm langs het lid), dan moeten draaipunt en eindstop toch in de wereld kloppen: de
    eerste vorm.snij geeft hier zogenaamd een RuntimeError. Alleen met Exact; Manifold heeft één poging. Sinds 14 dec
    is het eigen frame een reddingspoging (scharnier.EIGEN_FRAME); de toets zet die vlag zelf aan."""
    if sys.modules[eigen + ".gewricht"].solver_naam() != "EXACT":
        return
    sch = sys.modules[eigen + ".betaald.scharnier"]
    echt, teller = sch.vorm.snij, [0]

    def nep(*a, **k):
        teller[0] += 1
        if teller[0] == 1:
            raise RuntimeError("toets: eerste poging faalt")
        return echt(*a, **k)
    for plek in ("oorsprong", "object"):
        basis = _scharnier(stap, eigen, "staaf", plek)
        p1 = Vector(bpy.data.objects["vlid_B"]["cj_scharnier_punt"]) if basis else None
        sch.vorm.snij, teller[0] = nep, 0
        sch.EIGEN_FRAME[0] = True
        try:
            uit = _scharnier(stap, eigen, "staaf", plek)
        finally:
            sch.vorm.snij = echt
            sch.EIGEN_FRAME[0] = False
        b = bpy.data.objects.get("vlid_B")
        p2 = Vector(b["cj_scharnier_punt"]) if (uit and b) else None
        ok = (p1 is not None and p2 is not None and teller[0] == 2 and abs((p2 - p1).length - 0.013) < 0.002
              and abs(uit["stop"] - basis["stop"]) <= TOL_GRADEN)
        stap(f"Place hinge staaf, {plek}, pas poging 2: draaipunt 0,013 mm verder en zelfde eindstop", ok,
             f"snedes {teller[0]} punt {p1} -> {p2} stop {basis and basis['stop']} -> {uit and uit['stop']}")


def toets(stap, eigen):
    toets_scharnier(stap, eigen)
    toets_poging2(stap, eigen)
    toets_figuur(stap, eigen)
    _leeg()


if __name__ == "__main__":
    fouten = []

    def _stap(naam, ok, extra=""):
        print(f"[cj-betaald] {'OK' if ok else 'FOUT'} {naam} {extra}".rstrip(), flush=True)
        if not ok:
            fouten.append(naam)

    zip_pad = sys.argv[sys.argv.index("--") + 1]
    bpy.ops.extensions.package_install_files(filepath=zip_pad, repo="user_default", enable_on_install=True)
    print(f"[cj-betaald] Blender {bpy.app.version_string}")
    toets(_stap, "bl_ext.user_default.click_joints")
    print(f"[cj-betaald] KLAAR VERSCHOVEN {len(fouten)} FOUT", flush=True)
    sys.exit(1 if fouten else 0)
