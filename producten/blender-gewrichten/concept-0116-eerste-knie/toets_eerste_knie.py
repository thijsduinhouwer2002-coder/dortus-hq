"""Lukt het eerste gewricht met twee klikken: Load sample character en dan Place joint, zonder de 3D-cursor te zetten?
Draait in een echt Blender-venster met de fabrieksinstellingen (startkubus aanwezig). Vanuit deze map:
  python3 toets_eerste_knie.py <blender> <map met de add-on> <uitvoermap> [goed|fout]
Op Linux zonder scherm: zet er xvfb-run -a voor. Code 0: zoals verwacht. "fout" is voor een oudere versie, die hoort te weigeren.
Dit klikt de knoppen via hun opdracht (INVOKE_DEFAULT), niet met een echte muis."""
import json
import os
import shutil
import subprocess
import sys


def buiten():
    blender, bron, uit = (os.path.abspath(p) for p in sys.argv[1:4])
    verwacht = sys.argv[4] if len(sys.argv) > 4 else "goed"
    thuis = os.path.join(uit, "profiel")
    shutil.rmtree(thuis, ignore_errors=True)
    shutil.copytree(bron, os.path.join(thuis, "extensions", "user_default", "click_joints"))
    env = dict(os.environ, BLENDER_USER_RESOURCES=thuis, KNIE_UIT=uit, PYTHONDONTWRITEBYTECODE="1")
    r = subprocess.run([blender, "--factory-startup", "--window-geometry", "0", "0", "1400", "900", "--python", os.path.abspath(__file__)],
                       env=env, capture_output=True, text=True, timeout=300)
    pad = os.path.join(uit, "uitslag.json")
    if not os.path.exists(pad):
        sys.exit("FOUT: geen uitslag\n" + (r.stdout + r.stderr)[-3000:])
    u = json.load(open(pad, encoding="utf-8"))
    print(json.dumps(u, indent=1))
    eerste = u.get("eerste_klik", {})
    if verwacht == "fout":
        ok = eerste.get("delen") == 0
    else:
        ok = "fout" not in u and all(u["eisen"].values())
    print("GOED" if ok else "NIET GOED")
    sys.exit(0 if ok else 1)


