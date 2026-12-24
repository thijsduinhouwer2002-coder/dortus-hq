"""E18: komt een tweede gewricht op een in beeld verschoven deel op de goede plek? Zonder scherm, in Blender 4.2 en 5.3.
  python e18-exploded-proef.py         beide versies, 0.1.15-b zoals hij is (NU) en met e18-exploded.patch (HERSTELD)
  python e18-exploded-proef.py 5.3     alleen die versie
  python e18-exploded-proef.py droog   zip en patch nakijken, zonder Blender
Code 0: de proef draaide helemaal, NU toont de fout en HERSTELD niet. Code 1: iets anders, lees de tabel. Code 2 of 3: niet gestart.
Schrijft alleen in een nieuwe tijdelijke map. Dit ene bestand draait buiten (starten) en binnen Blender (meten)."""
import json
import os
import subprocess
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
KNIE1, KNIE2, ELLEBOOG = (11.0, 26.0), (-11.0, 26.0), (36.0, 80.0)      # (x, z) in mm, uit voorbeeld.py
GEVALLEN = (  # naam, plek, Exploded view, Bend, hoe
    ("knie 2, Exploded uit", KNIE2, False, 0, "knop"),
    ("knie 2, Exploded aan", KNIE2, True, 0, "knop"),
    ("elleboog, Exploded uit", ELLEBOOG, False, 0, "knop"),
    ("elleboog, Exploded aan", ELLEBOOG, True, 0, "knop"),
    ("knie 2, uit, Bend 15", KNIE2, False, 15, "knop"),
    ("knie 2, aan, Bend 15", KNIE2, True, 15, "knop"),
    ("knie 2, script (echte plek), aan", KNIE2, True, 0, "script"),
    ("knie 2, cursor gezet, dan pas uit", KNIE2, True, 0, "laat uit"),
)
FOUT_NU = {"knie 2, Exploded aan", "elleboog, Exploded aan"}    # hier hoort NU mis te gaan
NIET_GEEIST = {"knie 2, cursor gezet, dan pas uit"}             # dit lost de patch niet op, alleen ter info


