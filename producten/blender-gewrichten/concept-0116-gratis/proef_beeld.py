"""Staat het voorbeeldfiguur na een klik op Load sample character echt in beeld, en ligt een klik op de knie dan op het figuur?
Opent Blender met een venster, dus even van muis en toetsenbord afblijven (ongeveer een minuut). Geen andere Blender open.
  python -X utf8 producten/blender-gewrichten/concept-0116-gratis/proef_beeld.py 5.3      daarna met 4.2
Uitvoer: dortus-uitgaven/e44-0116/beeld-<versie>/ met drie schermbeelden en uitslag.json. Code 0: goed. 1: niet goed. 2 of 3: niet gestart.
De startkubus blijft gewoon staan. Bekijk de beelden ook zelf: a = na laden, b = na het gewricht, c = na een weigering."""
import json
import os
import subprocess
import sys
import zipfile

HIER = os.path.dirname(os.path.abspath(__file__))
STAP = [0]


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
            w, rv3d = reg["WINDOW"], gebied.spaces.active.region_3d
            R["na"] = round(rv3d.view_distance, 3)
            f = bpy.context.view_layer.objects.active
            hoeken = [vu.location_3d_to_region_2d(w, rv3d, f.matrix_world @ Vector(h)) for h in f.bound_box]
            R["in_beeld"] = all(h is not None and 0 <= h.x <= w.width and 0 <= h.y <= w.height for h in hoeken)
            if R["in_beeld"]:
                R["hoogte_pct"] = round(100 * (max(h.y for h in hoeken) - min(h.y for h in hoeken)) / w.height)
            if not R["in_beeld"] or R["hoogte_pct"] < 30:
                R["fout"].append("figuur niet of te klein in beeld")
            beeld("a-na-laden")
            R["knie"], p, R["knie_xy"] = wijs((11, 0, 26))
            if R["knie"] != "Sample character":
                R["fout"].append(f"een klik op de knie raakt {R['knie']}")
            else:
                bpy.context.scene.cursor.location = p
                R["plaats"] = knop(bpy.ops.click_joints.plaats)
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
    vol = {"4.2": "4.2.23", "5.3": "5.3.0"}.get(versie)
    if vol is None:
        print("FOUT: kies 5.3 of 4.2")
        return 2
    thuis = os.path.expanduser("~").replace("\\", "/")
    blender, slot = f"{thuis}/tools/blender/blender-{vol}-windows-x64/blender.exe", f"{thuis}/dortus-lokaal/blender-slot"
    uit = os.path.abspath(os.path.join(HIER, "..", "..", "..", "..", "dortus-uitgaven", "e44-0116", "beeld-" + versie))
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
