"""Toets issue 675 (1 dec): een figuur van meer meshes op één rig (lichaam, haar, broek), zoals MPFB dat maakt.

Figuur en rig zoals toetsen_rig.py (twee benen r 7 mm, knie op z = 30, romp tot z = 92). Erbij, elk een eigen mesh met
een eigen Armature-modifier naar dezelfde rig: haar (blok op de romp, tot z = 100) en een broek (twee pijpen r 8,3 mm (1,4 mm ertussen)
van z = 18 tot 56 om de benen, plus een band om de heup). Eisen:
- figuur_delen ziet lichaam + haar + broek; een mesh zonder vlakken op de rig staat bij "left out" met een reden;
- Make watertight (gratis) maakt één dichte mesh met alle drie erin (top op het haar, breedte van de broek), de
  originelen verborgen, de rig erop zonder dat de vorm verschuift;
- Figure from rig (Pro) op het lichaam: de knieën worden geplaatst en de broek is mee gesneden: in het deel onder
  de linkerknie zit broek (punten verder dan 7,6 mm van de beenas tussen z 19 en 29), alle delen gesloten, het haar
  zit in een deel, de originelen zijn verborgen;
- zonder rig: twee geselecteerde meshes gaan samen in Make watertight;
- één mesh zonder delen: geen cj_delen, zoals voor 675.
Gebruik: blender -b --factory-startup --python e2e/toetsen_delen.py -- <betaalde zip>
"""
import importlib
import os
import sys

import bmesh
import bpy
from mathutils import Matrix, Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from toetsen_rig import figuur, gesloten, leeg, rig  # noqa: E402

FOUT = []


def log(t):
    print(f"[cj-delen] {t}", flush=True)


def check(ok, t):
    log(("OK   " if ok else "FOUT ") + t)
    if not ok:
        FOUT.append(t)


def mesh_uit(naam, bouw):
    bm = bmesh.new()
    bouw(bm)
    me = bpy.data.meshes.new(naam)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(naam, me)
    bpy.context.scene.collection.objects.link(ob)
    return ob


def haar(bm):
    bmesh.ops.create_cube(bm, size=1, matrix=Matrix.Translation((0, 0, 94)) @ Matrix.Diagonal((30, 14, 12, 1)))


def broek(bm):
    for x in (-9.0, 9.0):
        bmesh.ops.create_cone(bm, cap_ends=True, segments=32, radius1=8.3, radius2=8.3, depth=38,
                              matrix=Matrix.Translation((x, 0, 37)))
    bmesh.ops.create_cube(bm, size=1, matrix=Matrix.Translation((0, 0, 56)) @ Matrix.Diagonal((38, 20, 8, 1)))


def op_rig(ob, arm):
    ob.modifiers.new("Armature", "ARMATURE").object = arm


def kader_wereld(ob):
    pts = [ob.matrix_world @ v.co for v in ob.data.vertices]
    return (Vector([min(p[i] for p in pts) for i in range(3)]), Vector([max(p[i] for p in pts) for i in range(3)]))


def bouw():
    leeg()
    inst = bpy.context.scene.click_joints
    inst.speling_mm, inst.as_bron, inst.uit_elkaar, inst.kogel_auto = 0.2, "CURSOR", False, True
    lijf = figuur()
    arm = rig(lijf)
    h, b = mesh_uit("haar", haar), mesh_uit("broek", broek)
    op_rig(h, arm)
    op_rig(b, arm)
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    lijf.select_set(True)
    bpy.context.view_layer.objects.active = lijf
    return lijf, h, b, arm


