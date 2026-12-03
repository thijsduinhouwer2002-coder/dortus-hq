    # ---- regisseur-57: eerst de Fit test strip, echt geklikt, getoond en een speling getypt ----
    vangnet = []
    deel("start")
    yield from tot(0.15)
    sp = yield from vind("Clearance")
    ft = yield from vind("Fit test ball")
    film["metingen"]["clearance_ocr"] = sp
    film["metingen"]["fittest_ocr"] = ft
    log(f"KORT clearance {sp} fit test {ft}")
    if ft is None:
        ft = (ui[0] + ui[2] // 3, ui[1] + 700)
        vangnet.append("fittest_ocr")
    if sp is not None:          # even langs de schuif Clearance, zoals iemand die leest wat er staat
        yield from naar(sp[0] + 70, sp[1], 0.42)
        yield from tot(T["t"] + 0.3)
    yield from naar(ft[0], ft[1], 0.36)
    yield from tot(T["t"] + 0.12)
    klik8()
    yield 1.0 / FPS7

    def strip_delen():
        c = bpy.data.collections.get("Fit test")
        return [o for o in c.all_objects if o.type == "MESH"] if c is not None else []
    for _ in range(90):
        if len(strip_delen()) >= 5:
            break
        yield 1.0 / FPS7
    deel("fit_klik")
    if not strip_delen():
        vangnet.append("fittest")
        log("KORT vangnet fit test via script")
        bpy.ops.click_joints.testkaart(soort="KOGEL")
    strip = strip_delen()
    film["metingen"]["strip_delen"] = len(strip)
    film["metingen"]["strip_namen"] = sorted(o.name for o in strip)
    log(f"KORT strip {len(strip)} delen: {film['metingen']['strip_namen']}")
    for _ in range(6):
        yield 1.0 / FPS7

    def strip_vak():
        pts = []
        for o in strip:
            for c in o.bound_box:
                q = scherm_punt(o.matrix_world @ Vector(c))
                if q is not None:
                    pts.append(q)
        if not pts:
            return None
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        return min(xs), min(ys), max(xs), max(ys)

    def strip_top():
        bb = [o.matrix_world @ Vector(c) for o in strip for c in o.bound_box]
        lo = Vector((min(v.x for v in bb), min(v.y for v in bb), min(v.z for v in bb)))
        hi = Vector((max(v.x for v in bb), max(v.y for v in bb), max(v.z for v in bb)))
        return Vector(((lo.x + hi.x) / 2, (lo.y + hi.y) / 2, hi.z))

    # bovenaanzicht: muis de weergave in, echte toets numpad 7
    yield from naar(wv[0] + int(wv[2] * 0.5), wv[1] + int(wv[3] * 0.45), 0.34)
    yield from tot(T["t"] + 0.1)
    # proef 2: de waaier van de add-on (witte boog en streep per kogel) liep over de getallen. Weergave-instelling
    # toon_bereik uit (dezelfde schakelaar staat in het paneel bij een gewricht); Figure from rig zet hem zelf weer aan.
    if os.environ.get("CJ9_WAAIER", "uit") == "uit":
        bpy.context.scene.click_joints.toon_bereik = False
    sh.show_cavity = True            # randen van het getal zichtbaar maken in de grijze solid-weergave
    try:
        sh.cavity_type = "BOTH"
        sh.cavity_ridge_factor = 2.0
        sh.cavity_valley_factor = 2.0
    except Exception as f:  # noqa: BLE001
        log(f"KORT cavity {f}")
    xdo("key", "KP_7")
    film["kliks"].append(round(T["t"], 3))
    for _ in range(8):
        yield 1.0 / FPS7
    deel("boven")
    # echt inzoomen met het wiel, de muis steeds op de middelste staaf (0.20), tot die ±190 px breed is: dan
    # staan 0.15, 0.20 en 0.25 groot in beeld en zijn de getallen te lezen (proef 1: hele strip, getallen te klein)
    midden_staaf = [o for o in strip if o.name.startswith("Fit 0.20")] or strip

    def staaf_breed():
        xs = [scherm_punt(o.matrix_world @ Vector(c)) for o in midden_staaf for c in o.bound_box]
        xs = [q[0] for q in xs if q is not None]
        return (max(xs) - min(xs)) if xs else 0

    def staaf_top():
        bb = [o.matrix_world @ Vector(c) for o in midden_staaf for c in o.bound_box]
        return Vector((sum(v.x for v in bb) / len(bb), sum(v.y for v in bb) / len(bb), max(v.z for v in bb)))
    for k in range(30):
        if staaf_breed() > int(os.environ.get("CJ9_STAAF_PX", "190")):
            break
        q = scherm_punt(staaf_top())
        if q is not None and (abs(q[0] - MUIS["x"]) > 12 or abs(q[1] - MUIS["y"]) > 12):
            yield from naar(q[0], q[1], 0.14)
        xdo("click", "4")
        yield 1.0 / FPS7
        yield 1.0 / FPS7
    vak = strip_vak()
    film["metingen"]["strip_vak"] = [int(v) for v in vak] if vak else None
    film["metingen"]["staaf_px"] = int(staaf_breed())
    log(f"KORT strip in beeld {film['metingen']['strip_vak']}")
    deel("cijfers")
    yield from naar(MUIS["x"] + 60, MUIS["y"] + 140, 0.5)
    yield from tot(T["t"] + 1.4)
    # speling typen: echte klik in de schuif (zonder slepen opent Blender het getal), alles kiezen, typen, Enter
    inst0 = bpy.context.scene.click_joints
    film["metingen"]["speling_voor"] = round(float(inst0.speling_mm), 3)
    deel("speling")
    getypt = os.environ.get("CJ9_SPELING", "0.15")
    if sp is not None:
        yield from naar(sp[0] + 70, sp[1], 0.42)
        yield from tot(T["t"] + 0.15)
        klik8()
        for _ in range(8):
            yield 1.0 / FPS7
        xdo("key", "ctrl+a")
        yield 1.0 / FPS7
        for teken in getypt:
            xdo("type", teken)
            for _ in range(3):
                yield 1.0 / FPS7
        for _ in range(4):
            yield 1.0 / FPS7
        xdo("key", "Return")
        for _ in range(10):
            yield 1.0 / FPS7
    if abs(float(inst0.speling_mm) - float(getypt)) > 1e-4:
        vangnet.append("speling")
        inst0.speling_mm = float(getypt)
    film["metingen"]["speling_na"] = round(float(inst0.speling_mm), 3)
    log(f"KORT speling {film['metingen']['speling_voor']} naar {film['metingen']['speling_na']}")
    # terug naar de robot: muis de weergave in, numpad 1 en Home (alles in beeld)
    yield from naar(rust[0], rust[1], 0.36)
    yield from tot(T["t"] + 0.1)
    xdo("key", "KP_1")
    film["kliks"].append(round(T["t"], 3))
    yield 1.0 / FPS7
    yield 1.0 / FPS7
    xdo("key", "Home")
    film["kliks"].append(round(T["t"], 3))
    for _ in range(4):
        yield 1.0 / FPS7
    yield from sleep_draai(-120, -40, 0.45)
    yield from tot(T["t"] + 0.2)
    deel("rig")
    # ---- daarna zoals v8: Figure from rig ----
