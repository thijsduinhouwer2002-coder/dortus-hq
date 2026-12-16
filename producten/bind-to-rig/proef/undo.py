"""Ongedaan maken (Ctrl+Z), opnieuw (Ctrl+Shift+Z) en F9 (laatste stap bijstellen) zoals een gebruiker, met venster.

Draaien (MET interface, niet -b):
  blender --factory-startup -P undo.py -- <click_bind-x.y.z.zip> <avatar_d.glb> <uitmap>
Installeert de extensie uit de zip, laadt het VRoid-model (Automatic Weights faalt daarop) zonder zijn eigen
gewichten, en doet via bpy.app.timers stap voor stap wat een gebruiker doet, met een screenshot per stap.
Daarna dezelfde proeven op ons rommelig figuur: binden geweigerd (gedeelde mesh), fout halverwege, en Ctrl+Z
daarna. Uitslag in <uitmap>/uitslag-<blenderversie>.txt, regels CB_UNDO <naam> GOED of FOUT.
"""
import os
import shutil
import sys
import traceback

import bpy

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
import proef  # noqa: E402

ARGS = sys.argv[sys.argv.index("--") + 1:]
ZIP, GLB, UIT = ARGS[0], ARGS[1], os.path.abspath(ARGS[2])
os.makedirs(UIT, exist_ok=True)
VERSIE = ".".join(str(x) for x in bpy.app.version)
MOD = "bl_ext.user_default.click_bind"
regels = []
goed = []


def log(s):
    print(s, flush=True)
    regels.append(s)


def proef_(naam, ok, extra=""):
    goed.append(bool(ok))
    log(f"CB_UNDO {naam} {'GOED' if ok else 'FOUT'} {extra}")


# ---------------------------------------------------------------- venster en context
def ctx():
    win = bpy.context.window_manager.windows[0]
    area = max((a for a in win.screen.areas if a.type == "VIEW_3D"), key=lambda a: a.width * a.height)
    region = next(r for r in area.regions if r.type == "WINDOW")
    return dict(window=win, screen=win.screen, area=area, region=region)


def op(f, *a, **k):
    with bpy.context.temp_override(**ctx()):
        return f(*a, **k)


def screenshot(naam):
    pad = os.path.join(UIT, f"{VERSIE}-{naam}.png")
    try:
        op(bpy.ops.screen.screenshot, filepath=pad)
        log(f"CB_BEELD {os.path.basename(pad)}")
    except Exception as e:  # noqa: BLE001
        log(f"CB_BEELD_MISLUKT {naam} {e}")


def zijbalk():
    c = ctx()
    space = c["area"].spaces.active
    space.show_region_ui = True
    for r in c["area"].regions:
        if r.type == "UI":
            try:
                r.active_panel_category = "Click Bind"
            except Exception as e:  # noqa: BLE001  oudere Blender: alleen lezen
                log(f"CB_INFO tab niet gezet: {e}")
    space.shading.type = "SOLID"


def kies(actief_naam, *ook):
    for o in bpy.context.view_layer.objects:
        if o is not None:  # Blender 4.2 geeft na het weghalen soms None terug
            o.select_set(False)
    for n in ook:
        bpy.data.objects[n].select_set(True)
    a = bpy.data.objects[actief_naam]
    a.select_set(True)
    bpy.context.view_layer.objects.active = a


# ---------------------------------------------------------------- toestand
def toestand():
    """Alles wat binden kan veranderen, op naam (na undo zijn Python-verwijzingen ongeldig)."""
    t = {"objecten": sorted(o.name for o in bpy.data.objects),
         "meshes": sorted(m.name for m in bpy.data.meshes),
         "scene": sorted(o.name for o in bpy.context.scene.objects)}
    per = {}
    for o in bpy.data.objects:
        d = {"type": o.type, "parent": o.parent.name if o.parent else None, "parent_type": o.parent_type,
             "parent_bone": o.parent_bone, "mw": tuple(round(x, 5) for r in o.matrix_world for x in r),
             "mods": [(m.name, m.type, getattr(getattr(m, "object", None), "name", None)) for m in o.modifiers]}
        if o.type == "MESH":
            d["groepen"] = [g.name for g in o.vertex_groups]
            d["punten"] = len(o.data.vertices)
            d["gewicht"] = round(sum(g.weight * (1 + g.weight) for v in o.data.vertices for g in v.groups), 3)
            d["data"] = o.data.name
        per[o.name] = d
    t["per"] = per
    return t


