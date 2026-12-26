"""X89: speelt deel 2, stap 3 tot en met 12, van de startgids na zoals een mens, in Blender 5.3.0 met venster onder Xvfb. Starten met neem_op.sh.
  blender --gpu-backend opengl -p 0 0 1920 1080 --python proef.py -- <uitmap> <pro.zip> <AvatarSample_D.glb>
Echte X-muis, toetsen en het lezen van knoppen (tesseract) komen uit commercie/filmpjes/demo-pro/demo.py; het verloop staat hier. Lukt een klik niet,
dan doet het script die ene handeling zelf en staat dat bij de stap onder `hulp`. Uit: gids.json (na elke stap bijgewerkt) en een schermbeeld per stap.
Oordeel per stap: klopt, klopt niet (de gids zegt iets anders dan wat er stond) of niet te zeggen (ons script miste, dat zegt niets over de gids)."""
import os, sys
_D = os.path.join(os.path.dirname(os.path.abspath(__file__)), *[".."] * 5, "commercie", "filmpjes", "demo-pro", "demo.py")
_S = open(_D, encoding="utf-8").read(); _A = "\ndef verloop():"
if _S.count(_A) != 1: sys.exit("FOUT: demo.py is veranderd, verloop() niet precies een keer gevonden")
exec(compile(_S[:_S.index(_A)], "demo.py, alleen de hulpfuncties", "exec"), globals())

import importlib  # noqa: E402
import difflib  # noqa: E402
import mss.tools  # noqa: E402
import numpy as np  # noqa: E402

TOT = int(os.environ.get("GIDS_TOT") or 99)          # stop na deze stap van de gids (99 = alles)
SCHAAL = 0.1857                                       # stap 4 van de gids
THUIS = os.environ["HOME"]                            # de map van onze nagebootste gebruiker
G = {"klaar": False, "fout": None, "machine": {}, "stappen": [], "metingen": {}}
HULP = []                                             # wat het script in deze stap zelf deed, zonder muis of toets
K["sct"] = mss.mss()


# ---------------------------------------------------------------- vastleggen
def bewaar():
    with open(os.path.join(MAP, "gids.json"), "w", encoding="utf-8") as f:
        json.dump(G, f, indent=1, ensure_ascii=False)


def foto(naam):
    teken()
    g = K["sct"].grab(K["sct"].monitors[0])
    mss.tools.to_png(g.rgb, g.size, output=os.path.join(MAP, f"{naam}.png"))


def stap(nr, titel, oordeel, zag, lezen=False):
    """Een regel in het verslag met een schermbeeld. oordeel: True klopt, False klopt niet, None niet te zeggen.
    lezen: in deze stap is niets bediend, alleen gescrold, gelezen of gemeten."""
    naam = f"stap-{len(G['stappen']) + 1:02d}-gids-{nr.split()[0]}"
    try:
        foto(naam)
    except Exception as e:  # noqa: BLE001
        log(f"geen schermbeeld: {e!r}")
    woord = "niet te zeggen" if oordeel is None else ("klopt" if oordeel else "klopt niet")
    G["stappen"].append({"gids": nr, "titel": titel, "oordeel": woord, "zag": zag, "hulp": list(HULP), "lezen": lezen, "beeld": naam + ".jpg"})
    HULP.clear()
    bewaar()
    log(f"STAP {nr} {titel}: {woord} | {zag}")


def hulp(t):
    HULP.append(t)
    log(f"HULP {t}")


def geheugen_nul():
    try:
        with open("/proc/self/clear_refs", "w") as f:
            f.write("5")                              # zet VmHWM terug naar het gebruik van nu
    except OSError as e:
        log(f"piekteller niet terug te zetten: {e}")


def geheugen():
    """Hoogste geheugengebruik van Blender sinds geheugen_nul, in GB."""
    with open("/proc/self/status") as f:
        return round(next(int(r.split()[1]) for r in f if r.startswith("VmHWM")) / 1048576, 2)


# ---------------------------------------------------------------- muis (zonder opnameklok, dus eigen versies)
def naar(x, y, duur=None, boog=1.0):
    x0, y0 = MUIS["x"], MUIS["y"]
    for i in range(1, 11):
        e = zacht5(i / 10)
        xzet(x0 + (x - x0) * e, y0 + (y - y0) * e)
        yield 0.02


def draai_beeld(dx):
    """Middelste muisknop vast, opzij en los: rond het figuur kijken."""
    w = rect("WINDOW")
    x0, y0 = w[0] + w[2] // 2 - dx // 2, w[1] + w[3] // 2
    yield from naar(x0, y0)
    xknop(2, True)
    yield 0.05
    for i in range(1, 31):
        xzet(x0 + dx * i / 30, y0)
        yield 0.03
    xknop(2, False)
    yield 0.2