def binnen():
    import time
    from math import radians

    import bpy
    from mathutils import Euler, Matrix
    uit, u = os.environ["KNIE_UIT"], {"blender": bpy.app.version_string}
    if os.path.exists(os.path.join(uit, "uitslag.json")):
        os.remove(os.path.join(uit, "uitslag.json"))

    def gebied():
        w = bpy.context.window_manager.windows[0]
        a = next(a for a in w.screen.areas if a.type == "VIEW_3D")
        return w, a, next(r for r in a.regions if r.type == "UI")

    def klik(naam):
        w, a, r = gebied()
        t = time.time()
        with bpy.context.temp_override(window=w, area=a, region=r):
            try:
                antwoord = ",".join(getattr(bpy.ops.click_joints, naam)("INVOKE_DEFAULT"))
            except RuntimeError as e:
                antwoord = "ERROR " + str(e).strip()[:200]
        sc = bpy.context.scene
        delen = [o for o in sc.objects if o.get("cj_deel")]
        ob = bpy.context.view_layer.objects.active
        return {"antwoord": antwoord, "s": round(time.time() - t, 1), "delen": len(delen), "passing": ob.get("cj_passing") if ob else None,
                "melding": list(sc.get("cj_melding") or [])[:1]}

    def foto(naam):
        w, a, r = gebied()
        a.spaces.active.show_region_ui = True
        with bpy.context.temp_override(window=w, area=a, region=r):
            if bpy.app.version >= (5, 0):  # in 4.2 loopt Blender hier vast op zelf laten tekenen, ook zonder deze wijziging
                bpy.ops.wm.redraw_timer(type="DRAW_WIN_SWAP", iterations=3)
            bpy.ops.screen.screenshot(filepath=os.path.join(uit, naam))

    def wis(*objecten):
        """Weghalen zonder resten: Blender 4.2 loopt anders vast bij de volgende knop."""
        lagen = bpy.context.view_layer
        lagen.objects.active = None
        for o in objecten:
            bpy.data.objects.remove(o)
        lagen.update()

    def stappen():
        sc = bpy.context.scene
        w, a, r = gebied()
        a.spaces.active.show_region_ui = True
        yield
        try:
            gebied()[2].active_panel_category = "Click Joints"
        except (AttributeError, TypeError):
            pass
        yield
        # twee keer laden: het tweede figuur moet op dezelfde plek staan als het eerste
        begin = sc.cursor.location.copy()
        klik("voorbeeld")
        een = bpy.context.view_layer.objects.active
        klik("voorbeeld")
        twee = bpy.context.view_layer.objects.active
        u["tweede_op_zelfde_plek"] = een is not twee and (een.location - twee.location).length < 1e-6
        wis(een, twee)
        # weg met het figuur, cursor blijft op de knie (zo laat Ctrl + Z het ook achter): toch weer op de oude plek
        klik("voorbeeld")
        wis(bpy.context.view_layer.objects.active)
        klik("voorbeeld")
        drie = bpy.context.view_layer.objects.active
        u["na_wissen_op_begin"] = (drie.location - begin).length < 1e-6
        # Edit Mode en een uitgezet voorbeeld mogen het paneel en de knop niet breken
        import importlib
        vb = importlib.import_module("bl_ext.user_default.click_joints.voorbeeld")
        if hasattr(vb, "cursor_op_knie"):
            bpy.ops.object.mode_set(mode="EDIT")
            u["edit_mode"] = vb.cursor_op_knie(sc, drie) is False
            bpy.ops.object.mode_set(mode="OBJECT")
            drie.hide_viewport = True
            bpy.context.view_layer.update()
            u["uitgezet"] = klik("voorbeeld")["antwoord"] == "FINISHED" and bpy.context.view_layer.objects.active is not drie
            # figuur een kwartslag gedraaid om de cursor
            vier = bpy.context.view_layer.objects.active
            m = Matrix.Translation(sc.cursor.location) @ Matrix.Rotation(radians(90), 4, "Z") @ Matrix.Translation(-sc.cursor.location)
            vier.matrix_world = m @ vier.matrix_world
            bpy.context.view_layer.update()
            u["figuur_gedraaid"] = klik("plaats")["passing"] == "groen"
        wis(*[o for o in sc.objects if o.type == "MESH" and o.name != "Cube"])
        sc.cursor.location = begin
        yield
        u["laden"] = klik("voorbeeld")
        ob = bpy.context.view_layer.objects.active
        u["figuur_op_begin"] = (ob.location - begin).length < 1e-6
        yield
        foto("a-na-laden.png")
        u["eerste_klik"] = klik("plaats")
        yield
        foto("b-na-eerste-klik.png")
        # export in een tijdelijke map
        sc.click_joints.exportmap = os.path.join(uit, "export") + os.sep
        shutil.rmtree(os.path.join(uit, "export"), ignore_errors=True)
        u["export"] = klik("exporteer")["antwoord"]
        u["stl"] = sorted(os.listdir(os.path.join(uit, "export"))) if os.path.isdir(os.path.join(uit, "export")) else []
        e = u["eerste_klik"]
        # opnieuw, met het beeld gedraaid tussen laden en klikken: van voren, opzij, boven, achter en schuin
        u["gedraaid"] = {}
        for x, z in ((90, 0), (90, 90), (0, 0), (63, 180), (63, -130), (20, 45), (100, 10)):
            wis(*[o for o in sc.objects if o.type == "MESH" and o.name != "Cube"])
            sc.cursor.location = begin
            klik("voorbeeld")
            gebied()[1].spaces.active.region_3d.view_rotation = Euler((radians(x), 0, radians(z))).to_quaternion()
            k = klik("plaats")
            u["gedraaid"][f"{x},{z}"] = [k["delen"], k["passing"]]
            yield
        # andere eenheid en een cursor die al ergens stond: figuur daar, eerste klik goed
        u["elders"] = {}
        for schaal, plek in ((1.0, (0.3, -0.2, 0.1)), (0.001, (0, 0, 0)), (0.001, (300, -200, 100)), (0.01, (0, 0, 0))):
            wis(*[o for o in sc.objects if o.type == "MESH" and o.name != "Cube"])
            sc.unit_settings.scale_length = schaal
            sc.cursor.location = plek
            klik("voorbeeld")
            k = klik("plaats")
            u["elders"][f"{schaal} {plek}"] = [k["delen"], k["passing"]]
            yield
        u["eisen"] = {"eerste klik snijdt": e["delen"] == 2, "groen": e["passing"] == "groen", "na wissen op de oude plek": u["na_wissen_op_begin"],
                      "Edit Mode": u.get("edit_mode"), "uitgezet voorbeeld": u.get("uitgezet"), "gedraaid figuur": u.get("figuur_gedraaid"), "twee stl": len(u["stl"]) == 2,
                      "tweede figuur op zelfde plek": u["tweede_op_zelfde_plek"], "figuur op de cursor": u["figuur_op_begin"],
                      "ook na draaien van het beeld": all(v == [2, "groen"] for v in u["gedraaid"].values()),
                      "andere eenheid en plek": all(v == [2, "groen"] for v in u["elders"].values())}

    gang = stappen()

    def tik():
        try:
            next(gang)
            return 0.5
        except StopIteration:
            pass
        except Exception as e:  # noqa: BLE001
            u["fout"] = repr(e)
        json.dump(u, open(os.path.join(uit, "uitslag.json"), "w", encoding="utf-8"), indent=1)
        sys.stdout.flush()
        os._exit(0)

    import addon_utils
    addon_utils.enable("bl_ext.user_default.click_joints", default_set=True)
    bpy.app.timers.register(tik, first_interval=1.0)


if "bpy" in sys.modules:
    binnen()
else:
    buiten()