def main():
    zip_pad = sys.argv[sys.argv.index("--") + 1]
    bpy.ops.extensions.package_install_files(filepath=zip_pad, repo="user_default", enable_on_install=True)
    gs = importlib.import_module("bl_ext.user_default.click_joints.gesloten")
    fig = importlib.import_module("bl_ext.user_default.click_joints.betaald.figuur")
    log(f"Blender {bpy.app.version_string}")

    # 1. Welke delen horen erbij.
    lijf, h, b, arm = bouw()
    leegte = bpy.data.objects.new("lijn", bpy.data.meshes.new("lijn"))  # geen vlakken
    bpy.context.scene.collection.objects.link(leegte)
    op_rig(leegte, arm)
    los = mesh_uit("los_blok", lambda bm: bmesh.ops.create_cube(bm, size=5, matrix=Matrix.Translation((60, 0, 0))))
    mee, buiten = gs.figuur_delen(bpy.context, lijf)
    log(f"mee {[o.name for o in mee]}, buiten {buiten}")
    check([o.name for o in mee] == ["pop", "haar", "broek"] or
          (mee[0] is lijf and sorted(o.name for o in mee[1:]) == ["broek", "haar"]),
          "lichaam eerst, dan haar en broek; het losse blok zonder rig telt niet")
    check(buiten == [("lijn", "no faces")], f"mesh zonder vlakken bij left out met reden: {buiten}")
    check(gs.delen_tekst(mee, buiten).startswith("pop + 2 parts, 1 left out"), gs.delen_tekst(mee, buiten))

    # 2. Make watertight (gratis knop) met haar en broek.
    lijf, h, b, arm = bouw()
    r = bpy.ops.click_joints.maak_gesloten()
    check(r == {"FINISHED"}, f"Make watertight ({r})")
    k = bpy.context.active_object
    lo, hi = kader_wereld(k)
    log(f"kopie {k.name}: {len(k.data.polygons)} vlakken, kader {tuple(round(x, 1) for x in lo)} tot "
        f"{tuple(round(x, 1) for x in hi)}")
    check(gesloten(k), "kopie gesloten")
    check(hi.z > 99.0, f"haar zit erin: top {hi.z:.1f} mm (romp tot 92, haar tot 100)")
    check(lo.x < -17.0 and hi.x > 17.0 and lo.y < -8.0, f"broek zit erin: x {lo.x:.1f} tot {hi.x:.1f}, y {lo.y:.1f}")
    check(list(k.get("cj_delen", [])) == ["pop", "haar", "broek"] or len(k.get("cj_delen", [])) == 3,
          f"cj_delen {list(k.get('cj_delen', []))}")
    check(all(not o.visible_get() for o in (lijf, h, b)), "originelen verborgen")
    am = [m for m in k.modifiers if m.type == "ARMATURE"]
    check(len(am) == 1 and am[0].object is arm, "rig staat op de kopie")
    dg = bpy.context.evaluated_depsgraph_get()
    ke = k.evaluated_get(dg).to_mesh()
    verschil = max((ke.vertices[i].co - v.co).length for i, v in enumerate(k.data.vertices))
    k.evaluated_get(dg).to_mesh_clear()
    check(verschil < 1e-4, f"rig zonder vertex groups verschuift niets ({verschil:.6f} mm)")

    # 3. Figure from rig (Pro) op het lichaam, met haar en broek op de rig.
    lijf, h, b, arm = bouw()
    try:
        r = bpy.ops.click_joints.figuur_uit_rig()
    except RuntimeError as e:
        r = f"fout {e}"
    check(r == {"FINISHED"}, f"Figure from rig ({r})")
    alle = fig.figuur_gewrichten(bpy.context.scene.objects, "pop_watertight")
    for rec in alle:
        log(f"regel: {fig.regel(rec)}")
    namen = {x["naam"] for x in alle}
    check("Left knee" in namen, f"Left knee geplaatst ({sorted(namen)})")
    delen = [o for o in bpy.context.scene.objects if o.get("cj_figuur") == "pop_watertight" and o.get("cj_deel")
             and o.visible_get()]
    log(f"{len(delen)} delen: {[o.name for o in delen]}")
    check(bool(delen) and all(gesloten(o) for o in delen), f"alle {len(delen)} delen gesloten")
    check(all(not o.visible_get() for o in (lijf, h, b)), "originelen verborgen")
    # Broek mee gesneden: onder de linkerknie (z 19 tot 29) punten verder dan 7,6 mm van de beenas x = -9.
    as_l = Vector((-9.0, 0.0))
    broek_onder = 0
    top = -1e9
    for o in delen:
        for v in o.data.vertices:
            p = o.matrix_world @ v.co
            top = max(top, p.z)
            if 19.0 < p.z < 29.0 and p.x < 0 and (Vector((p.x, p.y)) - as_l).length > 7.6:
                broek_onder += 1
    check(broek_onder > 20, f"broek onder de linkerknie zit in een deel ({broek_onder} punten buiten r 7,6 mm)")
    check(top > 99.0, f"haar zit in een deel (top {top:.1f} mm)")
    rec_l = next((x for x in alle if x["naam"] == "Left knee"), None)
    if rec_l:
        log(f"Left knee: {rec_l}")

    # 4. Zonder rig: twee geselecteerde meshes samen.
    leeg()
    a = mesh_uit("a", lambda bm: bmesh.ops.create_cube(bm, size=10))
    c = mesh_uit("c", lambda bm: bmesh.ops.create_cube(bm, size=10, matrix=Matrix.Translation((0, 0, 8))))
    for o in (a, c):
        o.select_set(True)
    bpy.context.view_layer.objects.active = a
    r = bpy.ops.click_joints.maak_gesloten()
    k = bpy.context.active_object
    lo, hi = kader_wereld(k)
    check(r == {"FINISHED"} and gesloten(k) and hi.z > 12.5 and lo.z < -4.5,
          f"zonder rig: geselecteerde meshes samen (z {lo.z:.1f} tot {hi.z:.1f})")
    check(len([o for o in bpy.context.scene.objects if o.visible_get() and o.type == "MESH"]) == 1,
          "zonder rig: alleen de kopie zichtbaar")

    # 5. Eén mesh: zoals voor 675.
    leeg()
    a = mesh_uit("a", lambda bm: bmesh.ops.create_cube(bm, size=10))
    a.select_set(True)
    bpy.context.view_layer.objects.active = a
    r = bpy.ops.click_joints.maak_gesloten()
    k = bpy.context.active_object
    check(r == {"FINISHED"} and "cj_delen" not in k and not any(m.type == "ARMATURE" for m in k.modifiers),
          "één mesh zonder rig: geen cj_delen, geen rig erbij")
    log(f"KLAAR {len(FOUT)} FOUT")


if __name__ == "__main__":
    main()
