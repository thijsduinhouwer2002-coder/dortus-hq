"""Winkelbeeld F3: echte opname van de GRATIS Click Joints 0.1.14. Shift + rechtsklik op de bovenarm, klik op Place joint, de kogel is te zien,
klik op Exploded view, en de arm beweegt met de schuif Bend. Muis, thema, schermafdruk en montage komen uit opname_blender.py (beeld 6).

EIGEN PROFIEL (bl_free): Pro en gratis hebben hetzelfde id en overschrijven elkaar. Stappen (opdrachten in het verslag van N2):
  1. bouw     blender -b --factory-startup --python-exit-code 1 --python opname_gratis.py -- bouw <gratis.zip> <robot-f3.blend>
              dezelfde robot, zonder rig; zoekt een plek op de huid waar de gratis versie netjes de hele rechterarm losmaakt en bewaart die plek
  2. opname   blender --factory-startup --window-fullscreen --enable-event-simulate --python opname_gratis.py -- <paneel|proef|vol> <gratis.zip> <robot-f3.blend> <ruwmap>
  3. monteer  python opname_gratis.py monteer <ruwmap> <renders/F3>
Omgeving: KLEUR=RANDOM (elk deel een eigen kleur) of MATERIAL (robotkleuren met rood #EF4B45; dan is de groene passingkleur van de add-on te zien),
BOGEN=1 toont de gradenboog, UI, VENSTER en KNIP zoals in opname_blender.py.

Eerlijk over de camera: na een klik op een hangende arm noemt de add-on de arm deel A en de romp deel B, en alleen deel B beweegt met Exploded view en
Bend. In beeld loopt de camera daarom met de romp mee, zodat je de arm ziet bewegen. De stand van de delen ten opzichte van elkaar is echt."""
import os, sys
os.environ.setdefault("KLEUR", "RANDOM"); os.environ.setdefault("BOGEN", "0")
_BRON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "opname_blender.py")
_S = open(_BRON, encoding="utf-8").read(); _KNIP = "# ---------- het verloop"
assert _S.count(_KNIP) == 1, "opname_blender.py is veranderd: kop 'het verloop' niet gevonden"
exec(compile(_S[:_S.index(_KNIP)], _BRON, "exec"), globals())      # 'monteer' wordt hierin al afgehandeld

import importlib                                                     # noqa: E402
import tomllib                                                       # noqa: E402
from mathutils import Matrix                                         # noqa: E402
VERSIE, ROOD, AZ = "0.1.14", "#EF4B45", 20.0
KIJK = Euler((math.radians(87.2), 0, math.radians(AZ))).to_matrix() @ Vector((0, 0, -1))   # kijkrichting tijdens de klik, zelfde als kijk()


def manifest():
    pad = os.path.join(bpy.utils.user_resource("EXTENSIONS"), "user_default", "click_joints", "blender_manifest.toml")
    if not os.path.exists(pad):
        return None
    with open(pad, "rb") as f:
        m = tomllib.load(f)
    return m["version"], m["name"]


def gratis_aan():
    if not os.environ.get("BLENDER_USER_RESOURCES"):
        raise RuntimeError("zet BLENDER_USER_RESOURCES op de map bl_free, anders overschrijft dit Pro")
    if manifest() not in (None, (VERSIE, "Click Joints")):
        raise RuntimeError(f"in dit profiel staat {manifest()}: kies de map bl_free")
    if manifest():
        bpy.ops.preferences.addon_enable(module="bl_ext.user_default.click_joints")
    else:
        bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
    knoppen = dir(bpy.ops.click_joints)
    if manifest() != (VERSIE, "Click Joints") or "plaats" not in knoppen or "figuur_uit_rig" in knoppen:
        raise RuntimeError(f"niet de gratis {VERSIE}: {manifest()}")
    log(f"gratis versie {VERSIE} actief")


# ---------------------------------------------------------------------- stap 1: robot en een goede plek om te klikken

