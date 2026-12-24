"""Staat het voorbeeldfiguur na een klik op Load sample character echt in beeld, en ligt een klik op de knie dan op het figuur?
Opent Blender met een venster, dus even van muis en toetsenbord afblijven (ongeveer een minuut). Geen andere Blender open.
  python -X utf8 producten/blender-gewrichten/concept-0116-gratis/proef_beeld.py 5.3      daarna met 4.2
Uitvoer: dortus-uitgaven/e44-0116/beeld-<versie>-<zip>/ met drie schermbeelden en uitslag.json. Code 0: goed. 1: niet goed. 2 of 3: niet gestart.
  ... proef_beeld.py droog     toetst alleen het oordeel over het beeld, zonder Blender
Gemeten wordt de echte huid van het figuur, niet de hoeken van zijn kader: bij schuin kijken ligt een lege hoek onder de hand net buiten
beeld terwijl het figuur er helemaal op staat. De hele huid moet in het vrije deel staan (naast zijbalk, knoppen en kop) en minstens 30%
van de hoogte vullen. Elke run zet het beeld daarna drie keer expres verkeerd (te ver weg, ernaast, achter de zijbalk) en eist dat dat wordt betrapt.
De startkubus blijft gewoon staan. Bekijk de beelden ook zelf: a = na laden, b = na het gewricht, c = na een weigering."""
import hashlib
import json
import os
import subprocess
import sys
import zipfile

HIER = os.path.dirname(os.path.abspath(__file__))
STAP = [0]
MIN_PCT = 30


def vrij_deel(venster, randen):
    """(links, onder, rechts, boven) van het 3D-beeld dat niet onder een balk ligt, in beeldpunten van het venster.
    venster: (x, y, breedte, hoogte); randen: lijst (soort, x, y, breedte, hoogte) van de andere gebieden."""
    vx, vy, b, h = venster
    links, onder, rechts, boven = 0, 0, b, h
    for soort, x, y, rb, rh in randen:
        if rb <= 1 or rh <= 1:      # dicht
            continue
        if soort == "TOOLS":
            links = max(links, x + rb - vx)
        elif soort == "UI":
            rechts = min(rechts, x - vx)
        elif soort in ("HEADER", "TOOL_HEADER"):
            if y + rh / 2 > vy + h / 2:
                boven = min(boven, y - vy)
            else:
                onder = max(onder, y + rh - vy)
    return links, onder, rechts, boven


def oordeel(punten, vrij, hoogte):
    """(goed, hoogte in %, reden). punten: elk punt van de huid in beeldpunten, of None als het achter de kijker ligt."""
    if not punten or any(p is None for p in punten):
        return False, 0, "deels achter de kijker"
    xs, ys = [p[0] for p in punten], [p[1] for p in punten]
    pct = 100 * (max(ys) - min(ys)) / hoogte
    if min(xs) < vrij[0] or max(xs) > vrij[2] or min(ys) < vrij[1] or max(ys) > vrij[3]:
        return False, round(pct), "deels buiten beeld of achter een balk"
    return pct >= MIN_PCT, round(pct), "" if pct >= MIN_PCT else "te klein"


def droog():
    """Het oordeel op nagemaakte beelden, met de maten van het scherm van 5.3."""
    vrij = vrij_deel((2, 93, 1311, 773), [("UI", 973, 93, 340, 710), ("TOOLS", 2, 93, 62, 710), ("HEADER", 2, 834, 1311, 32), ("TOOL_HEADER", 2, 803, 1311, 31)])
    if vrij != (62, 0, 971, 710):
        return f"FOUT: vrij deel is {vrij}"

    def vlak(x, y, b, h):
        return [(x, y), (x + b, y), (x, y + h), (x + b, y + h)]
    for naam, punten, goed in (("zoals in 5.3", vlak(552, 159, 279, 471), True), ("29% hoog", vlak(552, 159, 100, 224), False), ("31% hoog", vlak(552, 159, 100, 240), True),
                               ("stipje", vlak(650, 380, 8, 14), False), ("onder uit beeld", vlak(552, -4, 279, 471), False), ("half achter de zijbalk", vlak(800, 159, 279, 471), False),
                               ("achter de knoppen links", vlak(30, 159, 279, 471), False), ("onder de kop", vlak(552, 300, 279, 471), False),
                               ("achter de kijker", vlak(552, 159, 279, 471) + [None], False)):
        uit = oordeel(punten, vrij, 773)
        if uit[0] != goed:
            return f"FOUT: {naam}: {uit}"
        print(f"goed  {naam}: {uit}")
    return ""


