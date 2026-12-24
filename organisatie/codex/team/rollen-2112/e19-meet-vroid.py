"""E19: hoeveel van de 9 gewrichten zet Pro bij aangeklede VRoid-figuren, en helpt een andere maat, blokje of versie?

  python -B -X utf8 e19-meet-vroid.py --plan              wat er gemeten gaat worden, zonder Blender
  python -B -X utf8 e19-meet-vroid.py --fase 1            zes figuren met 1.2.30 op 300 mm, plus D en E als controle (8 runs)
  python -B -X utf8 e19-meet-vroid.py --fase 2            broekspijpen uit elkaar gezet voor Make watertight (7 runs)
  python -B -X utf8 e19-meet-vroid.py --fase 3            zelfde als fase 1 met main, PR 1276 en PR 1275 (24 runs)
  python -B -X utf8 e19-meet-vroid.py --fase 4            250, 300 en 400 mm met blokjes 0,5, 0,62 en 0,8 mm (42 runs)
  python -B -X utf8 e19-meet-vroid.py --tabel             tabel over wat er ligt, zonder Blender
Extra: --alleen <figuur>  --opnieuw  --tijd <seconden per run>  --wacht <minuten op het slot>
Een Blender per run, met het gedeelde slot. Onderbroken? Opnieuw starten gaat verder. Stoppen: bestand STOP in de uitvoermap.
Uitvoer: dortus-uitgaven/e19-vroid-2412/ (json en log per run, tabel.md). Wijzigt niets in de repo of in de Blender van Thijs.
Het bouwt main en de twee PR-versies zelf uit de vaste commits hieronder (git archive, alleen lezen)."""
import argparse
import contextlib
import ctypes
import io
import json
import os
import re
import subprocess
import sys
import tarfile
import time
import zipfile

HIER = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HIER, *[".."] * 4))
UITG = "C:/Users/thijs/Projects/dortus-uitgaven"
BLENDER = "C:/Users/thijs/Tools/blender/blender-5.3.0-windows-x64/blender.exe"
SLOT = "C:/Users/thijs/dortus-lokaal/blender-slot"
VERSIES = {"1.2.30": UITG + "/click-joints-pro-1.2.30/click_joints_pro-1.2.30.zip",
           "main": "aeb8cdf580dbf589c87dc8ea3e642368562255a5",  # 1.2.30 plus de schil van 16 dec: de basis van beide PR's
           "pr1276": "0c2b4a66d70f8b40907995478a8e2d3cbf22c403",
           "pr1275": "33cfccad11eacbd6f541b85fd107cca6721993ea"}
# Volgorde en uitslag van het cloudproject; welke figuur bij welk cijfer hoort is afgeleid van de kleding (GOK), B staat vast.
ZES = {"Victoria_Rubin": 8, "Sendagaya_Shino": 6, "Sakurada_Fumiriya": 3, "AvatarSample_C": 3, "AvatarSample_A": 2,
       "AvatarSample_B": 0}
CONTROLE = {"D": 9, "E": 9}
MAX_VOXELS = 600  # gesloten.py: hooguit zoveel blokjes op de langste zijde, anders maakt Pro het blokje groter


def plan(fase):
    r = []
    if fase == 1:
        r = [(f, "1.2.30", 300, 0.5, "gewoon") for f in [*ZES, *CONTROLE]]
    elif fase == 2:  # HairSample_Male is niet gebruikt om de oorzaak te vinden: de voorspelling is dat zijn knieen nu al lukken
        r = [("HairSample_Male", "1.2.30", 300, 0.5, "gewoon")]
        r += [(f, "1.2.30", 300, 0.5, "kier") for f in ("Sakurada_Fumiriya", "AvatarSample_A", "AvatarSample_C",
                                                       "AvatarSample_B", "HairSample_Male", "D")]
    elif fase == 3:
        r = [(f, v, 300, 0.5, "gewoon") for v in ("main", "pr1276", "pr1275") for f in [*ZES, *CONTROLE]]
    elif fase == 4:
        for h in (300, 250, 400):
            gehad = set()
            for v in (0.5, 0.62, 0.8):
                echt = round(max(v, h / MAX_VOXELS), 3)  # op 400 mm worden 0,5 en 0,62 allebei 0,67
                if echt in gehad or (h, v) == (300, 0.5):
                    continue
                gehad.add(echt)
                r += [(f, "1.2.30", h, v, "gewoon") for f in ZES]
    return r


