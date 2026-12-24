"""Draait IN Blender, gestart door toets_0115.py. Loopt de negen stappen van de hulp na op de zip en maakt schermbeelden.
Muis en toetsen zijn nagemaakt (--enable-event-simulate): N, H, klik op de kubus, klik op Sample character in de lijst, Shift + rechtsklik op elke knie, klik op de borst
en de klik die de hulp openklapt. Deel 3 (concept c) doet de twee knieen nog eens met Exploded view aan. De menu's en de grote knoppen (New, Save As, Frame Selected, Front, Load sample, Place joint,
Export) lopen via dezelfde operator als de knop. Exploded view wordt als instelling gezet. Stopt bij de eerste fout."""
import importlib
import json
import os
import sys
import time
import tomllib
import traceback

import bpy
from bpy_extras.view3d_utils import location_3d_to_region_2d
from mathutils import Vector

ZIP, UIT, WERK, SOORT = sys.argv[sys.argv.index("--") + 1:][:4]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nep_layout import Nep, T_BORST, T_KNIE, T_KUBUS, T_NA_H, T_UIT, tip    # noqa: E402

MOD = "bl_ext.user_default.click_joints"
R = {"klaar": False, "blender": bpy.app.version_string, "stappen": [], "let_op": [], "fotos": [], "stl_map": None}


def log(t):
    print(f"[toets] {t}", flush=True)


def eis(naam, goed, gezien=""):
    R["stappen"].append([naam, bool(goed), str(gezien)])
    log(f"{'GOED' if goed else 'FOUT'}  {naam}  {gezien}")
    if not goed:
        raise RuntimeError(f"{naam}: {gezien}")


def let_op(t):
    R["let_op"].append(t)
    log("LET OP  " + t)


# ---------- venster, muis en beeld

def win():
    return bpy.context.window_manager.windows[0]


def gebied():
    return max((a for a in win().screen.areas if a.type == "VIEW_3D"), key=lambda a: a.width * a.height)


def regio(soort):
    return next(r for r in gebied().regions if r.type == soort)


def hier(soort="WINDOW"):
    return bpy.context.temp_override(window=win(), area=gebied(), region=regio(soort))


def stuur(soort, waarde, xy, **k):
    win().event_simulate(type=soort, value=waarde, x=int(round(xy[0])), y=int(round(xy[1])), **k)


def druk(toets, xy, **k):
    """Muis naar xy (y van onder, zoals Blender telt), toets of knop indrukken en loslaten."""
    for dx in (3, 0):
        stuur("MOUSEMOVE", "NOTHING", (xy[0] + dx, xy[1]))
        yield 0.1
    stuur(toets, "PRESS", xy, **k)
    yield 0.12
    stuur(toets, "RELEASE", xy, **k)
    yield 0.4


def vrij():
    """Een leeg punt in het 3D-venster, links van de zijbalk."""
    w = regio("WINDOW")
    return w.x + w.width * 0.35, w.y + w.height * 0.12


def op_scherm(punt):
    w, ui = regio("WINDOW"), regio("UI")
    q = location_3d_to_region_2d(w, gebied().spaces.active.region_3d, punt)
    if q is None:
        raise RuntimeError(f"punt {tuple(punt)} ligt buiten beeld")
    xy = (w.x + q.x, w.y + q.y)
    if not (w.x + 60 < xy[0] < ui.x - 5 and w.y + 5 < xy[1] < w.y + w.height - 60):
        raise RuntimeError(f"punt {tuple(punt)} ligt achter de zijbalk of buiten het venster: {xy}")
    return xy


def foto(naam):
    w, ui = win(), regio("UI")
    pad = os.path.join(UIT, naam + ".png")
    with bpy.context.temp_override(window=w):
        bpy.ops.wm.redraw_timer(type="DRAW_WIN_SWAP", iterations=1)
        bpy.ops.screen.screenshot(filepath=pad, check_existing=False)
    if not os.path.isfile(pad):
        raise RuntimeError(f"geen schermbeeld {pad}")
    R["fotos"].append({"naam": naam, "venster": [w.width, w.height], "paneel": [ui.x, ui.y, ui.width, ui.height]})


