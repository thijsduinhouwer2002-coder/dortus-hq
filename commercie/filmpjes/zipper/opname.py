"""Echte schermopname van Zipper Anything in Blender met venster. Klok, muis en OCR komen uit pro-robot/film.py.
    blender --gpu-backend opengl -p 0 0 1920 1080 --python opname.py -- <map> <zip> <banaan|meloen>
Rekentijd van de rits wordt apart gemeten (metingen.rekentijd): de film loopt beeld voor beeld, dus de echte wachttijd
wordt in de montage teruggezet."""
import os
import time

HIER = os.path.dirname(os.path.abspath(__file__))
_bron = open(os.path.join(HIER, "..", "pro-robot", "film.py")).read()
_kop, _rest = _bron.split('\nif os.environ.get("CJ_R")')
exec(compile(_kop.replace('"Click Joints"', '"Zipper"'), "film_kop", "exec"))
sys.path.insert(0, HIER)
import fruit as FR  # noqa: E402
WAT = a[2]
VOL = os.environ.get("ZA_STAND", "MATERIAL")
RONDES = int(os.environ.get("ZA_RONDES", "4"))


def teken():
    herteken()
    venster = bpy.context.window_manager.windows[0]
    with bpy.context.temp_override(window=venster, screen=venster.screen):
        bpy.ops.wm.redraw_timer(type="DRAW_WIN_SWAP", iterations=RONDES if K["rec"] else 1)


def rits():
    return next((o for o in bpy.context.scene.objects if o.name.endswith(" Zipper") and o.visible_get()), None)


def open_waarde(zet=None):
    mod = next(m for m in rits().modifiers if m.type == "NODES")
    ident = next(i.identifier for i in mod.node_group.interface.items_tree
                 if getattr(i, "in_out", "") == "INPUT" and i.name == "Open")
    try:
        v = getattr(mod.properties.inputs, ident)
        if zet is not None:
            v.value = zet
        return v.value
    except AttributeError:
        if zet is not None:
            mod[ident] = zet
        return mod[ident]


def schuif_open(duur=2.4):
    q = yield from knop("Open", vak=rect("UI"))
    z = rect("UI")
    if not q:
        film["vangnet"].append("Open niet gevonden")
        open_waarde(1.0)
        rits().update_tag()
        return
    x0 = z[0] + 12 + (z[2] - 40) * open_waarde()                     # pak de schuif waar hij staat: eerst dicht, dan open
    yield from naar(x0, q[1] , .5)
    yield .15
    xknop(1, True)
    film["kliks"].append(round(tijd(), 3))
    deel("sleep begin")
    yield .1
    yield glij(z[0] + 8, q[1], .9, boog=0)
    yield .25
    deel("weer open")
    yield glij(z[0] + z[2] - 8, q[1], duur, boog=0)
    yield .2
    xknop(1, False)
    deel("sleep eind")
    yield .2
    film["metingen"]["open"] = open_waarde()
    if open_waarde() < .9:
        film["vangnet"].append(f"Open bleef op {open_waarde():.2f}")


