# Verloop hook-variant e (issue #704, Regisseur 1 dec 2026): de scharnier-Short met eindstop 115° (WqgDSDL5twg),
# nu als echte schermopname met de echte interface. Komt in proces_e.py ná verloop8.py, dus verloop_pro hieronder
# vervangt die van v8 en de hulpjes (xdo, ocr, rect, deel, film, MUIS, _glij, herteken, scherm_punt) blijven.
# Wat er echt gebeurt: een houten been (zelfde vorm als e2e/scherm_pro.py) staat rechtop in de weergave, de 3D-cursor
# staat op de knie (zoals je hem zelf zet), de echte muis klikt in het paneel van Click Joints Pro op de knop "115°"
# onder "Or a hinge that bends up to:", klikt het onderbeen aan, pakt de echte Bend-schuif en sleept tot de stop
# (gradenboog van de add-on) en voorbij (rood van de add-on), en terug.

def _been_e(naam="been"):
    def straal(x):
        if x < 0:
            r = 5.6 + 1.6 * (min(-x, 40.0) / 40.0) ** 0.9
        else:
            r = 5.6 - 1.4 * min(x, 40.0) / 40.0 + 0.6 * math.exp(-((x - 15.0) / 7.0) ** 2)
        r += 0.35 * math.exp(-(x / 4.0) ** 2)
        eind = abs(x) - 39.0
        if eind > 0:
            r *= math.sqrt(max(0.0, 1.0 - (eind / 3.0) ** 2))
        return r
    import bmesh as _bm
    xs = [-42.0 + 0.25 * i for i in range(12)] + [-39.0 + 0.5 * i for i in range(50)]
    xs = [x for x in xs if x < -14.0] + [round(-14.0 + 0.2 * i, 4) for i in range(141)]
    xs += [14.0 + 0.5 * i for i in range(1, 51)] + [39.0 + 0.25 * i for i in range(1, 12)]
    xs = sorted(set(round(x, 4) for x in xs if -42.0 < x < 42.0))
    n = 160
    bm = _bm.new()
    p0 = bm.verts.new((-42.0, 0, 0))
    p1 = bm.verts.new((42.0, 0, 0))
    ringen = []
    for x in xs:
        r = max(straal(x), 0.05)
        ringen.append([bm.verts.new((x, r * math.cos(2 * math.pi * k / n), r * math.sin(2 * math.pi * k / n)))
                       for k in range(n)])
    for k in range(n):
        bm.faces.new((p0, ringen[0][(k + 1) % n], ringen[0][k]))
        bm.faces.new((p1, ringen[-1][k], ringen[-1][(k + 1) % n]))
    for a, b in zip(ringen, ringen[1:]):
        for k in range(n):
            bm.faces.new((a[k], a[(k + 1) % n], b[(k + 1) % n], b[k]))
    _bm.ops.recalc_face_normals(bm, faces=bm.faces[:])
    me = bpy.data.meshes.new(naam)
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = True
    ob = bpy.data.objects.new(naam, me)
    bpy.context.scene.collection.objects.link(ob)
    mat = bpy.data.materials.new("Wood")
    mat.diffuse_color = (0.80, 0.58, 0.36, 1.0)
    mat.roughness = 0.5
    me.materials.append(mat)
    return ob