def binnen():
    import time
    import traceback
    from types import SimpleNamespace
    import bmesh
    import bpy
    from mathutils import Vector
    kaart, uit = sys.argv[sys.argv.index("--") + 1:][:2]
    sys.path.insert(0, kaart)
    import click_joints
    from click_joints import gewricht, uit_elkaar
    click_joints.register()
    C, scene = bpy.context, bpy.context.scene
    inst = scene.click_joints
    mm = 1.0 / (scene.unit_settings.scale_length * 1000.0)
    KIJK = Vector((0, 1, 0))                                    # vooraanzicht, het gezicht staat naar -Y
    heeft = "in_beeld" in bpy.ops.click_joints.plaats.get_rna_type().properties
    R = {"blender": bpy.app.version_string, "gevallen": []}

    def ververs():
        C.view_layer.update()

    def actief(ob):
        for o in C.view_layer.objects:
            if o is not None:
                o.select_set(False)
        ob.hide_set(False)
        ob.select_set(True)
        C.view_layer.objects.active = ob
        ververs()

    def plaats(knop):
        """knop: zoals een klik (invoke zet in_beeld). Zonder venster slaat Blender invoke over, dus hier zelf meegeven."""
        voor = set(bpy.data.objects.keys())
        t = time.time()
        extra = {"in_beeld": True} if knop and heeft else {}
        try:
            antwoord = ",".join(bpy.ops.click_joints.plaats(kijk_richting=KIJK, **extra))
        except RuntimeError as e:
            antwoord = "ERROR " + str(e).strip()[:120]
        ververs()
        return antwoord, [o for o in bpy.data.objects if o.name not in voor], time.time() - t

    def huid(ob, x, z):
        """Punt op de voorkant van het deel, op de echte plek: daar klikt iemand die van voren kijkt."""
        m = uit_elkaar.echte_matrix(ob)
        terug = m.inverted()
        o = terug @ Vector((x * mm, -1000 * mm, z * mm))
        raak, p, *_ = ob.ray_cast(o, (terug.to_3x3() @ KIJK).normalized())
        if not raak:
            raise RuntimeError(f"straal mist het deel op {x}, {z}")
        return m @ p

    def keur(ob):
        """(randen zonder precies twee vlakken, losse stukken)"""
        bm = bmesh.new()
        bm.from_mesh(ob.data)
        fout = sum(1 for e in bm.edges if len(e.link_faces) != 2)
        gezien, stukken = set(), 0
        for v in bm.verts:
            if v.index in gezien:
                continue
            stukken += 1
            rij = [v]
            gezien.add(v.index)
            while rij:
                for e in rij.pop().link_edges:
                    for w in e.verts:
                        if w.index not in gezien:
                            gezien.add(w.index)
                            rij.append(w)
        bm.free()
        return fout, stukken

    def meet(nieuw):
        delen = [o for o in nieuw if o.get("cj_deel") in ("A", "B")]
        if len(delen) != 2:
            return None, None
        return Vector(delen[0]["cj_centrum"]) / mm, [keur(o) for o in delen]

    try:
        for o in list(bpy.data.objects):
            bpy.data.objects.remove(o)
        scene.cursor.location = (0, 0, 0)
        bpy.ops.click_joints.voorbeeld()
        figuur = C.view_layer.objects.active
        R["standaard_aan"] = bool(inst.uit_elkaar)
        scene.cursor.location = huid(figuur, *KNIE1)
        antwoord, nieuw, duur = plaats(True)
        c, dicht = meet(nieuw)
        if c is None:
            raise RuntimeError(f"knie 1 mislukt: {antwoord}")
        lijf = next(o for o in nieuw if o["cj_deel"] == "B")
        R["knie1"] = {"z": c.z, "dicht": dicht, "duur": duur, "kogel_mm": 2 * lijf["cj_kogel_r"] / mm,
                      "verschoven_mm": lijf.delta_location.length / mm, "hoogte_B_mm": lijf.dimensions.z / mm}
        ref = {}
        for naam, plek, aan, bend, hoe in GEVALLEN:
            inst.uit_elkaar, inst.pose_graden = aan, bend
            actief(lijf)
            echt = huid(lijf, *plek)
            beeld = lijf.matrix_world @ uit_elkaar.echte_matrix(lijf).inverted() @ echt
            _, _, _, _, geraakt, _ = scene.ray_cast(C.evaluated_depsgraph_get(), beeld - KIJK * 1000 * mm, KIJK)
            scene.cursor.location = echt if hoe == "script" else beeld
            if hoe == "laat uit":
                inst.uit_elkaar = False
                ververs()
            antwoord, nieuw, duur = plaats(hoe != "script")
            c, dicht = meet(nieuw)
            if naam.endswith("Exploded uit") and c is not None:
                ref[plek] = c
            g = {"naam": naam, "antwoord": antwoord, "duur": duur, "cursor_naast_mm": (beeld - echt).length / mm, "dicht": dicht,
                 "zichtbaar": geraakt is not None and geraakt.name == lijf.name, "naast_mm": None, "z": c.z if c else None}
            if c is not None and plek in ref:
                g["naast_mm"] = (c - ref[plek]).length
            R["gevallen"].append(g)
            print("[e18]", json.dumps(g), flush=True)
            for o in nieuw:
                me = o.data
                bpy.data.objects.remove(o)
                if me is not None and me.users == 0:
                    bpy.data.meshes.remove(me)
            if "cj_te_dicht_mm" in lijf:
                del lijf["cj_te_dicht_mm"]
        if heeft:       # de knop zelf: invoke moet in_beeld aanzetten en dan gewoon uitvoeren
            nep = SimpleNamespace(in_beeld=False, execute=lambda _c: {"FINISHED"})
            R["invoke"] = gewricht.CLICK_JOINTS_OT_plaats.invoke(nep, C, None) == {"FINISHED"} and nep.in_beeld
        R["klaar"] = True
    except Exception:       # noqa: BLE001
        traceback.print_exc()
        R["fout"] = traceback.format_exc()[-600:]
    with open(uit, "w", encoding="utf-8") as f:
        json.dump(R, f, indent=1)
    sys.stdout.flush()
    os._exit(0 if R.get("klaar") else 1)


def goed(g):
    """Op de goede plek (0,5 mm; met Bend 2 mm, want dan kijk je schuin op het deel), dicht en elk deel een stuk."""
    return (g["naast_mm"] is not None and g["naast_mm"] <= (2.0 if "Bend" in g["naam"] else 0.5)
            and all(f == 0 and s == 1 for f, s in g["dicht"]))


def oordeel(r, hersteld):
    """Lijst met wat anders is dan verwacht. Leeg is goed."""
    if not r.get("klaar"):
        return ["proef niet afgemaakt: " + r.get("fout", "zie log").strip().splitlines()[-1]]
    uit = [] if r["standaard_aan"] else ["Exploded view staat niet standaard aan"]
    for g in r["gevallen"]:
        if g["naam"] in NIET_GEEIST:
            continue
        if hersteld and not goed(g):
            uit.append(f"{g['naam']}: nog niet goed")
        if not hersteld and g["naam"] in FOUT_NU and goed(g):
            uit.append(f"{g['naam']}: ging NU al goed, het vermoeden klopt niet")
        if not hersteld and (g["naam"].endswith("Exploded uit") or "script" in g["naam"]) and not goed(g):
            uit.append(f"{g['naam']}: hoort NU al goed te gaan")
    if hersteld and not r.get("invoke"):
        uit.append("de knop (invoke) zet in_beeld niet aan")
    return uit


