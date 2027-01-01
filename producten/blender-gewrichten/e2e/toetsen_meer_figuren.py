"""Toets (28 dec 2026, Pro na 1.2.33): figuren waar Figure from rig bijna niets op vond, lukken nu vanzelf.
  blender -b --factory-startup --python-exit-code 3 --python e2e/toetsen_meer_figuren.py -- <betaalde zip>
Zelfgemaakte figuren van 200 mm met een rig en gewichten, geen downloads. Code 0: alles goed.
1. Schoenen tegen elkaar: de knop zet de benen zelf open, zegt dat, en beide knieen lukken.
2. Benen die al los zijn: de rig blijft staan zoals hij stond.
3. Kan het niet (geen gewichten, IK op het been, bewerkte kopie): de rig staat weer precies zoals eerst en de uitleg blijft.
4. Botnamen met een volgnummer van Sketchfab: dezelfde gewrichten als zonder.
5. Een mesh met een gat erin: de knop maakt zelf een dichte kopie, het model blijft bewaard.
6. Korte bovenarm (niet in 4.2): de schouder past naast 135, en anders stopt de elleboog bij 90 graden; een grens uit de rig blijft.
7. Zwaar figuur: het omhulsel gaat nooit met Exact door Self Intersection (meer dan 10 GB, Blender viel om).
8. Na de keuring van 28 dec: lukt er geen enkel gewricht, staan de originelen in een verborgen collectie, of telt een
   ronde op de fijne mesh, dan staat de rig weer zoals eerst. De ronde met krappe ellebogen krijgt ook een spleet.
9. Een lijf in lappen langs zijn UV-naden krijgt geen vlies door de lucht.
10. Houdt een ander deel (een stijve jas) het lid eerder tegen, dan zegt de lijst op hoeveel
   graden; het eigen bereik van het scharnier blijft."""
import importlib
import math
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


