"""E24: gratis Click Joints oud en nieuw naast elkaar op tien eigen figuren, zonder scherm.

  python -X utf8 e24-proef.py droog                 zips bouwen en bestanden nakijken, zonder Blender
  python -X utf8 e24-proef.py --alleen cesium       begin hiermee: 1 figuur, 3 versies
  python -X utf8 e24-proef.py                       alles: 11 figuren x 3 versies in 5.3 (33 korte starts)
  python -X utf8 e24-proef.py --blender 4.2         hetzelfde in 4.2
  python -X utf8 e24-proef.py tabel                 tabel over wat er ligt, zonder Blender
Extra: --versie oud,tak   --opnieuw   --tijd <seconden per start, gewoon 900>
Versies: oud = 0.1.15 (zip van 29 dec), main = main met de schil van 16 dec, tak = pt/uv6o0g (PR 1276).
Per figuur: dicht, zelfde maat, hoeveel oppervlak weg is of erbij kwam, tot 6 gewrichten (dicht, losse stukken, kogel vast),
STL (aantal bestanden, slechte randen) en tijden. 'groot' meet ook wat het paneel per keer tekenen kost.
Een Blender per start, met het gedeelde slot. Onderbroken? Opnieuw starten gaat verder.
Code 0: tak nergens slechter dan oud. 1: wel ergens, of een run mislukt (zie tabel). 2 of 3: niet gestart.
Schrijft alleen in dortus-uitgaven/e24-uv6o0g. De controles hier zijn eigen rekenwerk, niet die van de add-on."""
import argparse
import io
import json
import os
import subprocess
import sys
import tarfile
import time
import zipfile

HIER = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HIER, *[".."] * 4))
UITG = os.path.join(os.path.dirname(REPO), "dortus-uitgaven")
UIT = os.path.join(UITG, "e24-uv6o0g")
PROD = "producten/blender-gewrichten"
VERSIES = {"oud": REPO + "/" + PROD + "/concept-0115-b/click_joints-0.1.15.zip",
           "main": "384862535a7c7d78ea317e0bd82e7e3b907f09b2",
           "tak": "0c2b4a66d70f8b40907995478a8e2d3cbf22c403"}
B, W = UITG + "/click-bind-modellen/", UITG + "/winkelset-2212/modellen/"
FIGUREN = {"cesium": B + "CesiumMan.glb", "robot": B + "RobotExpressive.glb", "ridder": B + "Knight.glb",
           "vroid-d": B + "D.glb", "meshy": B + "mix/Meshy_Survivor.glb", "michelle": B + "mix/Michelle.glb",
           "soldaat": B + "mix/Soldier.glb", "alien": W + "alien/alien.glb", "rode-robot": W + "tps-rode-robot/red_robot.glb",
           "seed-san": W + "seed-san/Seed-san.vrm",
           "groot": B + "mix/Michelle.glb"}  # zelfde figuur, 12 keer zoveel vlakken: alleen voor de tijden
HOOGTE_MM, VOXEL_MM, MAX_GEWRICHTEN = 280.0, 0.5, 6


