"""Lange film "Bone Heat Weighting": echte schermopnames in Blender 5.3, liggend 1920x1080. Starten met lang_bind.sh, niet los.
Vijf losse opnames, zodat een mislukte niet alles kost:
  los     model A (5 losse plaatjes): de fout, waarom, Save Copy en Ctrl+Z, fix 1 (By Loose Parts), samenvoegen, een deel met de hand
  naden   model B (open naden): fix 2 (By Distance). Daarna A met schaal 0,01 (Apply Scale helpt niet) en C (binnenstebuiten, Shift+N)
  kopie   model A: fix 3 (voxelkopie, kruimels weg, gewichten overzetten, controle)
  bind    VRoid D: Automatic Weights faalt, Click Bind, arm, vingers, diepe knie, zwaaien
  ridder  (mag ontbreken) KayKit Knight: melding, na fix 1 en na Click Bind in dezelfde houding als meting M27, met dezelfde maat nagerekend
Knippen, teksten en hoofdstukken: lang_bind_montage.py met lang_bind_knippen.json.
Echt: alle toetsen, menukeuzes en klikken gaan door Blender, op een model dat de fout op dat moment echt geeft. Elke scene heeft een controle (eis);
is de uitkomst anders dan het script zegt, dan stopt de opname. Door het script gezet: camera, houding van de botten, naam "proxy", de drie velden bij
het overzetten, het vinkje Face Orientation en de Save Copy zelf (het menu is echt). Zet dat in de beschrijving: "Camera and posing are scripted".
Lukt een klik of toets niet, dan doet het script die stap en komt hij in `nood`; de montage weigert dan tot iemand het beeld bekeek (NOOD_OK=1).
Menu's: de goede regel wordt vooraf buiten beeld opgezocht in een aparte scene "Practice". Blender opent het menu daarna met die regel onder de muis.
Kleurecht: view transform Standard, dus geen AgX; vlakke kleuren per materiaal bij A, B en C, texturen in Material Preview bij D.
Leest bind_opname.py (en daarmee short_a_opname.py) en v1b-gratisstappen-test.py in en verandert daar niets aan.
Omgeving: BEELDEN=30 (6 = proef)  UI=1.25  CB_VERSIE=0.2.4  ZWAAI=8"""
import os
import sys
_HL = os.path.dirname(os.path.abspath(__file__))
for _k, _w in (("VENSTER", "1920x1080"), ("KNIP", "1920"), ("UI", "1.25"), ("BEELDEN", "30"), ("CB_VERSIE", "0.2.4"), ("ZWAAI", "8")):
    os.environ.setdefault(_k, _w)
_B = open(os.path.join(_HL, "bind_opname.py"), encoding="utf-8").read()
for _m in ("\ndef verloop():", "\ndef weergave():", "\ndef haal_figuur():", "\ndef eerst():", "\ndef binden():", "\ndef daarna():", "\ndef leeg():",
           "\ndef houd(", "\ndef beweeg(", "\ndef zicht(", "\ndef blok(", "\ndef pak(", "\ndef laatste():"):
    assert _B.count(_m) == 1, f"bind_opname.py is veranderd: {_m!r} niet precies een keer gevonden"
_M = '    scene("melding")\n'                          # de waarschuwing kwam in de proef pas na dit beeld in de statusbalk: eerst afwachten
assert _B.count(_M) == 1, "bind_opname.py is veranderd: scene melding"
_B = _B.replace(_M, "    yield from wacht_melding()\n" + _M)
exec(compile(_B[:_B.index("\ndef verloop():")], "bind_opname.py", "exec"), globals())
import bmesh                                                                       # noqa: E402

_TP = os.path.join(_HL, "..", "..", "organisatie", "codex", "team", "rollen-2112", "v1b-gratisstappen-test.py")
_T = open(_TP, encoding="utf-8").read()
for _m in ("if not bpy.app.background:", "\n# ---------- de stappen ----------"):
    assert _T.count(_m) == 1, f"v1b-gratisstappen-test.py is veranderd: {_m!r}"
V = {"__name__": "v1b"}                             # eigen naamruimte: daar heet ook iets kies() en leeg()
exec(compile(_T[:_T.index("\n# ---------- de stappen ----------")].replace("if not bpy.app.background:", "if False:"), "v1b", "exec"), V)

INFO.update(nood=[], vakken={}, film="lang-bind")
MENU, LIJF = {}, []
SC = {"film": None}
ENG = {"heup": "hips", "borst": "chest", "hoofd": "head"}
for _z in "LR":
    ENG.update({f"bovenarm.{_z}": f"upper_arm.{_z}", f"onderarm.{_z}": f"forearm.{_z}", f"bovenbeen.{_z}": f"thigh.{_z}", f"onderbeen.{_z}": f"shin.{_z}"})
OUDER = {"chest": "hips", "head": "chest"}
for _z in "LR":
    OUDER.update({f"upper_arm.{_z}": "chest", f"forearm.{_z}": f"upper_arm.{_z}", f"thigh.{_z}": "hips", f"shin.{_z}": f"thigh.{_z}"})


# ====================================================================== controle

def eis(naam, waarde, goed, zin):
    """De zelfcontrole. Waarde komt in opname.json, de montage kijkt er nog een keer naar."""
    INFO["meting"][naam] = waarde
    log(f"{'GOED' if goed else 'FOUT'} {naam} = {waarde}")
    if not goed:
        raise RuntimeError(f"UITKOMST KLOPT NIET MET HET SCRIPT: {zin} ({naam} = {waarde})")


def nood(wat):
    """Een toets of klik deed niet wat hij moest doen; het script zette de stap zelf. Beeld nakijken."""
    INFO["nood"].append({"beeld": len(INFO["beelden"]), "wat": wat})
    log(f"NOODGREEP bij beeld {len(INFO['beelden'])}: {wat}")


# ====================================================================== scherm

def soort_gebied(soort):
    return next((a for a in venster().screen.areas if a.type == soort), None)


def rechthoek(g):
    return [g.x, VENSTER[1] - (g.y + g.height), g.width, g.height]


def vakken():
    d = {"venster3d": rechthoek(regio())}
    for naam, soort in (("outliner", "OUTLINER"), ("eigenschappen", "PROPERTIES")):
        if soort_gebied(soort):
            d[naam] = rechthoek(soort_gebied(soort))
    hud = next((r for r in gebied().regions if r.type == "HUD" and r.height > 8 and r.width > 8), None)
    if hud:
        d["hud"] = rechthoek(hud)
    ui = next((r for r in gebied().regions if r.type == "UI" and r.width > 40), None)
    if ui:
        d["paneel"] = rechthoek(ui)
    return d


_scene_a = scene


def scene(naam, sprong=True):                       # vervangt scene() van short_a: onthoudt ook waar alles op het scherm staat, voor het inzoomen
    if naam in INFO["delen"]:
        raise RuntimeError(f"deel {naam} bestaat al")
    _scene_a(naam, sprong)
    INFO["vakken"][naam] = vakken()


def rust(sec):                                      # vervangt rust(): stilstaand beeld is een schermafdruk, geen dertig
    neem(False)
    r = INFO["beelden"][-1]
    for _ in range(max(1, round(sec * BEELDEN)) - 1):
        INFO["beelden"].append(dict(r))
    yield 0.0


_weergave_b = weergave


def weergave():
    _weergave_b()
    vs = bpy.context.scene.view_settings
    for n, w in (("view_transform", "Standard"), ("look", "None"), ("exposure", 0.0), ("gamma", 1.0)):
        probeer(vs, n, w)
    INFO["kleur"] = vs.view_transform
    if vs.view_transform != "Standard":
        raise RuntimeError("Kleur niet echt: view transform is geen Standard")
    if MODUS not in ("bind", "ridder"):
        sp = gebied().spaces.active
        sp.shading.type, sp.shading.color_type = "SOLID", "MATERIAL"
        sp.overlay.show_bones = True
        a = gebied()
        if not sp.show_region_hud:  # buiten een venster om gezet crasht Blender 5.3 hier (ED_area_init)
            with bpy.context.temp_override(window=venster(), area=a, region=next(r for r in a.regions if r.type == "WINDOW")):
                probeer(sp, "show_region_hud", True)
        sp.show_region_ui = False


def panelen():
    """Object Data: Vertex Groups en Remesh open, de rest dicht. Moet voor de eerste tekening van dat tabblad."""
    import bl_ui.properties_data_mesh as pdm
    rij = [c for c in pdm.classes if issubclass(c, bpy.types.Panel)]
    for c in rij:
        bpy.utils.unregister_class(c)
    for c in rij:
        o = set(getattr(c, "bl_options", set()))
        if c.__name__ in ("DATA_PT_remesh", "DATA_PT_vertex_groups"):
            o.discard("DEFAULT_CLOSED")
        elif "HIDE_HEADER" not in o:
            o.add("DEFAULT_CLOSED")
        c.bl_options = o
        bpy.utils.register_class(c)


def open_vast():
    """Gewone indeling met Outliner en Properties. Alleen de tijdlijn gaat weg."""
    w = venster()
    for _ in range(12):
        if (w.width, w.height) == VENSTER:
            break
        yield 0.4
    if (w.width, w.height) != VENSTER:
        raise RuntimeError(f"venster is {w.width}x{w.height}, verwacht {VENSTER}")
    for a in [a for a in w.screen.areas if a.type == "DOPESHEET_EDITOR"]:
        try:
            with bpy.context.temp_override(window=w, area=a, region=a.regions[0]):
                bpy.ops.screen.area_close()
        except RuntimeError as e:
            log(f"tijdlijn blijft staan: {e}")
    yield 0.6
    ol = soort_gebied("OUTLINER")
    if not ol or not soort_gebied("PROPERTIES"):
        raise RuntimeError("Outliner of Properties staat niet in beeld")
    for n in ("use_filter_children", "use_filter_object_content"):      # platte lijst: na het koppelen blijven alle delen zichtbaar
        probeer(ol.spaces.active, n, False)
    yield from outliner_hoger(400)                  # negen rijen van 30 px plus de kop
    SC["film"] = w.scene.name
    weergave()
    yield 0.8
    INFO["statusbalk"] = gebied().y
    if INFO["statusbalk"] < 12 or INFO["statusbalk"] > 80:
        raise RuntimeError(f"Statusbalk niet gevonden (3D-venster begint op {INFO['statusbalk']} px)")


