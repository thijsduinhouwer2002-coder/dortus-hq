"""V20: doet precies de acht stappen die een partner na een ja krijgt (v20-na-een-ja.md) en vergelijkt met wat de tekst belooft.
Alleen de hoofdchat draait dit (Blender).

  python -B -X utf8 proef.py --controle        zonder Blender: zip, figuur, Blenders en alle knopnamen uit de tekst
  python -B -X utf8 proef.py                   route "tekst" in 5.3.0 en daarna in 4.5 (niet aanwezig: 4.2.23)
  python -B -X utf8 proef.py --alleen 5.3      alleen die Blender
  python -B -X utf8 proef.py --tabel           tabel over wat er ligt, zonder Blender
Extra: --route lang (eerst Check mesh en Make watertight, zoals de CI-toets toetsen_reis_vroid.py)   --opnieuw   --tijd <s>   --wacht <min>
Een Blender per keer, met het gedeelde slot uit e19-meet-vroid.py en een verse, lege BLENDER_USER_RESOURCES per run.
Uitvoer: dortus-uitgaven/v20-eerste-proef-2412/ (json, log, uitslag.md, en per run start.blend, klaar.blend en de STL's).
Exitcode 0: alles klopt met de tekst. 1: iets niet. Wijzigt niets in de repo of in de Blender van Thijs."""
import argparse
import contextlib
import glob
import hashlib
import importlib.util
import json
import mmap
import os
import re
import shutil
import struct
import subprocess
import sys
import time
import zipfile

HIER = os.path.dirname(os.path.abspath(__file__))
E19 = os.path.join(os.path.dirname(HIER), "e19-meet-vroid.py")
TEKST = os.path.join(os.path.dirname(HIER), "v20-na-een-ja.md")
UITG = "C:/Users/thijs/Projects/dortus-uitgaven"
TOOLS = "C:/Users/thijs/tools/blender"
ZIP = UITG + "/click-joints-pro-1.2.30/click_joints_pro-1.2.30.zip"
ZIP_SHA = "222f5272d0d22f23ba79307d70679c839a9759f5dc9bd22cb0ef516bef6ede13"
FIGUUR = UITG + "/e19-vroid-2412/vrm/D.glb"  # AvatarSample_D.vrm, al hernoemd; zelfde sha als in vroid-17cm-2212.md
FIGUUR_SHA = "9adf1b44e959d2688d62c2dd558e74315d6aa40e3bf8d281390b7a85dc0df9b7"
# Wat de tekst belooft. Verandert de tekst, verander dan dit mee.
SCHAAL = 0.1857
GEWRICHTEN = {"Neck", "Left shoulder", "Right shoulder", "Left elbow", "Right elbow", "Left hip", "Right hip", "Left knee", "Right knee"}
DELEN = 10
KNIE_GRADEN = 135
WACHT_S = 300  # "about five minutes"
WACHT_MAX = 420  # daarboven klopt "about five minutes" niet meer
# Namen die de partner letterlijk moet kunnen vinden. In de Pro-zip, en in de menu's van Blender zelf.
IN_PRO = ("Click Joints", "Rig found", "Figure from rig", "Exploded view", "Bend", "3  Fit and export", "Export", "STL",
          "Convert to mm")
IN_BLENDER = {"Get Extensions": "blender.exe", "Install from Disk...": "scripts/addons_core/bl_pkg/*.py",
              "glTF 2.0": "scripts/addons_core/io_scene_gltf2/__init__.py", "Bone Dir": "scripts/addons_core/io_scene_gltf2/__init__.py",
              "Bones & Skin": "scripts/addons_core/io_scene_gltf2/__init__.py", "Temperance": "scripts/addons_core/io_scene_gltf2/__init__.py",
              "Frame Selected": "scripts/startup/bl_ui/space_view3d.py"}