def verschil(a, b):
    uit = []
    for k in ("objecten", "meshes", "scene"):
        if a[k] != b[k]:
            uit.append(f"{k}: weg {sorted(set(a[k]) - set(b[k]))[:5]} erbij {sorted(set(b[k]) - set(a[k]))[:5]}")
    for n in sorted(set(a["per"]) & set(b["per"])):
        for k in a["per"][n]:
            if a["per"][n][k] != b["per"][n].get(k):
                uit.append(f"{n}.{k}: {str(a['per'][n][k])[:80]} -> {str(b['per'][n].get(k))[:80]}")
    return uit


def gebonden(t, meshes, arm):
    """Elke mesh: parent arm, één Armature-modifier op arm, groepen, gewicht > 0."""
    fout = []
    for n in meshes:
        d = t["per"].get(n)
        if d is None:
            fout.append(f"{n} weg")
            continue
        arm_mods = [m for m in d["mods"] if m[1] == "ARMATURE"]
        if d["parent"] != arm or len(arm_mods) != 1 or arm_mods[0][2] != arm or not d["groepen"] or d["gewicht"] <= 0:
            fout.append(f"{n}: parent {d['parent']} mods {arm_mods} groepen {len(d['groepen'])} gewicht {d['gewicht']}")
    return fout


def bind(**opties):
    """Zoals de knop: met undo=True (derde argument), anders maakt Blender voor een aanroep uit Python
    geen undo-stap (geldt voor elke operator, ook een lege proefoperator: gecontroleerd met print_undo_steps)."""
    try:
        return op(bpy.ops.object.click_bind, "EXEC_DEFAULT", True, **opties), ""
    except RuntimeError as e:
        return {"CANCELLED"}, str(e).strip()


def laatste_op():
    ops = bpy.context.window_manager.operators
    return ops[-1] if len(ops) else None


