"""Toetsen voor Zipper Anything. Draai met: python controle.py (met bpy) of blender -b -P controle.py"""
import math
import os
import sys
import tempfile
import traceback

import bpy

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
import zipper_anything as za  # noqa: E402
from zipper_anything import make, nodes  # noqa: E402

fout = []


def leeg():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    if not hasattr(bpy.types.Scene, "zipper_anything"):
        za.register()


def goed(naam, ok, extra=""):
    print(("goed  " if ok else "FOUT  ") + naam, extra)
    if not ok:
        fout.append(naam)


def bol(**k):
    bpy.ops.mesh.primitive_uv_sphere_add(**k)
    return bpy.context.object


def rits(**k):
    st = bpy.context.scene.zipper_anything
    for a, b in k.items():
        setattr(st, a, b)
    try:
        r = bpy.ops.zipper.add()
    except RuntimeError as e:
        return None, str(e)
    return (bpy.context.active_object if r == {"FINISHED"} else None), str(r)


def punten(ob, stand):
    """Plaats van alle punten van het model zelf bij een stand van de schuiver."""
    nodes.put(nodes.modifier(ob), "Open", stand)
    ob.update_tag()
    dg = bpy.context.evaluated_depsgraph_get()
    dg.update()
    me = ob.evaluated_get(dg).to_mesh()
    return [v.co.copy() for v in me.vertices], me


def t_delen():
    """Een model van losse objecten krijgt samen een rits, en Remove geeft de losse delen terug."""
    leeg()
    romp = bol(radius=1)
    romp.name = "Romp"
    hoofd = bol(radius=0.6, location=(0, 0, 1.4))
    hoofd.name = "Hoofd"
    leg = bpy.data.objects.new("Leeg", None)
    bpy.context.collection.objects.link(leg)
    hoofd.parent = leg
    knoop = bol(radius=0.05, location=(0, -1.0, 0.2))
    knoop.name = "Knoop"
    for o in (romp, hoofd, knoop):
        o.select_set(True)
    voor = {o.name: (len(o.data.vertices), [round(x, 4) for r in o.matrix_world for x in r]) for o in (romp, hoofd, knoop)}
    n, w = rits()
    goed("delen: samen een rits", n is not None and len(n.data.vertices) > 1000, w)
    if n is None:
        return
    onder = min((n.matrix_world @ v.co).z for v in n.data.vertices)
    boven = max((n.matrix_world @ v.co).z for v in n.data.vertices)
    goed("delen: alles zit erin", onder < -0.95 and boven > 1.9, (onder, boven))
    goed("delen: losse delen weg", all(not o.visible_get() for o in (romp, hoofd, knoop)))
    bpy.ops.zipper.add()                      # Update
    n = bpy.context.active_object
    goed("delen: Update werkt", make.result_of(n) == n and len(make.parts_of(make.original_of(n))) == 3)
    bpy.ops.zipper.remove()
    na = {o.name: (len(o.data.vertices), [round(x, 4) for r in o.matrix_world for x in r]) for o in (romp, hoofd, knoop)}
    goed("delen: Remove geeft alles terug", voor == na and all(o.visible_get() and o.select_get() for o in (romp, hoofd, knoop)))
    goed("delen: niets blijft liggen", len(bpy.context.scene.objects) == 4,
         [o.name for o in bpy.context.scene.objects])
    # op een skelet
    leeg()
    bpy.ops.object.armature_add()
    rig = bpy.context.object
    delen = []
    for naam, z in (("A", 0.4), ("B", 1.1)):
        o = bol(radius=0.5, location=(0, 0, z))
        o.name = naam
        g = o.vertex_groups.new(name="Bone")
        g.add(range(len(o.data.vertices)), 1.0, "REPLACE")
        o.modifiers.new("Rig", "ARMATURE").object = rig
        delen.append(o)
    for o in delen:
        o.select_set(True)
    n, w = rits()
    goed("delen: samen op een skelet", n is not None and any(m.type == "ARMATURE" for m in n.modifiers), w)
    if n is None:
        return
    p0 = punten(n, 0.0)[0]
    rig.pose.bones[0].location = (1, 0, 0)
    bpy.context.view_layer.update()
    p1 = punten(n, 0.0)[0]
    goed("delen: beweegt mee", len(p0) == len(p1) and all(abs((b - a).length - 1) < 1e-3 for a, b in zip(p0, p1)))


