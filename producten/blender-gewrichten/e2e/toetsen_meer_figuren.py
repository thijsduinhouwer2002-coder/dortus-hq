"""Toets (28 dec 2026, Pro na 1.2.33): figuren waar Figure from rig bijna niets op vond, lukken nu vanzelf.
  blender -b --factory-startup --python-exit-code 3 --python e2e/toetsen_meer_figuren.py -- <betaalde zip>
Zelfgemaakte figuren van 200 mm met een rig en gewichten, geen downloads. Code 0: alles goed.
1. Schoenen tegen elkaar: de knop zet de benen zelf open, zegt dat, en beide knieen lukken.
2. Benen die al los zijn: de rig blijft staan zoals hij stond.
3. Kan het niet (geen gewichten, IK op het been, bewerkte kopie): de rig staat weer precies zoals eerst en de uitleg blijft.
4. Botnamen met een volgnummer van Sketchfab: dezelfde gewrichten als zonder.
5. Een mesh met een gat erin: de knop maakt zelf een dichte kopie, het model blijft bewaard.
6. Korte bovenarm: de elleboog stopt bij 90 graden als de schouder er anders niet past; een grens uit de rig blijft.
7. Zwaar figuur: het omhulsel gaat nooit met Exact door Self Intersection (meer dan 10 GB, Blender viel om)."""
import importlib
import sys

import bpy
from mathutils import Matrix, Vector

FOUT = []
P = "bl_ext.user_default.click_joints.betaald."
X = 13  # halve afstand tussen de benen


def check(ok, tekst):
    print(f"[meer] {'OK  ' if ok else 'FOUT'} {tekst}", flush=True)
    if not ok:
        FOUT.append(tekst)


def _vorm(naam, delen, voxel=1.0):
    """Mesh uit (plek, halve maat, bot): kokers en bollen, elk los deel hangt helemaal aan zijn bot."""
    obs = []
    for plek, half, bot in delen:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, location=plek)
        o = bpy.context.object
        o.scale = half
        lang = max(range(3), key=lambda i: half[i])
        if half[lang] > 18:
            for v in o.data.vertices:
                v.co[lang] = max(-0.97, min(0.97, v.co[lang] * 6))
        bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
        g = o.vertex_groups.new(name=bot)
        g.add(range(len(o.data.vertices)), 1.0, "REPLACE")
        obs.append(o)
    for o in bpy.data.objects:
        o.select_set(o in obs)
    bpy.context.view_layer.objects.active = obs[0]
    bpy.ops.object.join()
    ob = bpy.context.object
    ob.name = naam
    return ob


def figuur(schoen=9, arm_lang=45, arm_dik=8, gewichten=True):
    """Pop met twee meshes (lijf en schoenen) op een rig. schoen: halve breedte; boven X raken ze elkaar."""
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    lijf = [((0, 0, 135), (24, 14, 38), "spine"), ((0, 0, 100), (24, 13, 12), "spine"), ((0, 0, 188), (13, 13, 15), "head"),
            ((0, 0, 172), (6, 6, 20), "spine")]
    schoenen = []
    for k, s in (("L", 1), ("R", -1)):
        lijf += [((s * X, 0, 76), (9.5, 9.5, 27), f"thigh.{k}"), ((s * X, 0, 30), (9, 9, 26), f"shin.{k}"),
                 ((s * (18 + arm_lang / 2), 0, 155), (arm_lang / 2 + 5, arm_dik, arm_dik), f"upper_arm.{k}"),
                 ((s * (18 + arm_lang * 1.5), 0, 155), (arm_lang / 2 + 5, arm_dik, arm_dik), f"forearm.{k}")]
        schoenen.append(((s * X, -5, 6), (schoen, 16, 7), f"foot.{k}"))
    a, b = _vorm("lijf", lijf), _vorm("schoenen", schoenen)
    data = bpy.data.armatures.new("rig")
    arm = bpy.data.objects.new("rig", data)
    bpy.context.scene.collection.objects.link(arm)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode="EDIT")

    def bot(naam, kop, staart, ouder=None):
        e = data.edit_bones.new(naam)
        e.head, e.tail, e.parent = kop, staart, ouder
        return e
    romp = bot("spine", (0, 0, 100), (0, 0, 165))
    bot("head", (0, 0, 178), (0, 0, 200), romp)
    for k, s in (("L", 1), ("R", -1)):
        dij = bot(f"thigh.{k}", (s * X, 0, 98), (s * X, 0, 52), romp)
        scheen = bot(f"shin.{k}", (s * X, 0, 52), (s * X, 0, 12), dij)
        bot(f"foot.{k}", (s * X, 0, 12), (s * X, -14, 5), scheen)
        boven = bot(f"upper_arm.{k}", (s * 18, 0, 155), (s * (18 + arm_lang), 0, 155), romp)
        bot(f"forearm.{k}", (s * (18 + arm_lang), 0, 155), (s * (18 + 2 * arm_lang), 0, 155), boven)
    bpy.ops.object.mode_set(mode="OBJECT")
    for o in (a, b):
        if not gewichten:
            o.vertex_groups.clear()
        o.modifiers.new("Armature", "ARMATURE").object = arm
    kies(a)
    return a, b, arm