def paneel_y():
    return regio("UI").view2d.region_to_view(0, 0)[1]


def wiel(knop, n):
    ui = regio("UI")
    xy = (ui.x + ui.width * 0.42, ui.y + ui.height * 0.5)
    stuur("MOUSEMOVE", "NOTHING", xy)
    yield 0.05
    for _ in range(n):
        stuur(knop, "PRESS", xy)
        yield 0.04


def reeks(naam, hoogstens=6):
    """Beelden van het paneel van boven naar onder, met wat overlap."""
    yield from wiel("WHEELUPMOUSE", 80)
    for i in range(hoogstens):
        stuur("MOUSEMOVE", "NOTHING", vrij())
        yield 0.3
        foto(f"{naam}-{i + 1}")
        begin = paneel_y()
        for _ in range(60):
            vorig = paneel_y()
            yield from wiel("WHEELDOWNMOUSE", 1)
            yield 0.04
            if abs(paneel_y() - vorig) < 0.5 or abs(paneel_y() - begin) > 0.75 * regio("UI").height:
                break
        if abs(paneel_y() - begin) < 0.5:
            break
    yield from wiel("WHEELUPMOUSE", 80)
    stuur("MOUSEMOVE", "NOTHING", vrij())
    yield 0.3


# ---------- het paneel

class Spion:
    """Ziet of de hulp echt getekend wordt: oefenhulp() roept textwrap.wrap alleen aan als hij open is."""
    regels = []

    def __init__(self, echt):
        self.echt = echt

    def wrap(self, *a, **k):
        uit = self.echt.wrap(*a, **k)
        Spion.regels += uit
        return uit


def open_hulp():
    Spion.regels = []
    regio("UI").tag_redraw()
    yield 0.4
    return bool(Spion.regels)


def tips():
    P = importlib.import_module(MOD + ".paneel")
    from types import SimpleNamespace
    nep = Nep()
    with hier("UI"):
        # De winkelzip hangt iets onder het paneel; Blender tekent dan via draw_ls, dat een echte layout wil en fouten inslikt.
        # Daarom elk deel rechtstreeks: dezelfde functies, en een fout in een van de delen laat de proef zakken.
        teken = P.CLICK_JOINTS_PT_paneel.draw
        for deel in getattr(teken, "_draw_funcs", [teken]):
            deel(SimpleNamespace(layout=nep), bpy.context)
    return tip(nep.log)


def zijbalk_en_tab():
    if not gebied().spaces.active.show_region_ui:
        yield from druk("N", vrij())
    eis("N opent de zijbalk", gebied().spaces.active.show_region_ui)
    for _ in range(15):
        ui = regio("UI")
        try:
            ui.active_panel_category = "Click Joints"
        except (TypeError, AttributeError):     # vóór de eerste tekening kent Blender de tabbladen nog niet
            pass
        ui.tag_redraw()
        yield 0.3
        if ui.active_panel_category == "Click Joints":
            break
    eis("tabblad Click Joints", regio("UI").active_panel_category == "Click Joints", f"zijbalk {regio('UI').width} px breed")


def klap_hulp():
    """Echte klik op de kop First steps. Zoekt vlak onder Load sample character; onder die plek hoort geen knop te zitten."""
    n = len(bpy.context.scene.objects)
    yield from wiel("WHEELUPMOUSE", 80)
    was = yield from open_hulp()
    eenheid = 20 * bpy.context.preferences.system.ui_scale
    for keer in (3.65, 3.5, 3.85):
        ui = regio("UI")
        yield from druk("LEFTMOUSE", (ui.x + ui.width * 0.5, ui.y + ui.height - keer * eenheid))
        nu = yield from open_hulp()
        if nu != was:
            break
    # Na het loslaten ruimt Blender zijn sleepregelaar pas op bij de volgende muisbeweging of toets. Wie File > New kiest, geeft die
    # altijd. Dit script niet: dan geeft wm_files.cc hetzelfde geheugen nog eens vrij en valt Blender om (23 dec, zie proef_val.py).
    stuur("MOUSEMOVE", "NOTHING", vrij())
    yield 0.2
    eis("klik op First steps klapt de hulp " + ("dicht" if was else "open"), nu != was and len(bpy.context.scene.objects) == n)


