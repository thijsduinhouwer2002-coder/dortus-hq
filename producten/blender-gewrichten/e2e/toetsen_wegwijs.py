"""Toetsen voor click_joints/wegwijs.py: de aanwijzingen voor een eigen model (skelet of startkubus gekozen, te klein,
losse stukken, volgende gewricht, geweigerde snede, na de export). Leest de regels en de velden, geen scherm nodig."""
import bmesh
import bpy
from mathutils import Matrix

import figuren
from hulp import addon, delen, plaats, stap, weg

REGEL_MAX = 34  # de zijbalk is standaard ongeveer 35 tekens breed
VERBODEN = ("pro ", "buy", "$", "shop", "store", "gumroad", "superhive", "dortus")  # platformregels 6.1 en 6.3


def actief(ob):
    for o in bpy.context.view_layer.objects:
        o.select_set(o is ob)
    bpy.context.view_layer.objects.active = ob


def dozen_model(dozen):
    """Eén object uit kubussen: (plek op de x-as, zijde, vlakken omgekeerd)."""
    bm = bmesh.new()
    for x, zijde, om in dozen:
        deel = bmesh.ops.create_cube(bm, size=zijde, matrix=Matrix.Translation((x, 0, 0)))["verts"]
        if om:
            bmesh.ops.reverse_faces(bm, faces=list({f for v in deel for f in v.link_faces}))
    me = bpy.data.meshes.new("wegwijs_dozen")
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new("wegwijs_dozen", me)
    bpy.context.scene.collection.objects.link(ob)
    return ob


def alles():
    """In de gratis versie staan de aanwijzingen aan, in Pro uit (init_betaald.py): Pro wijst zelf de weg. Dan toetsen
    we eerst dat er echt niets verschijnt, en daarna de regels zelf met de schakelaar even aan."""
    w = addon("wegwijs")
    aan = w.AAN[0]
    if not aan:
        ob = figuren.arm("wegwijs_uit")
        ob["cj_gesloten"], ob["cj_stukken"] = True, 3
        w.teken(None, ["mag niet verschijnen"])  # zou zonder layout een fout geven
        stap("wegwijs: in Pro staan de aanwijzingen uit", w.stukken_regels(ob) == [])
        stap("wegwijs: in Pro ook geen melding na een weigering", w.na_weigering(ob) == "")
        bpy.data.objects.remove(ob)
        w.AAN[0] = True
    try:
        inhoud(w)
    finally:
        w.AAN[0] = aan