def bouw_f3():
    import bmesh
    from mathutils.bvhtree import BVHTree
    gratis_aan()
    sys.path.insert(0, STUDIO)
    import figuur_robot as R
    rig, fig, p = R.laad_robot(220.0)
    for m in list(fig.modifiers):
        fig.modifiers.remove(m)
    fig.parent = None
    bpy.data.objects.remove(rig)                    # Place joint heeft geen rig nodig; de robot staat in rust, dus de vorm blijft gelijk
    fig.name = fig.data.name = "Robot"
    rood = bpy.data.materials["toy_oranje"]
    rgb = tuple(v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in hexk(ROOD))
    rood.diffuse_color = (*rgb, 1)
    sc = bpy.context.scene
    inst = sc.click_joints
    inst.soort, inst.speling_mm, inst.as_bron, inst.uit_elkaar, inst.kogel_auto = "KOGEL", 0.2, "KIJK", False, True
    sch, as_ = p["r-shoulder"], (p["r-elbow"] - p["r-shoulder"]).normalized()
    bpy.context.view_layer.update()
    bvh = BVHTree.FromObject(fig, bpy.context.evaluated_depsgraph_get())

    def meet(o):
        b = bmesh.new()
        b.from_mesh(o.data)
        vol, over, n = abs(b.calc_volume(signed=True)), set(b.verts), 0
        while over:
            n += 1
            rij = [over.pop()]
            while rij:
                for e in rij.pop().link_edges:
                    for v in e.verts:
                        if v in over:
                            over.discard(v)
                            rij.append(v)
        b.free()
        z = [v.co.z for v in o.data.vertices]
        return vol, n, min(z), max(z), max(v.co.x for v in o.data.vertices)

    heel, beste = meet(fig)[0], None
    for mm in (17.5, 16.5, 18.5, 15.5, 19.5, 14.5, 21.0, 23.0):     # zo ver onder de schouder; de kogel komt een stukje hoger uit
        q = sch + as_ * mm
        raak = bvh.ray_cast(q - KIJK * 400, KIJK)[0]
        if raak is None or (raak - q).length > 14:
            log(f"plek {mm}: de arm zit hier niet vooraan")
            continue
        voor = {o.name for o in bpy.data.objects}
        for o in bpy.context.view_layer.objects:
            if o is not None:
                o.select_set(False)
        fig.select_set(True)
        bpy.context.view_layer.objects.active = fig
        sc.cursor.location = raak
        fout = ""
        try:
            uitslag = bpy.ops.click_joints.plaats(kijk_richting=KIJK)
        except RuntimeError as e:
            uitslag, fout = None, str(e).strip()[:160]
        ab = {o["cj_deel"]: o for o in bpy.data.objects if o.name not in voor and o.get("cj_deel") in ("A", "B")}
        g = {"mm": mm, "plek": [round(c, 3) for c in raak]}
        if len(ab) == 2:
            ms = {k: meet(o) for k, o in ab.items()}
            arm = min(ms, key=lambda k: ms[k][3])               # het deel zonder hoofd
            romp = "B" if arm == "A" else "A"
            a = ab[arm]
            g.update(arm=arm, passing=a["cj_passing"], kogel_mm=round(2 * a["cj_kogel_r"], 1), bereik=[round(x, 1) for x in a.get("cj_buig_graden", [])],
                     kogel_onder_schouder=round((Vector(a["cj_centrum"]) - sch).dot(as_), 1), duur_s=a.get("cj_duur_s"))
            goed = (ms[arm][1] == ms[romp][1] == 1 and ms[arm][2] < p["r-hand"].z and ms[arm][3] < p["neck"].z and ms[arm][4] < 0
                    and ms[romp][3] > p["head"].z and ms[romp][2] < 3 and 0.97 < (ms["A"][0] + ms["B"][0]) / heel < 1.01)
            if not goed:
                g["fout"] = "niet precies de hele rechterarm"
        else:
            g["fout"] = fout or f"geen twee delen ({uitslag})"
        log(f"plek {mm}: {json.dumps(g)}")
        for o in [o for o in bpy.data.objects if o.name not in voor]:
            bpy.data.objects.remove(o, do_unlink=True)
        fig.hide_set(False)
        if "fout" in g:
            continue
        punt = (g["passing"] == "groen", min(g["bereik"] or [0]) >= 12, 6 <= g["kogel_onder_schouder"] <= 13, g["kogel_mm"])
        if beste is None or punt > beste[0]:
            beste = (punt, g)
        if all(punt[:3]):
            break
    if beste is None:
        raise RuntimeError("geen plek gevonden waar de gratis versie precies de rechterarm losmaakt")
    if not all(beste[0][:3]):
        log("LET OP: geen plek haalt alles (groen, 12 graden, kogel boven het witte pantser); dit is de beste")
    sc["f3"] = json.dumps(beste[1])
    sc.cursor.location = (0, 0, 0)
    inst.uit_elkaar = True                          # zoals de gratis versie zelf begint: de kogel is meteen te zien
    fig.select_set(True)
    bpy.context.view_layer.objects.active = fig
    bpy.ops.wm.save_as_mainfile(filepath=BLEND, compress=True)
    log(f"KLAAR: {BLEND}, nog heel, plek {json.dumps(beste[1])}")