def meet_breedte():
    import blf
    pref = bpy.context.preferences
    blf.size(0, pref.ui_styles[0].widget.points * pref.system.ui_scale)
    lang = max(Spion.regels, key=lambda r: blf.dimensions(0, r)[0])
    b, ruimte = blf.dimensions(0, lang)[0], regio("UI").width - 45 * pref.system.ui_scale
    log(f"langste hulpregel {b:.0f} px van ongeveer {ruimte:.0f}: {lang!r}; {len(Spion.regels)} regels")
    if b > ruimte:
        let_op(f"hulpregel past misschien niet: {lang!r} ({b:.0f} van {ruimte:.0f} px)")


def delen():
    return [o for o in bpy.context.scene.objects if o.get("cj_deel") and o.visible_get()]


def lijst_plek(naam):
    """Plek van een object in de lijst (Outliner), die standaard rechtsboven staat. Rijen: Scene Collection, Collection, dan op naam."""
    a = next(a for a in win().screen.areas if a.type == "OUTLINER")
    eis("de lijst staat rechtsboven", a.x + a.width > win().width - 5 and a.y > win().height * 0.5, (a.x, a.y, a.width, a.height))
    r = next(r for r in a.regions if r.type == "WINDOW")
    rij, u = 2 + sorted(o.name for o in bpy.context.scene.objects).index(naam), 20 * bpy.context.preferences.system.ui_scale
    _, y = r.view2d.view_to_region(0, -(rij + 0.5) * u, clip=False)
    eis(f"{naam} staat in beeld in de lijst", 5 < y < r.height - 5, f"rij {rij}, y {y} van {r.height}")
    return r.x + 6.3 * u, r.y + y


def maat_in_beeld(o):
    """(hoogte van het object, afstand tussen de knieen, hoogte van het 3D-venster) in beeldpunten."""
    w, r3 = regio("WINDOW"), gebied().spaces.active.region_3d
    punten = [location_3d_to_region_2d(w, r3, o.matrix_world @ Vector(c)) for c in o.bound_box]
    knieen = [location_3d_to_region_2d(w, r3, o.matrix_world @ (Vector((x, 0, 26)) / 1000)) for x in (-11, 11)]
    if None in punten + knieen:
        return 0, 0, w.height
    return max(p.y for p in punten) - min(p.y for p in punten), (knieen[0] - knieen[1]).length, w.height


def z_mm(o):
    z = [(o.matrix_world @ v.co).z * 1000 for v in o.data.vertices]
    return min(z), max(z)


def te_vroeg(nummer, namen):
    """Cursor staat goed op het verschoven deel; dan zet iemand Exploded view uit en klikt Place joint. Dat hoort niets te snijden, en de
    tip moet zeggen dat de cursor opnieuw gezet moet worden. Daarna gaat Exploded view weer aan en klopt de cursor weer."""
    bpy.context.scene.click_joints.uit_elkaar = False
    yield 0.4
    with hier("UI"):
        uitslag = bpy.ops.click_joints.plaats("INVOKE_DEFAULT")
    yield 0.6
    eis(f"knie {nummer}, Exploded view pas na de cursor uit: niets gesneden", uitslag == {"CANCELLED"} and [o.name for o in delen()] == namen, uitslag)
    eis(f"knie {nummer}, na de weigering zegt de tip: zet de cursor", tips() == T_BORST and "Then set the 3D cursor." in tips(), tips())
    foto("m-geweigerd")
    bpy.context.scene.click_joints.uit_elkaar = True
    yield 0.4