def figuur(schoen=9, arm_lang=45, arm_dik=8, dij_dik=9.5, gewichten=True):
    """Pop met twee meshes (lijf en schoenen) op een rig. schoen: halve breedte; boven X raken ze elkaar."""
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    lijf = [((0, 0, 135), (24, 14, 38), "spine"), ((0, 0, 100), (24, 13, 12), "spine"), ((0, 0, 188), (13, 13, 15), "head"),
            ((0, 0, 172), (6, 6, 20), "spine")]
    schoenen = []
    for k, s in (("L", 1), ("R", -1)):
        lijf += [((s * X, 0, 76), (dij_dik, 9.5, 27), f"thigh.{k}"), ((s * X, 0, 30), (9, 9, 26), f"shin.{k}"),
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


def boogbuis():
    """Veer van twee slagen (straal 50, dik 5) in twee lappen, binnen en buiten, die alleen op dezelfde plek aan elkaar liggen; de
    binnenste met een gat. Zoals een lijf van Sketchfab met losse UV-lappen."""
    import math
    import bmesh
    bm = bmesh.new()
    for lap in (0, 1):
        ring = []
        for i in range(129):
            a = 4 * math.pi * i / 128
            rij = []
            for j in range(9):
                b = math.pi * (j / 8 + lap) - math.pi / 2
                r = 50 + 5 * math.cos(b)
                rij.append(bm.verts.new((r * math.cos(a), 5 * math.sin(b) + 8 * a, r * math.sin(a))))
            ring.append(rij)
        for i in range(128):
            for j in range(8):
                if not (lap and i in (60, 61) and j in (3, 4)):
                    bm.faces.new((ring[i][j], ring[i + 1][j], ring[i + 1][j + 1], ring[i][j + 1]))
    return bm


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
    check(sum(o.name.startswith("lijf_watertight") and not o.get("cj_deel") for o in bpy.data.objects) == 1,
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
    if importlib.import_module(P.replace(".betaald.", ".gewricht")).solver_naam() == "MANIFOLD":
        check(armen <= n, f"korte bovenarm: schouders en ellebogen allebei ({sorted(armen - n)} ontbreken)")
        # Sinds 1.2.37 past de schouder naast een elleboog die gewoon 135 haalt (afstand.dicht_op).
        check(all("135" in graden(lijst, f"{k} elbow") for k in ("Left", "Right")) and "Elbows bend" not in t,
              f"korte bovenarm: de elleboog houdt 135 ({graden(lijst, 'Left elbow')})")
        # De ronde met ellebogen tot 90 blijft het vangnet: zet de nieuwe regel uit, dan moet die nog werken.
        af = importlib.import_module(P + "afstand")
        wand, af.DICHT_WAND_MM = af.DICHT_WAND_MM, 1e6
        try:
            figuur(schoen=9, arm_lang=30, arm_dik=9)
            n, lijst, t, over = draai()
        finally:
            af.DICHT_WAND_MM = wand
        check(armen <= n and all("90" in graden(lijst, f"{k} elbow") for k in ("Left", "Right")) and "Elbows bend up to 90" in t,
              f"korte bovenarm zonder de nieuwe regel: de elleboog stopt bij 90, en dat staat erbij ({graden(lijst, 'Left elbow')})")
    else:  # 4.2: geen tweede ronde (geheugen), dus zoals 1.2.33: ellebogen wel, schouders niet, en geen valse belofte
        check({"Left elbow", "Right elbow"} <= n and "Elbows bend" not in t, f"korte bovenarm in 4.2: ellebogen ({sorted(n)})")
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

    # 8. de rig van de koper blijft niet open staan (voxel 1 mm: hier telt het gedrag, niet de fijnheid)
    bpy.context.scene.click_joints.voxel_mm = 1.0
    a, b, arm = figuur(schoen=15)
    for o in (a, b):
        o.parent = arm
        o.matrix_parent_inverse.identity()
    arm.scale = (0.12,) * 3
    bpy.context.view_layer.update()
    v = stand(arm)
    n, _l, t, over = draai()
    check(not n and stand(arm) == v and "outward" not in t, f"figuur van 24 mm: niets gelukt en de rig staat als eerst ({t[:80]})")
    zicht = [o.name for o in bpy.data.objects if o.type == "MESH" and o.visible_get()]
    check(len(zicht) == 1 and not bpy.data.objects[zicht[0]].get("cj_deel"), f"figuur van 24 mm: het hele model in beeld ({zicht})")
    for wijze in ("exclude", "hide_viewport"):
        a, b, arm = figuur(schoen=15)
        bpy.ops.click_joints.maak_gesloten()
        kopie = bpy.context.object
        c = bpy.data.collections.new("orig_" + wijze)
        bpy.context.scene.collection.children.link(c)
        for o in (a, b):
            for cc in list(o.users_collection):
                cc.objects.unlink(o)
            c.objects.link(o)
        laag = bpy.context.view_layer.layer_collection.children[c.name]
        setattr(laag, wijze, True)
        kies(kopie)
        v = stand(arm)
        n, _l, t, over = draai()
        check(len(n) >= 4 and stand(arm) == v and "legs are joined" in over,
              f"originelen in een verborgen collectie ({wijze}): {len(n)} gewrichten, uitleg blijft, rig zoals eerst")
        setattr(laag, wijze, False)
    a, b, arm = figuur(schoen=15)
    kies(b)
    a.select_set(True)
    bpy.context.view_layer.objects.active = a
    bpy.ops.object.join()
    kies(a)
    v, ronde = stand(arm), [0]
    knop = importlib.import_module(P + "rig").CLICK_JOINTS_OT_figuur_uit_rig
    echt = knop._uit_rig

    def nep(op, context):  # ronde 1 en 3 (fijne mesh) nagespeeld: een stuk verloren en toch de meeste gewrichten
        ronde[0] += 1
        if ronde[0] == 2:
            uit = echt(op, context)
            open_[0] = stand(arm) != v
            return uit
        op._verloren, op._gelukt, op._al_dicht = 1, 99, False
        op._tekst, op._uitslag = "", ({"INFO"}, "")
        return {"FINISHED"}
    open_ = [False]
    knop._uit_rig = nep
    try:
        bpy.ops.click_joints.figuur_uit_rig()
    finally:
        knop._uit_rig = echt
    check(ronde[0] == 3 and open_[0] and stand(arm) == v, f"terug op de fijne mesh: de rig staat als eerst (ronde {ronde[0]})")
    # fout midden in de knop: alles weer zoals het stond
    a, b, arm = figuur(schoen=15)
    v, er = stand(arm), {o.name: o.hide_get() for o in bpy.data.objects}
    mod = importlib.import_module(P + "rig")
    noem = mod.noem_lid

    def stuk(*_a, **_k):
        raise RuntimeError("nagespeelde fout")
    mod.noem_lid = stuk
    try:
        bpy.ops.click_joints.figuur_uit_rig()
    except RuntimeError as e:
        print("[meer]", str(e)[-60:].strip())
    finally:
        mod.noem_lid = noem
    check(stand(arm) == v and {o.name: o.hide_get() for o in bpy.data.objects} == er, "fout midden in de knop: rig en model zoals ze stonden")
    check(bpy.context.object is a and a.select_get(), "fout midden in de knop: het model is weer gekozen")
    # delen die de koper zelf hernoemde blijven bestaan, ook al hernoemt noem_delen ze eerst
    a, b, arm = figuur(schoen=9)
    bpy.ops.click_joints.maak_gesloten()
    pop = bpy.context.object
    bpy.ops.click_joints.figuur_uit_rig()
    eigen = [o for o in bpy.data.objects if o.type == "MESH" and o.get("cj_deel") and o.visible_get()]
    for i, o in enumerate(eigen):
        o.name = f"mijn deel {i}"
    aantal = len(bpy.data.objects)
    pop.hide_set(False)
    kies(pop)
    heel = importlib.import_module(P + "heel_bereik")
    goed, heel.bijwerken = heel.bijwerken, stuk
    try:
        bpy.ops.click_joints.figuur_uit_rig()
    except RuntimeError as e:
        print("[meer]", str(e)[-60:].strip())
    finally:
        heel.bijwerken = goed
    check(len(eigen) > 3 and len(bpy.data.objects) == aantal and all(o.visible_get() for o in eigen),
          f"fout na het hernoemen: de {len(eigen)} eerdere delen van de koper bestaan nog")
    a, b, arm = figuur(schoen=9, arm_lang=30, arm_dik=9, dij_dik=13)
    kies(arm)
    bpy.ops.object.mode_set(mode="EDIT")
    for k, s in (("L", 1), ("R", -1)):
        e = arm.data.edit_bones.new(f"toe.{k}")
        e.head, e.tail, e.parent = (s * X, -14, 5), (s * X, -20, 5), arm.data.edit_bones[f"foot.{k}"]
    bpy.ops.object.mode_set(mode="OBJECT")
    kies(a)
    n, _l, t, over = draai()
    if gw.solver_naam() == "MANIFOLD":
        # Zonder nieuwe spleet in de tweede ronde 6 gewrichten en geen heup (keuring 28 dec); met spleet 7.
        check(n & {"Left hip", "Right hip"} and armen <= n, f"dijen tegen elkaar en krappe ellebogen: ook een heup ({sorted(n)})")

    # 9. geen vlies
    naden = importlib.import_module(P + "naden")
    bm = boogbuis()
    check(naden.naden_dicht(bm, alles=True) > 100, "veer in twee lappen: de naad is genaaid")
    bm.free()
    bm = boogbuis()
    naden.dicht_gaten(bm)
    lang = max(e.calc_length() for e in bm.edges)
    check(lang < 25, f"veer in twee lappen: geen vlies in de lucht (langste rand {lang:.0f} mm)")
    bm.free()

    # 9b. een schoudersnede dwars door de romp (Ready Player Me, keuring 1.2.35): een arm met benen eraan is fout, ook
    # als de andere arm vrij is. Een gewone arm mag wel.
    import bmesh
    rig = importlib.import_module(P + "rig")

    def arm_deel(met_romp):
        a, b, arm = figuur()
        b.hide_set(True)
        bm = bmesh.new()
        bm.from_mesh(a.data)
        weg = [v for v in bm.verts if (v.co.x < -12 and v.co.z > 140) or (not met_romp and v.co.x < 20)]
        bmesh.ops.delete(bm, geom=weg, context="VERTS")
        bmesh.ops.holes_fill(bm, edges=[e for e in bm.edges if e.is_boundary], sides=0)
        bm.to_mesh(a.data)
        bm.free()
        a.modifiers.clear()
        a.data.remesh_voxel_size = 1.0  # één dichte huid: losse bollen door elkaar tellen als buiten
        bpy.ops.object.voxel_remesh()
        a["cj_deel"] = "B"
        bpy.context.view_layer.update()
        los, rig.los_door_snede = rig.los_door_snede, lambda *_a: False  # hier alleen: wat zit er in het deel?
        try:
            return rig.kogel_fout(bpy.context, arm, "Left shoulder", [a], a)
        finally:
            rig.los_door_snede = los
    fout = arm_deel(True)
    check(fout is not None and "through the body" in fout, f"arm met romp en benen eraan wordt geweigerd ({fout})")
    fout = arm_deel(False)
    check(fout is None, f"gewone arm mag ({fout})")

    # 9c. lijmnaad aan de heup terwijl de knie is overgeslagen (Mech Suit, 31 dec): het hele been gaat mee. Eerst bleef de
    # scheen als los stuk zweven in het deel van de romp.
    lijm = importlib.import_module(P + "heup_lijm")
    a, b, arm = figuur()
    b.hide_set(True)
    a.modifiers.clear()
    a.data.remesh_voxel_size = 1.0
    bpy.ops.object.voxel_remesh()
    a["cj_figuur"] = "lijf"
    waren = rig.stukken(a)
    gelukt = lijm.heup_lijm(bpy.context, arm, arm.pose.bones["thigh.L"], a, "lijf", "Left hip")
    dij = next((o for o in bpy.data.objects if o.get("cj_lijm_naad")), None)
    laag = min((dij.matrix_world @ v.co).z for v in dij.data.vertices) if dij else None
    check(gelukt and dij and rig.stukken(a) == waren and laag < 10,
          f"lijmnaad zonder knie: scheen hangt aan de dij (romp {waren} naar {rig.stukken(a)} stukken, been tot z {laag})")

    # 10. eerlijk aantal graden: een been van 60 lang draait om (0, 0, 0) naar -Y, een muur op y = -40 houdt het tegen
    import json
    heel = importlib.import_module(P + "heel_bereik")
    fig = importlib.import_module(P + "figuur")
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)

    def blok(naam, plek, half, **data):
        bpy.ops.mesh.primitive_cube_add(location=plek)
        o = bpy.context.object
        o.name, o.scale = naam, half
        bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
        rec = {"nr": 1, "naam": "Left knee", "soort": "HINGE", "graden": 135.0, "punt": [0.0, 0.0, 0.0]}
        o["cj_figuur"], o["cj_gewrichten"] = "f", json.dumps([rec])
        for k, w in data.items():
            o[k] = w
        return o
    for muur, wil in ((-40, 36.0), (-90, None)):
        been = blok("been", (0, 0, -32), (3, 3, 28), cj_deel="B", cj_soort="SCHARNIER", cj_scharnier_punt=(0, 0, 0),
                    cj_snijpunt=(0, 0, 0), cj_as=(0, 0, -1), cj_buigkant=(0, -1, 0), cj_bereik_graden=135.0)
        been["cj_lid"] = "left thigh"
        scheen = blok("scheen", (0, 0, -61), (3, 3, 4), cj_deel="B", cj_lid="left shin")  # hangt eraan, houdt niets tegen
        tussen = blok("been_gesloten_A", (0, 0, 32), (3, 3, 28), cj_deel="A", cj_soort="SCHARNIER", cj_snijpunt=(0, 0, 0),
                      cj_bereik_graden=135.0)  # verborgen tussendeel: ook daar leest de lijst het getal
        tussen.hide_set(True)
        jas = blok("jas", (0, muur, 0), (30, 1, 100), cj_deel="A")
        bpy.context.view_layer.update()
        heel.bijwerken(bpy.context, "f")
        recs = [json.loads(o["cj_gewrichten"])[0] for o in (been, jas, tussen)]
        raakt = [r.get("raakt") for r in recs]
        goed = all(g is not None and abs(g - wil) < 4 for g in raakt) if wil else raakt == [None] * 3
        check(goed and all(bool(fig.raakt_regel(r)) == bool(wil) for r in recs), f"muur op {muur} mm: raakt op {raakt} (verwacht {wil})")
        # Het eigen bereik van het scharnier blijft: met de arm omhoog buigt een elleboog verder dan langs de romp.
        eigen = [r["graden"] for r in recs] + [been["cj_bereik_graden"], tussen["cj_bereik_graden"]]
        check(set(eigen) == {135.0}, f"muur op {muur} mm: het eigen bereik blijft 135 ({eigen})")
        for o in (been, scheen, jas, tussen):
            bpy.data.objects.remove(o)

    # 11. (Pro 1.2.36, proef met tien mensfiguren) een rig die alleen arm en been zegt, botten van meters lang na de import,
    # en een heupbot hoog in het bekken: dezelfde negen gewrichten als de gewone pop.
    def rig_om(arm, doe):
        kies(arm)
        bpy.ops.object.mode_set(mode="EDIT")
        doe(arm.data.edit_bones)
        bpy.ops.object.mode_set(mode="OBJECT")

    def namen_om(eb):
        for k in "LR":
            for oud, nw in (("thigh", f"leg_joint_{k}_1"), ("shin", f"leg_joint_{k}_2"), ("foot", f"leg_joint_{k}_3"),
                            ("upper_arm", f"Skeleton_arm_joint_{k}__4_"), ("forearm", f"Skeleton_arm_joint_{k}__3_")):
                eb[f"{oud}.{k}"].name = nw
            hand = eb.new(f"Skeleton_arm_joint_{k}__2_")
            hand.parent = eb[f"Skeleton_arm_joint_{k}__3_"]
            hand.head = hand.parent.tail
            hand.tail = hand.head + Vector((5 if k == "L" else -5, 0, 0))

    def lang(eb):
        for e in eb:
            if e.name.split(".")[0] in ("upper_arm", "thigh", "shin"):  # de onderarm heeft hier geen hand als kind
                e.tail = e.head + Vector((0, 0, 4000))

    def hoog(eb):
        for k, s in (("L", 1), ("R", -1)):
            eb[f"thigh.{k}"].head = (s * 6, 0, 108)
    a, b, arm = figuur()
    gewoon = draai()[0]
    if importlib.import_module(P.replace(".betaald.", ".gewricht")).solver_naam() == "MANIFOLD":  # 4.2: geen tweede ronde
        check({"Left hip", "Right hip"} <= gewoon, f"gewone pop: twee heupkogels naast de knieen ({sorted(gewoon)})")
    # 4.2 snijdt met Exact: daar valt per vorm soms een elleboog weg en komt er een heup bij, dus daar telt het aantal.
    exact = importlib.import_module(P.replace(".betaald.", ".gewricht")).solver_naam() != "MANIFOLD"
    for wat, doe in (("alleen arm en been in de naam", namen_om), ("botten van 4 meter", lang), ("heupbot hoog in het bekken", hoog)):
        a, b, arm = figuur()
        rig_om(arm, doe)
        kies(a)
        n = draai()[0]
        check({"Left shoulder", "Right shoulder"} <= n and (n >= gewoon - {"Neck"} or (exact and len(n) >= len(gewoon))),
              f"{wat}: {len(n)} gewrichten, gewone pop {len(gewoon)}, mist {sorted(gewoon - n)}")
    # 12. (Big Vegas: kogel van 9 mm onder een dikke buik) een kogel die een wig uit het lijf meeneemt, telt niet als gelukt.
    # Lijf van 140 hoog; tussen deel A en B (2 mm) ontbreekt een plak. Pas fout als dat veel is voor de kogel en het lijf.
    rig = importlib.import_module(P + "rig")
    for weg, r, wil in ((1, 4.5, False), (38, 4.5, True), (38, 20.0, False)):
        lijf = blok("wig_lijf", (0, 0, 70), (50, 40, 70))
        boven = blok("wig_A", (0, 0, 71 + weg / 2), (50, 40, 69 - weg / 2), cj_deel="A", cj_kogel_r=r)
        onder = blok("wig_B", (0, 0, 1), (50, 40, 1), cj_deel="B", cj_kogel_r=r)
        uit = rig.wig_weg(bpy.context, lijf, [boven, onder])
        check(uit is wil, f"kogel {2 * r:.0f} mm, {weg / 140:.1%} van het lijf weg: geweigerd {uit} (verwacht {wil})")
        for o in (lijf, boven, onder):
            bpy.data.objects.remove(o)
    # 13. (keuring 1 jan) knieën tot 90 alleen als de heup die erom vroeg er een kogel door krijgt. Hier lukt de rechterheup
    # nooit, de linker al naast 135: dan houden beide knieën 135.
    if not exact:
        echt = fig.plaats_gewricht

        def nooit_rechts(context, sleutel, naam, graden, herkomst, **k):
            if naam == "Right hip":
                return False, "too close to another joint, keep 47 mm apart", None
            return echt(context, sleutel, naam, graden, herkomst, **k)
        figuur(dij_dik=7.5)
        fig.plaats_gewricht = nooit_rechts
        try:
            n, lijst = draai()[:2]
        finally:
            fig.plaats_gewricht = echt
        knie = [x["graden"] for x in lijst if x["naam"] in knieen]
        check("Left hip" in n and "Right hip" not in n and len(knie) == 2 and min(knie) > 130, f"heup lukt ook niet naast 90: knieën {knie}, {sorted(n)}")
    # 14. (AvatarSample_D, Temperance) een kort dijbot dat naar een hulpbotje wijst: de heupcontrole moet toch in de dij kijken.
    def kort(eb):
        for k in "LR":
            dij, knie_kop = eb[f"thigh.{k}"], eb[f"shin.{k}"].head.copy()
            eb[f"shin.{k}"].use_connect = False
            dij.tail = dij.head + 0.2 * (knie_kop - dij.head)
            hulp = eb.new(f"hulpje.{k}")
            hulp.head, hulp.tail, hulp.parent = dij.tail, dij.tail + Vector((0, 0, -5)), dij
    a, b, arm = figuur(dij_dik=7.5)
    rig_om(arm, kort)
    ks = rig.knie_kanten([p.name for p in arm.pose.bones], rig.ouders_van(arm))
    for k in "LR":
        dij, knie_kop = arm.pose.bones[f"thigh.{k}"], arm.matrix_world @ arm.pose.bones[f"shin.{k}"].head
        kop = arm.matrix_world @ dij.head
        deel = (rig.driekwart_lid(arm, dij, ks) - kop).length / (knie_kop - kop).length
        check(abs(deel - 0.75) < 0.01, f"kort dijbot {k}: de controle kijkt op {deel:.0%} van heup naar knie (verwacht 75%)")
    kies(a)
    n = draai()[0]
    check(exact or {"Left hip", "Right hip"} <= n, f"kort dijbot: beide heupen ({sorted(n)})")
    # 15. (1 jan 2027, korte dijen en bovenarmen) een kogel dichter bij knie of elleboog dan de afstandsregel telt alleen als
    # het scharnier daarna nog net zo ver buigt en zijn eindstop houdt. Hier een hefboom die op een stop draait.
    heel = importlib.import_module(P + "scharnier_heel")
    zelf = {"cj_figuur": "proef", "cj_soort": "SCHARNIER", "cj_scharnier_punt": [0, 0, 50.0], "cj_snijpunt": [0, 0, 50.0],
            "cj_as": [0, 0, -1.0], "cj_buigkant": [0, 1.0, 0], "cj_breedte": 30.0, "cj_naad_r": 5.0, "cj_bereik_graden": 60.0, "cj_achter_graden": 60.0}
    hefboom = blok("heel_B", (0, 0, 30), (4, 4, 18), cj_deel="B", **zelf)
    as_ = Vector(zelf["cj_as"]).cross(Vector(zelf["cj_buigkant"]))

    def op(graden):  # midden van de hefboom na draaien om de scharnieras
        return tuple(Vector((0, 0, 50)) + Matrix.Rotation(math.radians(graden), 3, as_) @ Vector((0, 0, -20)))
    stop, achter, kolom = op(95), op(-95), (0, 0, 70)
    kogel = {"cj_soort": "KOGEL", "cj_centrum": [0, 0, 70.0], "cj_kogel_r": 4.0, "cj_naad_r": 6.0, "cj_speling_mm": 0.2, "cj_as": [0, 0, -1.0]}
    for wat, extra, wil in (("alles blijft", (stop, achter), True), ("eindstop weg", (achter,), False),
                            ("achterstop weg", (stop,), False), ("kogel in de weg", (stop, achter, op(50)), False),
                            ("scharnier niet te vinden", (stop, achter), False), ("wand te dun", (stop, achter), False)):
        doel = _vorm("heel_doel", [(kolom, (8, 8, 15), "a"), (stop, (4, 4, 4), "a"), (achter, (4, 4, 4), "a")])
        doel["cj_scharnieren"] = [0.0, 0.0, 50.0, 20.0, 3.0]
        boven = blok("heel_A", kolom, (8, 8, 15), cj_deel="A", **dict(kogel, cj_centrum=[0, 0, 58.0] if "dun" in wat else kogel["cj_centrum"]))
        hefboom["cj_snijpunt"] = [0, 0, 51.0] if "vinden" in wat else zelf["cj_snijpunt"]
        los = _vorm("heel_rest", [(q, (4, 4, 4), "a") for q in extra])
        los["cj_deel"] = "B"
        bpy.context.view_layer.update()
        uit = heel.heel(bpy.context, "proef", doel, [boven, los], 1.0)
        if "vinden" not in wat:  # botten die omhoog wijzen (Meebit): het onderste lid heet dan A, met dezelfde uitslag
            hefboom["cj_deel"], hefboom["cj_buigkant"] = "A", [0, -1.0, 0]
            anders = heel.heel(bpy.context, "proef", doel, [boven, los], 1.0)
            hefboom["cj_deel"], hefboom["cj_buigkant"] = "B", zelf["cj_buigkant"]
            check(anders is wil, f"hetzelfde met het onderste lid als deel A, {wat}: {anders} (verwacht {wil})")
        check(uit is wil, f"scharnier naast een nieuwe kogel, {wat}: {uit} (verwacht {wil})")
        for o in (doel, boven, los):
            bpy.data.objects.remove(o)
    bpy.data.objects.remove(hefboom)
    print("[meer] KLAAR", len(FOUT), "FOUT", flush=True)
    sys.exit(1 if FOUT else 0)


main()