# ------------------------------------------------------------------------------------------------ binnen Blender
def binnen():
    import math
    import re
    import tempfile
    import traceback
    from importlib import import_module
    import bmesh
    import bpy
    import numpy as np
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    figuur, bestand, zip_, uit = sys.argv[sys.argv.index("--") + 1:][:4]
    R, C, sc = {"figuur": figuur, "blender": bpy.app.version_string, "gewrichten": []}, bpy.context, bpy.context.scene

    def bewaar():
        with open(uit, "w", encoding="utf-8") as f:
            json.dump(R, f, indent=1)

    def knop(op, **k):
        t = time.perf_counter()
        try:
            antwoord = ",".join(op(**k))
        except RuntimeError as e:
            antwoord = "ERROR " + str(e).strip()[:200]
        C.view_layer.update()
        return antwoord, round(time.perf_counter() - t, 2)

    def kies(ob):
        C.view_layer.update()
        for o in C.view_layer.objects:
            if o is not None:
                o.select_set(False)
        ob.hide_set(False)
        ob.select_set(True)
        C.view_layer.objects.active = ob
        C.view_layer.update()

    def vlakken(ob):
        """(punten in mm, driehoeken) zoals het in de wereld staat."""
        ev = ob.evaluated_get(C.evaluated_depsgraph_get())
        me = ev.to_mesh()
        me.calc_loop_triangles()
        p = np.empty(len(me.vertices) * 3, dtype=np.float32)
        me.vertices.foreach_get("co", p)
        t = np.empty(len(me.loop_triangles) * 3, dtype=np.int32)
        me.loop_triangles.foreach_get("vertices", t)
        ev.to_mesh_clear()
        m = np.array(ob.matrix_world)
        p = (p.reshape(-1, 3).astype(float) @ m[:3, :3].T + m[:3, 3]) * sc.unit_settings.scale_length * 1000
        t = t.reshape(-1, 3)
        return p, t[:, ::-1] if ob.matrix_world.determinant() < 0 else t

    def samen(obs):
        ps, ts, n = [], [], 0
        for o in obs:
            p, t = vlakken(o)
            ps.append(p)
            ts.append(t + n)
            n += len(p)
        return np.concatenate(ps), np.concatenate(ts)

    def boom(p, t):
        return BVHTree.FromPolygons(p.tolist(), t.tolist())

    def prik(p, t, n=3000):
        """n vaste punten, gelijk verdeeld over het oppervlak."""
        g = np.random.default_rng(24)
        opp = np.linalg.norm(np.cross(p[t[:, 1]] - p[t[:, 0]], p[t[:, 2]] - p[t[:, 0]]), axis=1)
        k = g.choice(len(t), n, p=opp / opp.sum())
        a, b = g.random((2, n, 1))
        om = (a + b) > 1
        a, b = np.where(om, 1 - a, a), np.where(om, 1 - b, b)
        q = p[t[k]]
        return q[:, 0] + a * (q[:, 1] - q[:, 0]) + b * (q[:, 2] - q[:, 0])

    def ver(punten, bvh, grens):
        """Percentage punten dat verder dan grens van het andere oppervlak ligt."""
        return round(100 * sum(1 for q in punten if (bvh.find_nearest(Vector(q))[3] or 0) > grens) / len(punten), 2)

    def randen_fout(t):
        e = np.sort(np.concatenate([t[:, [0, 1]], t[:, [1, 2]], t[:, [2, 0]]]), axis=1).astype(np.int64)
        return int((np.unique(e[:, 0] * (int(t.max()) + 1) + e[:, 1], return_counts=True)[1] != 2).sum())

    def stukken(p, t):
        """Inhoud in mm3 per los stuk, grootste eerst."""
        lab = np.arange(len(p))
        while True:
            laag = lab[t].min(axis=1)
            nieuw = lab.copy()
            for i in range(3):
                np.minimum.at(nieuw, lab[t[:, i]], laag)
            while not np.array_equal(nieuw[nieuw], nieuw):
                nieuw = nieuw[nieuw]
            if np.array_equal(nieuw, lab):
                break
            lab = nieuw
        q = p - p.mean(axis=0)
        v = np.einsum("ij,ij->i", q[t[:, 0]], np.cross(q[t[:, 1]], q[t[:, 2]])) / 6
        _, wie = np.unique(lab[t[:, 0]], return_inverse=True)
        return sorted((round(abs(float(x)), 2) for x in np.bincount(wie.reshape(-1), weights=v)), reverse=True)

    def erin(bvh, q):
        """Ligt punt q in het lichaam? Tel de wanden langs drie stralen, de meerderheid beslist."""
        ja = 0
        for d in (Vector((0.31, 0.52, 0.795)), Vector((-0.71, 0.23, -0.665)), Vector((0.11, -0.93, 0.351))):
            n, o = 0, q.copy()
            while n < 200:
                raak = bvh.ray_cast(o, d)
                if raak[0] is None:
                    break
                n, o = n + 1, raak[0] + d * 1e-3
            ja += n % 2
        return ja >= 2

    def stl(pad):
        with open(pad, "rb") as f:
            d = f.read()
        n = int.from_bytes(d[80:84], "little")
        h = np.frombuffer(d[84:], dtype=[("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")], count=n)["v"].reshape(-1, 3) + 0.0
        sleutel = np.ascontiguousarray(h).view(np.dtype((np.void, 12))).reshape(-1)
        return randen_fout(np.unique(sleutel, return_inverse=True)[1].reshape(-1, 3))

    try:
        bpy.ops.extensions.package_install_files(filepath=zip_, repo="user_default", enable_on_install=True)
        cj = next(a.module for a in C.preferences.addons if a.module.endswith("click_joints"))
        schaal = import_module(cj + ".schaal")
        for o in list(bpy.data.objects):
            bpy.data.objects.remove(o)
        bpy.ops.import_scene.gltf(filepath=bestand)
        for o in list(bpy.data.objects):
            if o.name.startswith("Icosphere"):
                bpy.data.objects.remove(o)
        inst = sc.click_joints
        meshes = [o for o in sc.objects if o.type == "MESH" and o.visible_get() and len(o.data.polygons)]
        lijf = max(meshes, key=lambda o: len(o.data.polygons))
        rig = import_module(cj + ".gesloten").rig_van(lijf)
        mee = [o for o in meshes if o is lijf or (rig and import_module(cj + ".gesloten").rig_van(o) is rig)]
        if figuur == "groot":
            for o in mee:
                m = o.modifiers.new("dicht", "SUBSURF")
                m.subdivision_type, m.levels = "SIMPLE", 2
                kies(o)
                bpy.ops.object.modifier_apply(modifier="dicht")
        kies(lijf)
        R["vlakken"] = sum(len(o.data.polygons) for o in mee)

        # 1. Wat het paneel elke keer rekent, op de maat zoals het bestand binnenkomt (meestal 1,7 m).
        t = time.perf_counter()
        for _ in range(3):
            schaal.buiten_bereik(lijf, sc)
        R["paneel_ms"] = round((time.perf_counter() - t) / 3 * 1000, 1)
        R["maat_binnen_mm"] = round(schaal.maat_mm(lijf, sc), 1)
        if schaal.buiten_bereik(lijf, sc):
            R["convert"] = knop(bpy.ops.click_joints.zet_om_mm)[0]
            R["maat_na_convert_mm"] = round(schaal.maat_mm(lijf, sc), 1)
        # Daarna voor elke versie dezelfde hoogte.
        us = sc.unit_settings
        us.system, us.scale_length = "METRIC", 1.0
        p0, t0 = samen(mee)
        p0 = p0[np.unique(t0)]
        us.scale_length = HOOGTE_MM / float(np.ptp(p0, axis=0).max())
        p0, t0 = samen(mee)
        maat0 = np.ptp(p0[np.unique(t0)], axis=0)

        # 2. Check mesh en Make watertight.
        inst.voxel_mm = VOXEL_MM
        R["check"], R["check_s"] = knop(bpy.ops.click_joints.controleer)
        R["watertight"], R["watertight_s"] = knop(bpy.ops.click_joints.maak_gesloten)
        bewaar()
        kopie = C.view_layer.objects.active
        if not R["watertight"].startswith("FINISHED"):
            R["klaar"] = True
            return
        p1, t1 = vlakken(kopie)
        bron_stukken = stukken(p1, t1)
        grens = 3 * max(VOXEL_MM, HOOGTE_MM / 600)
        R.update(kopie_vlakken=len(kopie.data.polygons), kopie_randen_fout=randen_fout(t1), kopie_mm3=round(sum(bron_stukken)),
                 kopie_stukken=len(bron_stukken), maat_verschil_mm=np.round(np.ptp(p1, axis=0) - maat0, 2).tolist(),
                 weg_pct=ver(prik(p0, t0), boom(p1, t1), grens),       # huid van het figuur die de kopie mist
                 erbij_pct=ver(prik(p1, t1), boom(p0, t0), grens))     # huid van de kopie die het figuur niet had (deksels)
        bewaar()

        # 3. Gewrichten op vaste plekken: de kop van arm- en beenbotten, dezelfde voor elke versie.
        plekken = []
        if rig is not None:
            goed = re.compile(r"arm|elbow|leg|thigh|calf|shin|knee|hip", re.I)
            niet = re.compile(r"twist|roll|ik|pole|target|end|_sec_|hand|foot|hips|control|hair|skirt|armor", re.I)
            botten = [b for b in rig.pose.bones if goed.search(b.name) and not niet.search(b.name) and b.parent and b.children]
            botten.sort(key=lambda b: (-round(b.length, 4), b.name))
            for b in botten:
                kop = rig.matrix_world @ b.head
                if all((kop - k).length * us.scale_length * 1000 > 5 for _, k, _ in plekken):
                    plekken.append((b.name, kop, (rig.matrix_world.to_3x3() @ (b.head - b.tail)).normalized()))
        inst.as_bron, inst.soort, inst.kogel_auto, inst.uit_elkaar, inst.formaat = "CURSOR", "KOGEL", True, False, "STL"
        mm, laatste, begin = us.scale_length * 1000, [], [(o, o.visible_get()) for o in sc.objects]
        for naam, kop, as_ in plekken[:MAX_GEWRICHTEN if figuur != "groot" else 1]:
            for o in laatste:
                bpy.data.objects.remove(o)
            laatste = []
            for o, zicht in begin:
                o.hide_set(not zicht)
            kies(kopie)
            if "cj_te_dicht_mm" in kopie:
                del kopie["cj_te_dicht_mm"]
            sc.cursor.location, sc.cursor.rotation_mode = kop, "QUATERNION"
            sc.cursor.rotation_quaternion = as_.to_track_quat("Z", "Y")
            voor = set(bpy.data.objects.keys())
            antwoord, duur = knop(bpy.ops.click_joints.plaats)
            nieuw = [o for o in bpy.data.objects if o.name not in voor]
            laatste = nieuw
            a, b = (next((o for o in nieuw if o.get("cj_deel") == x), None) for x in "AB")
            g = {"bot": naam, "antwoord": antwoord, "sec": duur, "geplaatst": bool(a and b)}
            if a and b:
                (pa, ta), (pb, tb) = vlakken(a), vlakken(b)
                sa, sb = stukken(pa, ta), stukken(pb, tb)
                bvh, mid, r = boom(pb, tb), Vector(a["cj_centrum"]) * mm, a["cj_kogel_r"] * mm
                as2, vast = Vector(a["cj_as"]), 0
                for i in range(120):  # punten op de kogel, behalve aan de nek
                    z = 1 - 2 * (i + 0.5) / 120
                    k, s = i * math.pi * (3 - math.sqrt(5)), math.sqrt(1 - z * z)
                    d = Vector((s * math.cos(k), s * math.sin(k), z))
                    vast += d.dot(as2) > -0.3 and erin(bvh, mid + d * r)
                extra = max(0, len(sa) + len(sb) - len(bron_stukken) - 1)
                g.update(randen_fout=randen_fout(ta) + randen_fout(tb), stukken=[len(sa), len(sb)], extra_stukken=extra,
                         los_mm3=sorted(sa[1:] + sb[1:], reverse=True)[:extra], kogel_vast=int(vast),
                         inhoud_pct=round(100 * (sum(sa) + sum(sb)) / max(sum(bron_stukken), 1e-9), 1), fit=a.get("cj_passing"))
            else:
                g["weigering"] = "te dun" if any(o.get("cj_passing") == "rood" for o in nieuw) else "geen snede"
            R["gewrichten"].append(g)
            print("[e24]", json.dumps(g), flush=True)
            bewaar()

        # 4. Export van wat er staat; zonder gewricht krijgt de kopie zelf even het merkje van een deel.
        if not any(o.get("cj_deel") for o in laatste):
            kopie.hide_set(False)
            kopie["cj_deel"] = "A"
        inst.exportmap = map_ = tempfile.mkdtemp(prefix="e24-")
        C.view_layer.update()
        n = sum(1 for o in C.view_layer.objects if o is not None and o.get("cj_deel") and o.visible_get())
        R["export"], R["export_s"] = knop(bpy.ops.click_joints.exporteer)
        stls = [os.path.join(map_, f) for f in os.listdir(map_) if f.lower().endswith(".stl")]
        R["stl"] = [len(stls), n]
        R["stl_randen_fout"] = sum(stl(f) for f in stls)
        R["klaar"] = True
    except Exception:  # noqa: BLE001
        traceback.print_exc()
        R["fout"] = traceback.format_exc()[-700:]
    finally:
        bewaar()
        sys.stdout.flush()
        os._exit(0 if R.get("klaar") else 1)