def knie(x, nummer, verschoven=(0, 0, 0)):
    """Shift + rechtsklik op een kwart van de hoogte, dan Place joint. verschoven: hoeveel het deel in beeld van zijn plek staat."""
    fig = Vector((x, -7.0, 29.25)) / 1000 + Vector(verschoven)
    voor = {o.name for o in delen()}
    yield from druk("RIGHTMOUSE", op_scherm(fig), shift=True)
    c = bpy.context.scene.cursor.location
    mis = max(abs(c.x - fig.x), abs(c.z - fig.z)) * 1000
    eis(f"knie {nummer}: Shift + rechtsklik zet de cursor op de knie", mis < 1.5 and abs(c.y) < 0.012,
        f"{mis:.2f} mm ernaast, cursor {[round(v * 1000, 1) for v in c]}")
    if any(verschoven):
        yield from te_vroeg(nummer, [o.name for o in delen()])
    with hier("UI"):
        uitslag = bpy.ops.click_joints.plaats("INVOKE_DEFAULT")
    yield 0.6
    nieuw = [o for o in delen() if o.name not in voor]
    eis(f"knie {nummer}: Place joint maakt twee delen", uitslag == {"FINISHED"} and len(nieuw) == 2, [o.name for o in nieuw])
    a = bpy.context.view_layer.objects.active
    eis(f"knie {nummer}: Good fit", all(o.get("cj_passing") == "groen" for o in nieuw), [o.get("cj_passing") for o in nieuw])
    eis(f"knie {nummer}: het onderbeen is actief", a in nieuw and z_mm(a)[1] < 50, f"{a.name}, z {z_mm(a)}")


# ---------- het verloop

