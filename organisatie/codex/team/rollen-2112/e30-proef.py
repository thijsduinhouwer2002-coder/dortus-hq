"""E30: de eerste minuten van een beginner met de gratis Click Joints, echt uitgevoerd in Blender zonder scherm.

  python -X utf8 e30-proef.py droog               alles klaarzetten en nakijken, zonder Blender
  python -X utf8 e30-proef.py --alleen a          begin hiermee: het voorbeeldfiguur, 0.1.15 en 0.1.15 met e30-muren.patch
  python -X utf8 e30-proef.py                     alle zeven routes in 5.3
  python -X utf8 e30-proef.py --blender 4.2       hetzelfde in 4.2
  python -X utf8 e30-proef.py tabel               tabel over wat er ligt, zonder Blender
Extra: --versie c,e30,1269,1276   --opnieuw   --tijd <seconden per start, gewoon 1200>
Versies: c = concept-0115-c (29 dec), e30 = c met e30-muren.patch, 1269 en 1276 = de takken van het cloudproject.
Routes: a voorbeeldfiguur; b los .glb van 1,7 m (Meshy); c-lijf losse open delen, alleen het lijf aangeklikt; c-alles alles nog
gekozen na het laden; c-dicht dichte losse delen; c-een alle delen in een open net; d VRoid met skelet.
De beginner volgt de grote knoppen in het paneel van boven naar onder. Per klik: antwoord, melding, tijd en of het paneel de reden toont.
Een Blender per start, met het gedeelde slot. Onderbroken? Opnieuw starten gaat verder. Code 0: alles gedraaid (muren zijn de
uitslag, geen fout). 1: een run mislukt. 2 of 3: niet gestart. Schrijft alleen in dortus-uitgaven/e30-eerste-minuten.
Niet te zien zonder scherm: of het figuur in beeld staat en hoe de cursor bij een echte muisklik valt."""
import argparse
import contextlib
import io
import json
import os
import re
import subprocess
import sys
import tarfile
import time
import zipfile
from types import SimpleNamespace

HIER = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HIER, *[".."] * 4))
UITG = os.path.join(os.path.dirname(REPO), "dortus-uitgaven")
UIT = os.path.join(UITG, "e30-eerste-minuten")
PROD = "producten/blender-gewrichten"
ZIP_C = f"{REPO}/{PROD}/concept-0115-c/click_joints-0.1.15.zip"
TAKKEN = {"1269": "dfdc856463", "1276": "0c2b4a66d7"}
VERSIES = ("c", "e30", "1269", "1276")
B = UITG + "/click-bind-modellen/"
KNIGHT = ("Body", "Head", "ArmLeft", "ArmRight", "LegLeft", "LegRight")
# route: (bestand, knie op dit deel van de hoogte, elleboog op dit deel van de breedte vanaf het midden)
ROUTES = {"a": (None, 0.22, 0.265), "b": (B + "mix/Meshy_Survivor.glb", 0.27, 0.28), "c-lijf": (B + "Knight.glb", 0.12, 0.30),
          "c-alles": (B + "Knight.glb", 0.12, 0.30), "c-dicht": (B + "Knight.glb", 0.12, 0.30), "c-een": (B + "Knight.glb", 0.12, 0.30),
          "d": (B + "D.glb", 0.27, 0.28)}
LANG_S = 5.0
KNOPNAAM = re.compile(r"(?:Click|Use|Try|click|use) (Make watertight|Convert to mm|Join into one|Check mesh)")


class Nep:
    """Nagemaakt paneel: onthoudt tekst en knoppen in volgorde."""
    def __init__(self, log=None):
        self.log = [] if log is None else log

    def _kind(self, *_a, **_k):
        return Nep(self.log)

    box = column = row = split = grid_flow = _kind

    def panel(self, *_a, **_k):
        return self._kind(), None

    def label(self, text="", **_k):
        self.log.append(["label", text])

    def prop(self, _data, naam, **_k):
        self.log.append(["prop", naam])

    def operator(self, idname, text=None, **_k):
        self.log.append(["op", idname, text])
        return SimpleNamespace()

    def separator(self, **_k):
        pass