def t_sleutels():
    """Shape keys bewegen mee, ook op een model van twee delen."""
    for delen in (1, 2):
        leeg()
        a = bol(radius=1)
        a.shape_key_add(name="Basis")
        k = a.data.shape_keys and a.shape_key_add(name="Omhoog")
        for p in k.data:
            p.co.z += 1.0
        a.data.shape_keys.key_blocks["Omhoog"].value = 0
        if delen == 2:
            b = bol(radius=0.3, location=(0, 0, 1.6))
            b.select_set(True)
            a.select_set(True)
            bpy.context.view_layer.objects.active = a
        n, w = rits()
        goed("sleutels: rits %d" % delen, n is not None, w)
        if n is None:
            continue
        p0 = punten(n, 0.0)[0]
        a.data.shape_keys.key_blocks["Omhoog"].value = 1
        bpy.context.view_layer.update()
        p1 = punten(n, 0.0)[0]
        mee = sum(abs((q - p).z - 1) < 1e-3 for p, q in zip(p0, p1)) / len(p0)
        goed("sleutels: beweegt mee %d" % delen, mee > (0.99 if delen == 1 else 0.6) and (delen == 1 or mee < 0.999), mee)


def t_te_dun():
    """Een stok is niet geschikt: dan komt er uitleg en verandert er niets."""
    leeg()
    bpy.ops.mesh.primitive_cylinder_add(radius=0.01, depth=3)
    ob = bpy.context.object
    n, w = rits()
    goed("te dun geeft uitleg", n is None and "Draw Zipper" in w, w)
    goed("te dun verandert niets", ob.visible_get() and len(bpy.context.scene.objects) == 1)


def t_basis():
    leeg()
    ob = bol()
    voor = [tuple(v.co) for v in ob.data.vertices]
    n, w = rits()
    goed("bol krijgt een rits", n is not None and make.TAG in n, w)
    goed("origineel verborgen en ongewijzigd", ob.hide_render and [tuple(v.co) for v in ob.data.vertices] == voor)
    dicht, _ = punten(n, 0.0)
    goed("dicht = vorm van het origineel", max(abs(p.length - 1) for p in dicht) < 0.2)
    op, _ = punten(n, 1.0)
    goed("open beweegt echt", max((a - b).length for a, b in zip(dicht, op)) > 0.15)
    goed("geen kapotte getallen", all(math.isfinite(x) for p in op for x in p))
    bpy.ops.zipper.animate()
    ad = n.animation_data
    goed("animatie staat erop", ad is not None and ad.action is not None)
    bpy.context.scene.frame_set(1)
    a = nodes.read(nodes.modifier(n), "Open")
    bpy.context.scene.frame_set(73)
    b = nodes.read(nodes.modifier(n), "Open")
    goed("animatie loopt van 0 naar 1", a < 0.01 and b > 0.99, (a, b))
    m, w = rits(teeth="PLASTIC")
    goed("bijwerken houdt animatie en geeft geen dubbele", m is not None and m.animation_data and
         m.animation_data.action and sum(make.TAG in o for o in bpy.data.objects) == 1, w)
    bpy.context.scene.frame_set(1)
    c = nodes.read(nodes.modifier(m), "Open")
    bpy.context.scene.frame_set(73)
    goed("animatie werkt na bijwerken", c < 0.01 and nodes.read(nodes.modifier(m), "Open") > 0.99)
    k = len(bpy.data.objects)
    goed("kopie als gewoon model", bpy.ops.zipper.freeze() == {"FINISHED"} and len(bpy.data.objects) == k + 1 and
         len(bpy.context.object.data.polygons) > len(m.data.polygons) and not bpy.context.object.modifiers)
    bpy.context.view_layer.objects.active = m
    bpy.ops.zipper.remove()
    goed("rits eraf geeft origineel terug", not ob.hide_render and not ob.hide_get() and
         bpy.context.active_object == ob and not any(make.TAG in o or make.INSIDE in o for o in bpy.data.objects))