def verloop():
    sc = lambda: bpy.context.scene      # noqa: E731  na File > New is de oude scene weg
    actief = lambda: bpy.context.view_layer.objects.active      # noqa: E731
    yield 1.0
    log(f"venster {win().width}x{win().height}, schaal {bpy.context.preferences.system.ui_scale:.2f}")

    # Deel 1: hulp en tips, met de startkubus nog in beeld
    yield from zijbalk_en_tab()
    eis("hulp is dicht bij de eerste keer", not (yield from open_hulp()))
    yield from reeks("a-hulp-dicht", 1)
    yield from klap_hulp()
    meet_breedte()
    yield from reeks("b-hulp-open", 8)
    yield from klap_hulp()
    with hier("UI"):
        bpy.ops.click_joints.voorbeeld("INVOKE_DEFAULT")
    yield 0.6
    eis("tip bij het voorbeeld", tips() == T_KNIE, tips())
    foto("c-tip-voorbeeld")
    yield from druk("LEFTMOUSE", op_scherm(Vector((0, 0, 0))))
    eis("klik pakt de kubus", actief() and actief().name == "Cube", actief())
    eis("tip bij de kubus", tips() == T_KUBUS, tips())
    foto("d-tip-kubus")
    yield from druk("H", vrij())
    eis("H verbergt de kubus", not bpy.data.objects["Cube"].visible_get())
    eis("tip na H: kies het voorbeeld in de lijst", tips() == T_NA_H, tips())
    foto("e-na-H")
    fig = bpy.data.objects["Sample character"]
    log("voorbeeld na H: {:.0f} px hoog, knieen {:.0f} px uit elkaar, venster {} px".format(*maat_in_beeld(fig)))
    yield from druk("LEFTMOUSE", lijst_plek("Sample character"))
    eis("tip na H: klik in de lijst kiest het voorbeeld", actief() == fig and fig.select_get()
        and [o for o in bpy.context.scene.objects if o.select_get()] == [fig], actief())
    with hier():
        bpy.ops.view3d.view_selected("INVOKE_DEFAULT")
    yield 0.6
    hoog, knieen, venster = maat_in_beeld(fig)
    eis("tip na H: na Frame Selected groot genoeg voor stap 5", hoog > 0.35 * venster and knieen > 40,
        f"{hoog:.0f} px hoog van {venster}, knieen {knieen:.0f} px uit elkaar")
    eis("tip na H: daarna de knietip", tips() == T_KNIE, tips())
    foto("l-na-frame-selected")
    del fig                 # geen verwijzing naar een object bewaren over File > New heen

    # Deel 2: de negen stappen, vanaf een nieuw bestand
    yield from klap_hulp()
    log("nu File > New")
    bpy.ops.wm.read_homefile("EXEC_DEFAULT", app_template="")
    log("File > New is geladen")
    yield 1.5
    eis("stap 1: nieuw bestand met kubus", "Cube" in sc().objects and not any(o.get("cj_voorbeeld") for o in sc().objects))
    zij = gebied().spaces.active.show_region_ui
    log(f"na File > New: zijbalk {'nog open' if zij else 'dicht, zoals de hulp zegt'}")
    foto("f-nieuw-bestand")
    yield from druk("LEFTMOUSE", op_scherm(Vector((0, 0, 0))))
    eis("stap 1: klik pakt de kubus", actief() and actief().name == "Cube" and actief().select_get(), actief())
    yield from druk("H", vrij())
    eis("stap 1: H verbergt de kubus", not sc().objects["Cube"].visible_get())
    blend = os.path.join(WERK, "two-knees.blend")
    with hier():
        bpy.ops.wm.save_as_mainfile("EXEC_DEFAULT", filepath=blend, check_existing=False)
    yield 0.4
    eis("stap 2: opgeslagen", os.path.isfile(blend) and bool(bpy.data.filepath))
    yield from zijbalk_en_tab()
    log(f"hulp na File > New: {'open' if (yield from open_hulp()) else 'dicht'}")
    with hier("UI"):
        bpy.ops.click_joints.voorbeeld("INVOKE_DEFAULT")
    yield 0.6
    eis("stap 3: voorbeeld geladen en actief", actief() and actief().get("cj_voorbeeld"), actief())
    with hier():
        bpy.ops.view3d.view_selected("INVOKE_DEFAULT")
    yield 0.5
    with hier():
        bpy.ops.view3d.view_axis("INVOKE_DEFAULT", type="FRONT")
    yield 0.8
    kijk = gebied().spaces.active.region_3d.view_rotation @ Vector((0, 0, -1))
    eis("stap 4: vooraanzicht", kijk.y > 0.999, tuple(round(v, 3) for v in kijk))
    eis("stap 5: tip bij het voorbeeld", tips() == T_KNIE, tips())
    foto("g-stap4-voorbeeld")
    yield from knie(-11, 1)
    eis("stap 5: Exploded view staat aan", sc().click_joints.uit_elkaar)
    eis("tip na knie 1", tips() == T_UIT, tips())
    foto("h-tip-exploded")
    sc().click_joints.uit_elkaar = False
    yield 0.5
    eis("stap 6: tip zonder Exploded view", tips() == T_BORST, tips())
    foto("i-tip-borst")
    yield from druk("LEFTMOUSE", op_scherm(Vector((0, -11, 66)) / 1000))
    a = actief()
    eis("stap 7: klik op de borst kiest het lijf", a and a.get("cj_deel") == "B" and a.select_get() and z_mm(a)[1] > 100, a)
    yield from knie(11, 2)
    eis("stap 8: drie zichtbare delen", len(delen()) == 3, [o.name for o in delen()])
    eis("geen tip meer na knie 2", tips() == [], tips())
    foto("j-na-knie-2")
    knie2_uit = Vector(actief()["cj_centrum"]) * 1000
    yield from reeks("k-einde", 4)
    with hier("UI"):
        uitslag = bpy.ops.click_joints.exporteer("INVOKE_DEFAULT")
    kaart = os.path.join(WERK, "click_joints")
    stl = sorted(os.listdir(kaart)) if os.path.isdir(kaart) else []
    eis("stap 9: drie STL-bestanden naast het bestand", uitslag == {"FINISHED"} and len(stl) == 3
        and all(n.lower().endswith(".stl") for n in stl), stl)
    R["stl_map"] = kaart

    # Deel 3 (concept c): dezelfde twee knieen, maar Exploded view blijft aan, zoals de hulp nu zegt. Met de echte knop (invoke).
    del a                   # geen verwijzing naar een object bewaren over File > New heen
    stuur("MOUSEMOVE", "NOTHING", vrij())
    yield 0.3
    bpy.ops.wm.read_homefile("EXEC_DEFAULT", app_template="")
    yield 1.5
    bpy.data.objects.remove(sc().objects["Cube"])
    yield from zijbalk_en_tab()
    with hier("UI"):
        bpy.ops.click_joints.voorbeeld("INVOKE_DEFAULT")
    yield 0.6
    with hier():
        bpy.ops.view3d.view_selected("INVOKE_DEFAULT")
    yield 0.5
    with hier():
        bpy.ops.view3d.view_axis("INVOKE_DEFAULT", type="FRONT")
    yield 0.8
    yield from knie(-11, 1)
    lijf = next(o for o in delen() if o["cj_deel"] == "B")
    weg = tuple(lijf.delta_location)
    del lijf
    eis("deel 3: Exploded view staat aan en het lijf is verschoven", sc().click_joints.uit_elkaar and weg[2] > 0.005, [round(v * 1000, 1) for v in weg])
    yield from druk("LEFTMOUSE", op_scherm(Vector((0, -11, 66)) / 1000 + Vector(weg)))
    a = actief()
    eis("deel 3: klik op de borst kiest het verschoven lijf", a and a.get("cj_deel") == "B" and a.select_get(), a)
    yield from knie(11, 2, weg)
    eis("deel 3: drie zichtbare delen", len(delen()) == 3, [o.name for o in delen()])
    ernaast = (Vector(actief()["cj_centrum"]) * 1000 - knie2_uit).length
    eis("deel 3: knie 2 zit op dezelfde plek als met Exploded view uit", ernaast < 1.5, f"{ernaast:.2f} mm verschil")
    foto("n-knie-2-exploded-aan")