# ---------------------------------------------------------------------- camera die met de romp meeloopt

ROMP = [None]


def kijk(az, afstand, doel):                        # vervangt kijk() uit opname_blender.py; zonder snede is het precies hetzelfde
    bpy.context.view_layer.update()
    d = ROMP[0].matrix_world.copy() if ROMP[0] else Matrix.Identity(4)
    r3 = gebied().spaces.active.region_3d
    r3.view_perspective = "PERSP"
    r3.view_rotation = d.to_quaternion() @ Euler((math.radians(87.2), 0, math.radians(az))).to_quaternion()
    r3.view_distance, r3.view_location = afstand, d @ doel
    r3.update()
    return r3


# ---------- paneel: vooraf buiten beeld zoeken, in beeld echt scrollen

SCR = [0]


def wiel(n):
    for _ in range(abs(n)):
        stuur("WHEELDOWNMOUSE" if n > 0 else "WHEELUPMOUSE", "PRESS")
        yield 0.04


def scout(woord):
    """Zoekt een knop buiten beeld en zet paneel en muis daarna terug. Geeft (x, y, aantal klikken met het wiel vanaf boven)."""
    hier, ui = list(MUIS), regio("UI")
    yield from wijs(ui.x + ui.width * 0.42, VENSTER[1] / 2)
    yield from wiel(-60)
    yield 0.4
    v = yield from zoek(woord, scrol=7)
    if not v:
        raise RuntimeError(f"Knop {woord} niet gevonden in het paneel")
    yield from wiel(-60)
    yield from wiel(SCR[0])
    yield 0.4
    yield from wijs(*hier)
    log(f"{woord}: {v[0]:.0f}, {v[1]:.0f}, {v[2] * 4} klikken naar beneden")
    return v[0], v[1], v[2] * 4