# ---------------------------------------------------------------- het verloop
def verloop():
    u, p = _scherm(200, 400)  # beginscherm (splash) weg met Escape, zoals een gebruiker
    u.SetCursorPos(p.x, p.y)
    toets_escape()
    yield 1.0
    bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
    proef_("extensie_aan", MOD in bpy.context.preferences.addons)
    zijbalk()

    # VRoid zonder eigen gewichten
    proef.leeg_maken()
    op(bpy.ops.import_scene.gltf, filepath=GLB)
    arm = next(o for o in bpy.context.scene.objects if o.type == "ARMATURE")
    meshes = [o for o in bpy.context.scene.objects if o.type == "MESH" and any(m.type == "ARMATURE" for m in o.modifiers)]
    for o in [o for o in bpy.context.scene.objects if o.type == "MESH" and o not in meshes]:
        bpy.data.objects.remove(o)
    for o in meshes:
        mw = o.matrix_world.copy()
        o.parent = None
        o.matrix_world = mw
        for m in [m for m in o.modifiers if m.type == "ARMATURE"]:
            o.modifiers.remove(m)
        o.vertex_groups.clear()
    ARM, MESHES = arm.name, [o.name for o in meshes]
    kies(ARM, *MESHES)
    op(bpy.ops.view3d.view_selected)
    op(bpy.ops.ed.undo_push, message="VRoid geladen")
    yield 1.0

    # 1. toestand voor
    voor = toestand()
    log(f"CB_INFO VRoid: {len(MESHES)} meshes, rig {ARM}, {len(voor['objecten'])} objecten, {len(voor['meshes'])} meshdata")
    screenshot("1-voor")

    # 2. binden zoals de knop
    uit, fout = bind()
    na = toestand()
    g = gebonden(na, MESHES, ARM)
    proef_("2_binden_vroid", uit == {"FINISHED"} and not g, f"{uit} {fout} {g[:3]}")
    log(f"CB_INFO melding: {bpy.context.window_manager.get('click_bind_last')}")
    proef_("2_geen_hulpobjecten", na["objecten"] == voor["objecten"] and na["meshes"] == voor["meshes"],
           "; ".join(verschil(voor, na)[:3]) if na["objecten"] != voor["objecten"] else "")
    op(bpy.ops.view3d.view_selected)
    yield 1.5
    screenshot("2-gebonden")
    bpy.context.window_manager.print_undo_steps()

    # 3. Ctrl+Z
    op(bpy.ops.ed.undo)
    yield 1.0
    terug = toestand()
    v = verschil(voor, terug)
    proef_("3_undo_alles_terug", not v, "; ".join(v[:6]))
    screenshot("3-na-undo")

    # 4. Ctrl+Shift+Z
    op(bpy.ops.ed.redo)
    yield 1.0
    weer = toestand()
    v = verschil(na, weer)
    proef_("4_redo_binding_terug", not v and not gebonden(weer, MESHES, ARM), "; ".join(v[:6]))
    screenshot("4-na-redo")

    # 5. F9: opnieuw binden en de laatste stap bijstellen (Smooth 3 -> 0, Fine hands uit), zoals in het F9-paneel
    op(bpy.ops.ed.undo)
    yield 1.0
    kies(ARM, *MESHES)
    uit, fout = bind()
    eerste = toestand()
    lo = laatste_op()
    proef_("5_operator_in_redo_paneel", lo is not None and lo.bl_idname == "OBJECT_OT_click_bind",
           lo.bl_idname if lo else "geen")
    if lo is not None and lo.bl_idname == "OBJECT_OT_click_bind":
        lo.properties.smooth = 0
        lo.properties.fine_hands = False
        op(bpy.ops.ed.undo_redo, "EXEC_DEFAULT", True)  # zoals het F9-paneel; zonder True geen undo-stap
        yield 1.0
        bij = toestand()
        g = gebonden(bij, MESHES, ARM)
        anders = [n for n in MESHES if bij["per"][n]["gewicht"] != eerste["per"][n]["gewicht"]
                  or bij["per"][n]["groepen"] != eerste["per"][n]["groepen"]]
        lo2 = laatste_op()
        proef_("5_f9_bijstellen_een_binding", not g and bij["objecten"] == voor["objecten"]
               and bij["meshes"] == voor["meshes"], "; ".join(g[:3]))
        log(f"CB_INFO F9: smooth {lo2.properties.smooth if lo2 else '?'}, meshes met andere gewichten {len(anders)} van {len(MESHES)}"
            f"; melding {bpy.context.window_manager.get('click_bind_last')}")
        # nog eens F9 terug naar de standaard: moet hetzelfde geven als de eerste keer
        lo2.properties.smooth = 3
        lo2.properties.fine_hands = True
        op(bpy.ops.ed.undo_redo, "EXEC_DEFAULT", True)  # zoals het F9-paneel; zonder True geen undo-stap
        yield 1.0
        terug3 = toestand()
        v = verschil(eerste, terug3)
        proef_("5_f9_terug_naar_standaard_zelfde", not v, "; ".join(v[:4]))
        # en Ctrl+Z na F9: weer de toestand van voor
        op(bpy.ops.ed.undo)
        yield 1.0
        v = verschil(voor, toestand())
        proef_("5_undo_na_f9_alles_terug", not v, "; ".join(v[:6]))
        screenshot("5-undo-na-f9")

    # 6. geweigerd binden (gedeelde mesh) op het rommelig figuur, daarna Ctrl+Z
    proef.leeg_maken()
    for a in list(bpy.data.armatures):
        bpy.data.armatures.remove(a)
    fig = proef.rommelig_figuur("figuur", 0)
    rig = proef.armature("rig", 0)
    tweede = bpy.data.objects.new("figuur_kopie", fig.data)  # zelfde meshdata: Click Bind moet weigeren
    bpy.context.scene.collection.objects.link(tweede)
    tweede.location.x = 1.5
    paal = bpy.data.objects.new("paal", None)
    bpy.context.scene.collection.objects.link(paal)
    kies("rig", "figuur")
    op(bpy.ops.view3d.view_all)
    op(bpy.ops.ed.undo_push, message="figuur klaar")
    paal.location.z = 2.0  # een gewone gebruikersstap vlak voor het binden
    op(bpy.ops.ed.undo_push, message="paal omhoog")
    kies("rig", "figuur")
    yield 1.0
    voor = toestand()
    uit, fout = bind()
    na = toestand()
    v = verschil(voor, na)
    proef_("6_geweigerd_niets_veranderd", uit == {"CANCELLED"} and not v, f"{fout[:120]} | {'; '.join(v[:3])}")
    screenshot("6-geweigerd")
    op(bpy.ops.ed.undo)  # de gebruiker drukt toch Ctrl+Z: moet de paalstap terugdraaien, verder niets
    yield 1.0
    t = toestand()
    v = verschil(voor, t)
    proef_("6_undo_na_weigering_alleen_vorige_stap", v == ["paal.mw: " + str(voor["per"]["paal"]["mw"])[:80]
                                                         + " -> " + str(t["per"]["paal"]["mw"])[:80]]
           and t["per"]["paal"]["mw"][11] == 0.0, "; ".join(v[:4]))
    screenshot("6-undo-na-weigering")

    # 7. fout halverwege (heat breekt af), daarna Ctrl+Z
    op(bpy.ops.ed.redo)
    yield 1.0
    bpy.data.objects.remove(bpy.data.objects["figuur_kopie"])
    op(bpy.ops.ed.undo_push, message="kopie weg")
    kies("rig", "figuur")
    voor = toestand()
    kern = sys.modules[MOD + ".kern"]
    oud = kern._heat

    def kapot(*a, **k):
        raise RuntimeError("geforceerde fout")
    kern._heat = kapot
    try:
        uit, fout = bind()
    finally:
        kern._heat = oud
    na = toestand()
    v = verschil(voor, na)
    proef_("7_fout_halverwege_niets_over", uit == {"CANCELLED"} and not v, f"{fout[:80]} | {'; '.join(v[:3])}")
    op(bpy.ops.ed.undo)
    yield 1.0
    t = toestand()
    proef_("7_undo_na_fout_kopie_terug", "figuur_kopie" in t["objecten"] and not t["per"]["figuur"]["groepen"]
           and not t["per"]["figuur"]["mods"], "")
    # 8. echt binden op het figuur, undo, redo (tweede model)
    op(bpy.ops.ed.redo)
    yield 1.0
    kies("rig", "figuur")
    voor = toestand()
    uit, fout = bind()
    na = toestand()
    proef_("8_figuur_binden", uit == {"FINISHED"} and not gebonden(na, ["figuur"], "rig"), fout)
    op(bpy.ops.ed.undo)
    yield 1.0
    v = verschil(voor, toestand())
    proef_("8_figuur_undo", not v, "; ".join(v[:4]))
    op(bpy.ops.ed.redo)
    yield 1.0
    v = verschil(na, toestand())
    proef_("8_figuur_redo", not v, "; ".join(v[:4]))
    screenshot("8-figuur-redo")

    # 10. beeld voor de winkel: VRoid gebonden, in een pose, paneel met het rapport in de zijbalk
    proef.leeg_maken()
    for a in list(bpy.data.armatures):
        bpy.data.armatures.remove(a)
    vroid_laden()
    arm = bpy.data.objects[ARM]
    kies(ARM, *MESHES)
    uit, fout = bind()
    log(f"CB_INFO paneelbeeld binden {uit} {fout}")
    pose_vroid(arm)
    kies(ARM, *MESHES)  # zoals Click Bind het achterlaat
    zijbalk()
    c = ctx()
    c["area"].spaces.active.overlay.show_outline_selected = False
    c["area"].spaces.active.shading.color_type = "TEXTURE"  # VRoid-kleuren, zonder render
    c["area"].spaces.active.overlay.show_bones = False  # botten en hun vormen (bollen) uit beeld, het model zelf telt
    kader(arm)
    yield 2.0
    ui = next(r for r in ctx()["area"].regions if r.type == "UI")
    if ui.active_panel_category != "Click Bind":  # vanuit Python alleen-lezen: klik erop, zoals een gebruiker
        klik_tab()
        yield 2.0
    # zijbalk breder slepen, zodat de regels van het rapport heel in beeld staan
    for _ in sleep_zijbalk(260):
        yield 0.15
    kader(arm)
    yield 2.0
    ui = next(r for r in ctx()["area"].regions if r.type == "UI")
    log(f"CB_INFO zijbalk tab {ui.active_panel_category} breedte {ui.width}")
    screenshot("10-paneel-na-binden")

    # 9. het F9-paneel zelf in beeld (zelfde binding)
    try:
        op(bpy.ops.screen.redo_last, "INVOKE_DEFAULT")
    except Exception as e:  # noqa: BLE001
        log(f"CB_INFO redo_last: {e}")
    yield 1.5
    screenshot("9-f9-paneel")


