"""Blender-toets voor stap 0b van d47 (gratis Click Joints 0.1.15), zonder scherm, in 4.2.23 en 5.3.0. Raakt geen echte instellingen.
  python keuring-d47-toets.py droog    kijkt alleen of alle zips en Blenders klaarstaan
  python keuring-d47-toets.py          alles; einde 0 en "UITSLAG: GOED" = door naar stap 1, anders niet uitgeven
Eerst d47-bouw-direct.py draaien. Vier proeven per versie: gratis, direct (elk: 0.1.14 installeren, gewricht, bijwerken naar 0.1.15,
tweede gewricht, export, uit, aan, terug naar 0.1.14), Pro ernaast, en gratis over Pro heen (dat laatste is een melding, geen fout).
Geschreven door de keurder op 24 dec. Eerste run 24 dec 11:23: telde het verborgen origineel mee (4 in plaats van 3).
Sinds 11:30 tellen zichtbare delen, en moet elk verborgen deel de bron zijn van een paar A en B."""
import hashlib
import os
import subprocess
import sys
import tempfile
import tomllib

HIER = os.path.dirname(os.path.abspath(__file__))
HQ = os.path.abspath(os.path.join(HIER, "..", "..", "..", ".."))
UIT = os.path.abspath(os.path.join(HQ, "..", "dortus-uitgaven"))
CONCEPT = os.path.join(HQ, "producten/blender-gewrichten/concept-0115-c")
ZIPS = {
    "gratis14": (f"{UIT}/click-joints-0.1.14/click_joints-0.1.14.zip", "00280f6862d0847597abbfc20efaa12147f676ff31bea774411d66e1716f6f6c"),
    "direct14": (f"{UIT}/click-joints-0.1.14/click_joints_direct-0.1.14.zip", "a40d40675d08ecd3f259fd70c7efdb326e0aa49b4555e7ab19edcd6a94c70091"),
    "gratis15": (f"{UIT}/click-joints-0.1.15/click_joints-0.1.15.zip", "daca3e723f8ff5503b5ea000db3484d0cd48efd5a2dfbd0fe10a13b658600dbf"),
    "direct15": (f"{UIT}/click-joints-0.1.15/click_joints_direct-0.1.15.zip", "c68fc691aa6e0a3d1fd1edd7f154bd41aa39eed35d3b9b1a6e6ea74ee59997b1"),
    "pro": (f"{UIT}/click-joints-pro-1.2.30/click_joints_pro-1.2.30.zip", None)}
PROEVEN = ("gratis", "direct", "pro-ernaast", "over-pro")
fout = 0


def stap(naam, ok, extra=""):
    global fout
    fout += 0 if ok else 1
    print(f"[d47] {'OK' if ok else 'FOUT'} {naam} {extra}".rstrip(), flush=True)