def balk_breedte():
    """Hoe breed staat er iets in de statusbalk? Zelfde maat als de montage."""
    import numpy as np
    pad = os.path.join(ARG[3], "toets.png")
    with bpy.context.temp_override(window=venster()):
        bpy.ops.wm.redraw_timer(type="DRAW_WIN_SWAP", iterations=1)
        bpy.ops.screen.screenshot(filepath=pad, check_existing=False)
    im = bpy.data.images.load(pad)
    p = np.empty(im.size[0] * im.size[1] * im.channels, dtype=np.float32)
    im.pixels.foreach_get(p)
    p = p.reshape(im.size[1], im.size[0], -1)[2:max(8, INFO["statusbalk"]) - 2, :, :3]      # rij 0 is onderaan
    bpy.data.images.remove(im)
    os.remove(pad)
    kaal = np.median(p[:, :32].reshape(-1, 3), axis=0)
    return int(((np.abs(p - kaal).max(axis=2) > 0.05).sum(axis=0) > 2).sum())


def wacht_melding():
    """Wacht tot de waarschuwing helemaal uitgeschoven in de statusbalk staat."""
    vorig = 0
    for _ in range(16):
        yield 0.25
        nu = balk_breedte()
        if nu > 200 and nu == vorig:
            log(f"melding staat in beeld, {nu} px")
            return
        vorig = nu
    raise RuntimeError(f"De melding van Blender kwam niet in de statusbalk ({vorig} px)")


def outliner_hoger(doel):
    """De rand tussen Outliner en Properties omlaag, zoals slepen met de muis."""
    a = soort_gebied("OUTLINER")
    voor = a.height
    x, rand = a.x + a.width // 2, a.y
    for y in (rand - 2, rand - 1, rand, rand - 3):
        if a.height >= doel - 12:
            break
        try:
            with bpy.context.temp_override(window=venster(), screen=venster().screen):
                bpy.ops.screen.area_move(x=x, y=y, delta=-(doel - a.height))
        except (RuntimeError, TypeError) as e:
            log(f"rand verschuiven op {y}: {e}")
        yield 0.4
        a = soort_gebied("OUTLINER")
    if a.height < doel - 12:                        # dan echt slepen
        ui = soort_gebied("PROPERTIES")
        r0 = (a.y + ui.y + ui.height) / 2
        MUIS[:] = [x, VENSTER[1] - 1 - r0]
        stuur("MOUSEMOVE")
        yield 0.2
        stuur("LEFTMOUSE", "PRESS")
        yield 0.1
        for i in range(1, 11):
            MUIS[1] = VENSTER[1] - 1 - r0 + (doel - a.height) * i / 10
            stuur("MOUSEMOVE")
            yield 0.05
        stuur("LEFTMOUSE", "RELEASE")
        yield 0.4
        a = soort_gebied("OUTLINER")
    log(f"Outliner van {voor} naar {a.height} px hoog")
    if a.height < doel - 40:
        raise RuntimeError(f"Outliner blijft te laag ({a.height} px)")


# ====================================================================== toetsen, muis, menu's

def tt(soort, ctrl=False, shift=False, alt=False, teken=None):
    for waarde in ("PRESS", "RELEASE"):
        kw = {"unicode": teken} if teken and waarde == "PRESS" else {}
        venster().event_simulate(type=soort, value=waarde, x=int(round(MUIS[0])), y=int(round(VENSTER[1] - 1 - MUIS[1])), ctrl=ctrl, shift=shift,
                                 alt=alt, **kw)


def klik_op(ctrl=False, shift=False, film=True):
    xy = {"x": int(round(MUIS[0])), "y": int(round(VENSTER[1] - 1 - MUIS[1])), "ctrl": ctrl, "shift": shift}
    venster().event_simulate(type="LEFTMOUSE", value="PRESS", **xy)
    yield 0.05
    if film:
        neem(False)
    venster().event_simulate(type="LEFTMOUSE", value="RELEASE", **xy)
    yield 0.45                                      # langer dan een dubbelklik


def kz(obs, actief):
    with hier():
        kies(obs, actief)


def gekozen():
    with hier():
        vl = bpy.context.view_layer
        return {o.name for o in vl.objects if o and o.select_get()}, vl.objects.active.name if vl.objects.active else None


def modus(doel):
    with hier():
        o = bpy.context.view_layer.objects.active
        if o and o.mode != doel:
            bpy.ops.object.mode_set(mode=doel)


def modus_toets(doel, ctrl=False):
    """Tab of Ctrl+Tab, echt. Gaat er een taartmenu open of gebeurt er niets, dan Escape en zelf zetten."""
    tt("TAB", ctrl=ctrl)
    yield 0.5
    with hier():
        o = bpy.context.view_layer.objects.active
    if o is None or o.mode != doel:
        tt("ESC")
        yield 0.3
        nood(f"toets {'Ctrl+' if ctrl else ''}Tab gaf {getattr(o, 'mode', None)} in plaats van {doel}")
        modus(doel)
        yield 0.3


def duw(tekst):
    with hier():
        bpy.ops.ed.undo_push(message=tekst)


def roep_menu(naam):
    with hier():
        bpy.ops.wm.call_menu(name=naam)


def laatste_op():
    """(adres, naam, instellingen). Niet via ops[-1].properties: Apply Scale heeft zelf een vinkje dat "properties" heet, en dan geeft Blender dat."""
    ops = bpy.context.window_manager.operators
    return (ops[-1].as_pointer(), ops[-1].bl_idname, bpy.types.bpy_struct.path_resolve(ops[-1], "properties")) if len(ops) else (0, "", None)


def is_op(naam, **eigen):
    def kijkt():
        _, idn, e = laatste_op()
        return idn == naam and all(getattr(e, k, None) == w for k, w in eigen.items())
    return kijkt


def _overzet():
    with hier():
        bpy.ops.object.data_transfer("INVOKE_DEFAULT")


# naam: (hoe het menu opengaat, Edit Mode nodig, wat Blender dan als laatste heeft gedaan)
MENUS = {
    "auto": (lambda: tt("P", ctrl=True), False, is_op("OBJECT_OT_parent_set", type="ARMATURE_AUTO")),
    "legegroep": (lambda: tt("P", ctrl=True), False, is_op("OBJECT_OT_parent_set", type="ARMATURE_NAME")),
    "schaal": (lambda: tt("A", ctrl=True), False, is_op("OBJECT_OT_transform_apply", location=False, rotation=False, scale=True)),
    "trait": (lambda: roep_menu("VIEW3D_MT_edit_mesh_select_by_trait"), True, is_op("MESH_OT_select_ungrouped")),
    "delen": (lambda: tt("P"), True, is_op("MESH_OT_separate", type="LOOSE")),
    "afstand": (lambda: tt("M"), True, is_op("MESH_OT_remove_doubles")),
    "punten": (lambda: tt("X"), True, is_op("MESH_OT_delete", type="VERT")),
    "soort": (_overzet, False, is_op("OBJECT_OT_data_transfer", data_type="VGROUP_WEIGHTS")),
    "overzet": (lambda: roep_menu("VIEW3D_MT_make_links"), False, is_op("OBJECT_OT_data_transfer", data_type="VGROUP_WEIGHTS")),
}