def t_bewaren():
    leeg()
    bol()
    n, _ = rits()
    bpy.ops.zipper.animate()
    naam = n.name
    pad = os.path.join(tempfile.mkdtemp(), "rits.blend")
    bpy.ops.wm.save_as_mainfile(filepath=pad)
    bpy.ops.wm.open_mainfile(filepath=pad)
    n = bpy.data.objects[naam]
    bpy.context.scene.frame_set(73)
    goed("opslaan en openen houdt de animatie", nodes.read(nodes.modifier(n), "Open") > 0.99)
    bpy.context.view_layer.objects.active = n
    m, w = rits(metal="SILVER")
    goed("bijwerken na openen", m is not None, w)


def t_schaal():
    maten = []
    for schaal in ((1, 1, 1), (0.01, 0.01, 0.01), (250, 250, 250), (1, 2, 0.5), (-1, 1, 1)):
        leeg()
        ob = bol()
        ob.scale = schaal
        ob.rotation_euler = (0.3, 0.2, 0.1)
        ob.location = (12, -7, 3)
        bpy.context.view_layer.update()
        n, w = rits(where="FRONT")
        if n is None:
            goed("schaal %s" % (schaal,), False, w)
            continue
        mod = nodes.modifier(n)
        g = max(abs(x) for x in schaal)
        maten.append(nodes.read(mod, "Length") / g)
        doos = [n.matrix_world @ v.co for v in n.data.vertices]
        mid = sum(doos, doos[0] * 0) / len(doos)
        goed("schaal %s zit op zijn plek" % (schaal,), (mid - ob.location).length < g, round(maten[-1], 3))
    goed("rits even groot bij elke gelijke schaal", max(maten[:3]) - min(maten[:3]) < 0.02 * maten[0], maten[:3])


def t_soorten():
    leeg()
    bpy.ops.object.text_add()
    t = bpy.context.object
    t.data.extrude = 0.2
    n, w = rits()
    goed("tekst", n is not None, w)
    for naam, maak in (("kubus", bpy.ops.mesh.primitive_cube_add), ("ring", bpy.ops.mesh.primitive_torus_add),
                       ("aap", bpy.ops.mesh.primitive_monkey_add), ("kegel", bpy.ops.mesh.primitive_cone_add),
                       ("vlak", bpy.ops.mesh.primitive_plane_add), ("cilinder", bpy.ops.mesh.primitive_cylinder_add),
                       ("metabal", bpy.ops.object.metaball_add)):
        leeg()
        maak()
        n, w = rits()
        goed(naam, n is not None, w)