# ------------------------------------------------------------------------------------------------ buiten Blender
def bouw(naam):
    """Pad van de gratis zip van deze versie; main en tak komen uit de vaste commit, met LF."""
    bron = VERSIES[naam]
    if bron.endswith(".zip"):
        return bron
    doel = os.path.join(UIT, f"gratis-{naam}-{bron[:8]}.zip")
    if not os.path.isfile(doel):
        tar = subprocess.run(["git", "-C", REPO, "-c", "core.autocrlf=false", "archive", f"{bron}:{PROD}/click_joints"],
                             capture_output=True, check=True).stdout
        with tarfile.open(fileobj=io.BytesIO(tar)) as t, zipfile.ZipFile(doel + ".deel", "w", zipfile.ZIP_DEFLATED) as z:
            for m in t.getmembers():
                if m.isfile() and not m.name.startswith("betaald/"):
                    z.writestr(m.name, t.extractfile(m).read())
        os.replace(doel + ".deel", doel)
    return doel


def lees(pad):
    try:
        with open(pad, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def slechter(o, n):
    """Waarin is n (tak) slechter dan o (oud)? Lijst in gewone taal."""
    uit = []
    if not n or not n.get("klaar"):
        return ["run mislukt of niet af"]
    if not o or not o.get("klaar"):
        return ["geen oude uitslag om naast te leggen"]
    if n["paneel_ms"] > 50 and n["paneel_ms"] > 2 * o["paneel_ms"]:
        uit.append(f"paneel {n['paneel_ms']:.0f} ms per keer (was {o['paneel_ms']:.0f})")
    goed_o, goed_n = o["watertight"].startswith("FINISHED"), n["watertight"].startswith("FINISHED")
    if goed_o and not goed_n:
        return uit + ["Make watertight lukt niet meer"]
    if not goed_n:
        return uit
    if n["kopie_randen_fout"]:
        uit.append("kopie niet dicht")
    if n["watertight_s"] > 2 * o["watertight_s"] and n["watertight_s"] > o["watertight_s"] + 10:
        uit.append(f"Make watertight {n['watertight_s']} s (was {o['watertight_s']})")
    if n["stl"][0] != n["stl"][1]:
        uit.append(f"STL {n['stl'][0]} van {n['stl'][1]}")
    if n["export_s"] > 3 * o.get("export_s", 1e9) and n["export_s"] > 10:
        uit.append(f"export {n['export_s']} s (was {o['export_s']})")
    kapot = [g["bot"] for g in n["gewrichten"] if g["geplaatst"] and (g["randen_fout"] or g["kogel_vast"] or max(g["los_mm3"] or [0]) > 2)]
    if kapot:
        uit.append("gewricht niet goed: " + ", ".join(kapot))
    if not goed_o:
        return uit
    for w, tekst in (("weg_pct", "meer huid weg"), ("erbij_pct", "meer huid erbij (deksel?)")):
        if n[w] > o[w] + 2:
            uit.append(f"{tekst}: {n[w]}% (was {o[w]}%)")
    if max(map(abs, n["maat_verschil_mm"])) > max(map(abs, o["maat_verschil_mm"])) + 1:
        uit.append(f"maat {n['maat_verschil_mm']} mm (was {o['maat_verschil_mm']})")
    for a, b in zip(o["gewrichten"], n["gewrichten"]):
        heel = a["geplaatst"] and not (a["randen_fout"] or a["kogel_vast"] or max(a["los_mm3"] or [0]) > 2)
        if heel and not b["geplaatst"]:
            uit.append(f"{b['bot']}: lukte, nu {b['weigering']}")
        if b["sec"] > 2 * a["sec"] and b["sec"] > a["sec"] + 10:
            uit.append(f"{b['bot']}: {b['sec']} s (was {a['sec']})")
    return uit


def tabel(blender, versies, figuren):
    kop = (f"{'figuur':11}{'versie':6}{'vlakken':>9}{'paneel ms':>10}{'check s':>8}{'dicht s':>8}{'weg %':>7}{'erbij %':>8}{'maat mm':>8}"
           f"{'inhoud':>9}{'gewricht':>9}{'los':>4}{'vast':>5}{'snede s':>8}{'STL':>5}{'rand':>5}{'export s':>9}")
    regels, erg = [f"Blender {blender}. gewricht = geplaatst van geprobeerd; los = gewrichten met een los stuk boven 2 mm3; "
                   "vast = kogel in het andere deel; rand = slechte randen in de STL.", kop], []
    for f in figuren:
        u = {v: lees(os.path.join(UIT, f"{blender}__{f}__{v}.json")) for v in VERSIES}
        for v in versies:
            r = u[v]
            if not r or not r.get("klaar"):
                regels.append(f"{f:11}{v:6}  " + ("nog niet gedraaid" if not r else "MISLUKT: " + (r.get("fout") or "zie log").strip().splitlines()[-1][:110]))
                continue
            s = f"{f:11}{v:6}{r['vlakken']:>9}{r['paneel_ms']:>10}{r['check_s']:>8}{r['watertight_s']:>8}"
            if "stl" in r:
                g = r["gewrichten"]
                p = [x for x in g if x["geplaatst"]]
                s += (f"{r['weg_pct']:>7}{r['erbij_pct']:>8}{max(map(abs, r['maat_verschil_mm'])):>8}{r['kopie_mm3']:>9}{f'{len(p)}/{len(g)}':>9}"
                      f"{sum(max(x['los_mm3'] or [0]) > 2 for x in p):>4}{sum(x['kogel_vast'] > 0 for x in p):>5}"
                      f"{sum(x['sec'] for x in g) / max(len(g), 1):>8.1f}{r['stl'][0]:>3}/{r['stl'][1]}{r['stl_randen_fout']:>5}{r['export_s']:>9}")
            else:
                s += "  " + r["watertight"][:90]
            regels.append(s)
        if "oud" in versies and "tak" in versies:
            erg += [f"{f}: {x}" for x in slechter(u["oud"], u["tak"])]
    if "oud" in versies and "tak" in versies:
        regels += ["", "TAK SLECHTER DAN OUD:" if erg else "TAK NERGENS SLECHTER DAN OUD"] + ["  " + x for x in erg]
        regels.append("Meer huid erbij of een andere inhoud altijd zelf bekijken: een rok of jas kan met een deksel dichtgezet zijn.")
    print("\n".join(regels))
    with open(os.path.join(UIT, f"tabel-{blender}.txt"), "w", encoding="utf-8") as h:
        h.write("\n".join(regels) + "\n")
    return 1 if erg else 0


def buiten():
    p = argparse.ArgumentParser()
    p.add_argument("wat", nargs="?", choices=("alles", "droog", "tabel"), default="alles")
    p.add_argument("--blender", choices=("4.2", "5.3"), default="5.3")
    p.add_argument("--alleen", default=",".join(FIGUREN))
    p.add_argument("--versie", default=",".join(VERSIES))
    p.add_argument("--opnieuw", action="store_true")
    p.add_argument("--tijd", type=int, default=900)
    a = p.parse_args()
    figuren, versies = a.alleen.split(","), a.versie.split(",")
    if set(figuren) - set(FIGUREN) or set(versies) - set(VERSIES):
        print("FOUT: figuren:", ", ".join(FIGUREN), "| versies:", ", ".join(VERSIES))
        return 2
    os.makedirs(UIT, exist_ok=True)
    if a.wat == "tabel":
        return tabel(a.blender, versies, figuren)
    thuis = os.path.expanduser("~").replace("\\", "/")
    blender = f"{thuis}/tools/blender/blender-{ {'4.2': '4.2.23', '5.3': '5.3.0'}[a.blender] }-windows-x64/blender.exe"
    zips = {v: bouw(v) for v in versies}
    mis = [x for x in [blender, *zips.values(), *(FIGUREN[f] for f in figuren)] if not os.path.isfile(x)]
    if mis:
        print("FOUT: niet gevonden:", *mis, sep="\n  ")
        return 2
    if a.wat == "droog":
        for v, z in zips.items():
            with zipfile.ZipFile(z) as h:
                print(f"{v:5} {len(h.namelist())} bestanden, los_stuk.py {'ja' if 'los_stuk.py' in h.namelist() else 'nee'}  {z}")
        print(f"GOED: {len(figuren)} figuren, {len(figuren) * len(versies)} starts klaar voor Blender {a.blender}")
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
        for f in figuren:
            for v in versies:
                uit = os.path.join(UIT, f"{a.blender}__{f}__{v}.json")
                if not a.opnieuw and (lees(uit) or {}).get("klaar"):
                    continue
                if os.path.isfile(uit):
                    os.remove(uit)
                huis = os.path.join(UIT, "profiel", f"{a.blender}-{v}")
                env = {k: w for k, w in os.environ.items() if not k.startswith("BLENDER_")}
                env.update(BLENDER_USER_RESOURCES=huis, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
                os.makedirs(huis, exist_ok=True)
                t = time.time()
                with open(uit[:-5] + ".log", "w", encoding="utf-8") as log:
                    try:
                        subprocess.run([blender, "-b", "--factory-startup", "--python", os.path.abspath(__file__), "--", f, FIGUREN[f],
                                        zips[v], uit], env=env, stdout=log, stderr=subprocess.STDOUT, timeout=a.tijd)
                    except subprocess.TimeoutExpired:
                        r = dict(lees(uit) or {}, klaar=False, fout=f"TIJD: na {a.tijd} s gestopt")
                        with open(uit, "w", encoding="utf-8") as h:
                            json.dump(r, h)
                print(f"{f} {v}: {time.time() - t:.0f} s, {'af' if (lees(uit) or {}).get('klaar') else 'MISLUKT, zie ' + uit[:-5] + '.log'}", flush=True)
    finally:
        os.rmdir(slot)
    return tabel(a.blender, versies, figuren)


if __name__ == "__main__":
    if "--" in sys.argv:
        binnen()
    else:
        sys.exit(buiten())