def oefenspul(naam):
    """Klein los model in de scene Practice. Komt nooit in beeld."""
    modus("OBJECT")
    for o in [o for o in bpy.data.objects if o.name.startswith("Practice")]:
        bpy.data.objects.remove(o)
    sc = bpy.data.scenes["Practice"]
    kub = [(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
    vl = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    obs = []
    for i in range(2):
        me = bpy.data.meshes.new("Practice")
        me.from_pydata(kub + [(x + 4, y, z) for x, y, z in kub], [], vl + [tuple(j + 8 for j in f) for f in vl])
        o = bpy.data.objects.new(f"PracticeMesh{i}", me)
        sc.collection.objects.link(o)
        o.vertex_groups.new(name="Bone").add([0], 1.0, "REPLACE")
        obs.append(o)
    rig = bpy.data.objects.new("PracticeRig", bpy.data.armatures.new("PracticeRig"))
    sc.collection.objects.link(rig)
    kz([rig], rig)
    modus("EDIT")
    b = rig.data.edit_bones.new("Bone")
    b.head, b.tail = (0, 0, -0.5), (0, 0, 0.5)
    modus("OBJECT")
    if naam in ("auto", "legegroep"):
        kz([obs[0], rig], rig)
    else:
        kz(obs, obs[0])
        if MENUS[naam][1]:
            kz(obs[:1], obs[0])
            modus("EDIT")
            with hier():
                bpy.ops.mesh.select_all(action="SELECT")


def handtekening(op):
    """Naam en alle instellingen. Alleen de naam is te weinig: Location, Rotation en Scale in het menu Apply zijn dezelfde opdracht."""
    e, uit = op[2], []
    for p in e.bl_rna.properties if e is not None else ():
        if p.identifier != "rna_type" and p.type in {"BOOLEAN", "ENUM", "INT", "FLOAT", "STRING"}:
            w = getattr(e, p.identifier, None)
            uit.append(f"{p.identifier}={sorted(w) if isinstance(w, set) else tuple(w) if getattr(p, 'is_array', False) else w}")
    return op[1], " ".join(uit)[:160]


def volgende_stap(stap, leegte, nu, vorig):
    """Hoeveel pijltjes bij de volgende poging. Blender onthoudt de vorige keuze: een omlaag is dan de volgende regel. Gebeurde er niets
    (submenu, regel die hier niet kan), dan om en om een en meer. Komt dezelfde opdracht terug, dan onthoudt dit menu niets en tellen we door."""
    if nu is None:
        leegte += 1
        return (1 if leegte % 2 else 1 + leegte // 2), leegte
    return (stap + 1 if nu == vorig else 1), 0


def leer(naam):
    """Buiten beeld: de goede regel van een menu opzoeken. Blender onthoudt de laatste keuze per menu; doet hij dat niet, dan tellen we pijltjes."""
    openen, _, goed = MENUS[naam]
    keus, terug = gekozen(), list(MUIS)
    modus("OBJECT")
    if "Practice" not in bpy.data.scenes:
        bpy.data.scenes.new("Practice")
    venster().scene = bpy.data.scenes["Practice"]
    yield 0.4
    vorig, raak, stap, leegte = None, None, 0, 0
    for n in range(45):
        oefenspul(naam)
        MUIS[:] = in_vak(0.55, 0.50)
        stuur("MOUSEMOVE")
        yield 0.15
        voor = laatste_op()[0]
        openen()
        yield 0.4
        for _ in range(stap):
            tt("DOWN_ARROW")
            yield 0.06
        tt("RET")
        yield 0.5
        if naam == "overzet":                       # daarachter opent nog een lijst: Vertex Group(s)
            for _ in range(0 if MENU["soort"]["onthoudt"] else MENU["soort"]["omlaag"]):
                tt("DOWN_ARROW")
                yield 0.06
            tt("RET")
            yield 0.5
        nu = laatste_op()
        nieuw = nu[0] != voor
        if nieuw and goed():
            raak = {"omlaag": stap, "onthoudt": True, "pogingen": n + 1}
            break
        for _ in range(2):
            tt("ESC")
            yield 0.1
        hand_ = handtekening(nu) if nieuw else None
        log(f"zoek {naam} {n + 1}: {stap} omlaag gaf {hand_[0] + ' ' + hand_[1] if hand_ else 'niets'}")
        stap, leegte = volgende_stap(stap, leegte, hand_, vorig)
        vorig = hand_ or vorig
    if raak:                                        # onthoudt Blender de keuze echt? Dan geeft meteen Enter dezelfde uitkomst
        oefenspul(naam)
        stuur("MOUSEMOVE")
        yield 0.15
        voor = laatste_op()[0]
        openen()
        yield 0.4
        tt("RET")
        yield 0.5
        if naam == "overzet":
            tt("RET")
            yield 0.5
        raak["onthoudt"] = laatste_op()[0] != voor and goed()
        tt("ESC")
        yield 0.2
        yield from hud_open()
    modus("OBJECT")
    for o in [o for o in bpy.data.objects if o.name.startswith("Practice")]:
        bpy.data.objects.remove(o)
    venster().scene = bpy.data.scenes[SC["film"]]
    yield 0.4
    kz([bpy.data.objects[n] for n in keus[0] if n in bpy.data.objects], bpy.data.objects.get(keus[1] or ""))
    MUIS[:] = terug
    stuur("MOUSEMOVE")
    yield 0.2
    if not raak:
        raise RuntimeError(f"Menukeuze {naam} niet gevonden")
    MENU[naam] = raak
    if INFO["beelden"]:                             # een melding van het oefenen mag niet in de film staan
        yield 11.0
    log(f"menu {naam}: {raak}")


def hud_open():
    """Het paneel linksonder (Adjust Last Operation) staat soms dichtgeklapt. Een klik op de kop, een keer, buiten beeld."""
    r = next((r for r in gebied().regions if r.type == "HUD" and r.height > 8), None)
    if r and r.height < 45 * bpy.context.preferences.system.ui_scale:
        oud, x, y, b, h = list(MUIS), *rechthoek(r)
        MUIS[:] = [x + min(60, b * 0.3), y + h / 2]
        stuur("MOUSEMOVE")
        yield 0.1
        yield from klik_op(film=False)
        MUIS[:] = oud


def kies_regel(naam, deelnaam, tonen=1.0):
    """Menu open, een tel stil, en dan de echte klik."""
    m = MENU[naam]
    neem(False)                                     # stand vlak voor het menu: de montage zoekt daarmee waar het menu staat
    MENUS[naam][0]()
    yield 0.45
    yield from menu_klik(m, deelnaam, tonen)


def menu_klik(m, deelnaam, tonen):
    if m["onthoudt"]:
        yield from wijs(*MUIS)
    else:
        for _ in range(m["omlaag"]):
            tt("DOWN_ARROW")
            yield 0.05
    scene(deelnaam + "_menu", False)
    yield from rust(tonen)
    scene(deelnaam + "_klik", False)
    if m["onthoudt"]:
        yield from klik(2)
    else:
        neem(False)
        tt("RET")
    yield 0.8


# ---------- knoppen en rijen buiten het 3D-venster

def onder_in(a):
    wm = bpy.context.window_manager
    r = next(r for r in a.regions if r.type == "WINDOW")
    with bpy.context.temp_override(window=venster(), area=a, region=r):
        for f in (bpy.ops.ui.copy_python_command_button, bpy.ops.ui.copy_data_path_button):
            if f.poll():
                wm.clipboard = ""
                f()
                if wm.clipboard:
                    return wm.clipboard
    return ""


def vind_in(soort, woord):
    """Knop of veld zoeken in een ander venster dan het 3D-venster, buiten beeld. Scrolt zo nodig en laat die stand staan."""
    a, oud = soort_gebied(soort), list(MUIS)
    r = next(r for r in a.regions if r.type == "WINDOW")
    x0, y0, b, h = rechthoek(r)
    for beurt in range(7):
        raak = []
        for y in range(int(y0 + 6), int(y0 + h - 6), 8):
            treffer = None
            for deel_ in (0.62, 0.20, 0.35, 0.50, 0.85):     # Assign staat helemaal links, tussen 0,08 en 0,28
                yield from wijs(x0 + b * deel_, y)
                if woord in onder_in(a):
                    treffer = x0 + b * deel_
                    break
            if treffer:
                raak.append((treffer, y))
            elif raak:
                break
        if raak and raak[-1][1] < y0 + h - 20:
            MUIS[:] = oud
            stuur("MOUSEMOVE")
            yield 0.2
            log(f"{woord}: {[round(v) for v in raak[len(raak) // 2]]}, {beurt} keer gescrold")
            return raak[0][0], sum(q[1] for q in raak) / len(raak)
        for _ in range(3):
            stuur("WHEELDOWNMOUSE", "PRESS")
            yield 0.05
        yield 0.3
    raise RuntimeError(f"{woord} niet gevonden in {soort}")


def leer_rijen(namen):
    """Buiten beeld: op welke hoogte staat elk object in de Outliner? Gewoon klikken en kijken wat er gekozen is."""
    a, oud, keus = soort_gebied("OUTLINER"), list(MUIS), gekozen()
    r = next(r for r in a.regions if r.type == "WINDOW")
    x0, y0, b, h = rechthoek(r)
    raak, stap = {}, max(6, 10 * bpy.context.preferences.system.ui_scale)
    y = y0 + 5
    while y < y0 + h - 4:
        kz([], None)
        MUIS[:] = [x0 + b * 0.45, y]
        stuur("MOUSEMOVE")
        yield 0.05
        yield from klik_op(film=False)
        n = gekozen()[0]
        if len(n) == 1 and list(n)[0] in namen:
            raak.setdefault(list(n)[0], []).append(y)
        elif all(q in raak for q in namen):
            break
        y += stap
    mis = [n for n in namen if n not in raak]
    if mis:
        raise RuntimeError(f"Outliner: rij niet gevonden voor {mis}")
    kz([bpy.data.objects[n] for n in keus[0] if n in bpy.data.objects], bpy.data.objects.get(keus[1] or ""))
    MUIS[:] = oud
    stuur("MOUSEMOVE")
    yield 0.2
    return {n: (x0 + b * 0.45, sum(v) / len(v)) for n, v in raak.items()}


def rij_klik(rijen, naam, deelnaam, **mod):
    scene(deelnaam, False)
    yield from naar(*rijen[naam])
    yield from klik_op(**mod)
    yield from rust(0.5)


def zeker_gekozen(namen, actief, waar):
    n, a = gekozen()
    if n != set(namen) or a != actief:
        nood(f"{waar}: gekozen was {sorted(n)}, actief {a}")
        kz([bpy.data.objects[q] for q in namen], bpy.data.objects[actief])


# ====================================================================== de testfiguren

def verf(naam, kleur):
    m = bpy.data.materials.get(naam) or bpy.data.materials.new(naam)
    m.diffuse_color = (*kleur, 1.0)
    return m


def maak_figuur(data, schaal=1.0):
    """Model uit v1b-gratisstappen-test.py met dezelfde rig, Engelse botnamen en een botten-boom (die test had er geen; dat raakt de gewichten niet)."""
    modus("OBJECT")
    with hier():
        V["leeg"]()
        o = V["object_van"]("Figure", [tuple(c / schaal for c in p) for p in data[0]], data[1])
        o.scale = (schaal,) * 3
        rig = V["rig"]()
        bpy.ops.object.mode_set(mode="EDIT")
        for b in rig.data.edit_bones:
            b.name = ENG[b.name]
        for kind, ouder in OUDER.items():
            rig.data.edit_bones[kind].parent = rig.data.edit_bones[ouder]
        bpy.ops.object.mode_set(mode="OBJECT")
    o.data.materials.append(verf("Body", (0.62, 0.68, 0.76)))
    o.data.materials.append(verf("Loose parts", (0.95, 0.42, 0.08)))
    for i, p in enumerate(o.data.polygons):
        p.material_index = int(i >= len(LIJF[1]))
        p.use_smooth = i < len(LIJF[1])
    rig.show_in_front, rig.data.display_type = True, "OCTAHEDRAL"
    for pb in rig.pose.bones:
        pb.rotation_mode = "QUATERNION"
    HOEK.clear()
    F.clear()
    F.update(voor=Vector((0, -1, 0)), rechts=Vector((-1, 0, 0)), az=0.0, mid=Vector((0, 0, 0)), vervormt=set(ENG.values()))
    ververs()
    p = [o.matrix_world @ Vector(c) for c in o.bound_box]
    F["z0"], F["H"] = min(q.z for q in p), max(q.z for q in p) - min(q.z for q in p)
    doel = {"chest": F["rechts"], "head": F["rechts"], "hips": F["rechts"]}
    for z in "LR":
        doel.update({f"upper_arm.{z}": Vector((0, 0, 1)), f"forearm.{z}": Vector((0, 0, 1)), f"thigh.{z}": F["voor"], f"shin.{z}": -F["voor"]})
    F["as"] = {}
    for n, d in doel.items():
        b = rig.data.bones[n]
        F["as"][n] = (b.matrix_local.to_3x3().inverted() @ (b.tail_local - b.head_local).cross(d)).normalized()


def ververs():
    """Na Ctrl+Z, splitsen of samenvoegen zijn oude verwijzingen ongeldig. Dus altijd opnieuw op naam zoeken."""
    with hier():
        bpy.context.view_layer.update()
    rig = bpy.data.objects["Rig"]
    F["rig"], F["meshes"] = rig, sorted((o for o in bpy.data.objects if o.type == "MESH" and o.name.startswith("Figure")), key=lambda o: o.name)
    pols = rig.matrix_world @ rig.data.bones["forearm.R"].tail_local
    F["toets"] = min(((o, v.index) for o in F["meshes"] for v in o.data.vertices),
                     key=lambda q: (q[0].matrix_world @ q[0].data.vertices[q[1]].co - pols).length)
    o, i = F["toets"]
    F["toets_rust"] = o.matrix_world @ o.data.vertices[i].co


def rig_onderaan():
    """Na het splitsen stond Rig in de Outliner tussen de delen; Shift-klik zou hem dan meenemen."""
    rig = bpy.data.objects["Rig"]
    for c in list(rig.users_collection):
        c.objects.unlink(rig)
        c.objects.link(rig)


def eind_van(bot_):
    with hier():
        bpy.context.view_layer.update()
    rig = bpy.data.objects["Rig"]
    return rig.matrix_world @ rig.pose.bones[bot_].tail


def som(d=None):
    d = d or leeg()
    return [sum(v[0] for v in d.values()), sum(v[1] for v in d.values())]


def leeg_van(o):
    idx = {g.index for g in o.vertex_groups if g.name in F["vervormt"]}
    return [sum(1 for v in o.data.vertices if sum(g.weight for g in v.groups if g.group in idx) <= 1e-6), len(o.data.vertices)]


def gewichten(o):
    naam = {g.index: g.name for g in o.vertex_groups}
    uit = []
    for v in o.data.vertices:
        d = {naam[g.group]: g.weight for g in v.groups if g.weight > 1e-6}
        s = sum(d.values()) or 1.0
        uit.append({k: w / s for k, w in d.items()})
    return uit


def verschil(a, b):
    """Gemiddeld verschil in procenten, zelfde maat als v1b."""
    return round(100 * sum(0.5 * sum(abs(p.get(k, 0) - q.get(k, 0)) for k in set(p) | set(q)) for p, q in zip(a, b)) / len(a), 1)


def stil_bind(meshes, soort="ARMATURE_AUTO"):
    """Koppelen buiten beeld, alleen als voorbereiding van een volgende scene."""
    kz([bpy.data.objects["Rig"], *meshes], bpy.data.objects["Rig"])
    with hier():
        bpy.ops.object.parent_set(type=soort)


def bouw_lijf():
    with hier():
        V["leeg"]()
        LIJF[:] = V["maak_lijf"]()
        V["leeg"]()
    log(f"lijf: {len(LIJF[0])} punten")


LIJFVAK = (-0.47, 0.47, -0.02, 1.02)
ARMVAK = (-0.47, 0.50, 0.40, 1.22)


def staan(draai=14, vak=LIJFVAK, muis=(0.68, 0.62), hoogte=0.80):
    zicht(blok(*vak), draai, hoogte, 0.92)
    MUIS[:] = in_vak(*muis)
    stuur("MOUSEMOVE")
    camera()


def punten_gekozen():
    bm = bmesh.from_edit_mesh(bpy.data.objects[gekozen()[1]].data)
    return sum(v.select and not v.hide for v in bm.verts), len(bm.verts), sum(v.hide for v in bm.verts)


def koppel(naam, fout, alles=True, tonen=1.0):
    """A, Ctrl+P, With Automatic Weights. Controleert of Blender echt faalt of echt slaagt."""
    yield 11.0                                      # een oude melding moet eerst uit de statusbalk zijn
    if alles:
        kz([], bpy.data.objects["Rig"])
        duw("Ready")
        scene(naam + "_kies")
        yield from rust(0.4)
        tt("A")
        yield 0.3
        zeker_gekozen([o.name for o in F["meshes"]] + ["Rig"], "Rig", "toets A")
        yield from rust(0.6)
    yield from kies_regel("auto", naam, tonen)
    if not is_op("OBJECT_OT_parent_set", type="ARMATURE_AUTO")():
        raise RuntimeError(f"De klik in Ctrl+P deed iets anders: {laatste()}")
    ververs()
    n = som()
    if fout:
        eis(naam + "_leeg", n, n[0] >= 0.5 * n[1], "Automatic Weights hoort hier te falen")
        yield from wacht_melding()
        scene(naam + "_melding", False)
        yield from houd(4.0, *in_vak(0.60, 0.80))
    else:
        eis(naam + "_leeg", n, n[0] == 0, "na deze stap hoort elk punt gewicht te hebben")
        scene(naam + "_goed", False)
        yield from rust(1.6)


def naar_pose():
    kz([bpy.data.objects["Rig"]], bpy.data.objects["Rig"])
    yield from modus_toets("POSE", ctrl=True)
    ververs()


def arm(naam, mee, knie=False, borst=False):
    """Overal dezelfde beweging, dus eerlijk te vergelijken. mee=False: het lijf hoort stil te staan."""
    staan(10, ARMVAK if not knie else (-0.47, 0.50, -0.02, 1.22))
    pak("upper_arm.R")
    q = op_scherm(eind_van("forearm.R"))
    MUIS[:] = [q[0] + 8, q[1] + 6]
    yield 0.4
    scene(naam)
    yield from rust(0.2)
    yield from beweeg({"upper_arm.R": 50.0}, 1.0, lambda: eind_van("forearm.R"))
    pak("forearm.R")
    yield from beweeg({"forearm.R": 55.0}, 0.8, lambda: eind_van("forearm.R"))
    m = round(verplaatst(), 4)
    eis(naam + "_verplaatst", m, m > 0.10 if mee else m < 0.02, "de arm hoort " + ("mee te gaan" if mee else "stil te blijven"))
    yield from rust(0.4)
    yield from beweeg({"forearm.R": 25.0}, 0.5, lambda: eind_van("forearm.R"))
    if borst:
        pak("chest")
        yield from beweeg({"chest": 16.0}, 0.7)
        yield from beweeg({"chest": 0.0}, 0.6)
    if knie:
        pak("thigh.L")
        yield from beweeg({"thigh.L": 40.0, "shin.L": 60.0}, 0.9)
    yield from rust(0.6)


def terug_naar_object():
    nul()
    modus("OBJECT")
    ververs()


def ongedaan(naam, klaar, maximum=16):
    """Echte Ctrl+Z, net zo vaak tot de toestand terug is."""
    scene(naam, False)
    for n in range(1, maximum + 1):
        tt("Z", ctrl=True)
        yield 0.45
        yield from rust(0.2)
        if klaar():
            INFO["meting"][naam + "_keer"] = n
            break
    else:
        raise RuntimeError("Ctrl+Z bracht het model niet terug")
    modus("OBJECT")
    ververs()
    yield from rust(0.8)


def zonder_koppeling():
    o = bpy.data.objects.get("Figure")
    return o is not None and not any(m.type == "ARMATURE" for m in o.modifiers) and o.parent is None


def klik_figuur(deelnaam, naam="Figure", hoogte=0.955, tab=True):
    """Echte klik op het lijf, daarna Tab en A."""
    kz([], None)
    q = op_scherm(Vector((0.07, -0.06, F["z0"] + hoogte * F["H"])))
    scene(deelnaam, False)
    yield from naar(*q)
    yield from klik_op()
    zeker_gekozen([naam], naam, "klik op het figuur")
    yield from rust(0.3)
    if tab:
        yield from modus_toets("EDIT")
        with hier():
            bpy.context.tool_settings.mesh_select_mode = (True, False, False)
        tt("A")
        yield 0.3
        n = punten_gekozen()
        if n[0] != n[1]:
            nood(f"toets A in Edit Mode koos {n}")
            with hier():
                bpy.ops.mesh.select_all(action="SELECT")
        yield from rust(0.6)


# ====================================================================== opname los: de fout en fix 1

def model_a():
    return V["losse_plaatjes"](tuple(LIJF), 5, 1)


def los_verloop():
    for n in ("auto", "trait", "delen"):
        yield from leer(n)
    maak_figuur(model_a())
    eis("a_stukken", len(V["eilanden"](F["meshes"][0].data)), len(V["eilanden"](F["meshes"][0].data)) == 6, "model A is een lijf met vijf losse plaatjes")
    staan()
    yield from koppel("fout", True)
    n = INFO["meting"]["fout_leeg"]
    eis("geen_enkel_gewicht", n[0] == n[1], n[0] == n[1], "de film zegt dat geen enkel punt gewicht kreeg")
    yield from naar_pose()
    yield from arm("arm_stil", False)
    terug_naar_object()

    # niets heeft gewicht: Ungrouped Vertices
    staan()
    kz([], None)
    yield from klik_figuur("kijk_tab", tab=False)
    yield from modus_toets("EDIT")
    tt("ONE")
    yield 0.2
    with hier():
        bpy.ops.mesh.select_all(action="DESELECT")
        kan = bpy.ops.mesh.select_ungrouped.poll()
    INFO["meting"]["ungrouped_kan"] = bool(kan)     # helemaal geen gewichtslaag: dan is de regel grijs. De montage kiest de tekst die daarbij hoort
    yield 0.2
    scene("trait_voor", False)
    neem(False)
    if kan:
        yield from kies_regel("trait", "trait", 1.4)
        n = punten_gekozen()
        eis("ungrouped_a", list(n[:2]), n[0] == n[1], "alle punten horen op te lichten")
    else:
        roep_menu("VIEW3D_MT_edit_mesh_select_by_trait")
        yield 0.45
        scene("trait_menu", False)
        yield from rust(1.4)
        scene("trait_klik", False)
        yield from rust(0.3)
        tt("ESC")
        yield 0.3
    scene("alles_op", False)
    yield from rust(2.0)
    yield from modus_toets("OBJECT")

    # waarom: de plaatjes van opzij
    c = Vector((0, -0.10, 1.05))
    zicht(rond(c, 0.20), 62, 0.80, 0.95)
    MUIS[:] = in_vak(0.35, 0.70)
    camera()
    yield 0.3
    scene("plaatjes")
    yield from rust(0.6)
    yield from sleep(-VENSTER[1] * 0.10, 6, 4.0)
    yield from sleep(VENSTER[1] * 0.10, -6, 3.6)
    yield from rust(0.6)

    # Save Copy: het menu is echt, het bestand schrijft het script (anders komt er een bestandsvenster met mappen van deze computer)
    staan()
    MUIS[:] = [46.0, 40.0]
    stuur("MOUSEMOVE")
    yield 0.2
    scene("bewaar_voor")
    neem(False)
    roep_menu("TOPBAR_MT_file")
    yield 0.45
    scene("bewaar_menu", False)
    yield from rust(2.0)
    tt("ESC")
    yield 0.3
    with hier():
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(ARG[3], "copy.blend"), copy=True)
    MUIS[:] = in_vak(0.68, 0.62)
    stuur("MOUSEMOVE")
    yield 0.3
    yield from ongedaan("ongedaan", zonder_koppeling)

    # FIX 1
    staan()
    yield 0.3
    yield from klik_figuur("f1_tab")
    MUIS[:] = in_vak(0.70, 0.45)
    yield from kies_regel("delen", "f1_los", 1.4)
    ververs()
    namen = [o.name for o in F["meshes"]]
    eis("f1_objecten", len(namen), len(namen) == 6, "een object hoort er zes te worden")
    yield from modus_toets("OBJECT")
    rig_onderaan()
    ververs()
    yield 0.4
    scene("f1_delen", False)
    yield from rust(2.0)
    rijen = yield from leer_rijen([namen[0], namen[-1], "Rig"])
    if not rijen[namen[0]][1] < rijen[namen[-1]][1] < rijen["Rig"][1]:
        raise RuntimeError(f"Outliner staat niet op volgorde delen, dan Rig: {rijen}")
    kz([], None)
    yield 0.2
    yield from rij_klik(rijen, namen[0], "f1_eerste")
    yield from rij_klik(rijen, namen[-1], "f1_laatste", shift=True)
    yield from rij_klik(rijen, "Rig", "f1_rig", ctrl=True)
    zeker_gekozen([*namen, "Rig"], "Rig", "kiezen in de Outliner")
    yield from naar(*in_vak(0.70, 0.45))
    yield from koppel("fix1", False, alles=False)
    yield from naar_pose()
    yield from arm("fix1_arm", True, knie=True, borst=True)
    terug_naar_object()

    # weer een geheel
    staan()
    lijf = max(F["meshes"], key=lambda o: len(o.data.vertices)).name
    los_ = [n for n in namen if n != lijf]
    rijen = yield from leer_rijen(namen + ["Rig"])   # na het koppelen staat Rig weer tussen de delen
    ys = [rijen[n][1] for n in los_]
    if ys != sorted(ys) or any(ys[0] < rijen[n][1] < ys[-1] for n in (lijf, "Rig")):
        raise RuntimeError(f"Outliner: de losse delen staan niet onder elkaar: {rijen}")
    kz([], None)
    yield 0.3
    yield from rij_klik(rijen, los_[0], "j_eerste")
    yield from rij_klik(rijen, los_[-1], "j_laatste", shift=True)
    q = op_scherm(Vector((0.10, -0.10, F["z0"] + 0.63 * F["H"])))
    scene("j_lijf", False)
    yield from naar(*q)
    yield from klik_op(shift=True)
    zeker_gekozen(namen, lijf, "Shift-klik op het lijf")
    yield from rust(0.5)
    tt("J", ctrl=True)
    yield 0.8
    ververs()
    n = som()
    eis("j_objecten", len(F["meshes"]), len(F["meshes"]) == 1, "Ctrl+J hoort een object te geven")
    eis("j_leeg", n, n[0] == 0 and n[1] == len(model_a()[0]), "na het samenvoegen horen alle gewichten er nog te zijn")
    scene("j_klaar", False)
    yield from rust(1.4)
    yield from naar_pose()
    yield from arm("j_arm", True)
    terug_naar_object()

    # een hard deel met de hand: het lijf is al goed, een plaatje heeft nog niets
    yield from leer("legegroep")
    maak_figuur(model_a())
    with hier():
        kies([bpy.data.objects["Figure"]], bpy.data.objects["Figure"])
        bpy.ops.object.mode_set(mode="EDIT")
        bpy.ops.mesh.select_all(action="SELECT")
        bpy.ops.mesh.separate(type="LOOSE")
        bpy.ops.object.mode_set(mode="OBJECT")
    ververs()
    rij = sorted(F["meshes"], key=lambda o: -len(o.data.vertices))
    plaat = max(rij[1:], key=lambda o: sum(v.co.z for v in o.data.vertices) / len(o.data.vertices)).name
    stil_bind([o for o in rij if o.name != plaat])
    mid = sum((v.co for v in bpy.data.objects[plaat].data.vertices), Vector()) / len(bpy.data.objects[plaat].data.vertices)
    zicht(rond(mid + Vector((0, 0.05, 0.04)), 0.22), 24, 0.85, 0.95)
    kz([bpy.data.objects[plaat], bpy.data.objects["Rig"]], bpy.data.objects["Rig"])
    MUIS[:] = in_vak(0.72, 0.40)
    stuur("MOUSEMOVE")
    camera()
    yield 0.4
    scene("h_begin")
    yield from rust(0.4)
    yield from kies_regel("legegroep", "hand", 1.4)
    o = bpy.data.objects[plaat]
    n = leeg_van(o)
    eis("hand_voor", n, n[0] == n[1] and len(o.vertex_groups) == len(ENG), "lege groepen, nog geen gewicht")
    kz([o], o)
    soort_gebied("PROPERTIES").spaces.active.context = "DATA"
    yield 0.4
    scene("hand_tab", False)
    yield from rust(0.3)
    yield from modus_toets("EDIT")
    tt("A")
    yield 0.3
    yield from rust(0.6)
    ax, ay = yield from vind_in("PROPERTIES", "object.vertex_group_assign(")
    o.vertex_groups.active_index = o.vertex_groups["hips"].index
    ui, y, rijy = bpy.context.preferences.system.ui_scale, ay, None
    b = rechthoek(soort_gebied("PROPERTIES"))
    oud = list(MUIS)
    while y > ay - 190 * ui:                         # van onder naar boven door de lijst, tot chest gekozen is
        y -= 10 * ui
        if y > ay - 30 * ui:
            continue
        MUIS[:] = [b[0] + b[2] * 0.45, y]
        stuur("MOUSEMOVE")
        yield 0.05
        yield from klik_op(film=False)
        if o.vertex_groups.active and o.vertex_groups.active.name == "chest":
            rijy = y - 3 * ui
            break
    MUIS[:] = oud
    if rijy is None:
        nood("rij chest niet gevonden in Vertex Groups")
        rijy = ay - 120 * ui
    o.vertex_groups.active_index = o.vertex_groups["hips"].index
    stuur("MOUSEMOVE")
    yield 0.4
    scene("hand_bot", False)
    yield from naar(b[0] + b[2] * 0.45, rijy)
    yield from klik_op()
    if o.vertex_groups.active.name != "chest":
        nood("klik koos niet chest")
        o.vertex_groups.active_index = o.vertex_groups["chest"].index
        yield 0.2
    bpy.context.scene.tool_settings.vertex_group_weight = 1.0
    yield from rust(0.6)
    scene("hand_assign", False)
    yield from naar(ax, ay)
    yield from klik_op()
    yield from rust(0.6)
    MUIS[:] = in_vak(0.72, 0.40)
    stuur("MOUSEMOVE")
    yield 0.2
    yield from modus_toets("OBJECT")
    g = gewichten(bpy.data.objects[plaat])
    eis("hand_na", len(g), all(d == {"chest": 1.0} for d in g), "elk punt van het plaatje hoort gewicht 1 op chest te hebben")
    ververs()
    yield from naar_pose()
    pak("chest")
    voor = eind_hoek(plaat)
    scene("hand_mee")
    yield from rust(0.2)
    yield from beweeg({"chest": 22.0}, 0.9)
    d = round((eind_hoek(plaat) - voor).length / F["H"], 4)
    eis("hand_verplaatst", d, d > 0.005, "het plaatje hoort met de borst mee te gaan")
    yield from beweeg({"chest": -14.0}, 1.0)
    yield from beweeg({"chest": 0.0}, 0.6)
    yield from rust(0.4)
    terug_naar_object()


def eind_hoek(naam):
    with hier():
        bpy.context.view_layer.update()
        e = bpy.data.objects[naam].evaluated_get(bpy.context.evaluated_depsgraph_get())
        return (e.matrix_world @ e.data.vertices[0].co).copy()


# ====================================================================== opname naden: fix 2, schaal en normalen

def naden_verloop():
    for n in ("auto", "afstand", "schaal"):
        yield from leer(n)
    maak_figuur(V["flappen"](tuple(LIJF)))
    staan()
    yield from koppel("b_fout", True)
    MUIS[:] = in_vak(0.68, 0.62)
    yield from ongedaan("b_ongedaan", zonder_koppeling)
    voor = len(F["meshes"][0].data.vertices)
    zicht(rond(Vector((0, -0.05, 1.18)), 0.26), 20, 0.85, 0.95)
    MUIS[:] = in_vak(0.72, 0.35)
    stuur("MOUSEMOVE")
    camera()
    yield 0.3
    kz([F["meshes"][0]], F["meshes"][0])
    scene("b_tab")
    yield from rust(0.3)
    yield from modus_toets("EDIT")
    tt("A")
    yield 0.3
    if punten_gekozen()[0] != voor:
        nood("toets A in Edit Mode bij B")
        with hier():
            bpy.ops.mesh.select_all(action="SELECT")
    yield from rust(0.6)
    yield from kies_regel("afstand", "b_afstand", 1.4)
    weg = voor - len(bmesh.from_edit_mesh(bpy.data.objects["Figure"].data).verts)
    eis("b_samengevoegd", weg, weg > 0, "By Distance hoort punten samen te voegen")
    scene("b_veld", False)
    r = INFO["vakken"]["b_veld"].get("hud")
    if r:
        yield from naar(r[0] + r[2] * 0.7, r[1] + r[3] * 0.45)
    else:
        nood("paneel linksonder (Merge by Distance) staat niet in beeld")
    yield from rust(2.0)
    MUIS[:] = in_vak(0.72, 0.35)
    stuur("MOUSEMOVE")
    yield 0.2
    yield from modus_toets("OBJECT")
    ververs()
    staan()
    yield from koppel("fix2", False)
    yield from naar_pose()
    yield from arm("fix2_arm", True)
    terug_naar_object()

    # A opnieuw: schaal toepassen haalt de fout niet weg
    maak_figuur(model_a(), 0.01)
    staan()
    o = bpy.data.objects["Figure"]
    kz([o], o)
    yield 0.3
    scene("s_begin")
    yield from rust(0.4)
    yield from kies_regel("schaal", "s_schaal", 1.4)
    s = [round(v, 4) for v in bpy.data.objects["Figure"].scale]
    eis("s_schaal", s, s == [1.0, 1.0, 1.0], "de schaal hoort nu 1 te zijn")
    ververs()
    yield from koppel("s", True)

    # C: binnenstebuiten. Eerst een schoon lijf als maat, buiten beeld
    maak_figuur(tuple(LIJF))
    stil_bind(F["meshes"])
    schoon = gewichten(bpy.data.objects["Figure"])
    c = (LIJF[0], [tuple(reversed(f)) for f in LIJF[1]])
    maak_figuur(c)
    stil_bind(F["meshes"])
    n, v = som(), verschil(gewichten(bpy.data.objects["Figure"]), schoon)
    eis("c_leeg", n, n[0] == 0, "C hoort geen lege punten en dus geen melding te geven")
    eis("c_verschil_voor", v, v > 30, "omgekeerde vlakken horen slechte gewichten te geven")
    yield from naar_pose()
    staan(10, ARMVAK)
    pak("upper_arm.R")
    yield 11.0                                      # de oude melding stond in de proef nog in de balk, terwijl de tekst "No warning" zegt
    scene("c_slecht")
    yield from rust(0.2)
    yield from beweeg({"upper_arm.R": 50.0}, 1.2, lambda: eind_van("forearm.R"))
    yield from rust(1.4)
    maak_figuur(c)
    staan(muis=(0.80, 0.20))
    yield 0.3
    scene("c_voor")
    neem(False)
    try:
        with hier():
            bpy.ops.wm.call_panel(name="VIEW3D_PT_overlay", keep_open=True)
    except (RuntimeError, TypeError) as e:
        nood(f"paneel Overlays ging niet open: {e}")
    yield 0.5
    scene("c_overlay", False)
    yield from rust(0.8)
    gebied().spaces.active.overlay.show_face_orientation = True
    yield 0.4
    scene("c_rood", False)
    yield from rust(1.6)
    tt("ESC")
    yield 0.3
    o = bpy.data.objects["Figure"]
    kz([o], o)
    MUIS[:] = in_vak(0.68, 0.62)
    stuur("MOUSEMOVE")
    yield 0.2
    scene("c_tab")
    yield from modus_toets("EDIT")
    tt("A")
    yield 0.3
    yield from rust(0.8)
    tt("N", shift=True)
    yield 0.5
    scene("c_keer", False)
    yield from rust(1.0)
    yield from modus_toets("OBJECT")
    scene("c_blauw", False)
    yield from rust(1.6)
    gebied().spaces.active.overlay.show_face_orientation = False
    ververs()
    stil_bind(F["meshes"])
    v = verschil(gewichten(bpy.data.objects["Figure"]), schoon)
    eis("c_verschil_na", v, v < 5, "na Shift+N horen de gewichten weer goed te zijn")
    ververs()
    yield from naar_pose()
    yield from arm("c_goed", True)
    terug_naar_object()


# ====================================================================== opname kopie: fix 3

def verberg(naam, weg):
    with hier():
        bpy.data.objects[naam].hide_set(weg)


def typ(tekst):
    for t in tekst:
        tt({".": "PERIOD", "0": "ZERO", "1": "ONE"}[t], teken=t)
        yield 0.12
        neem(False)


def kopie_verloop():
    for n in ("auto", "schaal", "punten", "trait", "soort", "overzet"):
        yield from leer(n)
    maak_figuur(model_a())
    staan()
    kz([bpy.data.objects["Figure"], bpy.data.objects["Rig"]], bpy.data.objects["Rig"])
    yield 0.3
    scene("k_begin")
    yield from rust(0.4)
    yield from kies_regel("schaal", "k_schaal", 1.0)
    yield from klik_figuur("k_klik", tab=False)
    tt("D", shift=True)                             # Blender pakt de kopie meteen vast; Enter zet hem neer op dezelfde plek
    yield 0.4
    neem(False)
    tt("RET")
    yield 0.4
    nieuw = [o for o in bpy.data.objects if o.type == "MESH" and o.name.startswith("Figure") and o.name != "Figure"]
    eis("k_kopie", [len(nieuw), round(nieuw[0].location.length, 5) if nieuw else None], len(nieuw) == 1 and nieuw[0].location.length < 1e-4,
        "Shift+D en Enter horen een kopie op dezelfde plek te geven")
    nieuw[0].name = nieuw[0].data.name = "proxy"
    yield 0.4
    scene("k_dubbel", False)
    yield from rust(1.6)
    zeker_gekozen(["proxy"], "proxy", "na Shift+D")
    ververs()
    soort_gebied("PROPERTIES").spaces.active.context = "DATA"
    verberg("Figure", True)                         # buiten beeld gezet: anders zie je het rooster van de kopie niet door het origineel heen
    yield 0.6
    veld = yield from vind_in("PROPERTIES", "remesh_voxel_size")
    knop_ = yield from vind_in("PROPERTIES", "voxel_remesh")
    if knop_[1] <= veld[1]:                         # het zoeken naar de knop scrolde: veld opnieuw zoeken
        veld = yield from vind_in("PROPERTIES", "remesh_voxel_size")
    gebied().spaces.active.overlay.show_wireframes = True
    yield 0.3
    scene("k_paneel")
    yield from rust(0.5)
    yield from naar(*veld)
    yield from rust(0.3)
    scene("k_maat", False)
    p = bpy.data.objects["proxy"].data
    tt("RET")                                       # veld onder de muis openen, waarde staat dan al geselecteerd
    yield 0.3
    yield from typ("0.01")
    tt("RET")
    yield 0.4
    if abs(p.remesh_voxel_size - 0.01) > 1e-5:
        tt("ESC")
        yield 0.2
        nood(f"typen in Voxel Size gaf {p.remesh_voxel_size}")
        p.remesh_voxel_size = 0.01
        yield 0.3
    yield from rust(1.4)
    scene("k_remesh", False)
    yield from naar(*knop_)
    yield from klik_op()
    yield 1.0
    p = bpy.data.objects["proxy"].data
    st = [len(s) for s in V["eilanden"](p)]
    eis("k_stukken", [len(p.vertices), len(st)], len(p.vertices) > 2 * len(LIJF[0]) and len(st) >= 2,
        "de voxelkopie hoort fijner te zijn en minstens een losse kruimel te hebben")
    scene("k_dicht", False)
    yield from rust(1.6)

    # kruimels weg
    zicht(rond(Vector((0, -0.05, 1.10)), 0.24), 28, 0.85, 0.95)
    q = op_scherm(Vector((0.0, -0.13, 1.25)))
    MUIS[:] = [q[0] + 200, q[1] - 60]
    stuur("MOUSEMOVE")
    camera()
    yield 0.4
    scene("k_tab")
    yield from modus_toets("EDIT")
    with hier():
        bpy.context.tool_settings.mesh_select_mode = (True, False, False)
    tt("A", alt=True)
    yield 0.4
    yield from rust(0.4)
    yield from naar(*q)
    tt("L")
    yield 0.6
    n = punten_gekozen()
    eis("k_lijf_gekozen", n[0], n[0] == st[0], "L hoort precies het lijf te kiezen")
    scene("k_l", False)
    yield from rust(1.2)
    tt("H")
    yield 0.6
    n = punten_gekozen()
    eis("k_over", n[1] - n[2], n[1] - n[2] == sum(st[1:]), "na H horen alleen de kruimels over te blijven")
    scene("k_kruimel", False)
    yield from rust(1.8)
    tt("A")
    yield 0.4
    yield from rust(0.6)
    yield from kies_regel("punten", "k_weg", 1.2)
    tt("H", alt=True)
    yield 0.6
    scene("k_terug", False)
    yield from rust(1.0)
    yield from modus_toets("OBJECT")
    st2 = [len(s) for s in V["eilanden"](bpy.data.objects["proxy"].data)]
    eis("k_schoon", st2, st2 == st[:1], "alleen het lijf hoort over te blijven")
    gebied().spaces.active.overlay.show_wireframes = False
    verberg("Figure", False)

    # koppelen: kopie met Automatic Weights, origineel met Empty Groups
    staan()
    rijen = yield from leer_rijen(["Figure", "proxy", "Rig"])
    kz([], None)
    yield 0.3
    yield 11.0
    yield from rij_klik(rijen, "proxy", "k_kies1")
    yield from rij_klik(rijen, "Rig", "k_kies2", ctrl=True)
    zeker_gekozen(["proxy", "Rig"], "Rig", "proxy en rig")
    yield from naar(*in_vak(0.70, 0.45))
    yield from kies_regel("auto", "k_auto", 1.2)
    n = leeg_van(bpy.data.objects["proxy"])
    eis("k_proxy_leeg", n, n[0] == 0, "de kopie hoort overal gewicht te krijgen")
    scene("k_auto_goed", False)
    yield from rust(1.0)
    yield from leer("legegroep")
    kz([], None)
    yield 0.3
    yield from rij_klik(rijen, "Figure", "k_kies3")
    yield from rij_klik(rijen, "Rig", "k_kies4", ctrl=True)
    zeker_gekozen(["Figure", "Rig"], "Rig", "origineel en rig")
    yield from naar(*in_vak(0.70, 0.45))
    yield from kies_regel("legegroep", "k_leeg", 1.2)
    ververs()
    n = som()
    eis("k_figuur_voor", n, n[0] == n[1] and len(bpy.data.objects["Figure"].vertex_groups) == len(ENG), "het origineel hoort lege groepen te hebben")
    yield from rij_klik(rijen, "Figure", "k_kies5")
    yield from rij_klik(rijen, "proxy", "k_kies6", ctrl=True)
    zeker_gekozen(["Figure", "proxy"], "proxy", "origineel en kopie")
    yield from naar(*in_vak(0.55, 0.50))            # zelfde plek als bij het oefenen. Hoger past dit lange menu niet: Blender schuift het dan onder de muis weg
    voor = laatste_op()[0]
    neem(False)
    MENUS["overzet"][0]()
    yield 0.45
    yield from menu_klik(MENU["overzet"], "k_overzet", 1.8)
    if MENU["soort"]["onthoudt"]:                   # Enter in plaats van een klik: de regel is al gekozen, ook als deze lijst verschoven is
        scene("k_soort_menu", False)
        yield from rust(2.0)
        scene("k_soort_klik", False)
        neem(False)
        tt("RET")
        yield 0.8
    else:
        yield from menu_klik(MENU["soort"], "k_soort", 2.0)
    if not MENUS["overzet"][2]():
        nood(f"Transfer Mesh Data deed {laatste_op()[1]}; lijst met Vertex Group(s) opnieuw geopend")
        tt("ESC")
        yield 0.2
        if laatste_op()[0] != voor:
            tt("Z", ctrl=True)
            yield 0.5
        zeker_gekozen(["Figure", "proxy"], "proxy", "opnieuw overzetten")
        MENUS["soort"][0]()
        yield 0.45
        tt("RET")
        yield 0.8
    if not MENUS["overzet"][2]():
        raise RuntimeError(f"Transfer Mesh Data is niet uitgevoerd: {laatste()}")
    velden = {"vert_mapping": "POLYINTERP_NEAREST", "layers_select_src": "ALL", "layers_select_dst": "NAME"}
    e = laatste_op()[2]
    for k, w in velden.items():
        setattr(e, k, w)
    with hier():
        try:
            bpy.ops.ed.undo_redo()                  # wat Blender ook doet als je een veld in dat paneel verandert: terug en opnieuw
        except RuntimeError as fout:
            log(f"undo_redo: {fout}")
    yield 0.8
    ververs()
    n = som()
    if n[0]:
        nood(f"opnieuw uitvoeren met de drie velden liet {n[0]} punten leeg; het script zette ze over met dezelfde instellingen")
        kz([bpy.data.objects["Figure"], bpy.data.objects["proxy"]], bpy.data.objects["proxy"])
        with hier():
            bpy.ops.object.data_transfer(data_type="VGROUP_WEIGHTS", **velden)
        ververs()
        n = som()
    eis("k_figuur_na", n, n[0] == 0, "na het overzetten hoort elk punt gewicht te hebben")
    e = laatste_op()[2]
    eis("k_velden", {k: str(getattr(e, k, "")) for k in velden}, all(getattr(e, k, "") == w for k, w in velden.items()), "de drie velden in het paneel")
    scene("k_velden", False)
    if "hud" not in INFO["vakken"]["k_velden"]:
        nood("paneel linksonder (Transfer Mesh Data) staat niet in beeld")
    yield from rust(3.0)
    yield from rij_klik(rijen, "proxy", "k_kies7")
    zeker_gekozen(["proxy"], "proxy", "kopie kiezen")
    yield from naar(*in_vak(0.70, 0.45))
    tt("H")
    yield 0.4
    with hier():
        weg = bpy.data.objects["proxy"].hide_get()
    eis("k_verborgen", weg, weg, "H hoort de kopie te verbergen")
    scene("k_verberg", False)
    yield from rust(1.0)

    # controle
    yield from klik_figuur("k_controle_tab", tab=False)
    yield from modus_toets("EDIT")
    with hier():
        bpy.ops.mesh.select_all(action="DESELECT")
    yield 0.2
    yield from kies_regel("trait", "k_trait", 1.4)
    n = punten_gekozen()
    eis("k_ungrouped", list(n[:2]), n[0] == 0, "niets hoort op te lichten")
    scene("k_niets", False)
    yield from rust(1.8)
    yield from modus_toets("OBJECT")
    ververs()
    yield from naar_pose()
    yield from arm("k_arm", True, knie=True)
    terug_naar_object()


# ====================================================================== opname bind: VRoid D

def randen_rek():
    """Grootste rek van een rand in de rechterschoen, en hoe plat het been vlak boven de knie wordt (dunste richting, 1 = zoals in rust)."""
    import numpy as np
    rig, H = F["rig"], F["H"]
    knie = rig.matrix_world @ rig.data.bones[bot("R", "LowerLeg")].head_local
    heup = rig.matrix_world @ rig.data.bones[bot("R", "UpperLeg")].head_local
    as_ = np.array((heup - knie).normalized())
    kant = 1.0 if (knie - F["mid"]).dot(F["rechts"]) > 0 else -1.0
    rek, plat = 0.0, None
    with hier():
        dg = bpy.context.evaluated_depsgraph_get()
    dik_r, dik_p = [], []
    for o in F["meshes"]:
        e = o.evaluated_get(dg)
        r = np.array([o.matrix_world @ v.co for v in o.data.vertices])
        p = np.array([e.matrix_world @ v.co for v in e.data.vertices])
        if len(r) != len(p):
            continue
        rand = np.array([ed.vertices[:] for ed in o.data.edges])
        rechts = ((r - np.array(F["mid"])) @ np.array(F["rechts"])) * kant > 0
        laag = rechts & (r[:, 2] < F["z0"] + 0.09 * H)
        if len(rand):
            m = laag[rand].all(axis=1)
            l0 = np.linalg.norm(r[rand[:, 0]] - r[rand[:, 1]], axis=1)
            l1 = np.linalg.norm(p[rand[:, 0]] - p[rand[:, 1]], axis=1)
            m &= l0 > 0.002 * H
            if m.any():
                rek = max(rek, float((l1[m] / l0[m]).max()))
        t = (r - np.array(knie)) @ as_
        ver = np.linalg.norm((r - np.array(knie)) - t[:, None] * as_, axis=1)
        band = rechts & (t > 0.01 * H) & (t < 0.035 * H) & (ver < 0.07 * H)
        dik_r.append(r[band])
        dik_p.append(p[band])
    a, b = np.concatenate(dik_r), np.concatenate(dik_p)
    if len(a) > 20:
        q = rig.matrix_world.to_3x3() @ (rig.pose.bones[bot("R", "UpperLeg")].head - rig.pose.bones[bot("R", "LowerLeg")].head)
        dik = []
        for x, langs in ((a, as_), (b, np.array(q.normalized()))):     # doorsnede dwars op het bovenbeen, dunste richting
            x = x - x.mean(axis=0)
            dik.append(float(np.linalg.svd(x - np.outer(x @ langs, langs), compute_uv=False)[1]))
        plat = round(dik[1] / dik[0], 2)
    log(f"schoen rek {rek:.2f}, boven de knie {len(a)} punten, dikte {plat} van rust")
    return round(rek, 2), plat


def diepe_knie():
    """Precies de houding uit de keuring: bovenbeen 40 knie 80, dan bovenbeen 60 knie 85. Schoen en bovenbeen blijven in beeld."""
    nul()
    stand(True, False)
    zicht(blok(-0.26, 0.26, -0.03, 0.62, 0.32), 62, 0.88, 0.95)
    MUIS[:] = in_vak(0.80, 0.75)
    camera()
    yield 0.4
    scene("knie_diep")
    yield from rust(0.3)
    yield from beweeg({bot("R", "UpperLeg"): 40.0, bot("R", "LowerLeg"): 80.0}, 1.4)
    rek, plat = randen_rek()
    yield from rust(1.6)
    yield from beweeg({bot("R", "UpperLeg"): 60.0, bot("R", "LowerLeg"): 85.0}, 0.9)
    rek2, plat2 = randen_rek()
    INFO["meting"]["dij_plat"] = [plat, plat2]
    eis("schoen_rek", [rek, rek2], max(rek, rek2) >= 2.0, "de tekst zegt dat de schoen uitrekt; doet hij dat niet meer, dan moet de tekst anders")
    if plat2 is None or min(plat or 1, plat2) > 0.85:
        nood(f"dij boven de knie lijkt niet plat (dikte {plat} en {plat2} van rust): kijk of de tekst nog klopt")
    yield from rust(1.6)
    yield from sleep(-VENSTER[1] * 0.10, 0, 1.4)
    yield from rust(0.6)
    zet({bot("R", n): 0.0 for n in ("UpperLeg", "LowerLeg")})


def splitsproef():
    """Buiten beeld: lost fix 1 deze avatar ook op? Dan zegt de film dat eerlijk (montage, voorwaarde splitsen_helpt)."""
    INFO["meting"]["splitsen_helpt"] = None
    stand(False, True)
    haal_figuur()
    yield 0.5
    with hier():
        for o in list(F["meshes"]):
            kies([o], o)
            bpy.ops.object.mode_set(mode="EDIT")
            bpy.ops.mesh.select_all(action="SELECT")
            bpy.ops.mesh.separate(type="LOOSE")
            bpy.ops.object.mode_set(mode="OBJECT")
        F["meshes"] = [o for o in bpy.context.scene.objects if o.type == "MESH"]
        kies([F["rig"], *F["meshes"]], F["rig"])
        aantal = len(F["meshes"])
        bpy.ops.object.parent_set(type="ARMATURE_AUTO")
    yield 0.5
    n = som()
    INFO["meting"].update(splitsen_leeg=n, splitsen_delen=aantal, splitsen_helpt=n[0] <= 0.01 * n[1])
    log(f"splitsen op D: {aantal} delen, leeg {n}, helpt: {INFO['meting']['splitsen_helpt']}")


def bind_verloop():
    yield from open_scherm()
    haal_figuur()
    yield 1.0
    yield from paneel(False)
    stand(False, True)
    zicht(blok(*HEEL), 12, 0.80, 0.95)
    MUIS[:] = in_vak(0.60, 0.50)
    yield 0.4
    yield from oefen_menu()
    yield 0.4
    yield from eerst()                              # stopt als Automatic Weights lukt of de arm al beweegt
    yield from binden()                             # stopt bij punten zonder gewicht
    n = som()
    eis("bind_leeg", n, n[0] == 0 and n[1] > 20000, "Click Bind hoort elk punt gewicht te geven")
    yield from daarna()                             # stopt als de arm niet meegaat; eindigt met zwaaien
    yield from diepe_knie()
    yield from splitsproef()


# ====================================================================== opname ridder: KayKit Knight, houding en maat van M27

RIDDER = {"upperarm.l": 65.0, "upperleg.r": 40.0, "lowerleg.r": 80.0}


def haal_ridder():
    """Inladen zoals m27-bindmeting-2312/meting.py. Eerst meten waar de gewichten van de maker elk punt zetten, dan die gewichten eraf."""
    from mathutils import Matrix
    import numpy as np
    stand_uit = bpy.context.scene.objects
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    with hier():
        bpy.ops.import_scene.gltf(filepath=BLEND, bone_heuristic="TEMPERANCE")
    rig = max((o for o in stand_uit if o.type == "ARMATURE"), key=lambda a: len(a.data.bones))
    rig.animation_data_clear()
    meshes = [o for o in stand_uit if o.type == "MESH" and any(m.type == "ARMATURE" and m.object == rig for m in o.modifiers)]
    for o in [o for o in stand_uit if o is not rig and o not in meshes]:
        bpy.data.objects.remove(o)
    n = 0
    for o in meshes:
        o.data.attributes.new("m27_id", "INT", "POINT").data.foreach_set("value", np.arange(n, n + len(o.data.vertices), dtype=np.int32))
        n += len(o.data.vertices)
    HOEK.clear()
    F.clear()
    F.update(rig=rig, meshes=meshes, vervormt={b.name for b in rig.data.bones if b.use_deform}, aantal=n)
    rig.show_in_front, rig.data.display_type = True, os.environ.get("BOT", "OCTAHEDRAL")
    for pb in rig.pose.bones:
        pb.matrix_basis, pb.rotation_mode = Matrix(), "QUATERNION"
        if any(w in pb.name for w in ("IK", "control", "slot", "root")):
            if hasattr(pb, "hide"):
                pb.hide = True
            else:
                pb.bone.hide = True
    with hier():
        bpy.context.view_layer.update()
    k = {b.name: rig.matrix_world @ b.head_local for b in rig.data.bones}
    voor = k["toes.r"] - k["foot.r"]
    F["voor"] = Vector((voor.x, voor.y, 0)).normalized()
    F["rechts"] = F["voor"].cross(Vector((0, 0, 1)))
    F["az"] = math.degrees(math.atan2(F["voor"].x, -F["voor"].y))
    F["as"] = {}
    for b, kind, doel in (("upperarm.l", "lowerarm.l", Vector((0, 0, 1))), ("upperleg.r", "lowerleg.r", F["voor"]), ("lowerleg.r", "foot.r", -F["voor"])):
        m = (rig.matrix_world.to_3x3() @ rig.data.bones[b].matrix_local.to_3x3()).inverted()
        F["as"][b] = (m @ (k[kind] - k[b]).cross(doel)).normalized()
    F["P"] = plekken()
    zet(RIDDER)
    F["maker"] = plekken()
    nul()
    F["z0"], F["H"] = float(F["P"][:, 2].min()), float(np.ptp(F["P"][:, 2]))
    alles = np.concatenate([F["P"], F["maker"]])
    lo, hi = alles.min(axis=0), alles.max(axis=0)
    F["mid"] = Vector(((lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, 0))
    F["doos"] = [Vector((x, y, z)) for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])]
    F["plek"] = {o.name: o.matrix_world.copy() for o in meshes}
    los()
    log(f"ridder: {[o.name for o in meshes]}, {n} punten, hoogte {F['H']:.2f}, kijkt naar {tuple(round(v, 2) for v in F['voor'])}")


def plekken():
    """Waar elk punt nu staat, op het nummer dat het bij het inladen kreeg (blijft kloppen na splitsen)."""
    import numpy as np
    uit = np.zeros((F["aantal"], 3))
    with hier():
        bpy.context.view_layer.update()
        dg = bpy.context.evaluated_depsgraph_get()
    for o in F["meshes"]:
        e = o.evaluated_get(dg)
        c, nr = np.empty(len(e.data.vertices) * 3), np.empty(len(o.data.vertices), dtype=np.int32)
        e.data.vertices.foreach_get("co", c)
        o.data.attributes["m27_id"].data.foreach_get("value", nr)
        m = np.array(e.matrix_world)
        uit[nr] = c.reshape(-1, 3) @ m[:3, :3].T + m[:3, 3]
    return uit


def fout_pct():
    """Zelfde maat als maat.py: punten die meer dan 2% van de hoogte naast de plek van de maker staan, per 100 die horen te bewegen."""
    import numpy as np
    af, weg = (np.linalg.norm(a - F["maker"], axis=1) / F["H"] for a in (plekken(), F["P"]))
    return round(100 * float((af > 0.02).sum() / (weg > 0.02).sum()), 1)


def ridder_pose(naam, onder, boven, zin):
    """Beide keren dezelfde camera, dezelfde beweging en dezelfde tijd. Zonder botten: het gaat om de huid."""
    stand(True, False)
    gebied().spaces.active.overlay.show_outline_selected = False    # de oranje rand om 195 losse delen maakt fix 1 anders onnodig lelijk
    nul()
    zicht(F["doos"], 28, 0.84, 0.92)
    MUIS[:] = in_vak(0.84, 0.70)
    stuur("MOUSEMOVE")
    camera()
    yield 0.4
    scene(naam)
    yield from rust(0.3)
    yield from beweeg(RIDDER, 1.5)
    v = fout_pct()
    eis(naam + "_fout_pct", v, onder <= v <= boven, zin)
    yield from rust(1.0)
    yield from sleep(-VENSTER[1] * 0.14, 0, 1.4)
    yield from sleep(VENSTER[1] * 0.14, 0, 1.4)
    yield from rust(0.6)


def ridder_verloop():
    yield from open_scherm()
    haal_ridder()
    yield 1.0
    yield from paneel(False)
    stand(False, True)
    zicht(F["doos"], 14, 0.80, 0.92)
    MUIS[:] = in_vak(0.62, 0.40)
    yield 0.4
    yield from oefen_menu()
    yield 11.0
    kies([], F["rig"])
    scene("r_heel")
    yield from rust(0.3)
    yield from sleep(-VENSTER[1] * 0.10, 0, 1.0)
    yield from sleep(VENSTER[1] * 0.10, 0, 1.0)
    scene("r_kies", False)
    tt("A")
    yield 0.3
    zeker_gekozen([o.name for o in F["meshes"]] + [F["rig"].name], F["rig"].name, "toets A bij de ridder")
    yield from rust(0.5)
    neem(False)
    tt("P", ctrl=True)
    yield 0.45
    yield from menu_klik(INFO["menu"], "r", 1.2)
    if "ARMATURE_AUTO" not in laatste():
        raise RuntimeError(f"De klik in Ctrl+P deed iets anders: {laatste()}")
    n = som()
    eis("r_auto_leeg", n, 0.2 * n[1] < n[0] < 0.5 * n[1], "Automatic Weights liet in M27 1.147 van 3.716 punten leeg")
    yield from wacht_melding()
    scene("r_melding", False)
    yield from houd(4.0, *in_vak(0.62, 0.80))

    # fix 1, buiten beeld: dezelfde stap is eerder in de film te zien
    haal_ridder()
    with hier():
        kies(F["meshes"], F["meshes"][0])           # in Object Mode, zoals M27: een deel dat al heel is geeft dan geen fout
        bpy.ops.mesh.separate(type="LOOSE")
        F["meshes"] = [o for o in bpy.context.scene.objects if o.type == "MESH"]
        kies([F["rig"], *F["meshes"]], F["rig"])
        bpy.ops.object.parent_set(type="ARMATURE_AUTO")
    n = som()
    INFO["meting"]["r_delen"] = len(F["meshes"])
    eis("r_fix1_leeg", n, n[0] == 0, "na fix 1 hoort de melding weg te zijn en elk punt gewicht te hebben")
    yield from ridder_pose("r_fix1", 72.5, 73.5, "de tekst zegt 73 van de 100 punten verkeerd na fix 1")

    # Click Bind, met de echte knop
    stand(False, True)
    gebied().spaces.active.overlay.show_outline_selected = True
    haal_ridder()
    yield 0.4
    yield from binden()
    yield from paneel(False)
    yield from ridder_pose("r_cb", 0.0, 0.49, "de tekst zegt 0 van de 100 punten verkeerd na Click Bind")


# ====================================================================== starten

def verloop():
    if MODUS in ("bind", "ridder"):
        yield from (bind_verloop if MODUS == "bind" else ridder_verloop)()
        return
    yield from open_vast()
    bouw_lijf()
    yield 0.4
    yield from {"los": los_verloop, "naden": naden_verloop, "kopie": kopie_verloop}[MODUS]()


def einde(goed):
    INFO.update(klaar=goed, blender=bpy.app.version_string, click_bind=cb_versie() if MODUS in ("bind", "ridder") else None, menus=MENU)
    with open(os.path.join(ARG[3], "opname.json"), "w", encoding="utf-8") as f:
        json.dump(INFO, f, indent=1, default=str)
    log(f"{'KLAAR' if goed else 'MISLUKT'}: {MODUS}, {len(INFO['beelden'])} beelden, {len(INFO['beelden']) / BEELDEN:.1f} s, {len(INFO['nood'])} noodgrepen")
    bpy.context.window_manager.clipboard = KLADBLOK
    bpy.ops.wm.quit_blender()


if MODUS not in ("los", "naden", "kopie", "bind", "ridder") or "--enable-event-simulate" not in sys.argv:
    log("STOP: gebruik lang_bind.sh")
    os._exit(2)
os.makedirs(ARG[3], exist_ok=True)
if os.listdir(ARG[3]):
    log(f"STOP: {ARG[3]} is niet leeg")
    os._exit(2)
try:
    try:
        import ctypes
        ctypes.windll.user32.DisableProcessWindowsGhosting()
    except (AttributeError, OSError):
        pass
    if MODUS in ("bind", "ridder"):
        cb_aan()
    else:
        panelen()
    thema_bind()
except Exception:       # noqa: BLE001
    import traceback
    traceback.print_exc()
    os._exit(1)
KLADBLOK = bpy.context.window_manager.clipboard
GANG = verloop()
bpy.app.timers.register(tik, first_interval=2.0, persistent=True)