def plat(t):
    return re.sub(r"\s+", " ", t).strip()


def muren(stap):
    """Welke muren zitten in deze klik? Lijst in gewone taal."""
    uit = []
    tekst = plat(" ".join(r[1] for r in stap["paneel_na"] if r[0] == "label"))
    knoppen = {r[2] for r in stap["paneel_na"] if r[0] == "op"}
    for m in stap["meldingen"]:
        for naam in KNOPNAAM.findall(m):
            if naam not in knoppen:
                uit.append(f"melding noemt de knop {naam}, maar die staat niet in het paneel")
    if stap["geweigerd"]:
        redenen = [plat(re.sub(r"^(Error|Warning): ", "", m)) for m in stap["meldingen"] if m.startswith(("Error", "Warning"))]
        if redenen and not any(r[:30] in tekst for r in redenen):
            uit.append("reden van de weigering staat niet in het paneel")
        if stap["cursor_op"] and stap["cursor_op"] != stap["gekozen"] and any("Too thin" in r for r in redenen):
            uit.append("cursor staat op een ander deel, maar de melding zegt: te dun")
    if stap["knop"] and not stap["knop_aan"]:
        uit.append("knop is grijs")
    if stap["sec"] > LANG_S:
        uit.append(f"{stap['sec']:.0f} s wachten" + ("" if "plaats" in stap["knop"] else " zonder teken van leven"))
    return uit