def sha(pad):
    with open(pad, "rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


# ------------------------------------------------------------------------------------------------ binnen Blender
def binnen():
    import importlib
    import bpy
    from mathutils import Vector
    pad, map_, route = sys.argv[sys.argv.index("--") + 1:][:3]
    u = {"status": "BEZIG", "route": route, "blender": bpy.app.version_string, "stappen": []}
    begin = time.time()

    def bewaar(**k):
        u.update(k, sec=round(time.time() - begin, 1))
        with open(pad, "w", encoding="utf-8") as f:
            json.dump(u, f, indent=1, ensure_ascii=False)

    def mod(naam):
        return importlib.import_module("bl_ext.user_default.click_joints" + ("." + naam if naam else ""))

    def stap(nr, titel, doe, nodig=True):
        """Een stap uit de tekst. doe() geeft (goed, wat er gebeurde). Een fout stopt de rest alleen als de stap nodig is."""
        t = time.time()
        try:
            goed, wat = doe()
        except Exception as e:  # noqa: BLE001  de uitslag is juist: hier loopt de partner vast
            goed, wat = False, f"{type(e).__name__}: {str(e).strip()[:400]}"
        u["stappen"].append({"nr": nr, "titel": titel, "goed": bool(goed), "wat": wat, "sec": round(time.time() - t, 1)})
        print(f"[v20] stap {nr} {'GOED' if goed else 'FOUT'} {titel}: {wat}", flush=True)
        bewaar()
        if not goed and nodig:
            bewaar(status="GESTOPT", reden=f"stap {nr}: {wat}")
            sys.exit(0)
        return goed

    def klik(ob):
        """Een klik in beeld: alleen dit object gekozen en actief."""
        for o in bpy.context.view_layer.objects:
            if o is not None:
                o.select_set(False)
        ob.select_set(True)
        bpy.context.view_layer.objects.active = ob
        bpy.context.view_layer.update()

    def meshes():
        return [o for o in bpy.context.scene.objects if o.type == "MESH" and o.visible_get()]

    def delen():
        return [o for o in meshes() if o.get("cj_deel")]

    glb = os.path.join(map_, "AvatarSample_D.glb")

    def s1():
        shutil.copyfile(FIGUUR, glb)
        return sha(glb) == FIGUUR_SHA, "zelfde bestand als in onze metingen, naam eindigt op .glb"

    def s2():
        bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
        versie = mod("meld").manifest()
        return versie == ("Click Joints Pro", "1.2.30") and hasattr(bpy.types, "CLICK_JOINTS_OT_figuur_uit_rig"), " ".join(versie)

    def s3():
        kubus = bpy.data.objects.get("Cube")
        if kubus is not None:
            klik(kubus)
            bpy.ops.object.delete()
        bpy.ops.import_scene.gltf(filepath=glb, bone_heuristic="TEMPERANCE")
        rigs = [o for o in bpy.context.scene.objects if o.type == "ARMATURE"]
        op_rig = [o.name for o in meshes() if rigs and mod("gesloten").rig_van(o) == rigs[0]]
        gekozen = [o.name for o in bpy.context.view_layer.objects.selected]
        u["na_import"] = {"rigs": [r.name for r in rigs], "op_rig": op_rig, "gekozen": gekozen}
        # Stap 4 zegt "klik niets aan": dan moet het bot-object nu nog gekozen zijn.
        return len(rigs) == 1 and len(op_rig) >= 2 and rigs[0].name in gekozen, f"{len(op_rig)} meshes op {len(rigs)} rig, alles nog gekozen: {len(gekozen)}"

    def lijf():
        return bpy.data.objects.get("Body") or max(meshes(), key=lambda o: len(o.data.polygons))

    def s4():
        voor = lijf().dimensions.z
        noot = ""
        try:
            bpy.ops.transform.resize(value=(SCHAAL,) * 3)
        except RuntimeError as e:
            noot = f" (S ging niet op de achtergrond: {str(e).strip()[:80]})"
        bpy.context.view_layer.update()
        if abs(lijf().dimensions.z / voor - SCHAAL) > 0.001:
            # Zonder venster doet S soms niets. Zelfde uitkomst met de hand: elk gekozen object zonder gekozen ouder.
            noot = noot or " (S deed niets op de achtergrond)"
            for o in [o for o in bpy.context.view_layer.objects.selected if o.parent is None or not o.parent.select_get()]:
                o.scale = o.scale * SCHAAL
                o.location = o.location * SCHAAL
            bpy.context.view_layer.update()
            noot += ", geschaald via het object zelf"
        mm = lijf().dimensions.z * 1000 * bpy.context.scene.unit_settings.scale_length
        u["lijf_mm"] = round(mm, 1)
        return 290 <= mm <= 305, f"lijf {mm:.1f} mm hoog{noot}"

    def s5():
        ob = lijf()
        klik(ob)
        rig, schaal = mod("betaald.rig"), mod("schaal")
        if rig.zoek_armature(ob) is None:
            return False, "het paneel toont geen 'Rig found'"
        if schaal.buiten_bereik(ob, bpy.context.scene):
            return False, "het paneel toont 'Convert to mm'"
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(map_, "start.blend"), compress=True)
        if route == "lang":
            bpy.ops.click_joints.controleer()
            bpy.ops.click_joints.maak_gesloten()
        t = time.time()
        r = bpy.ops.click_joints.figuur_uit_rig()
        u["wachttijd_s"] = round(time.time() - t)
        return "FINISHED" in r, f"Figure from rig: {', '.join(r)}, {u['wachttijd_s']} s wachten"

    def s6():
        fig, ges = mod("betaald.figuur"), mod("gesloten")
        d = delen()
        naam = fig.figuur_naam(d[0])
        alle = fig.figuur_gewrichten(bpy.context.scene.objects, naam)
        over = next((o["cj_rig_overgeslagen"] for o in d if o.get("cj_rig_overgeslagen")), "")
        dicht = [o.name for o in d if not ges.is_gesloten(o)[0]]
        u.update(gewrichten=[fig.regel(x) for x in alle], aantal=len(alle), overgeslagen=over, delen=sorted(o.name for o in d), open=dicht,
                 paneel=fig.samenvatting(alle))
        mist = sorted(GEWRICHTEN - {x["naam"] for x in alle})
        return not mist and len(d) == DELEN and not dicht, (f"paneel: '{u['paneel']}', {len(d)} delen" + (f", mist {', '.join(mist)}" if mist else "")
                                                          + (f", open: {dicht}" if dicht else "") + (f"; Pro zegt: {over[:300]}" if over else ""))

    def buig(graden):
        """Exploded view uit, op een onderbeen klikken, aan Bend slepen. Geeft (hoeveel mm de voet verplaatst, graden bereik, rode vlakken)."""
        boog = mod("betaald.scharnier_boog")
        bpy.context.scene.click_joints.uit_elkaar = False
        been = next(o for o in delen() if "shin" in o.name.lower())
        klik(been)
        a, b = boog.paar(bpy.context.scene, been)
        if a is None or "cj_bereik_graden" not in a:
            raise RuntimeError(f"{been.name}: geen schuif Bend in stap 3")
        wm = bpy.context.window_manager
        wm.cj_scharnier_pose = 0.0
        bpy.context.view_layer.update()
        punt = Vector(a["cj_scharnier_punt"])
        voet = max((Vector(h) for h in b.bound_box), key=lambda h: (b.matrix_world @ h - punt).length)
        voor = b.matrix_world @ voet
        wm.cj_scharnier_pose = float(graden)
        bpy.context.view_layer.update()
        weg = (b.matrix_world @ voet - voor).length * 1000 * bpy.context.scene.unit_settings.scale_length
        rood = len(a.get("cj_rood_vlakken", [])) + len(b.get("cj_rood_vlakken", []))
        return been.name, b == been, round(weg, 1), round(float(a["cj_bereik_graden"])), rood

    def s7():
        naam, zelf, weg, bereik, rood = buig(90)
        return zelf and weg > 50 and rood == 0 and bereik >= KNIE_GRADEN, f"{naam}: op 90 graden is de voet {weg} mm verplaatst, bereik {bereik} graden, {rood} rode vlakken"

    def s8():
        bestand = os.path.join(map_, "klaar.blend")
        bpy.ops.wm.save_as_mainfile(filepath=bestand, compress=True)
        u["klaar_mb"] = round(os.path.getsize(bestand) / 2 ** 20, 1)
        bpy.context.scene.click_joints.formaat = "STL"
        bpy.ops.click_joints.exporteer()
        stl = sorted(glob.glob(os.path.join(map_, "click_joints", "*.stl")))
        laag, hoog, leeg = [1e9] * 3, [-1e9] * 3, []
        for p in stl:
            with open(p, "rb") as f:
                b = f.read()
            n = struct.unpack("<I", b[80:84])[0]
            if not n or len(b) != 84 + 50 * n:
                leeg.append(os.path.basename(p))
            for i in range(n):
                xyz = struct.unpack("<9f", b[84 + 50 * i + 12:84 + 50 * i + 48])
                for as_ in range(3):
                    laag[as_], hoog[as_] = min(laag[as_], *xyz[as_::3]), max(hoog[as_], *xyz[as_::3])
        maat = [round(h - x) for x, h in zip(laag, hoog)] if stl else None
        u.update(stl=[os.path.basename(p) for p in stl], stl_mm=maat)
        # De knie staat nu gebogen: is het geheel nog 30 cm, dan staat de export recht en in millimeters.
        return len(stl) == DELEN and not leeg and 285 <= maat[2] <= 315, f"{len(stl)} STL-bestanden, samen {maat} mm, klaar.blend {u['klaar_mb']} MB"

    def s9():
        bpy.ops.wm.open_mainfile(filepath=os.path.join(map_, "klaar.blend"))
        naam, _zelf, weg, _bereik, _rood = buig(60)
        return weg > 30, f"klaar.blend opnieuw geopend, {naam} buigt meteen ({weg} mm)"

    stap(1, "Get the character", s1)
    stap(2, "Install Pro", s2)
    stap(3, "Import", s3)
    stap(4, "Make it 30 cm tall", s4)
    stap(5, "Figure from rig", s5)
    stap(6, "9 joints, 10 parts", s6, nodig=False)
    stap(7, "Bend a knee", s7, nodig=False)
    stap(8, "Export STL", s8, nodig=False)
    stap("extra", "kant-en-klaar bestand", s9, nodig=False)
    bewaar(status="KLAAR")