def t_lijnen():
    leeg()
    bpy.ops.curve.primitive_bezier_curve_add()
    c = bpy.context.object
    c.scale = (3, 3, 3)
    bpy.context.view_layer.update()
    n, w = rits()
    goed("losse rits langs een curve", n is not None and n.get("uz_loose"), w)
    m, w = rits(slider="RING")
    goed("losse rits bijwerken", m is not None and m.get("uz_loose"), w)
    leeg()
    ob = bol()
    bpy.ops.curve.primitive_bezier_curve_add(location=(0, -1.3, 0), rotation=(math.pi / 2, 0, 0))
    bpy.context.object.scale = (0.6,) * 3
    ob.select_set(True)
    bpy.context.view_layer.update()
    n, w = rits()
    goed("curve op een model", n is not None and "uz_line" in n and make.original_of(n) == ob, w)
    lang = nodes.read(nodes.modifier(n), "Length")
    m, w = rits(width=0.8)
    goed("bijwerken houdt de eigen lijn", abs(nodes.read(nodes.modifier(m), "Length") - lang) < 0.02 * lang, w)
    # gekozen randen op een open koker, met open bovenkant
    leeg()
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, end_fill_type="NOTHING")
    ob = bpy.context.object
    for e in ob.data.edges:
        a, b = (ob.data.vertices[i].co for i in e.vertices)
        e.select = False
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_mode(type="EDGE")
    bpy.ops.mesh.select_all(action="DESELECT")
    bpy.ops.object.mode_set(mode="OBJECT")
    ob.data.edges.foreach_set("select", [False] * len(ob.data.edges))
    e = next(e for e in ob.data.edges if abs(ob.data.vertices[e.vertices[0]].co.z - ob.data.vertices[e.vertices[1]].co.z) > 1)
    e.select = True
    bpy.ops.object.mode_set(mode="EDIT")
    try:
        bpy.ops.zipper.edges()
        goed("een enkele rand geeft uitleg", False)
    except RuntimeError as err:
        goed("een enkele rand geeft uitleg", "row of edges" in str(err))
    bpy.ops.mesh.subdivide(number_cuts=6)
    st = bpy.context.scene.zipper_anything
    st.ends, st.inside = "OPEN", "NONE"
    goed("gekozen randen", bpy.ops.zipper.edges() == {"FINISHED"})
    n = bpy.context.object
    p, me = punten(n, 1.0)
    boven = [q for q in p if q.z > 0.98]
    goed("open bovenkant gaat uit elkaar", len(boven) > 10)


def t_binnen():
    leeg()
    bpy.ops.mesh.primitive_monkey_add(location=(9, 9, 9))
    aap = bpy.context.object
    ob = bol(radius=2)
    n, w = rits(inside="OBJECT")
    goed("zonder gekozen voorwerp komt er uitleg", n is None and "Pick an object" in w, w[:80])
    n, w = rits(inside="OBJECT", inside_object=aap)
    kind = [c for c in n.children if make.INSIDE in c]
    bpy.context.view_layer.update()
    ver = max((kind[0].matrix_world @ v.co).length for v in kind[0].data.vertices)
    goed("eigen voorwerp past erin", len(kind) == 1 and ver < 2, round(ver, 2))
    goed("voorwerp zelf blijft staan", tuple(aap.location) == (9, 9, 9))
    n, w = rits(inside="NONE")
    goed("leeg van binnen", not n.children, w)
    bpy.ops.zipper.remove()
    goed("voorwerp bestaat nog na verwijderen", aap.name in bpy.data.objects and len(aap.data.vertices) > 0)
    del ob


def t_kapot():
    leeg()
    me = bpy.data.meshes.new("niets")
    ob = bpy.data.objects.new("niets", me)
    bpy.context.collection.objects.link(ob)
    bpy.context.view_layer.objects.active = ob
    n, w = rits()
    goed("leeg model geeft uitleg", n is None and "no surface" in w, w[:80])
    leeg()
    ob = bol()
    ob.scale = (0, 0, 0)
    bpy.context.view_layer.update()
    n, w = rits()
    goed("schaal nul geeft uitleg", n is None and "Error" in w, w[:80])
    leeg()
    ob = bol()
    ob.name = "Ünïcode \"naam\" \\ met 'tekens' en een heel erg lange staart die niet past in 63"
    n, w = rits()
    goed("rare naam", n is not None, w)
    bpy.ops.zipper.animate()
    leeg()
    ob = bol()
    ob.modifiers.new("s", "SUBSURF")
    n, w = rits()
    goed("model met bewerker erop", n is not None and len(ob.modifiers) == 1, w)
    bpy.data.objects.remove(ob)
    n2, w = rits()
    goed("origineel weggegooid geeft uitleg", n2 is None and "original" in w, w[:80])
    bpy.ops.zipper.remove()
    leeg()
    bpy.ops.object.light_add()
    goed("lamp: knop staat uit", not bpy.ops.zipper.add.poll())