TAB_Y = float(os.environ.get("CB_TAB_Y", "300"))  # midden van de tab "Click Bind", pixels onder de bovenkant van de zijbalk


def klik_tab():
    """Muisklik (Windows) op de tab Click Bind in de zijbalk van de 3D-view."""
    import ctypes
    from ctypes import wintypes
    c = ctx()
    win, ui = c["window"], next(r for r in c["area"].regions if r.type == "UI")
    x = ui.x + ui.width - 9
    y = win.height - (ui.y + ui.height) + TAB_Y
    u = ctypes.windll.user32
    hwnd = u.GetActiveWindow() or u.GetForegroundWindow()
    p = wintypes.POINT(int(x), int(y))
    u.ClientToScreen(hwnd, ctypes.byref(p))
    u.SetForegroundWindow(hwnd)
    u.SetCursorPos(p.x, p.y)
    u.mouse_event(2, 0, 0, 0, 0)
    u.mouse_event(4, 0, 0, 0, 0)
    log(f"CB_INFO klik tab op venster {int(x)},{int(y)} scherm {p.x},{p.y}")


def _scherm(x_venster, y_boven):
    import ctypes
    from ctypes import wintypes
    u = ctypes.windll.user32
    hwnd = u.GetActiveWindow() or u.GetForegroundWindow()
    p = wintypes.POINT(int(x_venster), int(y_boven))
    u.ClientToScreen(hwnd, ctypes.byref(p))
    return u, p