# ------------------------------------------------------------------------------------------------ buiten Blender
def laad_e19():
    spec = importlib.util.spec_from_file_location("e19", E19)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def blenders():
    """[(versie, exe)]: eerst 5.3.0, dan de nieuwste 4.5; is die er niet, dan 4.2.23."""
    uit = [("5.3.0", f"{TOOLS}/blender-5.3.0-windows-x64/blender.exe")]
    v45 = sorted(glob.glob(TOOLS + "/blender-4.5*/blender.exe"), key=lambda p: [int(x) for x in re.findall(r"\d+", os.path.dirname(p))])
    if v45:
        p = v45[-1].replace("\\", "/")
        uit.append((re.search(r"blender-(4\.5[.\d]*)", p)[1], p))
    else:
        uit.append(("4.2.23", f"{TOOLS}/blender-4.2.23-windows-x64/blender.exe"))
    return uit


def in_tekst(versie):
    """De tekst vraagt Blender 4.5 of nieuwer. In 4.2 is minder dan 9 dus geen fout van de tekst."""
    return tuple(int(x) for x in versie.split(".")[:2]) >= (4, 5)


def controle():
    """Alles wat zonder Blender na te kijken is."""
    fout = []

    def kijk(ok, wat):
        print("goed" if ok else "FOUT", wat)
        if not ok:
            fout.append(wat)
    kijk(os.path.exists(ZIP) and sha(ZIP) == ZIP_SHA, "Pro 1.2.30-zip, sha256")
    kijk(os.path.exists(FIGUUR) and sha(FIGUUR) == FIGUUR_SHA, "AvatarSample_D, sha256")
    kijk(os.path.exists(E19) and all(hasattr(laad_e19(), n) for n in ("blenderslot", "lees", "schrijf", "zeg", "SLOT")), "slot uit e19-meet-vroid.py")
    with open(TEKST, encoding="utf-8") as f:
        gids = re.search(r"<!-- gids begin -->(.*?)<!-- gids eind -->", f.read(), re.S)
    kijk(gids is not None, "tekst voor de partner gevonden")
    gids = gids[1] if gids else ""
    kijk(len(re.findall(r"(?m)^\d+\. ", gids)) <= 8, "hooguit acht stappen")
    kijk(str(SCHAAL) in gids and "9 joints" in gids and f"{DELEN} files" in gids and f"{KNIE_GRADEN} degrees" in gids and "five minutes" in gids,
         "getallen in de tekst gelijk aan die in deze proef")
    kijk(gids.isascii() and not re.search(r"\*\*|`|\]\(|^#|^>", gids, re.M), "tekst zonder opmaak en vreemde tekens")
    with zipfile.ZipFile(ZIP) as z:
        pro = "\n".join(z.read(n).decode("utf-8") for n in z.namelist() if n.endswith(".py"))
    for n in IN_PRO:
        kijk(n in pro and re.sub(r"^3  ", "", n) in gids, f"'{n}' in Pro en in de tekst")
    for versie, exe in blenders():
        kijk(os.path.exists(exe), f"Blender {versie}")
        wortel = os.path.join(os.path.dirname(exe), ".".join(versie.split(".")[:2]))
        for n, waar in IN_BLENDER.items():
            if not in_tekst(versie):
                continue
            raak = False
            for p in [exe] if waar == "blender.exe" else glob.glob(os.path.join(wortel, waar)):
                with open(p, "rb") as f, mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) if os.path.getsize(p) else contextlib.nullcontext(b"") as m:
                    raak = raak or m.find(n.encode()) >= 0
            kijk(raak and n in gids, f"'{n}' in Blender {versie} en in de tekst")
    print("ALLES GOED" if not fout else f"{len(fout)} FOUT")
    return not fout