def tabel(kop, r):
    print(f"\n== {kop}")
    if "knie1" in r:
        k = r["knie1"]
        print(f"   na knie 1: kogel {k['kogel_mm']:.1f} mm, bovenlijf {k['verschoven_mm']:.1f} mm verschoven in beeld")
    print(f"   {'geval':34} {'naast':>9} {'hoogte':>8}  {'dicht':5} {'heel':4}  uitslag")
    for g in r.get("gevallen", []):
        naast = f"{g['naast_mm']:.2f} mm" if g["naast_mm"] is not None else "geen"
        z = f"{g['z']:.1f}" if g["z"] is not None else "-"
        d = g["dicht"] or []
        dicht, heel = ("ja" if all(f == 0 for f, _ in d) else "NEE", "ja" if all(s == 1 for _, s in d) else "NEE") if d else ("-", "-")
        woord = "goed" if goed(g) else "geweigerd" if g["naast_mm"] is None else "FOUT"
        extra = "" if g["zichtbaar"] else "  (plek van voren niet zichtbaar)"
        print(f"   {g['naam']:34} {naast:>9} {z:>8}  {dicht:5} {heel:4}  {woord}{extra}")


def buiten():
    import shutil
    import tempfile
    import zipfile
    thuis = os.path.expanduser("~").replace("\\", "/")
    blenders = {v: f"{thuis}/tools/blender/blender-{n}-windows-x64/blender.exe" for v, n in (("4.2", "4.2.23"), ("5.3", "5.3.0"))}
    zip_ = os.path.join(HIER, "..", "..", "..", "..", "producten", "blender-gewrichten", "concept-0115-b", "click_joints-0.1.15.zip")
    keuze = [a for a in sys.argv[1:] if a != "droog"] or list(blenders)
    if any(k not in blenders for k in keuze) or not all(os.path.isfile(blenders[k]) for k in keuze if k in blenders):
        print("FOUT: kies 4.2, 5.3 of niets, en Blender moet er staan")
        return 2
    basis = tempfile.mkdtemp(prefix="e18-")
    for soort in ("NU", "HERSTELD"):
        doel = os.path.join(basis, soort, "click_joints")
        with zipfile.ZipFile(zip_) as z:
            z.extractall(doel)
        if soort == "HERSTELD":
            with open(os.path.join(HIER, "e18-exploded.patch"), "rb") as f:
                patch = f.read().replace(b"\r\n", b"\n")
            env = dict(os.environ, GIT_CEILING_DIRECTORIES=basis)
            k = subprocess.run(["git", "apply", "-p4", "-"], input=patch, cwd=doel, env=env, capture_output=True)
            with open(os.path.join(doel, "gewricht.py"), encoding="utf-8") as f:
                tekst = f.read()
            if k.returncode or "in_beeld" not in tekst:
                print("FOUT: de patch past niet:", k.stderr.decode(errors="replace"))
                return 2
            compile(tekst, "gewricht.py", "exec")
    if "droog" in sys.argv:
        shutil.rmtree(basis)
        print("GOED: zip, patch en Blender staan klaar voor " + ", ".join(keuze))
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
    anders = []
    try:
        for v in keuze:
            for soort in ("NU", "HERSTELD"):
                kaart, uit = os.path.join(basis, soort), os.path.join(basis, f"{v}-{soort}.json")
                env = {k: w for k, w in os.environ.items() if not k.startswith("BLENDER_")}
                env.update(BLENDER_USER_RESOURCES=os.path.join(basis, "profiel"), PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
                with open(uit[:-5] + ".log", "w", encoding="utf-8") as log:
                    try:
                        subprocess.run([blenders[v], "-b", "--factory-startup", "--python", os.path.abspath(__file__), "--", kaart, uit],
                                       env=env, stdout=log, stderr=subprocess.STDOUT, timeout=900)
                    except subprocess.TimeoutExpired:
                        log.write("\nTIJD: na 15 minuten gestopt\n")
                r = {}
                if os.path.isfile(uit):
                    with open(uit, encoding="utf-8") as f:
                        r = json.load(f)
                tabel(f"Blender {v}, {soort}", r)
                anders += [f"{v} {soort}: {t}" for t in oordeel(r, soort == "HERSTELD")]
    finally:
        os.rmdir(slot)
    print("\n" + ("ANDERS DAN VERWACHT:\n   " + "\n   ".join(anders) if anders else
                  "ZOALS VERWACHT: de fout is er in 0.1.15-b, en de patch lost hem op"))
    print(f"Logs en cijfers: {basis}")
    return 1 if anders else 0


if __name__ == "__main__":
    if "bpy" in sys.modules or os.path.basename(sys.executable).lower().startswith("blender") or "--" in sys.argv:
        binnen()
    else:
        sys.exit(buiten())