def sleep_zijbalk(dx):
    """Sleep de linkerrand van de zijbalk dx pixels naar links (muis omlaag, schuiven, los)."""
    c = ctx()
    win, ui = c["window"], next(r for r in c["area"].regions if r.type == "UI")
    x0 = ui.x + 2
    y = win.height - (ui.y + ui.height) + 60  # bovenin, waar het paneel staat (eronder valt de rand weg)
    u, p = _scherm(x0, y)
    u.SetCursorPos(p.x, p.y)
    yield
    u.mouse_event(2, 0, 0, 0, 0)
    yield
    for i in range(1, 11):
        u.SetCursorPos(p.x - dx * i // 10, p.y)
        u.mouse_event(1, 0, 0, 0, 0)
        yield
    u.mouse_event(4, 0, 0, 0, 0)
    yield
    u.SetCursorPos(p.x - dx - 500, p.y + 500)  # muis uit de weg
    u.mouse_event(1, 0, 0, 0, 0)
    yield


def toets_escape():
    import ctypes
    u = ctypes.windll.user32
    u.keybd_event(0x1B, 0, 0, 0)
    u.keybd_event(0x1B, 0, 2, 0)


def vroid_laden():
    op(bpy.ops.import_scene.gltf, filepath=GLB)
    meshes = [o for o in bpy.context.scene.objects if o.type == "MESH" and any(m.type == "ARMATURE" for m in o.modifiers)]
    for o in [o for o in bpy.context.scene.objects if o.type == "MESH" and o not in meshes]:
        bpy.data.objects.remove(o)
    for o in meshes:
        mw = o.matrix_world.copy()
        o.parent = None
        o.matrix_world = mw
        for m in [m for m in o.modifiers if m.type == "ARMATURE"]:
            o.modifiers.remove(m)
        o.vertex_groups.clear()


def draai_wereld(arm, naam, as_, graden):
    import math
    from mathutils import Matrix, Vector
    pb = arm.pose.bones[naam]
    bpy.context.view_layer.update()
    kop = pb.head.copy()
    as_lokaal = (arm.matrix_world.to_3x3().inverted() @ Vector(as_)).normalized()
    pb.matrix = Matrix.Translation(kop) @ Matrix.Rotation(math.radians(graden), 4, as_lokaal) @ Matrix.Translation(-kop) @ pb.matrix
    bpy.context.view_layer.update()


def pose_vroid(arm):
    """Linkerarm omhoog (zwaaien), rechterarm omlaag, hoofd schuin: zo zie je dat alles meebeweegt."""
    for kant, graden in (("L", 50), ("R", -55)):
        naam = f"J_Bip_{kant}_UpperArm"
        pb = arm.pose.bones[naam]
        bpy.context.view_layer.update()
        z0 = (arm.matrix_world @ pb.tail).z
        draai_wereld(arm, naam, (0, 1, 0), graden)
        if ((arm.matrix_world @ pb.tail).z < z0) == (graden > 0):
            draai_wereld(arm, naam, (0, 1, 0), -2 * graden)
    draai_wereld(arm, "J_Bip_C_Neck", (0, 1, 0), 12)


def kader(arm):
    """Recht van voren, model vult de hoogte van het beeld."""
    import math
    from mathutils import Euler, Vector
    c = ctx()
    r3d = c["area"].spaces.active.region_3d
    r3d.view_perspective = "PERSP"
    r3d.view_rotation = Euler((math.radians(88), 0, math.radians(168)), "XYZ").to_quaternion()  # VRoid kijkt naar +Y
    hoog = max((arm.matrix_world @ Vector(b.tail_local)).z for b in arm.data.bones)
    r3d.view_location = Vector((-0.34, 0, hoog * 0.56))  # model links van het paneel
    r3d.view_distance = hoog * 1.75


def einde():
    try:
        bpy.ops.preferences.addon_disable(module=MOD)
        weg = os.path.join(bpy.utils.user_resource("EXTENSIONS", path="user_default"), "click_bind")
        if os.path.exists(weg):
            shutil.rmtree(weg)
    except Exception as e:  # noqa: BLE001
        log(f"CB_OPRUIMEN_MISLUKT {e}")
    log(f"CB_UNDO_UITSLAG Blender {bpy.app.version_string}: {sum(goed)} van {len(goed)} goed")
    with open(os.path.join(UIT, f"uitslag-{VERSIE}.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(regels) + "\n")
    os._exit(0 if goed and all(goed) else 1)


GEN = verloop()


def stap():
    try:
        return next(GEN)
    except StopIteration:
        einde()
    except Exception:  # noqa: BLE001
        log("CB_UNDO_CRASH " + traceback.format_exc().replace("\n", " | "))
        goed.append(False)
        einde()
    return None


bpy.app.timers.register(stap, first_interval=2.0)