# ---------- in Blender ----------
def in_blender(proef):
    import addon_utils
    import bpy
    from mathutils import Vector
    sys.path.insert(0, CONCEPT)
    from nep_layout import Nep

    def installeer(zip_, repo="user_default", aan=True):
        r = bpy.ops.extensions.package_install_files(filepath=ZIPS[zip_][0], repo=repo, enable_on_install=aan)
        stap(f"installeren {zip_} in {repo}", r == {"FINISHED"}, str(r))

    def manifest(repo="user_default"):
        map_ = next(r.directory for r in bpy.context.preferences.extensions.repos if r.module == repo)
        with open(os.path.join(map_, "click_joints", "blender_manifest.toml"), "rb") as f:
            m = tomllib.load(f)
        return m["name"], m["version"]

    def aan(repo="user_default"):
        return f"bl_ext.{repo}.click_joints" in {a.module for a in bpy.context.preferences.addons}

    def heeft(op):
        return op in dir(bpy.ops.click_joints)

    def delen():
        """Wat de gebruiker ziet. Het deel dat opnieuw is doorgesneden blijft met opzet verborgen staan (gewricht.py regel 3 en 488)."""
        return [o for o in bpy.context.scene.objects if o.get("cj_deel") and o.visible_get()]

    def reserve():
        """Elk verborgen deel moet echt de bron zijn van precies twee zichtbare delen, A en B; iets anders is een los stuk."""
        weg = [o for o in bpy.context.scene.objects if o.get("cj_deel") and not o.visible_get()]
        return len(weg), all(sorted(d["cj_deel"] for d in delen() if d.get("cj_bron") == o.name) == ["A", "B"] for o in weg)

    def gewricht(ob, kant, plek, verwacht):
        """Elleboog zoals in e2e/toetsen_voorbeeld.py: cursor in de onderarm, as langs de arm."""
        c = bpy.context.scene.cursor
        c.location = plek + Vector((46 * kant, 0, 80)) * 0.001
        c.rotation_mode = "QUATERNION"
        c.rotation_quaternion = Vector((kant, 0, 0)).to_track_quat("Z", "Y")
        for o in bpy.context.view_layer.objects:
            if o is not None:
                o.select_set(False)
        ob.select_set(True)
        bpy.context.view_layer.objects.active = ob
        try:
            r = bpy.ops.click_joints.plaats()
        except RuntimeError as e:
            r = str(e).strip()[:200]
        stap(f"gewricht geplaatst, {verwacht} delen", r == {"FINISHED"} and len(delen()) == verwacht, f"{r}, {len(delen())}")
        stap("verborgen reserve klopt", reserve() == (verwacht - 2, True), str(reserve()))

    def bijwerken(soort):
        eigen = "bl_ext.user_default.click_joints"
        installeer(soort + "14")
        stap("0.1.14 staat aan", aan() and heeft("plaats") and manifest()[1] == "0.1.14", str(manifest()))
        bpy.context.scene.cursor.location = (0, 0, 0)
        stap("voorbeeld laden", bpy.ops.click_joints.voorbeeld() == {"FINISHED"})
        figuur = bpy.context.view_layer.objects.active
        plek = figuur.location.copy()
        inst = bpy.context.scene.click_joints
        inst.as_bron, inst.uit_elkaar, inst.voxel_mm = "CURSOR", False, 0.7
        gewricht(figuur, 1, plek, 2)

        installeer(soort + "15")
        stap("bijgewerkt en nog aan", aan() and heeft("plaats") and manifest()[1] == "0.1.15", str(manifest()))
        inst = bpy.context.scene.click_joints
        stap("eigen instelling en delen blijven", abs(inst.voxel_mm - 0.7) < 1e-4 and len(delen()) == 2)
        stap("Pro-knoppen alleen in de eigen versie", heeft("pro_slot") == (soort == "direct"))
        stap("geen betaalde functies", not any(map(heeft, ("plaats_scharnier", "figuur_uit_rig", "testkaart"))))
        paneel = bpy.types.CLICK_JOINTS_PT_paneel
        nep = Nep()
        # Elk deel rechtstreeks: bij de winkelzip is draw de verzamelaar van Blender (draw_ls), en die wil een echte layout
        for deel in getattr(paneel.draw, "_draw_funcs", [paneel.draw]):
            deel(type("P", (), {"layout": nep})(), bpy.context)
        labels = [r[1] for r in nep.log if r[0] == "label"]
        stap("paneel tekent met First steps", "First steps: two knees" in labels)
        haken = [f for f in getattr(paneel.draw, "_draw_funcs", []) if f.__name__ == "teken"]
        stap("Pro-blok hangt er precies goed onder", len(haken) == (1 if soort == "direct" else 0), str(len(haken)))
        gewricht(max(delen(), key=lambda o: o.dimensions.z), -1, plek, 3)
        inst.exportmap = tempfile.mkdtemp(prefix="d47-stl-") + os.sep
        r = bpy.ops.click_joints.exporteer()
        stl = [os.path.join(inst.exportmap, n) for n in os.listdir(inst.exportmap)]
        stap("export geeft 3 gevulde STL's", r == {"FINISHED"} and len(stl) == 3 and all(os.path.getsize(p) > 1000 for p in stl), str(len(stl)))
        addon_utils.disable(eigen, default_set=True)
        stap("uit: knoppen en paneel weg", not aan() and not heeft("plaats") and not hasattr(bpy.types, "CLICK_JOINTS_PT_paneel"))
        addon_utils.enable(eigen, default_set=True)
        stap("weer aan", aan() and heeft("plaats"))
        installeer(soort + "14")
        stap("terug naar 0.1.14 kan, delen blijven", aan() and heeft("plaats") and manifest()[1] == "0.1.14" and len(delen()) == 3 and reserve() == (1, True))

    if proef in ("gratis", "direct"):
        bijwerken(proef)
    elif proef == "pro-ernaast":
        installeer("gratis14")
        bpy.ops.preferences.extension_repo_add(name="cj_pro", type="LOCAL")
        repo = bpy.context.preferences.extensions.repos[-1].module
        installeer("pro", repo)
        stap("Pro aan, gratis uit", aan(repo) and not aan())
        installeer("gratis15", aan=False)     # zoals de knop Update: een extensie die uit staat, blijft uit
        stap("na bijwerken van gratis: Pro nog aan, gratis uit", aan(repo) and not aan() and heeft("plaats_scharnier"))
        stap("gratis is 0.1.15", manifest()[1] == "0.1.15", str(manifest()))
    else:
        installeer("pro")
        installeer("direct15")
        naam = manifest()[0]
        print(f"[d47] LET OP gratis over Pro heen in dezelfde bron: nu staat er {naam!r}"
              + ("" if naam.endswith("Pro") else ", Pro is weg tot de koper zijn Pro-zip opnieuw installeert"), flush=True)
        stap("gratis werkt daarna", aan() and heeft("plaats"))