def boven_beeld():
    w = rect("WINDOW")
    yield from naar(w[0] + w[2] // 2, w[1] + int(w[3] * 0.55))
    yield 0.15


def wacht_tot(f, tikken=60, pauze=0.1):
    """Telt tikken, geen seconden: tijdens een zware knop staat de klok van Blender stil en telt er niets."""
    for _ in range(tikken):
        try:
            if f():
                return True
        except (ReferenceError, AttributeError):
            pass
        yield pauze
    return False


def woorden(vak, groot=1):
    """Alle woorden in vak: [(woord, x, y)], midden van het woord op het scherm."""
    g = K["sct"].grab(K["sct"].monitors[0])
    x0, y0, b, h = [int(v) for v in vak]
    arr = np.frombuffer(g.raw, np.uint8).reshape(g.height, g.width, 4)[y0:y0 + h, x0:x0 + b, :3].mean(axis=2)
    arr = np.repeat(np.repeat(arr, groot, axis=0), groot, axis=1)
    pgm = np.where(arr > 165, 0, 255).astype(np.uint8)
    pad = os.path.join(MAP, "ocr_w.pgm")
    with open(pad, "wb") as f_:
        f_.write(f"P5 {pgm.shape[1]} {pgm.shape[0]} 255\n".encode() + pgm.tobytes())
    r = subprocess.run(["tesseract", pad, "stdout", "--psm", "11", "tsv"], capture_output=True, text=True)
    uit = []
    for regel in r.stdout.splitlines()[1:]:
        d = regel.split("\t")
        if len(d) == 12 and d[11].strip():
            uit.append((d[11].strip(), x0 + (int(d[6]) + int(d[8]) // 2) // groot, y0 + (int(d[7]) + int(d[9]) // 2) // groot))
    return uit


def rij_tekst(y, marge=13):
    """Wat er in het paneel op deze hoogte staat, zoals tesseract het leest."""
    z = rect("UI")
    ws = [w for w in woorden([z[0], max(0, y - 30), z[2], 60], groot=2) if abs(w[2] - y) <= marge]
    return " ".join(w[0] for w in sorted(ws, key=lambda w: w[1]))


def zoek(tekst, kant="neer", keer=60):
    """Een knop of regel in het paneel, met het muiswiel als hij niet in beeld staat."""
    q = yield from knop(tekst, vak=rect("UI"), scrol=-keer if kant == "neer" else keer)
    if q is None:
        q = yield from knop(tekst, vak=rect("UI"), scrol=keer if kant == "neer" else -keer)
    return q


def druk_knop(tekst, kant="neer"):
    q = yield from zoek(tekst, kant)
    if q:
        yield from naar(*q)
        yield 0.15
        klik()
    return q


def menu(*pad, niet=None):
    """Bovenbalk: File, dan de regel, dan eventueel het submenu. True als alles gevonden en geklikt is."""
    q = yield from klik_op("File", [0, 0, 400, 70], "menu File")
    if q:
        q = yield from wacht_ocr(pad[0], [0, 30, 800, 1050], keer=20, niet=niet)
    if not q:
        xtoets("Escape")
        yield 0.3
        return False
    yield from naar(*q)
    yield 0.4
    if len(pad) == 1:
        klik()
        yield 0.3
        return True
    boven = max(0, q[1] - 400)
    r = yield from wacht_ocr(pad[1], [q[0] + 60, boven, 900, min(900, 1080 - boven)], keer=15)
    if not r:
        xtoets("Escape")
        yield 0.2
        xtoets("Escape")
        yield 0.3
        return False
    yield from naar(q[0] + 260, q[1])                 # eerst opzij, dan pas omlaag, anders klapt het submenu dicht
    yield from naar(*r)
    yield 0.2
    klik()
    yield 0.3
    return True


def niet_bewaren():
    """Het venstertje "Save changes before closing?" weg met Don't Save. True als het er stond."""
    yield 0.6
    teken()
    if not ocr("Save changes", vak=SCHERM):
        return False
    q = ocr("Don't Save", vak=SCHERM)
    if q:
        yield from naar(*q)
        yield 0.1
        klik()
        yield 0.3
    return True


# ---------------------------------------------------------------- bestandsvenster
def browser(soort=None):
    """Het bestandsvenster, of de rechthoek [x, y, b, h] van een regio daarin (None als het er niet is)."""
    for w in bpy.context.window_manager.windows:
        for a_ in w.screen.areas:
            if a_.type == "FILE_BROWSER":
                if soort is None:
                    return a_
                r = next((r for r in a_.regions if r.type == soort), None)
                return [w.x + r.x, w.y + w.height - (r.y + r.height), r.width, r.height] if r and r.width > 1 and r.height > 1 else None
    return None


def opties():
    """Het vak rechts met Bone Dir; staat dat dicht, dan het hele venster, zodat het lezen niet struikelt."""
    return browser("TOOL_PROPS") or browser("WINDOW")


def gekozen_nu():
    return [o for o in bpy.context.view_layer.objects if o.select_get()]


def operator(f, **kw):
    """Een knop van Pro of Blender zonder muis, met het 3D-venster als plek."""
    v, g = gebied_3d()
    r = next(r for r in g.regions if r.type == "WINDOW")
    with bpy.context.temp_override(window=v, screen=v.screen, area=g, region=r):
        return f(**kw)


def params():
    b = browser()
    return b.spaces.active.params if b else None


def map_goed():
    """Staat het venster niet in onze map (een echte gebruiker bladert dan), dan zetten wij de map."""
    p = params()
    d = p.directory.decode() if isinstance(p.directory, bytes) else p.directory
    if os.path.realpath(d) != os.path.realpath(THUIS):
        hulp("het bestandsvenster stond in een andere map; map door het script gezet")
        p.directory = THUIS.encode()
        yield 1.0


def kies_bestand(naam):
    teken()
    kand = [(difflib.SequenceMatcher(None, w[0].lower(), naam.lower()).ratio(), w) for w in woorden(browser("WINDOW"))]
    for _, w in sorted([k for k in kand if k[0] >= 0.72], key=lambda k: -k[0])[:4]:
        yield from naar(w[1], w[2])
        yield 0.1
        klik()
        yield 0.6
        if params() and params().filename == naam:
            return True
    hulp(f"{naam} niet met de muis te kiezen; bestandsnaam door het script ingevuld")
    params().filename = naam
    yield 0.3
    return False


def bevestig(tekst, f, tikken=100):
    """De knop rechtsonder in het bestandsvenster; mist die, dan Enter."""
    teken()
    q = ocr(tekst, vak=browser("EXECUTE") or browser("WINDOW"), laatste=True)
    if q:
        yield from naar(*q)
        yield 0.15
        klik()
        if (yield from wacht_tot(f, tikken)):
            return True
    if browser():
        w = browser("WINDOW")
        yield from naar(w[0] + w[2] // 2, w[1] + w[3] - 40)
        xtoets("Return")
        if (yield from wacht_tot(f, tikken)):
            log(f"{tekst}: met Enter bevestigd")
            return True
    return False


# ---------------------------------------------------------------- meten in Blender
def punten(o):
    """Hoekpunten zoals ze op het scherm staan (met modifiers), in wereldmaten."""
    e = o.evaluated_get(bpy.context.evaluated_depsgraph_get())
    me = e.to_mesh()
    co = np.empty(len(me.vertices) * 3, np.float32)
    me.vertices.foreach_get("co", co)
    e.to_mesh_clear()
    m = np.array(o.matrix_world)
    return co.reshape(-1, 3) @ m[:3, :3].T + m[:3, 3]


def maat_mm(objs):
    p = np.concatenate([punten(o) for o in objs])
    return [round(float(v), 1) for v in (p.max(axis=0) - p.min(axis=0)) * bpy.context.scene.unit_settings.scale_length * 1000]


def meshes():
    return [o for o in bpy.context.view_layer.objects if o.type == "MESH" and o.visible_get()]


def raakpunten(ob, houd, n=4):
    """Schermpunten waar ob echt vooraan ligt, het midden eerst en minstens 30 beeldpunten uit elkaar. houd kiest de hoekpunten."""
    from bpy_extras.view3d_utils import location_3d_to_region_2d, region_2d_to_origin_3d, region_2d_to_vector_3d
    venster, gebied = gebied_3d()
    regio = next(r for r in gebied.regions if r.type == "WINDOW")
    rv = gebied.spaces.active.region_3d
    dg = bpy.context.evaluated_depsgraph_get()
    p = houd(punten(ob))
    if len(p) == 0:
        return []
    p = p[::max(1, len(p) // 500)]
    p = p[np.argsort(np.linalg.norm(p - p.mean(axis=0), axis=1))]
    uit = []
    for v in p:
        q = location_3d_to_region_2d(regio, rv, Vector([float(c) for c in v]))
        if q is None or not (8 < q.x < regio.width - 8 and 8 < q.y < regio.height - 8):
            continue
        raak, _, _, _, hob, _ = bpy.context.scene.ray_cast(dg, region_2d_to_origin_3d(regio, rv, q), region_2d_to_vector_3d(regio, rv, q))
        s = (int(venster.x + regio.x + q.x), int(venster.y + venster.height - (regio.y + q.y)))
        if raak and hob is not None and hob.name == ob.name and all(math.dist(s, u) >= 30 for u in uit):
            uit.append(s)
            if len(uit) == n:
                break
    return uit


def klik_object(ob, plekken):
    """Klikt tot ob gekozen is: eerst twee keer op dezelfde plek, dan ernaast. Geeft wat elke klik koos."""
    koos, naam = [], ob.name
    for q in plekken[:1] * 2 + plekken[1:]:
        eerst = [o.name for o in gekozen_nu()]
        yield from naar(*q)
        yield 0.1
        klik()
        yield 0.8                                     # langer dan een dubbelklik
        nu = gekozen_nu()
        koos.append("niets" if not nu else f"niets nieuws, nog {len(nu)} onderdelen geselecteerd" if len(nu) > 1 or ([nu[0].name] == eerst and nu[0].name != naam)
                    else f"{nu[0].name} ({'botten' if nu[0].type == 'ARMATURE' else nu[0].type.lower()})")
        if len(nu) == 1 and nu[0].name == naam and bpy.context.view_layer.objects.active == nu[0]:
            return koos, True
    hulp(f"{naam} niet met de muis te kiezen, door het script gekozen")
    for o in gekozen_nu():
        o.select_set(False)
    ob = bpy.data.objects[naam]
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob
    yield 0.4
    return koos, False


def klik_uitleg(koos, gelukt, wat):
    if gelukt and len(koos) == 1:
        return f"een klik op {wat} koos meteen {koos[0]}"
    return f"klikken op {wat} koos achter elkaar: {', '.join(koos) or 'geen plek gevonden'}"


def klik_oordeel(koos, gelukt):
    return None if not koos or koos[0].startswith("niets") else bool(gelukt and len(koos) == 1)


def delen():
    return [o for o in bpy.context.scene.objects if o.get("cj_deel") and o.visible_get()]


def dicht_model():
    """De dichte kopie van Make watertight (cj_bron, nog geen gesneden deel)."""
    return next((o for o in bpy.context.scene.objects if o.type == "MESH" and o.get("cj_bron") and not o.get("cj_deel")), None)


def rig():
    return next((o for o in bpy.context.scene.objects if o.type == "ARMATURE"), None)


def pro(naam):
    return importlib.import_module("bl_ext.user_default.click_joints." + naam)


def zijbalk():
    return next(r for r in gebied_3d()[1].regions if r.type == "UI")


def open_tab():
    """N, en dan een klik op het verticale tabblad Click Joints."""
    if not gebied_3d()[1].spaces.active.show_region_ui:
        yield from boven_beeld()
        xtoets("n")
        yield 0.8
        teken()
        if not gebied_3d()[1].spaces.active.show_region_ui:
            hulp("zijbalk (N) door het script geopend")
            gebied_3d()[1].spaces.active.show_region_ui = True
            yield 0.6
            teken()
    if zijbalk().active_panel_category == "Click Joints":
        return "stond al open"
    q = tab_click_cuts()                              # zoekt in demo.py het tabblad dat met Click begint
    if q:
        yield from naar(*q)
        yield 0.1
        klik()
        yield 0.6
        teken()
        if zijbalk().active_panel_category == "Click Joints":
            return "klik op het tabblad"
    for _ in range(12):
        if tabblad():
            return "Ctrl en muiswiel boven de tabbladen (de klik op het tabblad miste)"
        yield 0.3
        teken()
    hulp("tabblad Click Joints door het script geopend")
    zijbalk().active_panel_category = "Click Joints"
    yield 0.5
    return "door het script"


def figuur_maken(sleutel):
    """Klik op Figure from rig, klok en piekgeheugen. Geeft True als er delen kwamen."""
    q = yield from zoek("Figure from rig", "op")
    if q:
        yield from naar(*q)
        yield 0.2
    geheugen_nul()
    t, klaar = time.time(), False
    if q:
        klik()
        klaar = yield from wacht_tot(delen, 150, 0.05)
    if not klaar:
        hulp("Figure from rig met de operator gestart" + ("" if q else " (knop niet gevonden)"))
        t = time.time()
        try:
            operator(bpy.ops.click_joints.figuur_uit_rig)
        except RuntimeError as e:
            log(f"Figure from rig: {e}")
    G["metingen"][sleutel] = {"seconden": round(time.time() - t, 1), "piek_gb": geheugen(), "gewrichten": figuur_lijst(), "delen": [o.name for o in delen()],
                              "overgeslagen": next((o["cj_rig_overgeslagen"] for o in delen() if o.get("cj_rig_overgeslagen")), "")}
    bewaar()
    yield 0.6
    return bool(delen())


def negen(sleutel):
    """Leest "9 joints" onder Figure joints. Geeft (uitleg, aantal)."""
    m = G["metingen"][sleutel]
    n = len(m["gewrichten"])
    q = yield from zoek(f"{n} joints", "neer")
    tekst = f"{n} gewrichten, {len(m['delen'])} delen"
    if q:
        kop = ocr("Figure joints", vak=rect("UI"))
        tekst += f"; in het paneel staat \"{rij_tekst(q[1])}\"" + (", onder de kop Figure joints" if kop and kop[1] < q[1] else ", de kop Figure joints stond niet in hetzelfde beeld")
    else:
        tekst += "; de regel in het paneel las ons script niet, dit aantal komt uit het bestand"
    if m["overgeslagen"]:
        tekst += f"; overgeslagen: {m['overgeslagen']}"
    return tekst, n


def stl_maat(pad):
    """(laagste hoek, hoogste hoek, aantal driehoeken) van een binaire STL."""
    with open(pad, "rb") as f:
        b = f.read()
    n = int.from_bytes(b[80:84], "little")
    v = np.frombuffer(b, dtype=np.dtype([("n", "<f4", 3), ("v", "<f4", 9), ("a", "<u2")]), count=n, offset=84)["v"].reshape(-1, 3)
    return v.min(axis=0), v.max(axis=0), n


# ---------------------------------------------------------------- het verloop, met de nummers van de gids
def reis():
    M_ = G["metingen"]
    with open("/proc/cpuinfo") as f:
        cpu = next((r.split(":")[1].strip() for r in f if r.startswith("model name")), "?")
    with open("/proc/meminfo") as f:
        ram = next(int(r.split()[1]) for r in f if r.startswith("MemTotal")) / 1048576
    if "bl_ext.user_default.click_joints" not in bpy.context.preferences.addons:
        raise RuntimeError("Click Joints Pro staat niet aan")
    with open(os.path.join(os.path.dirname(pro("paneel").__file__), "blender_manifest.toml"), encoding="utf-8") as f:
        versie = next((r.split('"')[1] for r in f if r.startswith("version")), "?")
    G["machine"] = {"blender": bpy.app.version_string, "pro": versie, "processor": cpu, "kernen": os.cpu_count(), "geheugen_gb": round(ram, 1),
                    "interface": round(bpy.context.preferences.view.ui_scale, 2)}
    bewaar()

    # ------------------------------------------------ stap 3
    bpy.context.scene["x89"] = 1                      # merkteken: weg na File > New
    yield from menu("New", "General")
    yield from niet_bewaren()
    if not (yield from wacht_tot(lambda: "x89" not in bpy.context.scene, 30)):
        hulp("nieuw bestand met de operator")
        bpy.ops.wm.read_homefile(app_template="")
    yield 1.5
    teken()
    begin = sorted(o.name for o in bpy.context.scene.objects)
    kubus = bpy.data.objects.get("Cube")
    if kubus:
        q = scherm_punt(kubus.matrix_world.translation)
        yield from naar(*q)
        klik()
        yield 0.5
        gekozen = kubus.select_get()
        xtoets("Delete")
        weg = yield from wacht_tot(lambda: "Cube" not in bpy.context.scene.objects, 15)
        if not weg:
            hulp("kubus door het script verwijderd")
            bpy.data.objects.remove(bpy.data.objects["Cube"])
        stap("3", "File > New > General, kubus weg", True if weg else None,
             f"nieuw bestand met {', '.join(begin)}; klik op de kubus {'koos hem' if gekozen else 'koos hem niet'}, Delete {'haalde hem meteen weg, zonder vraag' if weg else 'deed niets'}")
    else:
        stap("3", "File > New > General, kubus weg", False, f"geen kubus; wel: {', '.join(begin)}")

    yield from menu("Import", "2.0")
    if not (yield from wacht_tot(browser, 40)):
        hulp("importvenster met de operator geopend")
        with bpy.context.temp_override(window=bpy.context.window_manager.windows[0], area=gebied_3d()[1]):
            bpy.ops.import_scene.gltf("INVOKE_DEFAULT")
        yield from wacht_tot(browser, 40)
    yield 1.0
    yield from map_goed()
    yield from kies_bestand("AvatarSample_D.glb")
    sp = browser().spaces.active
    open_ = bool(sp.show_region_tool_props and browser("TOOL_PROPS"))
    if not open_:
        hulp("de opties rechts stonden dicht; door het script geopend (de gids noemt daarvoor het tandwiel)")
        sp.show_region_tool_props = True
        yield 0.8
    teken()
    kop = ocr("Bones & Skin", vak=opties()) or ocr("Bones", vak=opties())
    q = ocr("Bone Dir", vak=opties())
    gescrold = False
    for _ in range(8):
        if q:
            break
        z = opties()
        yield from naar(z[0] + z[2] // 2, z[1] + z[3] // 2)
        yield from wiel(False, 2)
        yield 0.3
        teken()
        gescrold, q = True, ocr("Bone Dir", vak=opties())
    eerst = sp.active_operator.bone_heuristic
    if q:
        yield from naar(q[0] + 150, q[1])
        yield 0.15
        klik()
        r = yield from wacht_ocr("Temperance", keer=10)
        if r:
            yield from naar(*r)
            yield 0.15
            klik()
            yield 0.5
        else:
            xtoets("Escape")                          # sluit alleen het lijstje
            yield 0.3
    keus = sp.active_operator.bone_heuristic
    if keus != "TEMPERANCE":
        hulp("Bone Dir door het script op Temperance gezet")
        sp.active_operator.bone_heuristic = "TEMPERANCE"
        yield 0.4
    stap("3", "Importvenster: Bone Dir op Temperance", True if q and keus == "TEMPERANCE" else None,
         f"opties rechts {'stonden meteen open' if open_ else 'stonden dicht, het tandwiel is dus nodig'}; kop Bones & Skin {'gelezen' if kop else 'niet gelezen'}; "
         f"Bone Dir stond op {eerst}, na de klik op {keus}{'; eerst scrollen in dat vak' if gescrold else ''}")

    voor = {o.name for o in bpy.data.objects}
    t = time.time()
    if not (yield from bevestig("Import glTF 2.0", rig, 80)):
        hulp("import met de operator")
        if browser():
            xtoets("Escape")
            yield 1.0
        bpy.ops.import_scene.gltf(filepath=GLB, bone_heuristic="TEMPERANCE")
    M_["import_s"] = round(time.time() - t, 1)
    yield 1.2
    teken()
    nieuw = [o for o in bpy.data.objects if o.name not in voor]
    zicht = [o for o in nieuw if o.visible_get()]
    stap("3", "AvatarSample_D.glb staat erin", bool(rig()) and sum(o.type == "MESH" for o in zicht) == 3,
         f"import {M_['import_s']} s; erbij: " + ", ".join(f"{o.name} ({o.type.lower()}{'' if o in zicht else ', verborgen hulpobject'})" for o in nieuw))

    # ------------------------------------------------ stap 4
    niet = [o.name for o in zicht if not o.select_get()]
    ander = [o.name for o in gekozen_nu() if o not in nieuw]
    stap("4", "Alles is nog geselecteerd na het importeren", not niet and not ander,
         f"{len(zicht) - len(niet)} van de {len(zicht)} zichtbare onderdelen geselecteerd" + (f", niet: {', '.join(niet)}" if niet else "") + (f", ook: {', '.join(ander)}" if ander else "")
         + f"; hele figuur {maat_mm(meshes())[2]} mm hoog", lezen=True)
    yield from boven_beeld()
    xtoets("s")
    yield 0.5
    yield from typ("0.1857")
    yield 0.4
    foto("extra-stap-4-typen")
    xtoets("Return")
    yield 0.6
    kreeg = rig().scale.x
    goed = abs(kreeg - SCHAAL) < 1e-3
    if not goed:
        hulp("schalen met de operator")
        xtoets("Escape")
        yield 0.3
        f_ = SCHAAL / rig().scale.x
        operator(bpy.ops.transform.resize, value=(f_, f_, f_))
        yield 0.4
    M_["hoogte_mm"], M_["body_mm"] = maat_mm(meshes()), maat_mm([bpy.data.objects["Body"]])
    raak = 297 <= M_["hoogte_mm"][2] <= 303
    d0, kader_ = gebied_3d()[1].spaces.active.region_3d.view_distance, False
    q = ocr("View", vak=rect("HEADER"))
    if q:
        yield from naar(*q)
        klik()
        r = yield from wacht_ocr("Frame Selected", keer=12)
        if r:
            yield from naar(*r)
            yield 0.15
            klik()
            yield 0.8
            kader_ = gebied_3d()[1].spaces.active.region_3d.view_distance < d0 * 0.8
        else:
            xtoets("Escape")
            yield 0.3
    if not kader_:
        hulp("Frame Selected met de punt op het cijferblok in plaats van het menu")
        yield from boven_beeld()
        xtoets("KP_Decimal")
        yield 0.8
    stap("4", "S, 0.1857, Enter, dan View > Frame Selected", False if goed and not raak else (True if goed and kader_ else None),
         f"schaal na Enter {kreeg:.4f}; hele figuur {M_['hoogte_mm'][2]} mm hoog (met haar), lijf {M_['body_mm'][2]} mm; Frame Selected {'via het menu gelukt' if kader_ else 'niet via het menu gelukt'}")

    # ------------------------------------------------ stap 5
    body = bpy.data.objects["Body"]

    def been(p):
        lo, hi = p[:, 2].min(), p[:, 2].max()
        x = (p[:, 0].min() + p[:, 0].max()) / 2
        return p[(p[:, 2] > lo + 0.12 * (hi - lo)) & (p[:, 2] < lo + 0.30 * (hi - lo)) & (p[:, 0] > x)]
    koos, gelukt = yield from klik_object(body, raakpunten(body, been))
    M_["klik_been"] = koos
    stap("5", "Klik op het lijf (een been)", klik_oordeel(koos, gelukt), klik_uitleg(koos, gelukt, "een been"))
    hoe = yield from open_tab()
    q = yield from zoek("Rig found", "op", 20)
    gelezen = rij_tekst(q[1]) if q else ""
    mm = ocr("Convert to mm", vak=rect("UI"))
    stap("5", "N, tabblad Click Joints: Rig found", True if q else None,
         f"tabblad: {hoe}. " + (f"Er staat \"{gelezen}\"" if q else "Rig found niet gelezen") + (". LET OP: Convert to mm staat er ook" if mm else ". Convert to mm staat er niet"))
    if TOT <= 5:
        return

    # ------------------------------------------------ stap 6
    inst = bpy.context.scene.click_joints
    q1 = yield from zoek("Clearance", "neer")
    r1 = rij_tekst(q1[1]) if q1 else "niet gelezen"
    kop = ocr("Place joint", vak=rect("UI"))
    q2 = ocr("Opening", vak=rect("UI"))
    if q2 is None:
        q2 = yield from zoek("Opening", "neer")
    r2 = rij_tekst(q2[1]) if q2 else "niet gelezen"
    M_["speling"], M_["opening"] = round(inst.speling_mm, 3), round(inst.opening, 3)
    stap("6", "Under 2 Joint: Clearance 0.20 en Opening 0.98", M_["speling"] == 0.2 and M_["opening"] == 0.98,
         f"waarden in het bestand {M_['speling']} en {M_['opening']}; op het scherm \"{r1}\" en \"{r2}\"; Clearance staat {'boven Opening' if q1 and q2 and q1[1] < q2[1] else 'niet in hetzelfde beeld als Opening'}"
         + (f", allebei boven de knop Place joint van vak 2" if kop and q1 and kop[1] > q1[1] else ""), lezen=True)

    # ------------------------------------------------ stap 7
    yield from druk_knop("Check mesh", "op")
    if not (yield from wacht_tot(lambda: "cj_gesloten" in bpy.data.objects["Body"], 60)):
        hulp("Check mesh met de operator")
        operator(bpy.ops.click_joints.controleer)
    yield 0.6
    teken()
    was_dicht = bool(bpy.data.objects["Body"]["cj_gesloten"])
    foto("extra-stap-7-na-check-mesh")
    q = yield from zoek("Make watertight", "neer")
    if q:
        yield from naar(*q)
        yield 0.2
    geheugen_nul()
    t, klaar = time.time(), False
    if q:
        klik()
        klaar = yield from wacht_tot(dicht_model, 150, 0.05)
    if not klaar:
        hulp("Make watertight met de operator")
        t = time.time()
        operator(bpy.ops.click_joints.maak_gesloten)
    k = dicht_model()
    mw = M_["make_watertight"] = {"seconden": round(time.time() - t, 1), "piek_gb": geheugen(), "vlakken": len(k.data.polygons), "samen": list(k.get("cj_delen", []))}
    yield 0.6
    stap("7", "Check mesh, dan Make watertight", len(mw["samen"]) == 3 and bpy.context.view_layer.objects.active == k and not was_dicht,
         f"Check mesh vond het lijf {'al dicht, dus geen knop Make watertight' if was_dicht else 'niet dicht, daarna kwam de knop Make watertight'}; {mw['seconden']} s, piek {mw['piek_gb']} GB; "
         f"{k.name} met {mw['vlakken']} vlakken uit {', '.join(mw['samen'])}; maat {maat_mm([k])} mm")

    # ------------------------------------------------ stap 8
    yield from boven_beeld()
    toets_combi("Control_L", "s")
    if (yield from wacht_tot(browser, 40)):
        yield 0.8
        yield from map_goed()
        if not params().filename:
            hulp("geen naam voorgesteld, door het script ingevuld")
            params().filename = "untitled.blend"
        yield from bevestig("Save", lambda: bool(bpy.data.filepath) and not browser(), 60)
    if not bpy.data.filepath:
        hulp("bewaren met de operator")
        if browser():
            xtoets("Escape")
            yield 0.8
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(THUIS, "untitled.blend"))
    eerste = bpy.data.filepath
    yield 0.8
    stap("8", "Bestand bewaren (Ctrl+S)", os.path.isfile(eerste), f"bewaard als {os.path.basename(eerste)}, {os.path.getsize(eerste) / 1e6:.0f} MB")
    if TOT <= 8:
        return

    # ------------------------------------------------ stap 9 en 10
    ok = yield from figuur_maken("figuur")
    m = M_["figuur"]
    stap("9", "Figure from rig", ok, f"{m['seconden']} s ({m['seconden'] / 60:.1f} minuten) op deze machine, piek {m['piek_gb']} GB; {len(m['delen'])} delen: {', '.join(m['delen'])}")
    if not ok:
        return
    tekst, n = yield from negen("figuur")
    stap("10", "Under Figure joints: 9 joints", n == 9, tekst, lezen=True)
    yield from boven_beeld()
    yield from wiel(False, 3)
    yield from draai_beeld(450)
    foto("extra-stap-10-andere-kant")
    yield from draai_beeld(-450)

    # ------------------------------------------------ stap 11
    inst = bpy.context.scene.click_joints
    stond = bool(inst.uit_elkaar)
    q = yield from druk_knop("Exploded view", "neer")
    yield 0.8
    if inst.uit_elkaar:
        hulp("Exploded view door het script uitgezet")
        inst.uit_elkaar = False
        yield 0.5
        q = None
    stap("11", "Under 2 Joint: Exploded view uit", stond if q else None, f"stond {'aan' if stond else 'al uit'}, nu uit; hele figuur {maat_mm(delen())} mm")
    schenen = [o for o in delen() if "shin" in o.name.lower()]

    def onderbeen(p):
        return p[p[:, 2] > p[:, 2].min() + 0.35 * np.ptp(p[:, 2])]
    plekken = {o.name: raakpunten(o, onderbeen) for o in schenen}
    b = next((o for o in schenen if plekken[o.name]), schenen[0] if schenen else None)
    if b is None:
        stap("11", "Klik op een onderbeen", False, f"geen los onderbeen: {', '.join(o.name for o in delen())}")
    else:
        koos, gelukt = yield from klik_object(b, plekken[b.name])
        M_["klik_onderbeen"] = koos
        b = bpy.context.view_layer.objects.active
        a_, _b = pro("betaald.scharnier_boog").paar(bpy.context.scene, b)
        grens = float(a_["cj_bereik_graden"]) if a_ is not None else 0.0
        stap("11", "Klik op een onderbeen", klik_oordeel(koos, gelukt), klik_uitleg(koos, gelukt, "het onderbeen") + f"; Pro mat deze knie tot {grens:.1f} graden")
        yield from zoek("Fit and export", "neer")
        wm = bpy.context.window_manager
        rij = None
        for _ in range(12):
            teken()
            z = rect("UI")
            rij = bend_rij(z)
            if rij and rij[1] < z[1] + z[3] - 60:
                break
            yield from naar(z[0] + z[2] // 2, z[1] + z[3] // 2)
            yield from wiel(False, 2)
            yield 0.3
        m0 = b.matrix_world.copy()
        if rij:
            x = rij[0] + 12
            yield from naar(x, rij[1])
            yield 0.15
            xknop(1, True)
            yield 0.1
            for _ in range(300):
                nu = float(wm.cj_scharnier_pose)
                if nu >= grens - 0.5:
                    break
                x += 1 if nu > grens - 15 else 3
                xzet(x, rij[1])
                yield 0.04
            xknop(1, False)
            yield 0.5
        hoek = float(wm.cj_scharnier_pose)
        gesleept = bool(rij) and hoek > 5
        if not gesleept:
            hulp("Bend door het script op 90 graden gezet")
            wm.cj_scharnier_pose = 90.0
            yield 0.5
        bpy.context.view_layer.update()
        M_["bend_graden"] = round(float(wm.cj_scharnier_pose), 1)
        teken()
        bereik = next((r for r in (rij_tekst(w[2]) for w in woorden(rect("UI")) if w[0].lower() == "bends") if any(c.isdigit() for c in r)), "")
        stap("11", "Under 3 Fit and export: Bend slepen", True if gesleept and b.matrix_world != m0 else None,
             f"Bend staat op {M_['bend_graden']} graden, {'met de muis gesleept' if gesleept else 'slepen lukte ons script niet'}; onderbeen {'draait mee' if b.matrix_world != m0 else 'beweegt niet'}, "
             f"{'wordt rood, voorbij de grens' if len(b.get('cj_rood_vlakken', [])) else 'niet rood'}" + (f"; er staat \"{bereik}\"" if bereik else ""))
    if TOT <= 11:
        return

    # ------------------------------------------------ stap 12
    yield from menu("Save As")
    if (yield from wacht_tot(browser, 40)):
        yield 0.8
        w = browser("WINDOW")
        yield from naar(w[0] + w[2] // 2, w[1] + w[3] - 60)
        oud = params().filename
        xtoets("KP_Add")                              # de plus op het cijferblok maakt er untitled1.blend van
        yield 0.5
        if params().filename == oud:
            hulp("nieuwe naam door het script ingevuld")
            params().filename = "untitled1.blend"
            yield 0.3
        yield from bevestig("Save", lambda: bpy.data.filepath != eerste and not browser(), 60)
    if bpy.data.filepath == eerste:
        hulp("bewaren onder een nieuwe naam met de operator")
        if browser():
            xtoets("Escape")
            yield 0.8
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(THUIS, "untitled1.blend"))
    yield 0.6
    tweede = bpy.data.filepath
    stap("12", "File > Save As, nieuwe naam", os.path.isfile(eerste) and os.path.isfile(tweede) and tweede != eerste, f"bewaard als {os.path.basename(tweede)}; {os.path.basename(eerste)} staat er nog")
    vorm = bpy.context.scene.click_joints.formaat
    doel = os.path.join(os.path.dirname(tweede), "click_joints")
    yield from druk_knop("Export STL", "neer")
    if not (yield from wacht_tot(lambda: "cj_laatste_export" in bpy.context.scene, 60)):
        hulp("Export STL met de operator")
        operator(bpy.ops.click_joints.exporteer)
    yield 0.5
    alles = sorted(os.listdir(doel)) if os.path.isdir(doel) else []
    maten = {f: stl_maat(os.path.join(doel, f)) for f in alles if f.lower().endswith(".stl")}
    M_["stl"] = {f: {"mm": [round(float(v), 1) for v in hi - lo], "driehoeken": n_} for f, (lo, hi, n_) in maten.items()}
    romp = next((f for f in maten if "torso" in f.lower()), None)
    if maten:
        geheel = np.max([hi for _, hi, _ in maten.values()], axis=0) - np.min([lo for lo, _, _ in maten.values()], axis=0)
        M_["stl_samen_mm"] = [round(float(v), 1) for v in geheel]
        recht = all(abs(a1 - b1) < 3 for a1, b1 in zip(M_["stl_samen_mm"], M_["hoogte_mm"]))
        stap("12", "Export STL: 10 bestanden in click_joints naast het Blender-bestand", len(alles) == len(maten) == 10 and recht,
             f"{len(maten)} STL-bestanden in de map click_joints naast {os.path.basename(tweede)}; {vorm} stond al gekozen; romp {romp}: {M_['stl'][romp]['mm'] if romp else 'niet gevonden'} mm; "
             f"alles samen {M_['stl_samen_mm']} mm (figuur voor het snijden {M_['hoogte_mm']}), dus {'in de rechte stand' if recht else 'NIET in de rechte stand'} terwijl de knie in beeld gebogen stond")
    else:
        stap("12", "Export STL: 10 bestanden in click_joints naast het Blender-bestand", False, "geen STL-bestanden in de map click_joints naast het Blender-bestand")
    if TOT <= 12:
        return

    # ------------------------------------------------ terug naar het bewaarde bestand (slot van stap 8)
    yield from menu("Open", niet="recent")
    vraag = yield from niet_bewaren()
    if (yield from wacht_tot(browser, 40)):
        yield 0.8
        yield from map_goed()
        yield from kies_bestand(os.path.basename(eerste))
        yield from bevestig("Open", lambda: bpy.data.filepath == eerste and not browser(), 80)
    if bpy.data.filepath != eerste:
        hulp("bestand met de operator geopend")
        if browser():
            xtoets("Escape")
            yield 0.8
        bpy.ops.wm.open_mainfile(filepath=eerste)
    yield 2.0
    teken()
    k, act = dicht_model(), bpy.context.view_layer.objects.active
    naam_act = act.name if act else "niets"
    zelfde = k is not None and act == k
    if k is not None and not zelfde:
        hulp("dicht model door het script gekozen")
        k.select_set(True)
        bpy.context.view_layer.objects.active = k
        yield 0.4
    hoe = yield from open_tab()
    q = yield from zoek("Rig found", "op", 20)
    stap("8 (terug)", "Bewaard bestand openen", (k is not None and not delen() and zelfde) if q or not zelfde else None,
         f"{os.path.basename(eerste)} open, {'met eerst de vraag om te bewaren, daar Do not Save gekozen' if vraag else 'zonder vraag om te bewaren'}; {k.name if k else 'geen dicht model'}, {len(delen())} gesneden delen; gekozen was: {naam_act}; "
         f"tabblad: {hoe}; Rig found {'staat er' if q else 'niet gelezen'}")
    q = yield from zoek("Clearance", "neer")
    hoe = ""
    for poging in ("een klik op het getal", "de muis erop en Enter"):
        if q is None or abs(bpy.context.scene.click_joints.speling_mm - 0.25) < 1e-3:
            break
        hoe = poging
        yield from naar(*q)
        yield 0.15
        klik() if poging.startswith("een klik") else xtoets("Return")   # daarna is het getal te typen
        yield 0.5
        toets_combi("Control_L", "a")
        yield 0.2
        yield from typ("0.25")
        xtoets("Return")
        yield 0.6
    s_ = bpy.context.scene.click_joints
    getypt = abs(s_.speling_mm - 0.25) < 1e-3
    if not getypt:
        hulp(f"Clearance door het script op 0.25 gezet (na typen stond er {s_.speling_mm:.3f})")
        s_.speling_mm = 0.25
        yield 0.4
    teken()
    q = ocr("Clearance", vak=rect("UI"))
    stap("6 (opnieuw)", "Clearance op 0.25", True if getypt else None, f"{hoe}, dan 0.25 en Enter; er staat \"{rij_tekst(q[1]) if q else 'niet gelezen'}\"")
    ok = yield from figuur_maken("figuur_025")
    m = M_["figuur_025"]
    tekst, n = (yield from negen("figuur_025")) if ok else ("geen delen", 0)
    echt = sorted({round(float(o["cj_speling_gemeten_mm"]), 2) for o in delen() if "cj_speling_gemeten_mm" in o})
    M_["speling_gemeten_025"] = echt
    stap("9 (opnieuw)", "Opnieuw snijden met 0.25: weer 9 joints", n == 9, f"{m['seconden']} s, piek {m['piek_gb']} GB; {tekst}" + (f"; gemeten speling in de delen {echt} mm" if echt else ""))


gang = reis()


def tik():
    try:
        return max(0.01, float(next(gang) or 0.01))
    except StopIteration:
        G["klaar"] = True
    except Exception as e:  # noqa: BLE001
        import traceback
        regels = [str(r.lineno) for r in traceback.extract_tb(e.__traceback__) if r.filename.endswith("proef.py")]
        G["fout"] = f"{type(e).__name__}: {e} (proef.py regel {', '.join(regels)})"
        log(f"FOUT {G['fout']}")
        try:
            foto("extra-fout")
        except Exception:  # noqa: BLE001
            pass
    bewaar()
    log("KLAAR" if G["klaar"] else "GESTOPT")
    bpy.ops.wm.quit_blender()
    return None


bpy.app.timers.register(tik, first_interval=2.0, persistent=True)   # persistent: File > New en Open mogen de proef niet stoppen