def kies(ob):
    for o in bpy.data.objects:
        o.select_set(o is ob)
    bpy.context.view_layer.objects.active = ob
    bpy.context.view_layer.update()


def draai():
    """(namen, lijst van gewrichten, bericht, overgeslagen) na Figure from rig."""
    rig = importlib.import_module(P + "rig")
    bewaard = []
    oud = rig.CLICK_JOINTS_OT_figuur_uit_rig._uit_rig

    def met_tekst(op, context):
        uit = oud(op, context)
        bewaard.append(getattr(op, "_tekst", ""))
        return uit
    rig.CLICK_JOINTS_OT_figuur_uit_rig._uit_rig = met_tekst
    try:
        bpy.ops.click_joints.figuur_uit_rig()
    except RuntimeError as e:
        print("[meer]", str(e)[:200])
    finally:
        rig.CLICK_JOINTS_OT_figuur_uit_rig._uit_rig = oud
    fig = importlib.import_module(P + "figuur")
    sc = bpy.context.scene
    deel = next((o for o in sc.objects if o.type == "MESH" and o.get("cj_figuur") and o.visible_get()), None)
    lijst = fig.figuur_gewrichten(sc.objects, fig.figuur_naam(deel)) if deel else []
    over = next((o["cj_rig_overgeslagen"] for o in sc.objects if o.get("cj_rig_overgeslagen")), "")
    print("[meer]", sorted(x["naam"] for x in lijst), "| overgeslagen:", over[:300], "|", bewaard[-1:], flush=True)
    return {x["naam"] for x in lijst}, lijst, (bewaard or [""])[-1], over


def stand(arm):
    return [tuple(round(c, 5) for r in b.matrix_basis for c in r) for b in arm.pose.bones]


def graden(lijst, naam):
    fig = importlib.import_module(P + "figuur")
    return next((fig.regel(x) for x in lijst if x["naam"] == naam), "")