def draai(versie, exe, a, e19):
    naam = f"{versie}__{a.route}"
    pad, map_ = os.path.join(a.uit, naam + ".json"), os.path.join(a.uit, naam)
    if (e19.lees(pad) or {}).get("status") in ("KLAAR", "GESTOPT") and not a.opnieuw:
        return e19.zeg(naam, "ligt er al (--opnieuw om te herhalen)")
    huis = os.path.join(a.uit, f"bl-{naam}-{int(time.time())}")  # altijd nieuw, dus leeg
    env = {k: v for k, v in os.environ.items() if not k.startswith("BLENDER_USER_")}
    env.update(BLENDER_USER_RESOURCES=huis, BLENDER_USER_CONFIG=huis + "/config", BLENDER_USER_EXTENSIONS=huis + "/extensions")
    with e19.blenderslot(a):
        for d in ("config", "extensions"):
            os.makedirs(os.path.join(huis, d))
        os.makedirs(map_, exist_ok=True)
        for oud in [pad, *glob.glob(os.path.join(map_, "click_joints", "*.stl"))]:  # alleen uitvoer van deze proef zelf
            with contextlib.suppress(OSError):
                os.remove(oud)
        t = time.time()
        with open(pad[:-5] + ".log", "w", encoding="utf-8") as log:
            try:
                rc = subprocess.run([exe, "-b", "--factory-startup", "--python-exit-code", "1", "-P", os.path.abspath(__file__), "--",
                                     pad, map_, a.route], env=env, stdout=log, stderr=subprocess.STDOUT, timeout=a.tijd).returncode
            except subprocess.TimeoutExpired:
                rc = f"langer dan {a.tijd} s"
        shutil.rmtree(huis, ignore_errors=True)
    u = e19.lees(pad) or {"stappen": []}
    if u.get("status") not in ("KLAAR", "GESTOPT"):
        u.update(status="GESTOPT", reden=f"Blender stopte tijdens de stap na {len(u['stappen'])} klaar ({rc}); zie {naam}.log")
    u.update(versie=versie, route=a.route, totaal_s=round(time.time() - t))
    e19.schrijf(pad, u)
    e19.zeg(naam, u["status"], u.get("aantal", "?"), "van 9,", u["totaal_s"], "s")