def naar_knop(v, woord, n=10):
    """In beeld: muis naar het paneel, scrollen als het moet, naar de knop. Controleert dat de knop er echt onder zit."""
    if v[2] != SCR[0]:
        yield from loop(max(4, n // 2), naar=(v[0], VENSTER[1] * 0.55))
        stap = 1 if v[2] > SCR[0] else -1
        for k in range(abs(v[2] - SCR[0])):
            yield from wiel(stap)
            if k % 2:
                yield from loop(1)
        SCR[0] = v[2]
        yield 0.3
    yield from loop(n, naar=v[:2])
    if woord not in onder_muis():
        raise RuntimeError(f"De muis staat niet op {woord}")


def verloop_f3():
    sc, w = bpy.context.scene, venster()
    for _ in range(6):
        if (w.width, w.height) == VENSTER:
            break
        yield 0.7
    if (w.width, w.height) != VENSTER:
        raise RuntimeError(f"Venster {w.width}x{w.height} in plaats van {VENSTER}. Start met --window-fullscreen, of zet VENSTER=BxH")
    with bpy.context.temp_override(window=w, area=gebied(), region=regio()):
        bpy.ops.screen.screen_full_area(use_hide_panels=True)
    yield 0.6
    weergave()
    probeer(gebied().spaces.active.overlay, "show_cursor", True)    # de gekozen plek moet te zien zijn
    probeer(bpy.context.preferences.inputs, "use_mouse_continuous", False)
    yield 0.8
    yield from tabblad()
    yield 0.6
    inst = sc.click_joints
    inst.toon_bereik = os.environ["BOGEN"] == "1"
    fig, plek = sc.objects["Robot"], json.loads(sc["f3"])
    INFO["plek"] = plek
    punt = Vector(plek["plek"])
    sc.cursor.location = (0, -5000, 0)              # nog geen plek gekozen: cursor achter de camera
    begin = list(MUIS)
    knop = yield from scout("click_joints.plaats")
    afstand, doel = pas(hoeken(), AZ, breedte=0.84)
    camera(AZ, afstand, doel)
    MUIS[0], MUIS[1] = begin
    yield 0.4

    rw = regio()
    q = location_3d_to_region_2d(rw, gebied().spaces.active.region_3d, punt)
    klikpunt = (rw.x + q.x, VENSTER[1] - 1 - (rw.y + q.y))
    INFO["klikpunt"], INFO["knop"] = [round(c) for c in klikpunt], [round(c) for c in knop[:2]]
    deel("begin")
    yield from loop(8)
    yield from loop(12, naar=klikpunt)
    yield from loop(2)
    if MODUS == "paneel":
        INFO["delen"]["stil"] = len(INFO["beelden"]) - 1
        return
    deel("plek")
    x, y = int(round(MUIS[0])), int(round(VENSTER[1] - 1 - MUIS[1]))
    for waarde in ("PRESS", "RELEASE"):             # echte Shift + rechtsklik, zoals het paneel zelf uitlegt
        w.event_simulate(type="RIGHTMOUSE", value=waarde, x=x, y=y, shift=True)
        yield 0.15
    mis = (sc.cursor.location - punt).length
    log(f"cursor {mis:.2f} mm van de geteste plek")
    if mis > 1.5:
        raise RuntimeError("De klik zette de cursor niet op de bovenarm")
    INFO["cursor_mis_mm"] = round(mis, 2)
    yield from loop(6)
    yield from naar_knop(knop, "click_joints.plaats")
    yield from loop(2)
    deel("klik")
    yield from klik()
    t0 = time.time()
    for _ in range(1200):                           # Blender rekent; de eerste yield komt pas terug als de knop klaar is
        yield 0.25
        if any(o.get("cj_deel") for o in sc.objects):
            break
    INFO["rekentijd_s"] = round(time.time() - t0, 1)
    ab = [o for o in delen() if o.get("cj_deel") in ("A", "B")]
    if len(ab) != 2:
        raise RuntimeError(f"Place joint gaf {len(ab)} delen")
    romp = max(ab, key=lambda o: max(c[2] for c in o.bound_box))
    arm = next(o for o in ab if o is not romp)
    ROMP[0] = romp
    INFO.update(onderdelen=sorted(o.name for o in ab), passing=arm["cj_passing"], kogel_mm=round(2 * arm["cj_kogel_r"], 1), arm_is_deel=arm["cj_deel"],
                camera="loopt mee met de romp")
    log(f"Place joint klaar na {INFO['rekentijd_s']} s: {INFO['onderdelen']}, {arm['cj_passing']}, kogel {INFO['kogel_mm']} mm, arm is deel {arm['cj_deel']}")
    probeer(gebied().spaces.active.overlay, "show_cursor", False)
    # richting van de schuif Bend: de arm van het lijf af. Buiten beeld gekozen, het is de rij knoppen onder Direction.
    rich = importlib.import_module("bl_ext.user_default.click_joints.uit_elkaar").richtingen(Vector(arm["cj_as"]).normalized())
    # Deel A ligt aan de min-kant van de as en deel B aan de plus-kant; gezien vanaf de romp zwaait de arm in beide gevallen naar `rich`.
    k = max(range(8), key=lambda i: rich[i].dot(Vector((-1, 0, 0))))
    inst.pose_richting = str(k)
    top = math.floor(min(min(arm["cj_buig_graden"]), arm["cj_hoek"])) - 1       # nooit voorbij het gemeten bereik
    INFO["buig_tot"] = top
    if top < 5:
        raise RuntimeError(f"Het gewricht buigt maar {top} graden")
    camera()
    uit = yield from scout("uit_elkaar")
    schuif = yield from scout("pose_graden")
    camera()
    yield 0.4

    deel("resultaat")
    yield from loop(14)                             # Exploded view staat aan, zoals standaard: kogel in beeld
    INFO["delen"]["stil"] = len(INFO["beelden"]) - 1
    yield from naar_knop(uit, "uit_elkaar", 6)
    deel("dicht")
    yield from klik(2)
    yield 0.5
    if inst.uit_elkaar:
        raise RuntimeError("De klik zette Exploded view niet uit")
    yield from loop(5)
    yield from naar_knop(schuif, "pose_graden", 8)
    deel("buigen")
    vb = regio("UI").width * 0.6                    # voorzichtige schatting van de breedte van de schuif; daarna sturen op de echte waarde
    x0 = MUIS[0]
    stuur("LEFTMOUSE", "PRESS")
    yield 0.06
    sleept = True
    for van, naar, n in ((0, top, 14), (top, 2, 12), (2, top, 12)):
        for i in range(n):
            wil = van + (naar - van) * ease((i + 1) / n)
            if sleept:
                for _ in range(3):
                    MUIS[0] += max(-60, min(60, (wil - inst.pose_graden) / 45 * vb))
                    stuur("MOUSEMOVE")
                    yield 0.03
                    if abs(wil - inst.pose_graden) < 0.6:
                        break
                if i == 5 and van == 0 and inst.pose_graden < 0.5:      # slepen werkt hier niet: zelfde instelling, door het script gezet
                    log("slepen aan Bend doet niets; de waarde wordt door het script gezet")
                    stuur("ESC", "PRESS")
                    yield 0.1
                    sleept = False
            if not sleept:
                inst.pose_graden = wil
                MUIS[0] = x0 + wil / 45 * vb
            if inst.pose_graden > top + 1.5:
                raise RuntimeError(f"Bend ging te ver: {inst.pose_graden:.1f} van {top}")
            camera()
            beeld()
            yield 0.01
    if sleept:
        stuur("LEFTMOUSE", "RELEASE")
        yield 0.1
    INFO["bend"] = "schuif echt gesleept" if sleept else "waarde door het script gezet"
    log(f"Bend: {INFO['bend']}, eindstand {inst.pose_graden:.1f} graden")
    yield from loop(6)


def einde(goed):
    INFO["klaar"], INFO["blender"], INFO["click_joints"] = goed, bpy.app.version_string, manifest()
    with open(os.path.join(ARG[3], "opname.json"), "w", encoding="utf-8") as f:
        json.dump(INFO, f, indent=1)
    log(f"{'KLAAR' if goed else 'MISLUKT'}: {len(INFO['beelden'])} beelden in {ARG[3]}")
    bpy.context.window_manager.clipboard = KLADBLOK
    bpy.ops.wm.quit_blender()


def tik():
    try:
        return next(GANG)
    except StopIteration:
        einde(True)
    except Exception:       # noqa: BLE001
        import traceback
        traceback.print_exc()
        einde(False)
    return None


if MODUS == "bouw":
    bouw_f3()
elif MODUS in ("paneel", "proef", "vol"):
    os.makedirs(ARG[3], exist_ok=True)
    if any(f.endswith(".png") for f in os.listdir(ARG[3])):
        log(f"STOP: {ARG[3]} bevat al beelden, kies een lege map")
        os._exit(2)
    if "--enable-event-simulate" not in sys.argv:
        log("STOP: start Blender met --enable-event-simulate")
        os._exit(2)
    try:
        import ctypes
        ctypes.windll.user32.DisableProcessWindowsGhosting()
    except (AttributeError, OSError):
        pass
    try:
        gratis_aan()
        bpy.ops.wm.open_mainfile(filepath=BLEND, load_ui=False)
        if "f3" not in bpy.context.scene:
            raise RuntimeError("geen geteste plek in dit bestand: draai eerst stap bouw")
        thema()
    except Exception:       # noqa: BLE001
        import traceback
        traceback.print_exc()
        os._exit(1)
    KLADBLOK = bpy.context.window_manager.clipboard
    GANG = verloop_f3()
    bpy.app.timers.register(tik, first_interval=2.0, persistent=True)
else:
    log(f"onbekende stap {MODUS}")
    os._exit(2)