def verloop_pro():
    log(f"Blender {bpy.app.version_string}, zip {zip_pad}")
    bpy.ops.extensions.package_install_files(filepath=zip_pad, repo="user_default", enable_on_install=True)
    yield 1.0
    pr = bpy.context.preferences
    try:
        pr.system.viewport_aa = "OFF"
    except Exception as f:  # noqa: BLE001
        log(f"KORT viewport_aa {f}")
    pr.inputs.use_mouse_continuous = False
    pr.system.use_region_overlap = False
    pr.view.ui_scale = float(os.environ.get("CJ_E_UI", "1.6"))
    pr.view.show_tooltips = False
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    us = bpy.context.scene.unit_settings
    us.system, us.scale_length, us.length_unit = "METRIC", 0.001, "MILLIMETERS"
    lid = _been_e()
    for o in bpy.context.scene.objects:
        o.select_set(False)
    lid.select_set(True)
    bpy.context.view_layer.objects.active = lid
    mc = Matrix.Identity(4)
    for i, v in enumerate((Vector((0, 1, 0)), Vector((0, 0, 1)), Vector((1, 0, 0)))):   # H, buigkant, lidas
        mc.col[i][:3] = v
    c = bpy.context.scene.cursor
    c.rotation_mode = "QUATERNION"
    c.matrix = mc
    inst = bpy.context.scene.click_joints
    inst.as_bron = "CURSOR"
    inst.uit_elkaar = False
    inst.toon_bereik = True
    venster, g3 = gebied3d()
    try:      # Ctrl+Space: de 3D-weergave over het hele venster, met kop en paneel (zoals iemand dat zelf doet)
        with bpy.context.temp_override(window=venster, area=g3):
            bpy.ops.screen.screen_full_area(use_hide_panels=False)
        yield 0.3
        venster, g3 = gebied3d()
    except Exception as f:  # noqa: BLE001
        log(f"KORT full_area {f}")
    ruimte = g3.spaces.active
    ruimte.show_region_header = True
    ruimte.show_region_toolbar = False
    ruimte.show_region_ui = True
    ruimte.show_gizmo_navigate = True
    ov = ruimte.overlay
    ov.show_floor = ov.show_axis_x = ov.show_axis_y = False
    ov.show_text = False
    ov.show_cursor = True            # de 3D-cursor op de knie is te zien, zoals bij iemand die hem zelf zette
    ov.show_outline_selected = True
    sh = ruimte.shading
    sh.type = "SOLID"
    sh.light = "STUDIO"
    sh.color_type = "MATERIAL"
    sh.background_type = "THEME"
    try:
        gr = pr.themes[0].view_3d.space.gradients
        gr.background_type = "SINGLE_COLOR"
        gr.high_gradient = (0.188, 0.188, 0.188)
    except Exception as f:  # noqa: BLE001
        log(f"KORT thema {f}")
    ruimte.clip_start, ruimte.clip_end = 0.1, 5000.0
    ruimte.lens = 50.0
    for _ in range(16):
        if wiel_naar_tabblad():
            break
        yield 0.2
    # weergave: been rechtop (dij boven, -X omhoog in beeld), knie buigt naar rechts (+Z), iets schuin van voren
    a = math.radians(float(os.environ.get("CJ_E_SCHUIN", "22")))
    boven = Vector((-1.0, 0.0, 0.0))
    kijk = Vector((0.0, math.cos(a), math.sin(a) * -1.0))
    terug = -kijk
    rechts = boven.cross(terug)
    rechts.normalize()
    terug = rechts.cross(boven)
    rot = Matrix((rechts, boven, terug)).transposed().to_quaternion()
    rv = ruimte.region_3d
    rv.view_perspective = "PERSP"
    rv.view_rotation = rot
    rv.view_location = Vector((float(os.environ.get("CJ_E_MIDX", "4")), 0.0, float(os.environ.get("CJ_E_MIDZ", "14"))))
    rv.view_distance = float(os.environ.get("CJ_E_AFSTAND", "160"))
    herteken()
    yield 0.4

    def vind(tekst, keer=4):
        for _ in range(keer):
            herteken()
            r = ocr(tekst)
            if r:
                return r
            yield 0.15
        return None

    lab = yield from vind("bends up to")
    wv = rect("WINDOW")
    ui = rect("UI")
    film["metingen"]["weergave"] = wv
    film["metingen"]["paneel"] = ui
    film["metingen"]["label_ocr"] = lab
    log(f"KORT paneel {ui} weergave {wv} label {lab}")
    if lab is not None:
        knop = (ui[0] + ui[2] // 2, lab[1] + int(20 * pr.view.ui_scale))
    else:
        knop = (ui[0] + ui[2] // 2, ui[1] + 600)
    rust = (wv[0] + int(wv[2] * 0.55), wv[1] + int(wv[3] * 0.70))
    xdo("mousemove", str(rust[0]), str(rust[1]))
    MUIS["x"], MUIS["y"] = rust
    T = {"t": 0.0}
    _vk = globals().get("_VK")

    def tik():
        T["t"] += 1.0 / FPS7
    if _vk is not None:
        _vk["elke"] = tik

    def tot(sec):
        while T["t"] < sec - 1e-6:
            yield 1.0 / FPS7

    def naar(x, y, duur):
        g = _glij(x, y, duur, 0.8)
        n = max(1, int(round(duur * FPS7)))
        for _ in range(n):
            yield 1.0 / FPS7
        g.wait()
        MUIS["x"], MUIS["y"] = int(x), int(y)

    def klik8():
        xdo("click", "1")
        film["kliks"].append(round(T["t"], 3))

    vangnet = []
    deel("start")
    yield from tot(0.5)
    # 1. de knop 115°: muis erheen, kort stil, echte klik
    yield from naar(knop[0], knop[1], 0.55)
    yield from tot(1.25)
    klik8()
    yield 1.0 / FPS7
    for _ in range(90):
        if bpy.data.objects.get("been_A") and bpy.data.objects.get("been_B"):
            break
        yield 1.0 / FPS7
    if not (bpy.data.objects.get("been_A") and bpy.data.objects.get("been_B")):
        vangnet.append("knop")
        log("KORT vangnet knop: Place hinge 115 via script")
        bpy.ops.click_joints.plaats_scharnier(stand="115")
    deel("klik")
    a_, b_ = bpy.data.objects.get("been_A"), bpy.data.objects.get("been_B")
    stop = float(a_["cj_bereik_graden"]) if a_ is not None and "cj_bereik_graden" in a_ else 115.0
    film["metingen"]["stop"] = round(stop, 2)
    film["metingen"]["stand"] = int(a_["cj_stand"]) if a_ is not None and "cj_stand" in a_ else None
    log(f"KORT scharnier A={a_ is not None} B={b_ is not None} stop {stop}")
    yield 0.5
    # 2. onderbeen aanklikken
    if b_ is not None:
        bb = [b_.matrix_world @ Vector(cc) for cc in b_.bound_box]
        mid = sum(bb, Vector()) / 8.0
        mid = mid + (Vector((0.0, 0.0, 0.0)) - mid) * 0.25   # iets naar de knie toe
        pt = scherm_punt(mid)
        if pt is not None:
            yield from naar(pt[0], pt[1], 0.45)
            yield 0.15
            for o in bpy.context.scene.objects:
                o.select_set(False)
            klik8()
            yield 1.0 / FPS7
            yield 1.0 / FPS7
        if bpy.context.view_layer.objects.active is not b_:
            vangnet.append("onderbeen")
            for o in bpy.context.scene.objects:
                o.select_set(False)
            b_.select_set(True)
            bpy.context.view_layer.objects.active = b_
    deel("onderbeen")
    yield 0.2
    # 3. Bend-schuif: tot de stop, even stil, voorbij (rood), terug
    wm = bpy.context.window_manager
    schuif = None
    for _ in range(4):
        herteken()
        yield 1.0 / FPS7
        schuif = ocr("Bend")
        if schuif:
            break
    film["metingen"]["bend_ocr"] = schuif
    gesleept = False
    if schuif is not None:
        sx = schuif[0] + 30
        yield from naar(sx, schuif[1], 0.4)
        yield 0.1
        deel("schuif")
        xdo("mousedown", "1")
        film["kliks"].append(round(T["t"], 3))
        yield 1.0 / FPS7
        x = sx
        rechts_x = ui[0] + ui[2] + 400
        k = 0
        while float(wm.cj_scharnier_pose) < stop - 1.2 and k < 120:
            x = min(rechts_x, x + (6 if float(wm.cj_scharnier_pose) < stop - 14.0 else 2))
            xdo("mousemove", str(int(x)), str(schuif[1]))
            k += 1
            yield 1.0 / FPS7
        film["metingen"]["bij_stop"] = round(float(wm.cj_scharnier_pose), 1)
        deel("stop")
        for _ in range(28):           # bijna 1 s stil op de stop
            yield 1.0 / FPS7
        k = 0
        while float(wm.cj_scharnier_pose) < stop + 12.0 and k < 40:
            x = min(rechts_x, x + 5)
            xdo("mousemove", str(int(x)), str(schuif[1]))
            k += 1
            yield 1.0 / FPS7
        film["metingen"]["rood"] = round(float(wm.cj_scharnier_pose), 1)
        film["metingen"]["rood_vlakken"] = len(a_.get("cj_rood_vlakken", [])) // 2 if a_ is not None else 0
        deel("rood")
        for _ in range(30):
            yield 1.0 / FPS7
        k = 0
        while float(wm.cj_scharnier_pose) > 0.5 and k < 60:
            x -= 10
            xdo("mousemove", str(int(x)), str(schuif[1]))
            k += 1
            yield 1.0 / FPS7
        xdo("mouseup", "1")
        MUIS["x"], MUIS["y"] = int(x), schuif[1]
        gesleept = film["metingen"]["rood"] > stop
        deel("terug")
        log(f"KORT sleep: stop {stop}, bij stop {film['metingen']['bij_stop']}, rood {film['metingen']['rood']} "
            f"({film['metingen']['rood_vlakken']} vlakken)")
    if not gesleept:
        vangnet.append("schuif")
    yield from naar(rust[0], rust[1], 0.5)
    yield 0.6
    film["metingen"]["vangnet"] = vangnet
    log(f"KORT vangnet {vangnet}")
    subprocess.run(["import", "-window", "root", os.path.join(scherm_basis.uitmap, "laatste.png")])