# ------------------------------------------------------------------------------------------------ binnen Blender
def binnen():
    import tempfile
    import traceback
    import bmesh
    import bpy
    from mathutils import Matrix, Vector
    route, bestand, kaart, uit = sys.argv[sys.argv.index("--") + 1:][:4]
    knie_h, elle_b = ROUTES[route][1:]
    sys.path.insert(0, kaart)
    import click_joints
    from click_joints import paneel, uit_elkaar
    click_joints.register()
    C, sc = bpy.context, bpy.context.scene
    inst, VOOR = sc.click_joints, Vector((0, 1, 0))                    # vooraanzicht, het gezicht staat naar -Y
    heeft = "in_beeld" in bpy.ops.click_joints.plaats.get_rna_type().properties
    R = {"route": route, "blender": bpy.app.version_string, "stappen": [], "gewrichten": 0, "let_op": []}
    staat = {"cursor_op": ""}

    def bewaar():
        with open(uit, "w", encoding="utf-8") as f:
            json.dump(R, f, indent=1)

    def alle(soort="MESH"):
        return [o for o in C.view_layer.objects if o is not None and o.type == soort]

    def bollen():
        return [o for o in alle() if "_joint_too_thin" in o.name]

    def figuur():
        return [o for o in alle() if o.visible_get() and o.name != "Cube" and o not in bollen() and len(o.data.polygons)]

    def kies(ob):
        for o in C.view_layer.objects:
            if o is not None:
                o.select_set(False)
        ob.hide_set(False)
        ob.select_set(True)
        C.view_layer.objects.active = ob
        C.view_layer.update()

    def paneel_nu():
        n = Nep()
        paneel.CLICK_JOINTS_PT_paneel.draw(SimpleNamespace(layout=n), C)
        return n.log

    def klik(wat, knop, **k):
        """Een klik op een knop van Click Joints, met alles wat de gebruiker daarna ziet."""
        op, voor, ob = getattr(bpy.ops.click_joints, knop), paneel_nu(), C.view_layer.objects.active
        aan, had, rood = op.poll(), set(bpy.data.objects.keys()), len(bollen())
        buf, t, antwoord, meld = io.StringIO(), time.perf_counter(), "GRIJS", []
        if aan:
            try:
                with contextlib.redirect_stdout(buf):
                    antwoord = ",".join(op(**k))
            except RuntimeError as e:
                antwoord, meld = "ERROR", [r.strip() for r in str(e).splitlines() if r.strip()]
        duur = time.perf_counter() - t
        C.view_layer.update()
        for r in buf.getvalue().splitlines():
            if r.startswith(("Info: ", "Warning: ", "Error: ")) and r.strip() not in meld:
                meld.append(r.strip())
        delen = [o for o in bpy.data.objects if o.name not in had and o.get("cj_deel")]
        s = {"wat": wat, "knop": knop, "knop_aan": aan, "gekozen": ob.name if ob else "", "cursor_op": staat["cursor_op"] if knop == "plaats" else "",
             "antwoord": antwoord, "meldingen": meld, "sec": round(duur, 2), "paneel_voor": voor, "paneel_na": paneel_nu(),
             "gesneden": len(delen) == 2, "rode_bol_erbij": len(bollen()) - rood}
        s["geweigerd"] = antwoord != "GRIJS" and (antwoord != "FINISHED" or (knop == "plaats" and len(delen) != 2))
        s["muren"] = muren(s)
        if len(delen) == 2:
            R["gewrichten"] += 1
            s["passing"], s["delen_dicht"] = delen[0].get("cj_passing"), [randen_fout(o) for o in delen]
        R["stappen"].append(s)
        print("[e30]", json.dumps({x: s[x] for x in ("wat", "antwoord", "sec", "meldingen", "muren")}), flush=True)
        bewaar()
        return s

    def randen_fout(ob):
        bm = bmesh.new()
        bm.from_mesh(ob.data)
        n = sum(1 for e in bm.edges if len(e.link_faces) != 2)
        bm.free()
        return n

    def prik(x, z):
        """Wat raakt een klik van voren op (x, z)? (object, plek). Rode draadbollen tellen niet, daar kijk je doorheen."""
        weg = [o for o in bollen() if o.visible_get()]
        for o in weg:
            o.hide_set(True)
        C.view_layer.update()
        raak, p, _, _, ob, _ = sc.ray_cast(C.evaluated_depsgraph_get(), Vector((x, -20, z)), VOOR)
        for o in weg:
            o.hide_set(False)
        return (ob, p) if raak else (None, None)

    def kader(obs):
        ps = [o.matrix_world @ Vector(h) for o in obs for h in o.bound_box]
        return [min(p[i] for p in ps) for i in range(3)], [max(p[i] for p in ps) for i in range(3)]

    def stroken(punten):
        """Aaneengesloten stukken waar een klik iets raakt: lijst van middens."""
        uit_, nu = [], []
        for p in punten:
            if prik(*p)[0] is not None:
                nu.append(p)
            elif nu:
                uit_.append(nu)
                nu = []
        if nu:
            uit_.append(nu)
        return [s[len(s) // 2] for s in uit_ if len(s) > 1]

    def zoek_plekken():
        """Knieen en elleboog op de voorkant, zoals iemand ze van voren aanwijst. Echte plek, voor de eerste snede."""
        kubus = bpy.data.objects.get("Cube")
        zag = kubus is not None and kubus.visible_get()
        if zag:
            kubus.hide_set(True)
        lo, hi = kader(figuur())
        B_, H = hi[0] - lo[0], hi[2] - lo[2]
        z = lo[2] + knie_h * H
        benen = stroken([(lo[0] + B_ * i / 160, z) for i in range(161)])
        if len(benen) < 2:
            R["let_op"].append("benen niet los te zien op kniehoogte")
            m = (lo[0] + hi[0]) / 2
            benen = [(m - 0.05 * H, z), (m + 0.05 * H, z)]
        midden = (lo[0] + hi[0]) / 2
        benen.sort(key=lambda p: abs(p[0] - midden))
        x = midden + elle_b * B_
        arm = stroken([(x, hi[2] - H * i / 160) for i in range(100)])
        uit_ = {"knie 1": prik(*benen[0])[1], "knie 2": prik(*benen[1])[1], "elleboog": prik(*arm[0])[1] if arm else None}
        if zag:
            kubus.hide_set(False)
        C.view_layer.update()
        return uit_

    def cursor(p, goed_deel):
        """Shift + rechtsklik op plek p zoals die nu in beeld staat; goed_deel: eerst het deel aanklikken dat daar zit."""
        beste = None
        for o in figuur():
            echt = uit_elkaar.echte_matrix(o)
            raak, q, _, _ = o.closest_point_on_mesh(echt.inverted_safe() @ p, depsgraph=C.evaluated_depsgraph_get())
            if raak and (beste is None or (echt @ q - p).length < beste[0]):
                beste = ((echt @ q - p).length, o, o.matrix_world @ q)
        _, ob, plek = beste
        zicht, _ = prik(plek.x, plek.z)
        if zicht is not None and zicht.name != ob.name:
            R["let_op"].append(f"{ob.name}: van voren zit {zicht.name} ervoor")
        if goed_deel:
            kies(ob)
        sc.cursor.location, staat["cursor_op"] = plek, ob.name

    def plaats(wat):
        return klik(wat, "plaats", kijk_richting=VOOR, **({"in_beeld": True} if heeft else {}))

    def volg_paneel():
        """Doet wat het paneel van boven naar onder aanbiedt, tot er niets nieuws meer staat."""
        gehad = set()
        for _ in range(6):
            knoppen = [r for r in paneel_nu() if r[0] == "op"]
            ids = [r[1].split(".")[1] for r in knoppen if r[1].startswith("click_joints.")]
            ob = C.view_layer.objects.active
            doe = next((k for k in ("zet_om_mm", "maak_gesloten", "controleer") if k in ids and (k, ob.name) not in gehad), None)
            if doe is None:
                return
            gehad.add((doe, ob.name))
            naam = next(r[2] for r in knoppen if r[1].endswith(doe))
            s = klik(f"klikt {naam}", doe)
            if s["antwoord"] == "ERROR":
                return

    def losse_delen(pad, houd, samen, dicht, doel):
        """Maakt van een figuur met skelet een los bestand zonder skelet, 1,7 m hoog, en laadt dat zoals een gebruiker."""
        had = set(bpy.data.objects.keys())
        bpy.ops.import_scene.gltf(filepath=pad)
        dg = C.evaluated_depsgraph_get()
        bron = [o for o in alle() if o.name not in had and len(o.data.polygons) and not o.name.startswith("Icosphere")
                and (houd is None or o.name.split("_")[-1].split(".")[0] in houd)]
        nieuw = []
        for o in bron:
            me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
            me.transform(o.matrix_world)
            if dicht:
                bm = bmesh.new()
                bm.from_mesh(me)
                bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-5)
                bmesh.ops.holes_fill(bm, edges=[e for e in bm.edges if e.is_boundary], sides=0)
                bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
                bm.to_mesh(me)
                bm.free()
            nieuw.append(bpy.data.objects.new("Part_" + o.name.split("_")[-1], me))
        for n in set(bpy.data.objects.keys()) - had - {o.name for o in nieuw}:
            bpy.data.objects.remove(bpy.data.objects[n])
        for o in nieuw:
            sc.collection.objects.link(o)
        C.view_layer.update()
        lo, hi = kader(nieuw)
        f = 1.7 / (hi[2] - lo[2])
        for o in nieuw:
            o.data.transform(Matrix.Scale(f, 4))
            o.data.update()
        C.view_layer.update()
        kies(nieuw[0])
        for o in nieuw:
            o.select_set(True)
        if samen and len(nieuw) > 1:
            bpy.ops.object.join()
            nieuw = [C.view_layer.objects.active]
        if dicht:
            # Een .glb splitst zijn punten en is dus nooit dicht. Dichte losse delen komen uit een .blend of STL's: hier al goed.
            return
        bpy.ops.export_scene.gltf(filepath=doel, use_selection=True, export_format="GLB")
        for o in nieuw:
            bpy.data.objects.remove(o)
        bpy.ops.import_scene.gltf(filepath=doel)

    try:
        t = time.perf_counter()
        werk = tempfile.mkdtemp(prefix="e30-")
        ruimte = next((a.spaces.active for s in bpy.data.screens for a in s.areas if a.type == "VIEW_3D"), None)
        if route == "a":
            klik("klikt Load sample character", "voorbeeld")
            kub, f = bpy.data.objects.get("Cube"), figuur()[0]
            lo, hi = kader([f])
            klo, khi = kader([kub])
            R["voorbeeld_in_kubus"] = all(klo[i] <= lo[i] and hi[i] <= khi[i] for i in range(3))
            if ruimte is not None:      # breedte van het beeld op de afstand van het midden: 72 mm sensor in de 3D-weergave
                R["voorbeeld_pct_van_beeld"] = round(100 * (hi[0] - lo[0]) / (ruimte.region_3d.view_distance * 72 / ruimte.lens), 2)
        else:
            if route == "d":
                bpy.ops.import_scene.gltf(filepath=bestand)
            else:
                losse_delen(bestand, KNIGHT if route.startswith("c") else None, route == "c-een", route == "c-dicht", os.path.join(werk, "figuur.glb"))
            C.view_layer.update()
        R["laden_s"] = round(time.perf_counter() - t, 1)
        a = C.view_layer.objects.active
        lo, hi = kader(figuur())
        R["na_laden"] = {"gekozen": a.name if a else "", "soort": a.type if a else "", "objecten": len(figuur()),
                         "hoogte_mm": round((hi[2] - lo[2]) * sc.unit_settings.scale_length * 1000), "vlakken": sum(len(o.data.polygons) for o in figuur()),
                         "gekozen_mm": round(max(a.dimensions) * sc.unit_settings.scale_length * 1000) if a else 0, "paneel": paneel_nu()}
        plek = zoek_plekken()
        R["plekken"] = {k: [round(c, 4) for c in v] if v else None for k, v in plek.items()}
        bewaar()

        # 1. Meteen op de grote knop, zonder iets aan te wijzen. De cursor staat op de oorsprong.
        plaats("klikt meteen Place joint, cursor nog op de oorsprong")
        kub = bpy.data.objects.get("Cube")
        if kub is not None:
            ob, p = prik(plek["knie 1"].x, plek["knie 1"].z)
            R["kubus_voor_de_knie"] = ob is not None and ob.name == "Cube"
            if R["kubus_voor_de_knie"]:
                sc.cursor.location, staat["cursor_op"] = p, "Cube"
                plaats("wijst de knie aan, maar de startkubus staat ervoor")
            kub.hide_set(True)
            C.view_layer.update()
        # 2. Knie aanwijzen en Place joint, nog zonder Check mesh.
        if route == "c-lijf":
            kies(next(o for o in figuur() if "Body" in o.name))
        cursor(plek["knie 1"], False)
        eerste = plaats("wijst een knie aan, klikt Place joint")
        if not eerste["gesneden"]:
            volg_paneel()
            cursor(plek["knie 1"], False)
            if not plaats("wijst de knie weer aan, klikt Place joint")["gesneden"]:
                cursor(plek["knie 1"], True)
                plaats("kiest eerst het deel onder de knie, klikt Place joint")
        # 3. Verder, eerst zonder het juiste deel aan te klikken.
        for naam in ("knie 2", "elleboog"):
            if plek[naam] is None:
                R["let_op"].append(f"{naam} niet gevonden")
                continue
            cursor(plek[naam], False)
            if not plaats(f"{naam}: kiest geen deel, klikt Place joint")["gesneden"]:
                cursor(plek[naam], True)
                plaats(f"{naam}: kiest eerst het goede deel, klikt Place joint")
        # 4. Exporteren zonder het .blend-bestand te bewaren.
        klik("klikt Export STL, bestand nooit bewaard", "exporteer")
        paden = list(sc.get("cj_laatste_export", []))
        R["export"] = {"bestanden": len(paden), "map": "tijdelijke map" if paden and os.path.dirname(paden[0]).lower().startswith(tempfile.gettempdir().lower())
                       else "andere map" if paden else "", "map_openen_in_paneel": any(r[0] == "op" and r[1] == "wm.path_open" for r in paneel_nu())}
        lo, hi = kader(figuur())
        R["hoogte_eind_mm"] = round((hi[2] - lo[2]) * sc.unit_settings.scale_length * 1000)
        R["rode_bollen_over"] = len(bollen())
        R["klaar"] = True
    except Exception:  # noqa: BLE001
        traceback.print_exc()
        R["fout"] = traceback.format_exc()[-900:]
    finally:
        bewaar()
        sys.stdout.flush()
        os._exit(0 if R.get("klaar") else 1)


# ------------------------------------------------------------------------------------------------ buiten Blender
def bouw(versie):
    """Map met daarin click_joints van deze versie, elke keer vers."""
    import shutil
    kaart = os.path.join(UIT, "bron-" + versie)
    doel = os.path.join(kaart, "click_joints")
    shutil.rmtree(kaart, ignore_errors=True)
    os.makedirs(doel)
    if versie in TAKKEN:
        tar = subprocess.run(["git", "-C", REPO, "-c", "core.autocrlf=false", "archive", f"{TAKKEN[versie]}:{PROD}/click_joints"],
                             capture_output=True, check=True).stdout
        with tarfile.open(fileobj=io.BytesIO(tar)) as t:
            for m in t.getmembers():
                if m.isfile() and not m.name.startswith("betaald/"):
                    with open(os.path.join(doel, os.path.basename(m.name)), "wb") as f:
                        f.write(t.extractfile(m).read())
        return kaart
    with zipfile.ZipFile(ZIP_C) as z:
        z.extractall(doel)
    if versie == "e30":
        with open(os.path.join(HIER, "e30-muren.patch"), "rb") as f:
            patch = f.read().replace(b"\r\n", b"\n")
        k = subprocess.run(["git", "-c", "core.autocrlf=false", "apply", "-p4", "-"], input=patch, cwd=doel, capture_output=True,
                           env=dict(os.environ, GIT_CEILING_DIRECTORIES=kaart))
        with open(os.path.join(doel, "gewricht.py"), encoding="utf-8") as f:
            if k.returncode or "onder_cursor" not in f.read():
                raise SystemExit("FOUT: e30-muren.patch past niet: " + k.stderr.decode(errors="replace"))
    return kaart


def lees(pad):
    try:
        with open(pad, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def tabel(blender, routes, versies):
    regels, mis = [f"Blender {blender}. gewricht = gelukt van 3; geweigerd = klikken zonder resultaat; langst = langste klik in seconden",
                   f"{'route':9}{'versie':7}{'gewricht':>9}{'klikken':>8}{'geweigerd':>10}{'muren':>6}{'langst':>8}{'hoogte mm':>10}{'rode bol':>9}  na laden gekozen"], 0
    uitleg = []
    for r in routes:
        for v in versies:
            u = lees(os.path.join(UIT, f"{blender}__{r}__{v}.json"))
            if not u or not u.get("klaar"):
                mis += 1
                regels.append(f"{r:9}{v:7}  " + ("nog niet gedraaid" if not u else "MISLUKT: " + (u.get("fout") or "zie log").strip().splitlines()[-1][:120]))
                if not u:
                    continue
            s = u["stappen"]
            if u.get("klaar"):
                n = u["na_laden"]
                regels.append(f"{r:9}{v:7}{u['gewrichten']:>9}{len(s):>8}{sum(x['geweigerd'] for x in s):>10}{sum(len(x['muren']) for x in s):>6}"
                              f"{max([x['sec'] for x in s] or [0]):>8.1f}{u['hoogte_eind_mm']:>10}{u['rode_bollen_over']:>9}  {n['gekozen']} ({n['soort']}, {n['gekozen_mm']} mm)")
            uitleg.append(f"\n== route {r}, versie {v}" + (f", let op: {'; '.join(dict.fromkeys(u['let_op']))}" if u["let_op"] else ""))
            for i, x in enumerate(s, 1):
                uitleg.append(f" {i}. {x['wat']} [{x['gekozen']}] -> {'gesneden, ' + str(x.get('passing')) if x['gesneden'] else x['antwoord']}, {x['sec']} s")
                uitleg += [f"      zegt: {m}" for m in x["meldingen"]] + [f"      MUUR: {m}" for m in x["muren"]]
            uitleg += [f"      {k}: {u[k]}" for k in ("voorbeeld_in_kubus", "voorbeeld_pct_van_beeld", "kubus_voor_de_knie", "export") if k in u]
    print("\n".join(regels))
    with open(os.path.join(UIT, f"tabel-{blender}.txt"), "w", encoding="utf-8") as h:
        h.write("\n".join(regels + uitleg) + "\n")
    print(f"Elke klik met melding en muur: {os.path.join(UIT, f'tabel-{blender}.txt')}")
    return 1 if mis else 0


def buiten():
    p = argparse.ArgumentParser()
    p.add_argument("wat", nargs="?", choices=("alles", "droog", "tabel"), default="alles")
    p.add_argument("--blender", choices=("4.2", "5.3"), default="5.3")
    p.add_argument("--alleen", default=",".join(ROUTES))
    p.add_argument("--versie", default="c,e30")
    p.add_argument("--opnieuw", action="store_true")
    p.add_argument("--tijd", type=int, default=1200)
    a = p.parse_args()
    routes, versies = a.alleen.split(","), a.versie.split(",")
    if set(routes) - set(ROUTES) or set(versies) - set(VERSIES):
        print("FOUT: routes:", ", ".join(ROUTES), "| versies:", ", ".join(VERSIES))
        return 2
    os.makedirs(UIT, exist_ok=True)
    if a.wat == "tabel":
        return tabel(a.blender, routes, versies)
    thuis = os.path.expanduser("~").replace("\\", "/")
    blender = f"{thuis}/tools/blender/blender-{ {'4.2': '4.2.23', '5.3': '5.3.0'}[a.blender] }-windows-x64/blender.exe"
    mis = [x for x in [blender, ZIP_C, *(ROUTES[r][0] for r in routes if ROUTES[r][0])] if not os.path.isfile(x)]
    if mis:
        print("FOUT: niet gevonden:", *mis, sep="\n  ")
        return 2
    if a.wat == "droog":
        for v in versies:
            kaart = bouw(v)
            for n in os.listdir(kaart + "/click_joints"):
                if n.endswith(".py"):
                    with open(f"{kaart}/click_joints/{n}", encoding="utf-8") as f:
                        compile(f.read(), n, "exec")
            print(f"goed: {v} staat klaar in {kaart}")
        print(f"GOED: {len(routes) * len(versies)} starts klaar voor Blender {a.blender}")
        return 0
    if "blender.exe" in subprocess.run(["tasklist", "/fi", "imagename eq blender.exe"], capture_output=True, text=True).stdout.lower():
        print("FOUT: er draait al een Blender, wacht tot die klaar is")
        return 3
    slot = f"{thuis}/dortus-lokaal/blender-slot"
    try:
        os.mkdir(slot)
    except FileExistsError:
        print(f"FOUT: Blender-slot is bezet: {slot}")
        return 3
    try:
        kaarten = {v: bouw(v) for v in versies}
        for r in routes:
            for v in versies:
                uit = os.path.join(UIT, f"{a.blender}__{r}__{v}.json")
                if not a.opnieuw and (lees(uit) or {}).get("klaar"):
                    continue
                if os.path.isfile(uit):
                    os.remove(uit)
                env = {k: w for k, w in os.environ.items() if not k.startswith("BLENDER_")}
                env.update(BLENDER_USER_RESOURCES=os.path.join(UIT, "profiel", a.blender), PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
                os.makedirs(env["BLENDER_USER_RESOURCES"], exist_ok=True)
                t = time.time()
                with open(uit[:-5] + ".log", "w", encoding="utf-8") as log:
                    try:
                        subprocess.run([blender, "-b", "--factory-startup", "--python", os.path.abspath(__file__), "--", r, ROUTES[r][0] or "-",
                                        kaarten[v], uit], env=env, stdout=log, stderr=subprocess.STDOUT, timeout=a.tijd)
                    except subprocess.TimeoutExpired:
                        u = dict(lees(uit) or {"stappen": [], "let_op": []}, klaar=False, fout=f"TIJD: na {a.tijd} s gestopt; de klik na de laatste stap duurde te lang")
                        with open(uit, "w", encoding="utf-8") as h:
                            json.dump(u, h, indent=1)
                print(f"{r} {v}: {time.time() - t:.0f} s, {'af' if (lees(uit) or {}).get('klaar') else 'MISLUKT, zie ' + uit[:-5] + '.log'}", flush=True)
    finally:
        os.rmdir(slot)
    return tabel(a.blender, routes, versies)


if __name__ == "__main__":
    if "--" in sys.argv:
        binnen()
    else:
        sys.exit(buiten())