# ---------- daarbuiten ----------
def start():
    thuis = os.path.expanduser("~")
    blenders = [f"{thuis}/tools/blender/blender-{v}-windows-x64/blender.exe" for v in ("4.2.23", "5.3.0")]
    for pad, som in ZIPS.values():
        if not os.path.isfile(pad):
            sys.exit("FOUT: ontbreekt: " + pad)
        with open(pad, "rb") as f:
            if som and hashlib.sha256(f.read()).hexdigest() != som:
                sys.exit("FOUT: andere sha256: " + pad)
    for b in blenders:
        if not os.path.isfile(b):
            sys.exit("FOUT: ontbreekt: " + b)
    if "droog" in sys.argv:
        print("GOED: zips en Blenders staan klaar")
        return 0
    slot = f"{thuis}/dortus-lokaal/blender-slot"
    try:
        os.mkdir(slot)
    except FileExistsError:
        sys.exit("FOUT: Blender-slot is bezet: " + slot)
    slecht = []
    try:
        for b in blenders:
            for proef in PROEVEN:
                kop = f"{b.split('blender-')[1][:6].strip('-w')} {proef}"
                werk = tempfile.mkdtemp(prefix="d47-toets-")
                env = {k: v for k, v in os.environ.items() if not k.startswith("BLENDER_")}
                env.update(BLENDER_USER_RESOURCES=werk, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
                try:
                    p = subprocess.run([b, "-b", "--factory-startup", "--offline-mode", "--python-exit-code", "1", "--python", os.path.abspath(__file__),
                                        "--", proef], env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=900)
                    code, uit = p.returncode, p.stdout.decode("utf-8", "replace")
                except subprocess.TimeoutExpired as e:
                    code, uit = "te lang", (e.stdout or b"").decode("utf-8", "replace")
                with open(os.path.join(werk, "blender.log"), "w", encoding="utf-8") as f:
                    f.write(uit)
                print(f"== {kop}: code {code}, log {werk}")
                print("\n".join(r for r in uit.splitlines() if r.startswith("[d47]")))
                if code != 0 or "[d47] KLAAR 0 FOUT" not in uit or "Traceback" in uit:
                    slecht.append(kop)
    finally:
        os.rmdir(slot)
    print("UITSLAG: " + ("NIET UITGEVEN, kijk naar " + ", ".join(slecht) if slecht else "GOED"))
    return 1 if slecht else 0


if "bpy" in sys.modules:
    in_blender(sys.argv[sys.argv.index("--") + 1])
    print(f"[d47] KLAAR {fout} FOUT", flush=True)
    sys.exit(1 if fout else 0)
sys.exit(start())