def inhoud(w):
    ctx, scene = bpy.context, bpy.context.scene
    gezien = []

    def zie(naam, regels, moet):
        gezien.extend(regels)
        stap(f"wegwijs {naam}: {regels}", (moet in " ".join(regels)) if moet else not regels)

    arm = figuren.arm()
    zie("los model van goede maat: niets", w.verkeerd_object(ctx, arm) + w.volgende(ctx, arm), "")

    # Skelet, leeg object en startkubus.
    rig = bpy.data.objects.new("wegwijs_rig", bpy.data.armatures.new("wegwijs_rig"))
    leeg = bpy.data.objects.new("wegwijs_leeg", None)
    scene.collection.objects.link(rig)
    scene.collection.objects.link(leeg)
    zie("skelet gekozen", w.verkeerd_object(ctx, rig), "Skeleton selected")
    zie("leeg object gekozen", w.verkeerd_object(ctx, leeg), "no mesh")
    oud = bpy.data.objects.get("Cube")
    if oud is not None:
        oud.name = "Cube_oud"
    bpy.ops.mesh.primitive_cube_add(size=20)
    kubus = ctx.view_layer.objects.active
    kubus.name = "Cube"
    zie("startkubus gekozen", w.verkeerd_object(ctx, kubus), "Press H")
    kubus.hide_set(True)
    zie("startkubus verborgen", w.verkeerd_object(ctx, kubus), "")

    # Losse stukken: Check mesh telt ze.
    actief(arm)
    bpy.ops.click_joints.controleer()
    stap(f"wegwijs: arm is één stuk ({arm.get('cj_stukken')})", arm.get("cj_stukken") == 1)
    zie("één stuk: niets", w.stukken_regels(arm), "")
    stap("wegwijs: bij één stuk geen melding na een weigering", w.na_weigering(arm) == "")
    dubbel = bpy.data.objects.new("wegwijs_dubbel", arm.data.copy())
    ander = bpy.data.objects.new("wegwijs_ander", arm.data.copy())
    ander.location.y = 100
    scene.collection.objects.link(dubbel)
    scene.collection.objects.link(ander)
    actief(dubbel)
    ander.select_set(True)
    bpy.ops.object.join()
    bpy.ops.click_joints.controleer()
    zie("twee stukken", w.stukken_regels(dubbel), "Made of 2 separate pieces")
    del dubbel["cj_stukken"], dubbel["cj_gesloten"]
    zie("nog niet geteld: niets", w.stukken_regels(dubbel), "")
    scene.cursor.location = (0, 500, 0)  # naast het model: Place joint weigert, zonder dat Check mesh is aangeklikt
    gewricht, gemeld = addon("gewricht"), []
    echt = gewricht.meld
    gewricht.meld = lambda op, soort, tekst: (gemeld.append(tekst), echt(op, soort, tekst))[1]
    try:
        bpy.ops.click_joints.plaats()
    except RuntimeError:
        pass
    finally:
        gewricht.meld = echt
    stap("wegwijs: Place joint meldt het zelf bij de weigering", "Join into one" in gemeld[-1])
    zie("twee stukken na een weigering", w.stukken_regels(dubbel), "Made of 2 separate pieces")
    stap("wegwijs: de melding noemt de knop", "Join into one" in w.na_weigering(dubbel))
    dubbel["cj_deel"] = "A"
    zie("op een gesneden deel geen Join into one", w.stukken_regels(dubbel), "")
    stap("wegwijs: ook geen melding bij een gesneden deel", w.na_weigering(dubbel) == "")
    del dubbel["cj_deel"]
    dubbel["cj_voxel"] = 0.5
    stap("wegwijs: geen melding als er al is samengevoegd", w.na_weigering(dubbel) == "")
    del dubbel["cj_voxel"]
    bpy.ops.click_joints.maak_gesloten()
    kopie = ctx.view_layer.objects.active
    bpy.ops.click_joints.controleer()
    zie("samengevoegd maar los van elkaar", w.stukken_regels(kopie), "2 pieces do not touch")
    bpy.data.objects.remove(kopie)
    bpy.data.objects.remove(dubbel)

    # Een holte is geen los stuk (keuring 24 dec), een los onderdeel met omgekeerde vlakken wel.
    for naam, dozen, moet in (
            ("holle kubus", ((0, 20, False), (0, 16, True)), 1),
            ("holle kubus met een los blok ernaast", ((0, 20, False), (0, 16, True), (40, 10, False)), 2),
            ("blok met een omgekeerd blok ernaast", ((0, 20, False), (40, 10, True)), 2),
            ("blok met een gewoon blok erin", ((0, 20, False), (0, 10, False)), 2)):
        ob = dozen_model(dozen)
        actief(ob)
        bpy.ops.click_joints.controleer()
        stap(f"wegwijs: {naam} telt {moet} ({ob.get('cj_stukken')})", ob.get("cj_stukken") == moet)
        stap(f"wegwijs: {naam}, advies klopt", bool(w.stukken_regels(ob)) == (moet > 1) == bool(w.na_weigering(ob)))
        bpy.data.objects.remove(ob)
    ob = dozen_model(((0, 20, True), (0, 16, False)))  # Check mesh keurt dit af, dus hier alleen de telling zelf
    stap("wegwijs: holle kubus helemaal binnenstebuiten telt 1", w.losse_stukken(ob.data) == 1)
    bpy.data.objects.remove(ob)

    # Maat: een figuur aan een rig onder 25 cm krijgt advies, en de genoemde Unit Scale klopt.
    actief(arm)
    bpy.ops.object.duplicate()
    pop = ctx.view_layer.objects.active
    pop.modifiers.new("Armature", "ARMATURE").object = rig
    ctx.view_layer.update()
    regels = w.maat_regels(ctx, pop)
    zie("klein figuur met rig", regels, "Longest side")
    schaal = scene.unit_settings.scale_length
    scene.unit_settings.scale_length = float(regels[-1].split()[2])
    mm = w.langste_zijde([pop], scene)
    stap(f"wegwijs: met de genoemde Unit Scale wordt het {mm:.0f} mm", 265 <= mm <= 295)
    zie("figuur van 28 cm: niets", w.maat_regels(ctx, pop), "")
    scene.unit_settings.scale_length = schaal

    # Te groot als geheel terwijl het gekozen deel zelf past: Convert to mm staat er dan niet.
    ver = bpy.data.objects.new("wegwijs_ver", arm.data.copy())
    ver.location.x = 700
    ver.modifiers.new("Armature", "ARMATURE").object = rig
    scene.collection.objects.link(ver)
    ctx.view_layer.update()
    regels = w.maat_regels(ctx, pop)
    zie("elk deel past, samen te groot", regels, "too big")
    scene.unit_settings.scale_length = float(regels[-1].split()[2])
    mm = w.langste_zijde([pop, ver], scene)
    stap(f"wegwijs: ook dan klopt de genoemde Unit Scale ({mm:.0f} mm)", 265 <= mm <= 295)
    scene.unit_settings.scale_length = schaal
    ver.scale = (20, 20, 20)
    ctx.view_layer.update()
    zie("ander deel te groot", w.maat_regels(ctx, pop), "Convert to mm")
    actief(ver)
    stap("wegwijs: bij dat deel staat Convert to mm echt", bpy.ops.click_joints.zet_om_mm.poll())
    zie("naast de knop Convert to mm geen tweede advies", w.maat_regels(ctx, ver), "")
    bpy.data.objects.remove(ver)
    bpy.data.objects.remove(pop)

    # Gewricht, daarna een weigering naast het model: stap 3 zegt dat er niets is gesneden.
    del arm["cj_stukken"]
    lijst = plaats("wegwijs arm", arm, (0, 0, 0), (1, 0, 0))
    stap("wegwijs: na een gelukte snede wordt er niet geteld", "cj_stukken" not in arm)
    stap("wegwijs: snede gelukt, geen melding", len(lijst) == 2 and not w.niet_gesneden(ctx, lijst[0]))
    zie("eerste paar: niets extra", w.volgende(ctx, lijst[0]), "")
    zie("na de eerste snede geen maatadvies", w.maat_regels(ctx, arm), "")
    derde = bpy.data.objects.new("wegwijs_derde", lijst[0].data.copy())
    derde["cj_deel"] = "A"
    scene.collection.objects.link(derde)
    ctx.view_layer.update()
    zie("derde deel erbij", w.volgende(ctx, lijst[0]), "Click the part you want to cut")
    bpy.data.objects.remove(derde)
    deel = lijst[0]
    actief(deel)
    scene.cursor.location = (0, 500, 0)
    try:
        bpy.ops.click_joints.plaats()
    except RuntimeError:
        pass
    zie("geweigerde snede", w.niet_gesneden(ctx, deel), "nothing was cut")
    zie("weigering niet bij een ander deel", w.niet_gesneden(ctx, lijst[1]), "")
    stap("wegwijs: nog steeds twee delen", len(delen()) == 2)
    scene["cj_laatste_export"] = ["x.stl"]
    zie("na export", w.na_export(ctx), "Print one joint first")
    del scene["cj_laatste_export"]
    scene["cj_niet_gesneden"] = ""

    stap("wegwijs: elke regel past in de zijbalk", all(len(r) <= REGEL_MAX for r in gezien))
    stap("wegwijs: geen reclame", not any(v in (r + " ").lower() for r in gezien for v in VERBODEN))

    for o in [o for o in scene.objects if o.get("cj_passing") == "rood"]:
        bpy.data.objects.remove(o)
    weg(lijst)
    for o in (rig, leeg, kubus, arm):
        bpy.data.objects.remove(o)
    if oud is not None:
        oud.name = "Cube"