def verloop():
    import importlib
    log(f"Blender {bpy.app.version_string}")
    film["metingen"]["blender"] = bpy.app.version_string
    bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
    yield .5
    za = importlib.import_module("bl_ext.user_default.zipper_anything")
    oud = za.run

    def gemeten(*p, **k):
        t = time.time()
        uit = oud(*p, **k)
        film["metingen"].setdefault("rekentijd", []).append(round(time.time() - t, 2))
        return uit
    za.run = gemeten
    s = bpy.context.scene
    for o in list(s.objects):
        bpy.data.objects.remove(o)
    ob = FR.banaan() if WAT == "banaan" else FR.meloen()
    film["metingen"]["vlakken"] = len(ob.data.polygons)
    ob.location.z = -min(v.co.z for v in ob.data.vertices)
    kijk()
    bpy.context.preferences.inputs.use_mouse_continuous = False
    sp = gebied_3d()[1].spaces.active
    sp.shading.type = VOL
    if VOL == "SOLID":
        sp.shading.color_type = "MATERIAL"
        ob.active_material.diffuse_color = (.96, .54, .02, 1) if WAT == "banaan" else (.08, .25, .05, 1)
    sp.overlay.show_outline_selected = False           # de oranje rand valt over de tandjes
    s.render.fps = 30
    s.frame_end = 120
    st = s.zipper_anything
    st.inside_color = (.93, .70, .33, 1) if WAT == "banaan" else (.80, .05, .04, 1)
    # voering in de kleur van de schil: diep binnenin houdt de voering op en zie je de schil zelf
    st.lining_color = (.93, .55, .05, 1) if WAT == "banaan" else (.24, .42, .11, 1)
    if WAT == "banaan":
        zet_weergave(Quaternion((0, 0, 1), .34) @ Quaternion((1, 0, 0), math.radians(84)), Vector((0, .3, 1.6)), 4.5)
    else:
        zet_weergave(Quaternion((0, 0, 1), .10) @ Quaternion((1, 0, 0), math.radians(74)), Vector((0, 0, .95)), 3.9)
    yield .5
    for _ in range(14):
        teken()
        if tabblad():
            break
        yield .3
    # materialen een keer klaarzetten (rits erop, weer eraf), zodat het beeld niet half gekleurd is
    v, g = gebied_3d()
    regio = next(r for r in g.regions if r.type == "WINDOW")
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob
    with bpy.context.temp_override(window=v, area=g, region=regio):
        bpy.ops.zipper.add()
    for _ in range(90):
        teken()
        yield .5
    with bpy.context.temp_override(window=v, area=g, region=regio):
        bpy.ops.zipper.remove()
    film["metingen"]["rekentijd_vooraf"] = film["metingen"].pop("rekentijd")
    for o in s.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = ob if WAT == "meloen" else None
    if WAT == "meloen":
        ob.select_set(True)
    w = rect("WINDOW")
    xzet(w[0] + int(w[2] * .25), w[1] + int(w[3] * .7))
    for _ in range(6):
        teken()
        yield .3
    begin_opname()
    deel("start")
    yield .5
    if WAT == "banaan":
        yield from kies(ob)
        deel("gekozen")
        yield .35
        yield from druk("Add Zipper", vak=rect("UI"))
        yield .5
        if rits() is None:
            film["vangnet"].append("Add Zipper")
            with bpy.context.temp_override(window=v, area=g, region=regio):
                bpy.ops.zipper.add()
        yield .6
        yield from schuif_open()
        yield 1.0
        yield from druk("Animate", vak=rect("UI"))
        yield .5
        deel("afspelen")
        begin, laatste = s.frame_current, s.frame_current + 90
        n0 = K["n"]

        def speel():
            s.frame_set(min(laatste, begin + K["n"] - n0))
            return s.frame_current < laatste
        K["haken"].append(speel)
        yield 3.6
    else:
        yield from druk("Draw Zipper", vak=rect("UI"))
        yield .3
        # een glimlach over de schil
        from mathutils.bvhtree import BVHTree
        boom = BVHTree.FromPolygons([v_.co for v_ in ob.data.vertices], [tuple(p.vertices) for p in ob.data.polygons])
        plek = []
        for i in range(61):
            t = i / 60
            x = -.95 + 1.9 * t
            z = .42 * (x / .95) ** 2 - .28
            h = boom.ray_cast(Vector((x, -5, z)), Vector((0, 1, 0)))
            plek.append(scherm_punt(tuple(h[0] + ob.location)))
        yield from naar(*plek[0], .6)
        yield .2
        xknop(1, True)
        film["kliks"].append(round(tijd(), 3))
        deel("lijn begin")
        yield .1
        n0 = K["n"]

        def lijn():
            e = min(1, (K["n"] - n0 + 1) / 66)
            e = e * e * (3 - 2 * e) * 60
            i = min(59, int(e))
            p, q = plek[i], plek[i + 1]
            xzet(p[0] + (q[0] - p[0]) * (e - i), p[1] + (q[1] - p[1]) * (e - i))
            return e < 60
        K["haken"].append(lijn)
        yield 2.4
        xknop(1, False)
        deel("lijn eind")
        yield .4
        if rits() is None:
            film["vangnet"].append("Draw Zipper")
        yield .1
        yield from schuif_open(2.0)
        yield 1.4
    deel("eind")
    film["metingen"]["objecten"] = [o.name for o in s.objects]


gang = verloop()
exec(compile("RUST = " + _rest.split("\nRUST = ", 1)[1], "film_staart", "exec"))