def main():
    bpy.ops.extensions.package_install_files(filepath=sys.argv[sys.argv.index("--") + 1], repo="user_default",
                                             enable_on_install=True)
    us = bpy.context.scene.unit_settings
    us.system, us.scale_length, us.length_unit = "METRIC", 0.001, "MILLIMETERS"
    bpy.context.scene.click_joints.uit_elkaar = False
    knieen = {"Left knee", "Right knee"}

    # 1. schoenen tegen elkaar
    a, b, arm = figuur(schoen=15)
    n, _l, t, over = draai()
    mw = arm.matrix_world
    wijd = abs((mw @ arm.pose.bones["shin.L"].head).x - (mw @ arm.pose.bones["shin.R"].head).x)
    check(knieen <= n, "schoenen tegen elkaar: beide knieen geplaatst")
    check("outward" in t and "Ctrl+Z" in t, "schoenen tegen elkaar: het bericht zegt dat de benen gedraaid zijn")
    check(wijd > 2 * X + 10, f"schoenen tegen elkaar: de knieen staan verder uit elkaar ({wijd:.0f} mm, was {2 * X})")
    voet = (arm.pose.bones["foot.L"].matrix.to_quaternion().rotation_difference(
        arm.data.bones["foot.L"].matrix_local.to_quaternion())).angle
    check(voet < 0.01, "schoenen tegen elkaar: de voeten blijven plat staan")
    check(a.name in bpy.data.objects and not a.visible_get(), "schoenen tegen elkaar: het model is bewaard, verborgen")
    check(sum(o.name.startswith("lijf_gesloten") and not o.get("cj_deel") for o in bpy.data.objects) == 1,
          "schoenen tegen elkaar: maar een dichte kopie over")
    zicht = [o for o in bpy.data.objects if o.type == "MESH" and o.visible_get()]
    check(all(o.get("cj_deel") for o in zicht), f"schoenen tegen elkaar: alleen delen in beeld ({[o.name for o in zicht]})")

    # 1b. eerst zelf Make watertight, dan de knop
    a, b, arm = figuur(schoen=15)
    bpy.ops.click_joints.maak_gesloten()
    n, _l, t, over = draai()
    check(knieen <= n and "outward" in t, "eerst Make watertight, dan de knop: ook open gezet")

    # 2. benen al los
    a, b, arm = figuur(schoen=9)
    voor = stand(arm)
    n2, _l, t, over = draai()
    check(knieen <= n2 and stand(arm) == voor and "outward" not in t, "losse benen: de rig blijft staan zoals hij stond")

    # 3. het kan niet
    for naam in ("geen gewichten", "IK op het been", "bewerkte kopie"):
        a, b, arm = figuur(schoen=15, gewichten=naam != "geen gewichten")
        if naam == "IK op het been":
            for k in "LR":
                doel = bpy.data.objects.new(f"ik.{k}", None)
                bpy.context.scene.collection.objects.link(doel)
                doel.location = (X if k == "L" else -X, 0, 12)
                c = arm.pose.bones[f"shin.{k}"].constraints.new("IK")
                c.target, c.chain_count = doel, 2
            bpy.context.view_layer.update()
        elif naam == "bewerkte kopie":
            bpy.ops.click_joints.maak_gesloten()
            k = bpy.context.object
            k["cj_vlakken"] = len(k.data.polygons) + 7
        voor = stand(arm)
        n, _l, t, over = draai()
        check(stand(arm) == voor, f"{naam}: de rig staat weer precies zoals eerst")
        check(not n & knieen and "legs are joined" in over and "outward" not in t, f"{naam}: de uitleg blijft staan")

    # 4. volgnummers van Sketchfab
    a, b, arm = figuur(schoen=9)
    for i, bot in enumerate(arm.data.bones, 1):
        bot.name = f"{bot.name}_{i:02d}"
    n, _l, t, over = draai()
    check(n == n2 and knieen <= n, f"botnamen van Sketchfab: dezelfde gewrichten ({sorted(n ^ n2)} anders)")

    # 5. een gat in de enige mesh
    a, b, arm = figuur(schoen=9)
    kies(b)
    a.select_set(True)
    bpy.context.view_layer.objects.active = a
    bpy.ops.object.join()
    top = max(a.data.polygons, key=lambda p: p.center.z).index
    import bmesh
    bm = bmesh.new()
    bm.from_mesh(a.data)
    bm.faces.ensure_lookup_table()
    bmesh.ops.delete(bm, geom=[bm.faces[top]], context="FACES")
    bm.to_mesh(a.data)
    bm.free()
    kies(a)
    vlakken = len(a.data.polygons)
    n, _l, t, over = draai()
    check(knieen <= n and "watertight copy" in t, f"mesh met een gat: gelukt op een dichte kopie ({sorted(n)})")
    check(a.name in bpy.data.objects and len(a.data.polygons) == vlakken, "mesh met een gat: het model is niet veranderd")

    # 6. korte bovenarm
    a, b, arm = figuur(schoen=9, arm_lang=30, arm_dik=9)
    n, lijst, t, over = draai()
    armen = {f"{k} {g}" for k in ("Left", "Right") for g in ("shoulder", "elbow")}
    check(armen <= n, f"korte bovenarm: schouders en ellebogen allebei ({sorted(armen - n)} ontbreken)")
    check(all("90" in graden(lijst, f"{k} elbow") for k in ("Left", "Right")) and "Elbows bend up to 90" in t,
          f"korte bovenarm: de elleboog stopt bij 90, en dat staat erbij ({graden(lijst, 'Left elbow')})")
    a, b, arm = figuur(schoen=9, arm_lang=45)
    n, lijst, t, over = draai()
    check(armen <= n and "135" in graden(lijst, "Left elbow") and "Elbows bend" not in t,
          f"gewone bovenarm: de elleboog houdt 135 ({graden(lijst, 'Left elbow')})")

    # 7. zwaar omhulsel (alleen waar Manifold er is; in 4.2 is het omhulsel zelf al kleiner)
    gw = importlib.import_module(P.replace(".betaald.", ".gewricht"))
    lid = importlib.import_module(P.replace(".betaald.", ".een_lid"))
    if gw.solver_naam() == "MANIFOLD":
        oud = dict(lid.STAND)
        for n_seg, wil in ((400, "MANIFOLD"), (60, "EXACT")):
            bpy.ops.mesh.primitive_uv_sphere_add(segments=n_seg, ring_count=n_seg // 2)
            h = bpy.context.object
            bpy.ops.mesh.primitive_cube_add()
            blok = bpy.context.object
            lid.STAND.update(h=h, kant="A", solver="EXACT", bronnen={})
            lid._snijd_met_h(blok)
            kreeg = [m.solver for m in blok.modifiers]
            check(kreeg == [wil], f"omhulsel van {len(h.data.polygons)} vlakken: {wil} (kreeg {kreeg})")
        lid.STAND.clear()
        lid.STAND.update(oud)
    print("[meer] KLAAR", len(FOUT), "FOUT", flush=True)
    sys.exit(1 if FOUT else 0)


main()