def binnen(kaart, uit):
    import traceback
    import bpy
    from bpy_extras import view3d_utils as vu
    from mathutils import Vector
    sys.path.insert(0, kaart)
    import click_joints
    click_joints.register()
    bpy.context.preferences.view.show_splash = False
    R = {"blender": bpy.app.version_string, "fout": []}

    def plek():
        venster = bpy.context.window_manager.windows[0]
        gebied = next(a for a in venster.screen.areas if a.type == "VIEW_3D")
        return venster, gebied, {r.type: r for r in gebied.regions}

    def knop(op):
        """Zoals een klik in de zijbalk: via invoke, met de zijbalk als plek."""
        venster, gebied, reg = plek()
        with bpy.context.temp_override(window=venster, area=gebied, region=reg["UI"]):
            try:
                return ",".join(op("INVOKE_DEFAULT"))
            except RuntimeError as e:
                return "ERROR " + str(e).strip()

    def beeld(naam):
        venster, gebied, reg = plek()
        with bpy.context.temp_override(window=venster, area=gebied, region=reg["WINDOW"]):
            bpy.ops.screen.screenshot(filepath=os.path.join(uit, naam + ".png"))

    def meet(f):
        """Oordeel over figuur f zoals het nu in beeld staat, plus het vrije deel en het kader van de huid in beeldpunten."""
        _, gebied, reg = plek()
        w, rv3d = reg["WINDOW"], gebied.spaces.active.region_3d
        punten = [vu.location_3d_to_region_2d(w, rv3d, f.matrix_world @ p.co) for p in f.data.vertices]
        vrij = vrij_deel((w.x, w.y, w.width, w.height), [(r.type, r.x, r.y, r.width, r.height) for r in gebied.regions if r.type != "WINDOW"])
        zie = [p for p in punten if p is not None]
        huid = [round(g(p[i] for p in zie)) for g in (min, max) for i in (0, 1)] if zie else []
        return (*oordeel(punten, vrij, w.height), vrij, huid)

    def tegenproef(f):
        """Zet het beeld expres verkeerd; elk verkeerd beeld moet worden afgekeurd. Daarna alles terug."""
        venster, gebied, reg = plek()
        rv3d = gebied.spaces.active.region_3d
        afstand, midden = rv3d.view_distance, rv3d.view_location.copy()
        opzij = rv3d.view_rotation @ Vector((1, 0, 0))
        uit_ = {}

        def zet(d, waar):
            rv3d.view_distance, rv3d.view_location = d, waar
            with bpy.context.temp_override(window=venster, area=gebied, region=reg["WINDOW"]):
                rv3d.update()
        for naam, d, schuif in (("te ver weg", 3 * afstand, 0), ("uit beeld", afstand, 2 * afstand), ("achter de zijbalk", afstand, -0.4 * afstand)):
            zet(d, midden + opzij * schuif)
            uit_[naam] = list(meet(f)[:3])
        zet(afstand, midden)
        return uit_

    def wijs(mm):
        """Shift + rechtsklik op de plek waar punt mm van het figuur in beeld staat: (geraakt object, plek)."""
        _, gebied, reg = plek()
        w, rv3d = reg["WINDOW"], gebied.spaces.active.region_3d
        xy = vu.location_3d_to_region_2d(w, rv3d, Vector(mm) * 0.001)
        if xy is None:
            return None, None, None
        raak, p, _, _, ob, _ = bpy.context.scene.ray_cast(bpy.context.view_layer.depsgraph, vu.region_2d_to_origin_3d(w, rv3d, xy),
                                                          vu.region_2d_to_vector_3d(w, rv3d, xy))
        return (ob.name if raak else None), p, [round(xy.x / w.width, 3), round(xy.y / w.height, 3)]

    def stap():
        _, gebied, reg = plek()
        STAP[0] += 1
        if STAP[0] == 1:
            gebied.spaces.active.show_region_ui = True
        elif STAP[0] == 2:
            try:      # tabblad kiezen kan pas nadat de zijbalk getekend is
                reg["UI"].active_panel_category = "Click Joints"
            except Exception as e:  # noqa: BLE001
                R["tabblad"] = str(e)
            R["voor"] = round(gebied.spaces.active.region_3d.view_distance, 3)
            R["laden"] = knop(bpy.ops.click_joints.voorbeeld)
        elif STAP[0] == 3:
            rv3d = gebied.spaces.active.region_3d
            R["na"] = round(rv3d.view_distance, 3)
            f = bpy.context.view_layer.objects.active
            goed, R["hoogte_pct"], R["beeldreden"], R["vrij"], R["huid"] = meet(f)
            R["in_beeld"] = goed
            if not goed:
                R["fout"].append(f"figuur niet goed in beeld: {R['beeldreden']} ({R['hoogte_pct']}%)")
            beeld("a-na-laden")
            R["tegenproef"] = tegenproef(f)
            if any(u[0] for u in R["tegenproef"].values()):
                R["fout"].append("de proef keurt een expres verkeerd beeld goed")
            if list(meet(f)) != [goed, R["hoogte_pct"], R["beeldreden"], R["vrij"], R["huid"]]:
                R["fout"].append("beeld staat na de tegenproef niet terug")
            R["knie"], p, R["knie_xy"] = wijs((11, 0, 26))
            if R["knie"] != "Sample character":
                R["fout"].append(f"een klik op de knie raakt {R['knie']}")
            else:
                bpy.context.scene.cursor.location = p
                paneel, getekend = click_joints.paneel, []
                echt = paneel.regels
                paneel.regels = lambda layout, context, tekst, icoon: (getekend.append(tekst), echt(layout, context, tekst, icoon))[1]
                R["plaats"] = knop(bpy.ops.click_joints.plaats)
                paneel.regels = echt
                R["werkt_getekend"] = any(x.startswith("Working.") for x in getekend)      # getekend terwijl de knop nog bezig was
                if not R["werkt_getekend"]:
                    R["fout"].append("geen teken van leven getekend voor het rekenen")
                R["delen"] = [o.name for o in bpy.data.objects if o.get("cj_deel")]
                if len(R["delen"]) != 2:
                    R["fout"].append("geen gewricht op de knie")
        elif STAP[0] == 4:
            beeld("b-na-gewricht")
            bpy.context.scene.cursor.location = (0, 0, 5)
            R["ernaast"] = knop(bpy.ops.click_joints.plaats)
            R["reden"] = str(list(bpy.context.scene.get("cj_melding", [])))
            if "is not on" not in R["reden"]:
                R["fout"].append("reden niet bewaard")
        else:
            beeld("c-na-weigering")
            klaar()
            return None
        return 1.5

    def klaar():
        with open(os.path.join(uit, "uitslag.json"), "w", encoding="utf-8") as h:
            json.dump(R, h, indent=1)
        print(json.dumps(R), flush=True)
        os._exit(1 if R["fout"] else 0)

    def veilig():
        try:
            return stap()
        except Exception:  # noqa: BLE001
            R["fout"].append(traceback.format_exc()[-900:])
            klaar()
    bpy.app.timers.register(veilig, first_interval=3)