def plekken(ob):
    dg = bpy.context.evaluated_depsgraph_get()
    ev = ob.evaluated_get(dg)
    me = ev.to_mesh()
    uit = [ev.matrix_world @ v.co for v in me.vertices]
    ev.to_mesh_clear()
    return uit


def verschil(a, b):
    """Grootste afstand van punten van a tot het dichtste punt van b."""
    from mathutils.kdtree import KDTree
    boom = KDTree(len(b))
    for i, p in enumerate(b):
        boom.insert(p, i)
    boom.balance()
    return max(boom.find(p)[2] for p in a)


def t_beweging():
    leeg()
    ob = bol()
    ob.keyframe_insert("location", frame=1)
    ob.location.x = 5
    ob.keyframe_insert("location", frame=20)
    bpy.context.scene.frame_set(1)
    n, w = rits()
    nodes.put(nodes.modifier(n), "Open", 0.0)
    n.update_tag()
    bpy.context.scene.frame_set(20)
    goed("beweegt mee met een model dat beweegt", verschil(plekken(ob), plekken(n)) < .1, verschil(plekken(ob), plekken(n)))
    leeg()                                                          # armature, rits gemaakt terwijl het model gebogen is
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32)
    ob = bpy.context.object
    ob.scale = (1, .8, 2)
    bpy.ops.object.transform_apply(scale=True)
    data = bpy.data.armatures.new("a")
    arm = bpy.data.objects.new("a", data)
    bpy.context.collection.objects.link(arm)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode="EDIT")
    onder, boven = data.edit_bones.new("onder"), data.edit_bones.new("boven")
    onder.head, onder.tail = (0, 0, -2), (0, 0, 0)
    boven.head, boven.tail, boven.parent = (0, 0, 0), (0, 0, 2), onder
    bpy.ops.object.mode_set(mode="OBJECT")
    a, b = ob.vertex_groups.new(name="onder"), ob.vertex_groups.new(name="boven")
    for v in ob.data.vertices:
        k = min(1, max(0, v.co.z * .5 + .5))
        a.add([v.index], 1 - k, "REPLACE")
        b.add([v.index], k, "REPLACE")
    ob.modifiers.new("arm", "ARMATURE").object = arm
    bot = arm.pose.bones["boven"]
    bot.rotation_mode = "XYZ"
    bot.rotation_euler = (.5, 0, .3)
    bpy.context.view_layer.objects.active = ob
    ob.select_set(True)
    n, w = rits()
    goed("armature komt mee", n is not None and [m.type for m in n.modifiers] == ["ARMATURE", "NODES"], w)
    nodes.put(nodes.modifier(n), "Open", 0.0)
    n.update_tag()
    for hoek in ((.5, 0, .3), (-.8, .2, 0), (0, .9, -.5)):
        bot.rotation_euler = hoek
        bpy.context.view_layer.update()
        ver = verschil(plekken(ob), plekken(n))
        goed("rits volgt het gebogen model", ver < .12, round(ver, 3))
    n, w = rits(inside="BALLS")
    kind = n.children[0]
    voor = plekken(kind)
    bot.rotation_euler = (.6, 0, 0)
    bpy.context.view_layer.update()
    ver = max((a - b).length for a, b in zip(voor, plekken(kind)))
    goed("ballen bewegen mee met de armature", ver > .3, round(ver, 2))
    n.location.x += 3                                               # met de hand verschoven, dan Update
    bpy.context.view_layer.update()
    n2, w = rits()
    goed("verschoven rits blijft na Update op zijn plek", n2 is not None and abs(n2.matrix_world.translation.x - 3) < .01, w)
    bpy.ops.zipper.remove()
    goed("na weghalen is de armature nog op het origineel", [m.type for m in ob.modifiers] == ["ARMATURE"])