def naam(run):
    f, v, h, vox, var = run
    return f"{f}__{v}__{h}__{vox}__{var}"


# ------------------------------------------------------------------------------------------------ binnen Blender
def binnen():
    import importlib
    import bmesh
    import bpy
    pad, zip_, vrm, hoogte, voxel, variant = sys.argv[sys.argv.index("--") + 1:][:6]
    hoogte, voxel, t0 = float(hoogte), float(voxel), time.time()
    u = {"status": "BEZIG"}

    def bewaar(**k):
        u.update(k, sec=round(time.time() - t0, 1))
        with open(pad, "w", encoding="utf-8") as f:
            json.dump(u, f, indent=1, ensure_ascii=False)

    def kies(obs, actief):
        for o in bpy.context.view_layer.objects:
            if o is not None:
                o.select_set(False)
        for o in obs:
            o.select_set(True)
        bpy.context.view_layer.objects.active = actief
        bpy.context.view_layer.update()

    bpy.ops.extensions.package_install_files(filepath=zip_, repo="user_default", enable_on_install=True)
    if not hasattr(bpy.types, "CLICK_JOINTS_OT_figuur_uit_rig"):
        raise RuntimeError("Pro niet geladen")
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    us = bpy.context.scene.unit_settings
    us.system, us.scale_length, us.length_unit = "METRIC", 0.001, "MILLIMETERS"
    # Zoals levering/maak_kit.py: Bone Dir Temperance, hoogte op het lijf, meshes samen, Make watertight, Figure from rig.
    bpy.ops.import_scene.gltf(filepath=vrm, bone_heuristic="TEMPERANCE")
    for o in list(bpy.context.scene.objects):
        if o.name.startswith("Icosphere"):
            bpy.data.objects.remove(o)
    rig = next(o for o in bpy.context.scene.objects if o.type == "ARMATURE")
    meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"]
    body = bpy.data.objects.get("Body") or max(meshes, key=lambda o: len(o.data.polygons))
    bpy.context.view_layer.update()
    rig.scale = rig.scale * (hoogte / body.dimensions.z)
    bpy.context.view_layer.update()
    kies(list(bpy.context.scene.objects), rig)
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)

    def kop(bot):
        return rig.matrix_world @ rig.pose.bones[bot].head
    heup, knie = {k: kop(f"J_Bip_{k}_UpperLeg") for k in "LR"}, {k: kop(f"J_Bip_{k}_LowerLeg") for k in "LR"}
    if variant == "kier":  # elk punt van een been minstens 1 mm aan zijn eigen kant van het midden, onder het kruis
        mid = (heup["L"].x + heup["R"].x) / 2
        kant = {k: (1 if heup[k].x > mid else -1) for k in "LR"}
        n = 0
        for o in meshes:
            groep = {}
            for g in o.vertex_groups:
                m = re.match(r"J_Bip_([LR])_(UpperLeg|LowerLeg|Foot|ToeBase)", g.name)
                if m:
                    groep[g.index] = m.group(1)
            if not groep:
                continue
            if o.data.shape_keys:
                o.shape_key_clear()
            inv, mw = o.matrix_world.inverted(), o.matrix_world.copy()
            for v in o.data.vertices:
                w = {"L": 0.0, "R": 0.0}
                for g in v.groups:
                    if g.group in groep:
                        w[groep[g.group]] += g.weight
                k = max(w, key=w.get)
                p = mw @ v.co
                if w[k] > 0.3 and p.z < heup["L"].z - 0.047 * hoogte and (p.x - mid) * kant[k] < 1.0:
                    p.x = mid + kant[k]
                    v.co = inv @ p
                    n += 1
        u["kier_punten"] = n
    kies(meshes, body)
    if len(meshes) > 1:
        bpy.ops.object.join()
    body = bpy.context.view_layer.objects.active
    inst = bpy.context.scene.click_joints
    inst.voxel_mm = voxel
    try:
        bpy.ops.click_joints.maak_gesloten()
    except RuntimeError as e:
        u["dicht_geweigerd"] = str(e).strip()[:400]
    body = bpy.context.view_layer.objects.active
    if not any(m.type == "ARMATURE" for m in body.modifiers):
        body.modifiers.new("Armature", "ARMATURE").object = rig
    inst.speling_mm, inst.as_bron, inst.uit_elkaar, inst.kogel_auto = 0.2, "CURSOR", False, True
    bewaar(vlakken=len(body.data.polygons), voxel_echt=round(float(body.get("cj_voxel", 0)), 3),
           maat=[round(x, 1) for x in body.dimensions])

    # Zitten de benen aan elkaar? Doorsnede op kniehoogte en halverwege de dij: ligt links in dezelfde lus als rechts?
    def benen(z):
        bm = bmesh.new()
        bm.from_mesh(body.data)
        bm.transform(body.matrix_world)
        r = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, z), plane_no=(0, 0, 1),
                                   clear_inner=True, clear_outer=True)["geom_cut"]
        bm.verts.index_update()
        ouder = {v: v for v in r if isinstance(v, bmesh.types.BMVert)}

        def top(v):
            while ouder[v] is not v:
                ouder[v] = v = ouder[ouder[v]]
            return v
        for e in r:
            if isinstance(e, bmesh.types.BMEdge):
                ouder[top(e.verts[0])] = top(e.verts[1])
        lus = {}
        for v in ouder:
            lus.setdefault(top(v), []).append(v.co.x)
        kader = [(min(x), max(x)) for x in lus.values() if max(x) - min(x) > 0.01 * hoogte]
        bm.free()
        return {"lussen": len(kader), "samen": any(a < min(knie["L"].x, knie["R"].x) and b > max(knie["L"].x, knie["R"].x)
                                                   for a, b in kader)}
    try:
        u["bij_knie"] = benen(knie["L"].z)
        u["halve_dij"] = benen((knie["L"].z + heup["L"].z) / 2)
    except Exception as e:  # noqa: BLE001  de telling van gewrichten gaat voor
        u["benen_fout"] = repr(e)[:200]
    bewaar()
    kies([body], body)
    fignaam = body.name
    try:
        u["knop"] = str(bpy.ops.click_joints.figuur_uit_rig())
    except RuntimeError as e:
        u["knop"] = "fout: " + str(e).strip()[:400]
    fig = importlib.import_module("bl_ext.user_default.click_joints.betaald.figuur")
    ges = importlib.import_module("bl_ext.user_default.click_joints.gesloten")
    eigen = [o for o in bpy.context.scene.objects if o.get("cj_figuur") == fignaam and o.type == "MESH"]
    delen = [o for o in eigen if o.visible_get()]
    over = next((o["cj_rig_overgeslagen"] for o in delen + eigen if o.get("cj_rig_overgeslagen")), "")
    alle = fig.figuur_gewrichten(bpy.context.scene.objects, fignaam)
    bewaar(gewrichten=[fig.regel(x) for x in alle], aantal=len(alle), overgeslagen=over, delen=len(delen),
           open=[o.name for o in delen if not ges.is_gesloten(o)[0]], status="KLAAR")
    print("E19 KLAAR", len(alle), "gewrichten; overgeslagen:", over, flush=True)