def buiten():
    versie = (sys.argv[1:] or ["5.3"])[0]
    mis = droog()
    if mis or versie == "droog":
        print(mis or "GOED: het oordeel over het beeld klopt")
        return 1 if mis else 0
    vol = {"4.2": "4.2.23", "5.3": "5.3.0"}.get(versie)
    if vol is None:
        print("FOUT: kies 5.3 of 4.2")
        return 2
    thuis = os.path.expanduser("~").replace("\\", "/")
    blender, slot = f"{thuis}/tools/blender/blender-{vol}-windows-x64/blender.exe", f"{thuis}/dortus-lokaal/blender-slot"
    repo = HIER
    while not os.path.isdir(os.path.join(repo, "organisatie", "codex")):      # werkt ook vanuit de submap volgende
        repo = os.path.dirname(repo)
        if repo == os.path.dirname(repo):
            print("FOUT: de repo is niet gevonden")
            return 2
    with open(os.path.join(HIER, "click_joints-0.1.16.zip"), "rb") as f:
        merk = hashlib.sha256(f.read()).hexdigest()[:4]
    uit = os.path.join(os.path.dirname(repo), "dortus-uitgaven", "e44-0116", f"beeld-{versie}-{merk}")
    if "blender.exe" in subprocess.run(["tasklist", "/fi", "imagename eq blender.exe"], capture_output=True, text=True).stdout.lower():
        print("FOUT: er draait al een Blender, wacht tot die klaar is")
        return 3
    try:
        os.mkdir(slot)
    except FileExistsError:
        print(f"FOUT: Blender-slot is bezet: {slot}")
        return 3
    try:
        kaart = os.path.join(uit, "bron")
        with zipfile.ZipFile(os.path.join(HIER, "click_joints-0.1.16.zip")) as z:
            z.extractall(os.path.join(kaart, "click_joints"))
        env = {k: w for k, w in os.environ.items() if not k.startswith("BLENDER_")}
        env.update(BLENDER_USER_RESOURCES=os.path.join(uit, "profiel"), PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
        os.makedirs(env["BLENDER_USER_RESOURCES"], exist_ok=True)
        code = subprocess.run([blender, "--factory-startup", "--window-geometry", "0", "0", "1600", "900", "--python", os.path.abspath(__file__), "--", kaart, uit],
                              env=env, timeout=300).returncode
    except subprocess.TimeoutExpired:
        print("FOUT: na 5 minuten gestopt")
        return 1
    finally:
        os.rmdir(slot)
    print("GOED" if code == 0 else "NIET GOED", "zie", uit)
    return 1 if code else 0


if __name__ == "__main__":
    if "--" in sys.argv:
        binnen(*sys.argv[sys.argv.index("--") + 1:][:2])
    else:
        sys.exit(buiten())