def t_meteen():
    leeg()
    bpy.ops.mesh.primitive_monkey_add()
    n, w = rits()
    st = bpy.context.scene.zipper_anything
    goed("aap krijgt een gevulde binnenkant", len(n.children) == 1, list(n["uz_told"]))
    st.teeth, st.metal, st.slider = "COIL", "SILVER", "RING"
    st.lining_color = (0, 1, 0, 1)
    mod = nodes.modifier(n)
    goed("andere tanden en trekker meteen te zien", "Coil" in nodes.read(mod, "Teeth").name
         and "Ring" in nodes.read(mod, "Slider").name)
    goed("andere voering meteen te zien", any(tuple(m.diffuse_color) == (0, 1, 0, 1) for m in n.data.materials if m))
    leeg()
    bpy.ops.mesh.primitive_cube_add()
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="DESELECT")
    bpy.ops.object.mode_set(mode="OBJECT")
    ob = bpy.context.object
    ob.data.polygons[max(range(6), key=lambda i: ob.data.polygons[i].center.z)].select = True
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.delete(type="FACE")
    bpy.ops.object.mode_set(mode="OBJECT")
    n, w = rits()
    goed("open doos krijgt een dunne laag, met melding", len(n.children) == 1 and "hollow" in str(list(n["uz_told"]))
         and n.children[0].data.materials[0].use_backface_culling)


def t_ballen():
    leeg()
    ob = bol(segments=48, ring_count=32)
    n, w = rits(inside="BALLS")
    goed("ballen erin", len(n.children) == 1 and len(n.children[0].data.materials) == 5, w)
    ver = max((n.children[0].matrix_world @ v.co).length for v in n.children[0].data.vertices)
    goed("ballen blijven binnen het model", ver < 1.0, round(ver, 3))
    bpy.ops.zipper.remove()
    goed("ballen weg na weghalen", len(bpy.data.objects) <= 3 and not [o for o in bpy.data.objects if "Inside" in o.name])
    leeg()
    bpy.ops.mesh.primitive_monkey_add()
    bpy.context.object.modifiers.new("dik", "SOLIDIFY").thickness = .02
    n, w = rits(inside="BALLS")
    goed("ballen achter een dubbele wand", len(n.children) == 1, list(n["uz_told"]))
    leeg()
    bpy.ops.mesh.primitive_cube_add(scale=(1, .004, 1))
    n, w = rits(inside="BALLS")
    goed("geen ruimte voor ballen geeft uitleg", not n.children and "room for balls" in str(list(n["uz_told"])))


