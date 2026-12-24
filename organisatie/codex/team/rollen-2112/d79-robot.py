"""D79: krijgt een koper met de oefenrobot wat de startkaart belooft? Een Blender tegelijk; schrijft alleen in de werkmap.
  python d79-robot.py <practice-robot.blend> <werkmap> [--blender 4.2|5.3] [--alleen bestand|knie|figuur]
Zonder het echte bestand kan proefdraaien met dortus-uitgaven/winkelset-2212/figuren/robot-rig.blend (220 mm, 5.3).
Knie: ongeveer een minuut (GOK). Figuur: rekende 600 s op de HP (GEZIEN 22 dec); per stap hooguit 45 minuten.
"""
import json
import os
import subprocess
import sys

TH = "C:/Users/thijs/"
BL = {"4.2": TH + "Tools/blender/blender-4.2.23-windows-x64/blender.exe",
      "5.3": TH + "Tools/blender/blender-5.3.0-windows-x64/blender.exe"}
PRO = TH + "Projects/dortus-uitgaven/click-joints-pro-1.2.30/click_joints_pro-1.2.30.zip"


def buiten():
    a = sys.argv[1:]
    opt = {k: a[a.index(k) + 1] for k in ("--blender", "--alleen") if k in a}
    blend, werk = os.path.abspath(a[0]), os.path.abspath(a[1])
    fout = 0
    for v in [opt["--blender"]] if "--blender" in opt else ["5.3", "4.2"]:
        for stap in [opt["--alleen"]] if "--alleen" in opt else ["bestand", "knie", "figuur"]:
            m = os.path.join(werk, f"{v}-{stap}")
            os.makedirs(m, exist_ok=True)
            uit = os.path.join(m, "uit.json")
            if os.path.exists(uit):
                os.remove(uit)
            env = dict(os.environ, BLENDER_USER_RESOURCES=os.path.join(m, "bl"), PYTHONUTF8="1")  # eigen Blender-map
            with open(os.path.join(m, "log.txt"), "w", encoding="utf8") as log:
                try:
                    subprocess.run([BL[v], "-b", "--factory-startup", "--python", os.path.abspath(__file__), "--",
                                    blend, m, stap], env=env, stdout=log, stderr=log, timeout=2700)
                except subprocess.TimeoutExpired:
                    print(v, stap, "TE LANG, na 45 minuten gestopt")
            r = json.load(open(uit, encoding="utf8")) if os.path.exists(uit) else {"fout": ["geen uitslag, zie log.txt"]}
            fout += bool(r["fout"])
            print(f"== Blender {v} {stap}: {'FOUT' if r['fout'] else 'GOED'}\n" + json.dumps(r, indent=1, ensure_ascii=False))
    sys.exit(1 if fout else 0)