# ------------------------------------------------------------------------------------------------ buiten Blender
def zeg(*x):
    print(time.strftime("%H:%M"), *x, flush=True)


def lees(pad):
    try:
        with open(pad, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def schrijf(pad, u):
    with open(pad + ".deel", "w", encoding="utf-8") as f:
        json.dump(u, f, indent=1, ensure_ascii=False)
    os.replace(pad + ".deel", pad)


def zip_van(versie, uit):
    """Pad van de zip; een PR-versie wordt een keer gebouwd zoals e2e/maak_zip.sh betaald."""
    bron = VERSIES[versie]
    if os.path.exists(bron):
        return bron
    doel = os.path.join(uit, f"click_joints_{versie}_{bron[:8]}.zip")
    if os.path.exists(doel):
        return doel
    p = "producten/blender-gewrichten"
    tar = subprocess.run(["git", "-C", REPO, "-c", "core.autocrlf=false", "archive", f"{bron}:{p}", "click_joints", "kern",
                          "e2e/betaald/init_betaald.py"], capture_output=True, check=True).stdout
    best = {}
    with tarfile.open(fileobj=io.BytesIO(tar)) as t:
        for m in t.getmembers():
            if m.isfile():
                best[m.name] = t.extractfile(m).read()
    uitz = {}
    for n, b in best.items():
        if n.startswith("click_joints/"):
            uitz[n[13:]] = b
        elif n.startswith("kern/") and not n.startswith("kern/tests/"):
            uitz[n] = b
    uitz["__init__.py"] += best["e2e/betaald/init_betaald.py"]
    m = uitz["blender_manifest.toml"].decode("utf-8")
    m = re.sub(r"(?m)^name = .*", 'name = "Click Joints Pro"', m)
    uitz["blender_manifest.toml"] = re.sub(r"(?m)^version = .*", 'version = "1.2.31"', m).encode("utf-8")
    with zipfile.ZipFile(doel + ".deel", "w", zipfile.ZIP_DEFLATED) as z:
        for n in sorted(uitz):
            z.writestr(n, uitz[n])
    os.replace(doel + ".deel", doel)
    return doel


class _Mem(ctypes.Structure):
    _fields_ = [("n", ctypes.c_ulong), ("load", ctypes.c_ulong)] + [(x, ctypes.c_ulonglong) for x in "abcdefg"]


def vrij_mb():
    m = _Mem()
    m.n = ctypes.sizeof(m)
    ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
    return m.b // 2 ** 20


def loopt(filter_, woord):
    r = subprocess.run(["tasklist", "/FI", filter_, "/NH"], capture_output=True, text=True, errors="replace")
    return woord in r.stdout.lower()


@contextlib.contextmanager
def blenderslot(a):
    """Het slot is een map (mkdir). Een slot van een ander raken we nooit aan; een eigen slot na een harde stop wel."""
    merk, begin, n = os.path.join(a.uit, "slot-is-van-ons.json"), time.time(), 0
    m = lees(merk)
    if m:
        if m["pid"] != os.getpid() and loopt(f"PID eq {m['pid']}", "python"):
            raise SystemExit(f"Deze meting draait al (proces {m['pid']}).")
        if os.path.isdir(a.slot) and os.stat(a.slot).st_mtime_ns == m["tijd"] and not loopt("IMAGENAME eq blender.exe", "blender.exe"):
            os.rmdir(a.slot)
        os.remove(merk)
    while True:
        if os.path.exists(os.path.join(a.uit, "STOP")):
            raise SystemExit("STOP gevonden. Haal het bestand weg en start opnieuw; hij gaat verder waar hij was.")
        reden = None
        if loopt("IMAGENAME eq blender.exe", "blender.exe"):
            reden = "een andere Blender"
        elif vrij_mb() < a.vrij:
            reden = f"{a.vrij} MB vrij geheugen (nu {vrij_mb()})"
        else:
            try:
                os.mkdir(a.slot)
                break
            except FileExistsError:
                reden = "het Blender-slot van een ander"
        if time.time() - begin > a.wacht * 60:
            raise SystemExit(f"Na {a.wacht:.0f} minuten nog steeds wachten op {reden}. Start later opnieuw.")
        if n % 20 == 0:
            zeg("wacht op", reden)
        n += 1
        time.sleep(a.pauze)
    try:
        schrijf(merk, {"pid": os.getpid(), "tijd": os.stat(a.slot).st_mtime_ns})
        yield
    finally:
        for weg in (lambda: os.rmdir(a.slot), lambda: os.remove(merk)):
            with contextlib.suppress(OSError):
                weg()


def meet(run, a):
    f, versie, hoogte, voxel, variant = run
    pad = os.path.join(a.uit, naam(run) + ".json")
    if (lees(pad) or {}).get("status") in ("KLAAR", "GESTOPT") and not a.opnieuw:
        return
    vrm = next((p for p in (os.path.join(a.uit, "vrm", f + e) for e in (".vrm", ".glb")) if os.path.exists(p)), None)
    if vrm is None:
        return zeg(f"{f}: bestand ontbreekt in {a.uit}/vrm")
    zip_ = zip_van(versie, a.uit)
    huis = os.path.join(a.uit, "bl-" + versie)
    env = {k: v for k, v in os.environ.items() if not k.startswith("BLENDER_USER_")}
    env.update(BLENDER_USER_RESOURCES=huis, BLENDER_USER_CONFIG=huis + "/config", BLENDER_USER_EXTENSIONS=huis + "/extensions")
    for d in ("config", "extensions"):
        os.makedirs(os.path.join(huis, d), exist_ok=True)
    with blenderslot(a):
        with contextlib.suppress(OSError):
            os.remove(pad)
        t = time.time()
        with open(pad[:-5] + ".log", "w", encoding="utf-8") as log:
            try:
                rc = subprocess.run([*a.blender, "-b", "--factory-startup", "--python-exit-code", "1", "-P", os.path.abspath(__file__), "--",
                                     pad, zip_, vrm, str(hoogte), str(voxel), variant], env=env, stdout=log,
                                    stderr=subprocess.STDOUT, timeout=a.tijd).returncode
            except subprocess.TimeoutExpired:
                rc = f"langer dan {a.tijd} s"
    u = lees(pad) or {}
    if u.get("status") != "KLAAR":
        u.update(status="GESTOPT", reden=str(rc))
    u.update(figuur=f, versie=versie, hoogte=hoogte, voxel=voxel, variant=variant, totaal_s=round(time.time() - t))
    schrijf(pad, u)
    zeg(naam(run), u["status"], u.get("aantal", u.get("reden")), "van 9,", u["totaal_s"], "s;", u.get("overgeslagen", "")[:160])


SOORT = (("benen of delen zitten vast", "both sides of the cut|both legs|both arms"), ("te dicht bij ander gewricht", "too close|next to the"),
         ("geen schone plek", "no clean spot"), ("te dun", "too thin|too little limb|thinner than"), ("kleine kogel", "tiny ball"),
         ("vast na de snede", "blocked|inside the other"), ("snede verloor een stuk", "lost part|loose piece"),
         ("buiten de mesh", "outside the mesh"), ("naad om te lijmen", "glued seam"))


def tabel(a):
    r = [x for x in (lees(os.path.join(a.uit, n)) for n in sorted(os.listdir(a.uit)) if n.count("__") == 4 and n.endswith(".json")) if x]
    kol = sorted({(x["versie"], x["hoogte"], x["voxel"], x["variant"]) for x in r if "versie" in x})
    fig = [f for f in [*ZES, *CONTROLE, "HairSample_Male"] if any(x.get("figuur") == f for x in r)]
    cel = {(x.get("figuur"), x["versie"], x["hoogte"], x["voxel"], x["variant"]): x for x in r if "versie" in x}

    def toon(x):
        if not x:
            return "-"
        return str(x["aantal"]) + ("*" if x.get("dicht_geweigerd") else "") if x["status"] == "KLAAR" else "gestopt"
    uit = ["# Gewrichten van de 9 (GEZIEN, Blender 5.3.0)", "",
           "* = Make watertight weigerde. Op 400 mm maakt Pro van 0,5 en 0,62 allebei 0,67 mm (hooguit 600 blokjes).", "",
           "| figuur | cloud | " + " | ".join(f"{v} {h} mm {str(x).replace('.', ',')}{'' if w == 'gewoon' else ' ' + w}" for v, h, x, w in kol) + " |",
           "|---" * (len(kol) + 2) + "|"]
    for f in fig:
        uit.append(f"| {f} | {ZES.get(f, CONTROLE.get(f, '-'))} | " + " | ".join(toon(cel.get((f, *k))) for k in kol) + " |")
    uit += ["", "| run | gewricht | reden van Pro |", "|---|---|---|"]
    tel = {}
    for x in r:
        for d in (x.get("overgeslagen") or "").split("; "):
            m = re.match(r"\s*([^(]+?)\s*\((.*)\)\s*$", d)
            if not m:
                continue
            uit.append(f"| {x['figuur']} {x['versie']} {x['hoogte']} {x['voxel']} {x['variant']} | {m[1]} | {m[2][:150]} |")
            s = next((s for s, p in SOORT if re.search(p, m[2].lower())), "anders")
            tel[(x["versie"], x["variant"], s)] = tel.get((x["versie"], x["variant"], s), 0) + 1
    uit += ["", "| versie | variant | oorzaak | gewrichten |", "|---|---|---|---|"]
    uit += [f"| {v} | {w} | {s} | {n} |" for (v, w, s), n in sorted(tel.items(), key=lambda t: (t[0][0], t[0][1], -t[1]))]
    uit += ["", "| run | benen aan elkaar bij de knie | halverwege de dij | blokje echt | vlakken | s |", "|---|---|---|---|---|---|"]
    for x in r:
        uit.append(f"| {x.get('figuur')} {x.get('versie')} {x.get('hoogte')} {x.get('voxel')} {x.get('variant')} | "
                   + " | ".join(str(y) for y in ((x.get("bij_knie") or {}).get("samen"), (x.get("halve_dij") or {}).get("samen"),
                                                 x.get("voxel_echt"), x.get("vlakken"), x.get("totaal_s"))) + " |")
    with open(os.path.join(a.uit, "tabel.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(uit) + "\n")
    print("\n".join(uit[:6 + len(fig)]))
    zeg("alles in", os.path.join(a.uit, "tabel.md"))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--fase", type=int, choices=(1, 2, 3, 4), action="append")
    for vlag in ("--plan", "--tabel", "--opnieuw"):
        p.add_argument(vlag, action="store_true")
    p.add_argument("--alleen")
    p.add_argument("--uit", default=UITG + "/e19-vroid-2412")
    p.add_argument("--slot", default=SLOT)
    p.add_argument("--blender", nargs="+", default=[BLENDER])
    p.add_argument("--tijd", type=int, default=2700)
    p.add_argument("--wacht", type=float, default=600)
    p.add_argument("--pauze", type=float, default=15)
    p.add_argument("--vrij", type=int, default=4500, help="MB vrij geheugen voor een start (piek van VRoid D was 2,9 tot 4,3 GB)")
    a = p.parse_args()
    if a.tabel:
        return tabel(a)
    runs = [r for f in (a.fase or [1, 2, 3, 4]) for r in plan(f) if a.alleen in (None, r[0])]
    if a.plan:
        for r in runs:
            print(naam(r), (lees(os.path.join(a.uit, naam(r) + ".json")) or {}).get("status", "nog doen"))
        return print(len(runs), "runs")
    os.makedirs(a.uit, exist_ok=True)
    for r in runs:
        meet(r, a)
        tabel(a) if r is runs[-1] else None


if __name__ == "__main__":
    binnen() if "bpy" in sys.modules else main()