def t_binnenstebuiten():
    leeg()
    ob = bol()
    ob.data.flip_normals()
    n, w = rits()
    maat = max(p.length for p in plekken(n))
    goed("binnenstebuiten model blijft klein", n is not None and maat < 1.6, maat)
    leeg()
    ob = bol()
    ob.data.normals_split_custom_set([tuple(-x for x in (0, 0, -1))] * len(ob.data.loops))
    n, w = rits()
    zelf = [c.vector.z for p, c in ((p, n.data.corner_normals[p.loop_start]) for p in n.data.polygons)
            if p.material_index == 0]
    goed("eigen schaduw van een spelmodel blijft", sorted(zelf)[len(zelf) // 2] > .99)


def t_losse_vlakjes():
    """Hoekige modellen uit een GLB: elk vlakje zit los van zijn buren."""
    import bmesh
    for naam, maak in (("bol", bpy.ops.mesh.primitive_uv_sphere_add), ("cilinder", bpy.ops.mesh.primitive_cylinder_add),
                       ("ring", bpy.ops.mesh.primitive_torus_add), ("kubus", bpy.ops.mesh.primitive_cube_add)):
        leeg()
        maak()
        ob = bpy.context.object
        bm = bmesh.new()
        bm.from_mesh(ob.data)
        bmesh.ops.split_edges(bm, edges=bm.edges[:])
        bm.to_mesh(ob.data)
        bm.free()
        n, w = rits()
        goed("losse vlakjes: " + naam, n is not None)


def t_plat():
    """Een vlak van vier punten, een doos zonder deksel, en een fles uit losse delen."""
    import bmesh
    leeg()
    bpy.ops.mesh.primitive_plane_add(size=2)
    n, w = rits()
    goed("plat vlak", n is not None, w)
    leeg()
    bpy.ops.mesh.primitive_cube_add(size=2)
    bm = bmesh.new()
    bm.from_mesh(bpy.context.object.data)
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.normal.z > .9], context="FACES_ONLY")
    bm.to_mesh(bpy.context.object.data)
    bm.free()
    n, w = rits()
    goed("open doos", n is not None, w)
    leeg()
    bpy.ops.mesh.primitive_cylinder_add(radius=.6, depth=1.6)
    bpy.ops.mesh.primitive_cone_add(radius1=.6, radius2=.2, depth=.7, location=(0, 0, 1.1))
    bpy.ops.mesh.primitive_cylinder_add(radius=.2, depth=.8, location=(0, 0, 1.7))
    for ob in bpy.data.objects:
        ob.select_set(ob.type == "MESH")
    bpy.ops.object.join()
    voor = len(bpy.data.meshes)
    n, w = rits()
    delen = make.rt.islands(n.children[0].data) if n and n.children else []
    goed("fles uit losse delen heeft een vulling uit een stuk", len(set(delen)) == 1, len(set(delen)))
    goed("geen rommel achtergelaten", not [m for m in bpy.data.meshes if "Temp" in m.name], len(bpy.data.meshes) - voor)


def t_dubbele_wand():
    """Een wand met dikte: de binnenwand mag niet voor de opening hangen, de buitenwand blijft heel."""
    leeg()
    ob = bol()
    m = ob.modifiers.new("Solidify", "SOLIDIFY")
    m.thickness = 0.05
    n, w = rits()
    goed("dubbele wand: geen melding dat het model hol is", not list(n["uz_told"]), list(n["uz_told"]))


def t_dicht():
    """Een dichte rits: van buiten kijk je nergens door de huid heen. Vlakken achter een pit of knoop blijven staan."""
    import random
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    leeg()
    bpy.ops.mesh.primitive_cube_add(size=2)
    ob = bpy.context.object
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.45, location=(0, -1, 0))
    knoop = bpy.context.object
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob
    bpy.ops.object.join()
    boom = BVHTree.FromObject(ob, bpy.context.evaluated_depsgraph_get())
    n, w = rits()
    co, me = punten(n, 0.0)
    na = BVHTree.FromPolygons([n.matrix_world @ c for c in co], [tuple(p.vertices) for p in me.polygons])
    random.seed(1)
    door = 0
    for _ in range(3000):
        start = Vector([random.gauss(0, 1) for _ in range(3)]).normalized() * 5
        kant = (Vector([random.uniform(-1, 1) for _ in range(3)]) - start).normalized()
        a, b = boom.ray_cast(start, kant), na.ray_cast(start, kant)
        door += a[0] is not None and (b[0] is None or b[3] > a[3] + .05)
    goed("dichte rits heeft geen gaten", door <= 3, door)


for toets in (t_delen, t_sleutels, t_te_dun, t_plat, t_dicht, t_losse_vlakjes, t_dubbele_wand, t_beweging, t_ballen, t_meteen, t_binnenstebuiten, t_basis, t_bewaren, t_schaal, t_soorten, t_lijnen, t_binnen, t_kapot):
    if len(sys.argv) > 1 and toets.__name__ not in sys.argv[1:] and "--" not in sys.argv and "-P" not in sys.argv:
        continue
    try:
        toets()
    except Exception:
        traceback.print_exc()
        fout.append(toets.__name__)
        print("FOUT  " + toets.__name__)
print("\nBlender", bpy.app.version_string, "| FOUT: %d" % len(fout), fout)
sys.stdout.flush()
os._exit(1 if fout else 0)