def binnen():
    import time
    import bpy
    blend, werk, stap = sys.argv[sys.argv.index("--") + 1:]
    r = {"fout": [], "blender": bpy.app.version_string, "MB": round(os.path.getsize(blend) / 1e6, 1)}

    def eis(ok, tekst):
        if not ok:
            r["fout"].append(tekst)

    def klaar():
        json.dump(r, open(os.path.join(werk, "uit.json"), "w", encoding="utf8"), indent=1, ensure_ascii=False)

    try:
        bpy.ops.extensions.package_install_files(filepath=PRO, repo="user_default", enable_on_install=True)
        try:
            bpy.ops.wm.open_mainfile(filepath=blend, use_scripts=False, load_ui=True)
        except RuntimeError as e:
            eis(False, "bestand opent niet: " + str(e).strip()[:200])
            return
        import importlib
        naam = next(m for m in sys.modules if m.endswith(".click_joints.betaald.rig") or m.endswith("click_joints_pro.betaald.rig"))
        pak = naam[:-len(".betaald.rig")]
        rig, fig, ges, maat = (importlib.import_module(pak + s) for s in (".betaald.rig", ".betaald.figuur", ".gesloten", ".eigenschappen"))
        sc = bpy.context.scene
        inst = sc.click_joints
        zicht = [o for o in sc.objects if o.type == "MESH" and o.visible_get()]
        met = [o for o in zicht if rig.zoek_armature(o)]
        eis(len(zicht) == 1 and len(met) == 1, f"zichtbare meshes {[o.name for o in zicht]}, met rig {len(met)}; hoort 1 en 1")
        if not met:
            return
        ob, arm = met[0], rig.zoek_armature(met[0])
        mm = maat.eenheid_per_mm(sc)
        actief = bpy.context.view_layer.objects.active
        if stap == "bestand":
            r["hoogte_mm"], r["vlakken"] = round(ob.dimensions.z / mm, 1), len(ob.data.polygons)
            r["instellingen"] = {k: str(getattr(inst, k)) for k in ("speling_mm", "opening", "voxel_mm", "uit_elkaar", "exportmap", "formaat")}
            eis(250 <= r["hoogte_mm"] <= 350, "geen 25 tot 35 cm")
            eis(r["MB"] <= 25, "groter dan 25 MB: opslaan met Compress, verborgen kopieen weg")
            eis(ges.is_gesloten(ob)[0], "mesh niet dicht: koper krijgt eerst Make watertight")
            eis(not any(o.get("cj_deel") for o in bpy.data.objects), "er zit al een gewricht in")
            eis(actief is ob, "robot is niet gekozen bij openen: Figure from rig is dan niet te zien")
            eis(not inst.exportmap, "exportmap van de maker staat ingevuld")
            r["ongebruikt"] = [m.name for m in bpy.data.meshes if m is not ob.data]
            beeld = [(a.spaces.active.region_3d, a.spaces.active) for s in bpy.data.screens for a in s.areas if a.type == "VIEW_3D"]
            r["beeld"] = [{"afstand": round(x.view_distance, 1), "clip_end": round(s.clip_end)} for x, s in beeld]
            eis(any(ob.dimensions.z < x.view_distance * 2 < ob.dimensions.z * 12 for x, _ in beeld), "robot staat niet in beeld bij openen")
            ruw = open(blend, "rb").read()
            if ruw[:4] == b"\x28\xb5\x2f\xfd":
                import io
                import zstandard
                ruw = zstandard.ZstdDecompressor().stream_reader(io.BytesIO(ruw)).read()
            r["opgeslagen_in"] = ruw[:17].decode("latin1")
            eis(b"thijs" not in ruw.lower(), "naam van de maker staat in een pad in het bestand")
            return
        bpy.ops.object.select_all(action="DESELECT")
        ob.select_set(True)
        bpy.context.view_layer.objects.active = ob
        t0, figuur = time.perf_counter(), ob.name
        try:
            if stap == "knie":  # zonder scherm: cursor uit de rig. De echte klik van opzij blijft handwerk.
                bot = next(b for b, _p, n in rig.gewrichten(arm) if n.lower() == "left knee")
                inst.as_bron = "CURSOR"
                sc.cursor.matrix = rig.cursor_matrix(arm, arm.pose.bones[bot])
                bpy.context.view_layer.update()
                r["knop"] = str(bpy.ops.click_joints.plaats_preset(deel="KNEE"))
            else:
                r["knop"] = str(bpy.ops.click_joints.figuur_uit_rig())
        except RuntimeError as e:
            r["knop"] = str(e).strip()[:400]
        r["seconden"] = round(time.perf_counter() - t0)
        delen = [o for o in sc.objects if o.get("cj_deel") and o.visible_get()]
        namen = {o.get("cj_figuur") for o in delen}
        lijst = [x for f in namen for x in fig.figuur_gewrichten(sc.objects, f)]
        r["figuur"], r["gewrichten"] = figuur, [fig.regel(x) for x in lijst]
        r["overgeslagen"] = next((o["cj_rig_overgeslagen"] for o in delen if o.get("cj_rig_overgeslagen")), "")
        doel = 1 if stap == "knie" else 9
        eis(len(lijst) == doel, f"{len(lijst)} gewrichten, de kaart belooft {doel}")
        eis(all(ges.is_gesloten(o)[0] for o in delen), "een deel is niet dicht")
        inst.exportmap = os.path.join(werk, "stl")
        inst.formaat = "STL"
        if delen:
            bpy.ops.click_joints.exporteer()
        r["stl"] = len(sc.get("cj_laatste_export", []))
        eis(r["stl"] == doel + 1, f"{r['stl']} STL-bestanden, hoort {doel + 1}")
        eis(stap != "knie" or r["seconden"] <= 120, "knie duurt langer dan twee minuten")
    except Exception as e:  # ook een fout van het script zelf moet in de uitslag
        import traceback
        traceback.print_exc()
        r["fout"].append(repr(e)[:300])
    finally:
        klaar()


if __name__ == "__main__":
    try:
        import bpy  # noqa: F401
    except ImportError:
        if len(sys.argv) < 3:
            sys.exit(__doc__)
        buiten()
    else:
        binnen()