def tabel(a, e19):
    """Schrijft uitslag.md en geeft True als elke run binnen de tekst alles haalt."""
    runs = [x for x in (e19.lees(p) for p in sorted(glob.glob(os.path.join(a.uit, "*__*.json")))) if x and "versie" in x]
    uit, klopt = ["# Eerste proef van een partner, Pro 1.2.30, AvatarSample_D (GEZIEN)"], bool(runs)
    for x in runs:
        mee = in_tekst(x["versie"])
        acht = [s for s in x["stappen"] if s["nr"] != "extra"]
        goed = x["status"] == "KLAAR" and len(acht) == 8 and all(s["goed"] for s in acht)
        traag = x.get("wachttijd_s", 0) > WACHT_MAX
        if mee and x["route"] == "tekst":
            klopt = klopt and goed and not traag
        oordeel = ("KLOPT MET DE TEKST" if goed and not traag else "KLOPT NIET MET DE TEKST") if mee else "BUITEN DE TEKST (die vraagt 4.5 of nieuwer)"
        uit += ["", f"## Blender {x['versie']}, route {x['route']}: {oordeel}",
                f"{x.get('aantal', '?')} van 9 gewrichten, wachten op Figure from rig {x.get('wachttijd_s', '?')} s (tekst: ongeveer {WACHT_S}), hele proef {x['totaal_s']} s."]
        if traag:
            uit.append("LET OP: 'about five minutes' in de tekst aanpassen.")
        if x["status"] != "KLAAR":
            uit.append(f"GESTOPT: {x.get('reden')}")
        uit += ["", "| stap | uitslag | s | wat er gebeurde |", "|---|---|---|---|"]
        uit += [f"| {s['nr']} {s['titel']} | {'goed' if s['goed'] else 'FOUT'} | {s['sec']} | {str(s['wat']).replace('|', '/').replace(chr(10), ' ')} |" for s in x["stappen"]]
        if x.get("gewrichten"):
            uit += ["", "Gewrichten: " + "; ".join(x["gewrichten"]) + "."]
    if os.path.isdir(a.uit):
        with open(os.path.join(a.uit, "uitslag.md"), "w", encoding="utf-8") as f:
            f.write("\n".join(uit) + "\n")
    print("\n".join(uit) if runs else "Er ligt nog niets.")
    return klopt


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for vlag in ("--controle", "--tabel", "--opnieuw"):
        p.add_argument(vlag, action="store_true")
    p.add_argument("--route", choices=("tekst", "lang"), default="tekst")
    p.add_argument("--alleen", help="begin van het versienummer, bijvoorbeeld 5.3")
    p.add_argument("--uit", default=UITG + "/v20-eerste-proef-2412")
    p.add_argument("--slot")
    p.add_argument("--tijd", type=int, default=2700)
    p.add_argument("--wacht", type=float, default=600, help="minuten wachten op het slot")
    p.add_argument("--pauze", type=float, default=15)
    p.add_argument("--vrij", type=int, default=4500, help="MB vrij geheugen voor een start")
    a = p.parse_args()
    if a.controle:
        sys.exit(not controle())
    e19 = laad_e19()
    a.slot = a.slot or e19.SLOT
    if not a.tabel:
        if not controle():
            raise SystemExit("Eerst de controle goed krijgen, dan pas Blender.")
        os.makedirs(a.uit, exist_ok=True)
        for versie, exe in blenders():
            if versie.startswith(a.alleen or ""):
                draai(versie, exe, a, e19)
    sys.exit(not tabel(a, e19))


if __name__ == "__main__":
    binnen() if "bpy" in sys.modules else main()