def einde(goed):
    R["klaar"] = goed
    with open(os.path.join(UIT, "uitslag.json"), "w", encoding="utf-8") as f:
        json.dump(R, f, indent=1)
    log("KLAAR" if goed else "MISLUKT")
    sys.stdout.flush()
    sys.stderr.flush()
    if goed:
        bpy.ops.wm.quit_blender("EXEC_DEFAULT")     # netjes sluiten, zoals een gebruiker: de add-on wordt dan ook afgemeld
    else:
        os._exit(1)


def tik():
    try:
        return next(GANG)
    except StopIteration:
        einde(True)
    except BaseException:       # noqa: BLE001
        traceback.print_exc()
        try:
            foto("z-fout")
        except Exception as e:  # noqa: BLE001
            log(f"geen foto van de fout: {e}")
        einde(False)


try:
    t0 = time.time()
    p = bpy.context.preferences
    p.use_preferences_save = False
    p.view.show_splash = p.view.show_tooltips = False
    p.view.smooth_view = 0
    eis("schone gebruikersmap", not os.path.exists(os.path.join(bpy.utils.user_resource("EXTENSIONS"), "user_default", "click_joints")))
    bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
    paneel = importlib.import_module(MOD + ".paneel")
    with open(os.path.join(os.path.dirname(paneel.__file__), "blender_manifest.toml"), "rb") as f:
        m = tomllib.load(f)
    eis(f"dit is de zip {SOORT}: Pro-knoppen op slot {'wel' if SOORT == 'direct' else 'niet'}", ("pro_slot" in dir(bpy.ops.click_joints)) == (SOORT == "direct"))
    eis("gratis 0.1.15 geinstalleerd en aan", MOD in p.addons and (m["version"], m["name"]) == ("0.1.15", "Click Joints")
        and "plaats" in dir(bpy.ops.click_joints) and "figuur_uit_rig" not in dir(bpy.ops.click_joints), f"{time.time() - t0:.1f} s")
    paneel.textwrap = Spion(paneel.textwrap)
    GANG = verloop()
    bpy.app.timers.register(tik, first_interval=2.0, persistent=True)
except BaseException:           # noqa: BLE001
    traceback.print_exc()
    einde(False)
