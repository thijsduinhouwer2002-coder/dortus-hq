"""E28: Zipper Anything 1.1.0 op Windows, tien gewone modellen, zonder scherm, uit de zip zoals een koper hem krijgt.

  python -X utf8 e28-proef.py droog                  zip bouwen en bestanden nakijken, zonder Blender
  python -X utf8 e28-proef.py --alleen kist          begin hiermee: 1 model in 5.3 en 4.2
  python -X utf8 e28-proef.py                        alles: 10 modellen x 2 Blenders (20 starts)
  python -X utf8 e28-proef.py tabel                  tabel en plaatjesbladen over wat er ligt, zonder Blender
Extra: --blender 5.3   --opnieuw   --tijd <seconden per model, gewoon 600>   --motor cycles   --binnen BALLS
Per model: een keer op Add Zipper drukken (alles op standaard), vijf plaatjes: dicht, half open, open, dichtbij, en
hetzelfde model met een losse rits erop (nagebootst met onze eigen rits op dezelfde lijn). Dan Remove Zipper.
Een Blender per start, met het gedeelde slot. Onderbroken? Opnieuw starten gaat verder. Schrijft in dortus-uitgaven/e28-zipper.
Code 0: overal een rits en overal het origineel heel terug. 1: ergens niet, zie tabel. 2 of 3: niet gestart.
Of het er goed uitziet zegt dit script NIET: dat doe je met BEOORDELING.md."""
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
REPO = os.path.abspath(os.path.join(HIER, *[".."] * 5))
UITG = os.path.join(os.path.dirname(REPO), "dortus-uitgaven").replace("\\", "/")
UIT = os.environ.get("E28_UIT") or UITG + "/e28-zipper"
RITS = "4a815854bf:producten/zipper-anything/zipper_anything"            # tak pt/7v7n6k, versie 1.1.0
KIST = "7527ac32a6:producten/mimic-maker/voorbeeldspel/props/chest.glb"  # tak pt/kh5vi9, KayKit, CC0
B, W = UITG + "/click-bind-modellen/", UITG + "/winkelset-2212/modellen/"
# naam: (wat het is, bestand, welke objecten; leeg = alles wat je ziet)
MODELLEN = {
    "kist": ("schatkist", UIT + "/chest.glb", []),
    "vos": ("vos", B + "Fox.glb", []),
    "hond": ("hond, eigen model", UITG + "/winkelset-2212/figuren/hond-rig.blend", []),
    "trol": ("dikke trol", W + "trol/trol.blend", ["med", "eye med", "cloth", "cloth.001"]),
    "draak": ("draak met drie koppen", W + "draak-3-koppen/bron/dragon3Headed/dragon3headed_work5_NoHighRez.blend", []),
    "robot": ("robot van losse delen", B + "RobotExpressive.glb", []),
    # zonder wapens, helm en mantel: die hangen los aan een bot, en dan neemt de add-on niet alles samen (zie robot)
    "ridder": ("ridder", B + "Knight.glb", ["Knight_Body", "Knight_Head", "Knight_ArmLeft", "Knight_ArmRight", "Knight_LegLeft",
                                           "Knight_LegRight"]),
    "meshy": ("figuur zoals uit Meshy", B + "mix/Meshy_Survivor.glb", []),
    "vroid": ("VRoid-figuur", B + "D.glb", []),
    "theepot": ("theepot", UITG + "/recept-video/assets/tea_set_01/tea_set_01_1k.gltf",
                ["tea_set_01_teapot_01", "tea_set_01_teapot_01_lid"]),
    # reserve, alleen met --alleen
    "imp": ("duivel", W + "imp/imp.blend", ["Male_degrade.002"]),
    "michelle": ("danseres", B + "mix/Michelle.glb", []),
}
TIEN = list(MODELLEN)[:10]
BEELDEN = ("dicht", "half", "open", "dichtbij", "los")


# ------------------------------------------------------------------------------------------------ binnen Blender
def binnen():
    import hashlib
    import traceback
    from importlib import import_module
    import bpy
    import numpy as np
    from mathutils import Matrix, Vector
    from mathutils.bvhtree import BVHTree
    naam, zip_, uit, motor, vulling = sys.argv[sys.argv.index("--") + 1:][:5]
    _wat, bestand, wie = MODELLEN[naam]
    R = {"model": naam, "blender": bpy.app.version_string, "tijden": {}, "beelden": []}

    def bewaar():
        with open(uit + ".json", "w", encoding="utf-8") as f:
            json.dump(R, f, indent=1, ensure_ascii=False)

    def klok(wat, begin):
        R["tijden"][wat] = round(time.perf_counter() - begin, 2)
        print("[e28]", naam, wat, R["tijden"][wat], "s", flush=True)
        bewaar()

    def ververs():
        bpy.context.view_layer.update()

    def kies(obs, actief):
        ververs()
        for o in bpy.context.view_layer.objects:
            if o is not None:                                    # komt in Blender 5.3 voor
                o.select_set(False)
        for o in obs:
            o.select_set(True)
        bpy.context.view_layer.objects.active = actief
        ververs()

    def vlakken(ob):
        """(punten in de wereld, driehoeken, randen) van wat er nu staat; tandjes en schuiver zitten er niet in."""
        ev = ob.evaluated_get(bpy.context.evaluated_depsgraph_get())
        me = ev.to_mesh()
        me.calc_loop_triangles()
        p, t = np.empty(len(me.vertices) * 3, np.float32), np.empty(len(me.loop_triangles) * 3, np.int32)
        e = np.empty(len(me.edges) * 2, np.int32)
        me.vertices.foreach_get("co", p)
        me.loop_triangles.foreach_get("vertices", t)
        me.edges.foreach_get("vertices", e)
        ev.to_mesh_clear()
        m = np.array(ob.matrix_world)
        return p.reshape(-1, 3).astype(float) @ m[:3, :3].T + m[:3, 3], t.reshape(-1, 3), e.reshape(-1, 2)

    def boom(obs):
        ps, ts, n = [], [], 0
        for o in obs:
            p, t, _e = vlakken(o)
            ps.append(p)
            ts.append(t + n)
            n += len(p)
        if not ps or not sum(len(t) for t in ts):
            return None, np.zeros((0, 3))
        p = np.concatenate(ps)
        return BVHTree.FromPolygons(p.tolist(), np.concatenate(ts).tolist()), p

    def vinger(o, zicht=True):
        """Vingerafdruk van een object: vorm, vlakken, naden, gewichten, plek, stof, modifiers, zichtbaar of niet."""
        h, me = hashlib.sha1(), o.data
        co, lus = np.empty(len(me.vertices) * 3, np.float32), np.empty(len(me.loops), np.int32)
        me.vertices.foreach_get("co", co)
        me.loops.foreach_get("vertex_index", lus)
        h.update(co.tobytes() + lus.tobytes())
        for laag in me.uv_layers:
            uv = np.empty(len(me.loops) * 2, np.float32)
            laag.data.foreach_get("uv", uv)
            h.update(laag.name.encode() + uv.tobytes())
        h.update(repr([(g.group, round(g.weight, 5)) for v in me.vertices for g in v.groups]).encode())
        h.update(repr((o.name, me.name, [round(x, 5) for r in o.matrix_world for x in r], [g.name for g in o.vertex_groups],
                       [(m.name, m.type, m.show_viewport, m.show_render) for m in o.modifiers],
                       [s.material.name if s.material else None for s in o.material_slots],
                       o.parent.name if o.parent else None, o.parent_type,
                       sorted(a.name for a in me.attributes if not a.name.startswith(".")),
                       [k.name for k in me.shape_keys.key_blocks] if me.shape_keys else None)).encode())
        if zicht:
            h.update(repr((o.hide_render, o.hide_viewport, o.visible_get())).encode())
        return h.hexdigest()

    try:
        # 1. Installeren zoals een koper: uit de zip.
        t = time.perf_counter()
        bpy.ops.extensions.package_install_files(filepath=zip_, repo="user_default", enable_on_install=True)
        mod_naam = next(a.module for a in bpy.context.preferences.addons if a.module.endswith("zipper_anything"))
        make, nodes = import_module(mod_naam + ".make"), import_module(mod_naam + ".nodes")
        klok("installeren", t)

        # 2. Model erin.
        t = time.perf_counter()
        if bestand.endswith(".blend"):
            bpy.ops.wm.open_mainfile(filepath=bestand, load_ui=False, use_scripts=False)
        else:
            for o in list(bpy.data.objects):
                bpy.data.objects.remove(o)
            bpy.ops.import_scene.gltf(filepath=bestand)
        sc = bpy.context.scene
        ververs()
        if wie:
            mee = [bpy.data.objects[n] for n in wie if n in bpy.data.objects and bpy.data.objects[n].type == "MESH"]
            R["niet_gevonden"] = [n for n in wie if n not in {o.name for o in mee}]
            for o in mee:
                o.hide_viewport = False
                if o.name not in bpy.context.view_layer.objects or not o.visible_get():
                    if o.name not in sc.collection.objects:
                        sc.collection.objects.link(o)
                    ververs()
                    o.hide_set(False)
        else:
            mee = [o for o in bpy.context.view_layer.objects if o and o.type == "MESH" and o.visible_get() and not o.hide_render
                   and len(o.data.polygons) > 8 and not o.name.startswith("Icosphere")]
        if not mee:
            raise RuntimeError("geen model gevonden; meshes in het bestand: "
                               + ", ".join(o.name for o in bpy.data.objects if o.type == "MESH")[:400])
        for o in sc.objects:                                    # lampen, vloeren en reservedelen van de maker uit beeld
            o.hide_render = o not in mee
            if o not in mee and o.type != "ARMATURE" and o.name in bpy.context.view_layer.objects:
                o.hide_set(True)
        ververs()
        R["delen"] = [o.name for o in mee]
        R["vlakken"] = sum(len(vlakken(o)[1]) for o in mee)
        klok("laden", t)
        b0, p0 = boom(mee)
        lo, hi = p0.min(0), p0.max(0)
        diag = float(np.linalg.norm(hi - lo))
        R["maat"] = [round(float(x), 3) for x in hi - lo]
        namen = [o.name for o in mee]
        voor, voor_kaal = {n: vinger(bpy.data.objects[n]) for n in namen}, {n: vinger(bpy.data.objects[n], False) for n in namen}
        alles_voor = {o.name for o in sc.objects}

        # 3. Alles kiezen, grootste deel als laatste, en een keer op de knop. Lukt het niet: een andere kant, zoals een koper doet.
        grootste = max(mee, key=make.area_of)
        st, rits, R["pogingen"] = sc.zipper_anything, None, []
        st.inside = vulling
        for kant in ("AUTO", "FRONT", "TOP", "SIDE", "BACK"):
            st.where = kant
            kies(mee, grootste)
            t = time.perf_counter()
            try:
                antwoord = ",".join(bpy.ops.zipper.add())
            except RuntimeError as err:
                antwoord = str(err).strip()
            sec = round(time.perf_counter() - t, 2)
            R["pogingen"].append([kant, sec, antwoord[:300]])
            rits = make.result_of(bpy.context.view_layer.objects.active) if antwoord == "FINISHED" else None
            if rits is not None:
                R["tijden"]["knop"] = sec
                break
            ververs()
            if {n: vinger(bpy.data.objects[n]) for n in namen} != voor:
                R["na_weigering_veranderd"] = True
        bewaar()
        if rits is None:
            R["rits"], R["klaar"] = False, True
            return
        ververs()
        R["rits"], R["melding"] = True, list(rits.get("uz_told") or [])
        mod = nodes.modifier(rits)
        R["kreeg_de_rits"] = "alle delen samen" if len(make.parts_of(make.original_of(rits))) == len(mee) > 1 else \
            make.original_of(rits).name
        R["lengte_pct"] = round(100 * float(nodes.read(mod, "Length")) / diag, 1)
        R["origineel_heel_onder_rits"] = {n: vinger(bpy.data.objects[n], False) for n in namen} == voor_kaal

        def stand(ob, x):
            nodes.put(nodes.modifier(ob), "Open", x)
            ob.update_tag()
            ververs()

        def te_zien():
            obs = [o for o in bpy.context.view_layer.objects if o and o.type == "MESH" and o.visible_get()
                   and (o.name in namen or o.name not in alles_voor)]
            return [o for o in obs if make.INSIDE not in o], [o for o in obs if make.INSIDE in o]

        # 4. Blijft het net heel? Dezelfde 3000 stralen van buitenaf op het model voor en na, met de rits dicht.
        t = time.perf_counter()
        stand(rits, 0.0)
        buiten_, binnen_ = te_zien()
        b1, _p = boom(buiten_)
        b2, _p = boom(binnen_)
        g = np.random.default_rng(28)
        richting = g.normal(size=(3000, 3))
        richting /= np.linalg.norm(richting, axis=1, keepdims=True)
        doel = lo + (hi - lo) * g.random((3000, 3))
        raak = gat = bult = prik = 0
        for k, d in zip(richting, doel):
            van, naar = Vector(d + k * diag * 1.5), Vector(-k)
            a = b0.ray_cast(van, naar)[3]
            if a is None:
                continue
            raak += 1
            c = b1.ray_cast(van, naar)[3]
            i = b2.ray_cast(van, naar)[3] if b2 else None
            gat += c is None or c > a + 0.015 * diag
            bult += c is not None and c < a - 0.015 * diag
            prik += i is not None and (c is None or i < c - 0.002 * diag)
        R["gat_pct"], R["bult_pct"], R["vulling_door_huid_pct"] = (round(100 * x / max(raak, 1), 2) for x in (gat, bult, prik))
        dicht_p, _t, rand = vlakken(rits)
        stand(rits, 1.0)
        open_p = vlakken(rits)[0]
        R["punten_kapot"] = int((~np.isfinite(open_p)).any(1).sum() + (~np.isfinite(dicht_p)).any(1).sum())
        if len(open_p) == len(dicht_p):
            la, lb = (np.linalg.norm(p[rand[:, 0]] - p[rand[:, 1]], axis=1) for p in (dicht_p, open_p))
            R["uitgerekt"] = int(((lb > 5 * la) & (lb > 0.04 * diag)).sum())
            R["opening_pct"] = round(100 * float(np.linalg.norm(open_p - dicht_p, axis=1).max()) / diag, 1)
        open_p = open_p[np.isfinite(open_p).all(1)]
        klok("meten", t)

        # De lijn van de rits zoals hij op het model ligt, voor de camera en voor de losse rits.
        mod.show_viewport = False
        ververs()
        ev = rits.evaluated_get(bpy.context.evaluated_depsgraph_get())
        me = ev.to_mesh()
        soort, co = np.empty(len(me.vertices), np.int32), np.empty(len(me.vertices) * 3, np.float32)
        me.attributes["uz_kind"].data.foreach_get("value", soort)
        me.vertices.foreach_get("co", co)
        ev.to_mesh_clear()
        mod.show_viewport = True
        m = np.array(rits.matrix_world)
        co = co.reshape(-1, 3).astype(float) @ m[:3, :3].T + m[:3, 3]
        ids = np.nonzero(soort == 3)[0]                          # op de lijn; twee verder ligt het punt naar buiten
        lijn, buit = co[ids], co[ids + 2] - co[ids]
        buit /= np.maximum(np.linalg.norm(buit, axis=1, keepdims=True), 1e-12)
        weg = buit.mean(0) / max(np.linalg.norm(buit.mean(0)), 1e-9)
        lang = float(np.linalg.norm(np.diff(lijn, axis=0), axis=1).sum())

        # 5. Plaatjes. Overal hetzelfde licht, camera schuin voor de rits.
        r = sc.render
        if motor == "cycles":
            r.engine, sc.cycles.samples, sc.cycles.device = "CYCLES", 32, "CPU"
        else:
            try:
                r.engine = "BLENDER_EEVEE_NEXT"                  # 4.2
            except TypeError:
                r.engine = "BLENDER_EEVEE"
            sc.eevee.taa_render_samples = 32
        r.resolution_x = r.resolution_y = 720
        r.pixel_aspect_x = r.pixel_aspect_y = 1.0
        r.resolution_percentage, r.use_border, r.film_transparent = 100, False, False
        r.use_compositing = r.use_sequencer = False
        r.use_single_layer = True
        if hasattr(r.image_settings, "media_type"):
            r.image_settings.media_type = "IMAGE"
        r.image_settings.file_format = "PNG"
        sc.view_settings.view_transform, sc.view_settings.exposure = "AgX", 0.0
        wereld = bpy.data.worlds.new("e28")
        wereld.use_nodes = True
        achter = next(n for n in wereld.node_tree.nodes if n.type == "BACKGROUND")
        achter.inputs[0].default_value, achter.inputs[1].default_value = (0.75, 0.82, 0.95, 1), 0.5
        sc.world = wereld
        midden = Vector((lo + hi) / 2)
        cam = bpy.data.objects.new("e28 cam", bpy.data.cameras.new("e28 cam"))
        sc.collection.objects.link(cam)
        sc.camera = cam
        cam.data.lens, cam.data.clip_start, cam.data.clip_end = 60, diag / 500, diag * 40
        d = Vector(weg)
        opzij = Vector((-d.y, d.x, 0))
        opzij = opzij.normalized() if opzij.length > 0.2 else Vector((0.5, -0.85, 0))
        kijk = d * 0.95 + opzij * 0.32
        kijk.z = max(kijk.z + 0.12, 0.10)
        kijk.normalize()
        draai = (-kijk).to_track_quat("-Z", "Y").to_matrix()
        vlak = Vector((kijk.x, kijk.y, 0))
        vlak = vlak.normalized() if vlak.length > 0.1 else Vector((0, -1, 0))
        for (opz, vooruit, hoog), watt, groot in (((-0.9, 1.6, 1.5), 330, 1.0), ((1.6, 1.4, 0.5), 110, 1.5), ((0.4, -1.6, 1.6), 260, 0.8)):
            licht = bpy.data.lights.new("e28 licht", "AREA")
            licht.energy, licht.size = watt * diag * diag, groot * diag
            o = bpy.data.objects.new("e28 licht", licht)
            sc.collection.objects.link(o)
            o.location = midden + (Vector((-vlak.y, vlak.x, 0)) * opz + vlak * vooruit + Vector((0, 0, hoog))) * diag
            o.rotation_euler = (midden - o.location).to_track_quat("-Z", "Y").to_euler()
        s = diag * 12
        vloer = bpy.data.meshes.new("e28 vloer")
        vloer.from_pydata([(-s, -s, 0), (s, -s, 0), (s, s, 0), (-s, s, 0)], [], [(0, 1, 2, 3)])
        stof = bpy.data.materials.new("e28 vloer")
        stof.use_nodes = True
        kleur = next(n for n in stof.node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs
        kleur["Base Color"].default_value, kleur["Roughness"].default_value = (0.10, 0.32, 0.36, 1), 0.9
        vloer.materials.append(stof)
        o = bpy.data.objects.new("e28 vloer", vloer)
        sc.collection.objects.link(o)
        o.location = (midden.x, midden.y, float(min(lo[2], open_p[:, 2].min())) - diag * 0.002)

        def zet_camera(punten, ruim):
            cam.rotation_mode, cam.rotation_euler = "XYZ", draai.to_euler()
            ververs()
            plek, _ = cam.camera_fit_coords(bpy.context.evaluated_depsgraph_get(), [float(x) for p in punten for x in p])
            mik = Vector(np.asarray(punten).mean(0))
            cam.location = plek + kijk * ((plek - mik).length * ruim)
            ververs()

        def foto(wat):
            begin = time.perf_counter()
            r.filepath = uit + "-" + wat + ".png"
            bpy.ops.render.render(write_still=True)
            if not os.path.isfile(r.filepath):
                raise RuntimeError("geen plaatje: " + wat)
            R["beelden"].append(wat)
            klok("foto_" + wat, begin)

        heel = np.concatenate([p0[:: max(1, len(p0) // 3000)], open_p[:: max(1, len(open_p) // 3000)]])
        zet_camera(heel, 0.08)
        for wat, x in (("dicht", 0.0), ("half", 0.5), ("open", 1.0)):
            stand(rits, x)
            foto(wat)
        dwars = np.cross(np.gradient(lijn, axis=0), buit)
        dwars /= np.maximum(np.linalg.norm(dwars, axis=1, keepdims=True), 1e-12)
        zet_camera(np.concatenate([lijn, lijn + dwars * lang * 0.3, lijn - dwars * lang * 0.3]), 0.05)
        stand(rits, 0.75)
        foto("dichtbij")

        # 6. Remove Zipper: is alles precies terug, en blijft er niets liggen?
        tand = float(nodes.read(mod, "Tooth Size"))
        kies([rits], rits)
        t = time.perf_counter()
        R["weghalen"] = ",".join(bpy.ops.zipper.remove())
        klok("weghalen", t)
        ververs()
        na = {n: vinger(bpy.data.objects[n]) if n in bpy.data.objects else None for n in namen}
        R["origineel_terug"] = na == voor
        R["veranderd"] = [n for n in namen if na[n] != voor[n]]
        R["blijft_liggen"] = sorted(o.name for o in sc.objects if o.name not in alles_voor and not o.name.startswith("e28"))
        bewaar()

        # 7. Ter vergelijking een losse rits op dezelfde plek: die gaat open, het model niet.
        op = lijn[::4] + buit[::4] * diag * 0.006
        thuis = Matrix.Translation(Vector(op.mean(0))) @ d.to_track_quat("Z", "Y").to_matrix().to_4x4()
        cu = bpy.data.curves.new("e28 lijn", "CURVE")
        cu.dimensions = "3D"
        sp = cu.splines.new("POLY")
        sp.points.add(len(op) - 1)
        terug = thuis.inverted()
        for q, p in zip(sp.points, op):
            q.co = (*(terug @ Vector(p)), 1)
        lijn_ob = bpy.data.objects.new("e28 lijn", cu)
        sc.collection.objects.link(lijn_ob)
        lijn_ob.matrix_world = thuis
        st.zipper_size = min(3.0, max(0.3, tand * 45 / lang))
        kies([lijn_ob], lijn_ob)
        t = time.perf_counter()
        try:
            bpy.ops.zipper.add()
            los = make.result_of(bpy.context.view_layer.objects.active)
            stand(los, 0.5)
            klok("losse_rits", t)
            zet_camera(heel, 0.08)
            foto("los")
        except Exception as err:  # noqa: BLE001  alleen vergelijking, telt niet mee in de uitslag
            R["losse_rits_fout"] = str(err)[:300]
        R["klaar"] = True
    except Exception:  # noqa: BLE001
        traceback.print_exc()
        R["fout"] = traceback.format_exc()[-900:]
    finally:
        bewaar()
        sys.stdout.flush()
        os._exit(0 if R.get("klaar") else 1)


# ------------------------------------------------------------------------------------------------ buiten Blender
def git(*a):
    return subprocess.run(["git", "-C", REPO, "-c", "core.autocrlf=false", *a], capture_output=True, check=True).stdout


def bouw():
    """De zip zoals maak_zip.sh hem maakt (dat script vraagt het losse programma zip, dat hier ontbreekt)."""
    doel = UIT + "/zipper_anything-1.1.0.zip"
    if not os.path.isfile(doel):
        with tarfile.open(fileobj=io.BytesIO(git("archive", RITS))) as t, zipfile.ZipFile(doel + ".deel", "w", zipfile.ZIP_DEFLATED) as z:
            for m in sorted(t.getmembers(), key=lambda m: m.name):
                if m.isfile() and (m.name.endswith((".py", ".toml")) or m.name == "LICENSE"):
                    z.writestr(m.name, t.extractfile(m).read())
        os.replace(doel + ".deel", doel)
    if not os.path.isfile(UIT + "/chest.glb"):
        inhoud = git("show", KIST)
        with open(UIT + "/chest.glb", "wb") as f:
            f.write(inhoud)
    return doel


def lees(pad):
    try:
        with open(pad, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def let_op(r):
    """Wat er opvalt, in gewone taal: (hier goed kijken, hard fout)."""
    kijk, fout = [], []
    if not r.get("klaar"):
        return kijk, ["MISLUKT: " + (r.get("fout") or "gestopt zonder uitleg, zie log").strip().splitlines()[-1][:150]]
    if r.get("na_weigering_veranderd"):
        fout.append("ORIGINEEL VERANDERD na een weigering")
    if not r["rits"]:
        return kijk, fout + ["GEEN RITS: " + r["pogingen"][0][2][:150]]
    if not (r["origineel_terug"] and r["origineel_heel_onder_rits"]):
        fout.append("ORIGINEEL VERANDERD: " + ", ".join(r["veranderd"] or ["terwijl de rits erop zat"]))
    if r["blijft_liggen"]:
        fout.append("blijft liggen na Remove: " + ", ".join(r["blijft_liggen"])[:100])
    if r["punten_kapot"]:
        fout.append(f"{r['punten_kapot']} kapotte punten")
    if r.get("niet_gevonden"):
        kijk.append("niet in het bestand: " + ", ".join(r["niet_gevonden"]))
    if r["pogingen"][-1][0] != "AUTO":
        kijk.append("pas gelukt met kant " + r["pogingen"][-1][0])
    if len(r["delen"]) > 1 and r["kreeg_de_rits"] != "alle delen samen":
        kijk.append("alleen dit deel kreeg de rits: " + r["kreeg_de_rits"])
    if r["gat_pct"] > 1:
        kijk.append(f"gat in de huid ({r['gat_pct']}%)")
    if r["bult_pct"] > 1:
        kijk.append(f"steekt uit ({r['bult_pct']}%)")
    if r["vulling_door_huid_pct"] > 0.3:
        kijk.append(f"vulling prikt door de huid ({r['vulling_door_huid_pct']}%)")
    if r.get("uitgerekt"):
        kijk.append(f"{r['uitgerekt']} uitgerekte randen")
    if r.get("opening_pct", 99) < 4:
        kijk.append("gaat nauwelijks open")
    if r.get("losse_rits_fout"):
        kijk.append("losse rits lukte niet (alleen vergelijking)")
    return kijk + ["melding: " + x[:90] for x in r["melding"]], fout


def blad(blender, modellen, soort):
    """Een vel met per model een rij plaatjes, om samen met BEOORDELING.md te bekijken."""
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        print("Geen PIL in deze Python: geen plaatjesblad, bekijk de losse png's")
        return
    m, kop = 380, 26
    vel = Image.new("RGB", (m * len(BEELDEN), (m + kop) * len(modellen)), "white")
    teken, letter = ImageDraw.Draw(vel), ImageFont.load_default(16)
    for i, n in enumerate(modellen):
        for k, b in enumerate(BEELDEN):
            tekst = {"dicht": n.upper() + ": dicht", "half": "half open", "los": "losse rits (nagebootst)"}.get(b, b)
            teken.text((k * m + 6, i * (m + kop) + 4), tekst, "black", font=letter)
            pad = f"{UIT}/{blender}{soort}__{n}-{b}.png"
            if os.path.isfile(pad):
                with Image.open(pad) as p:
                    vel.paste(p.convert("RGB").resize((m - 4, m - 4)), (k * m, i * (m + kop) + kop))
    vel.save(f"{UIT}/blad-{blender}{soort}.jpg", quality=88)
    print("Plaatjesblad:", f"{UIT}/blad-{blender}{soort}.jpg\n")


def tabel(blender, modellen, soort):
    regels = [f"Blender {blender}{soort}. knop = seconden na een klik op Add Zipper; heel = origineel precies terug na Remove Zipper.",
              f"{'model':10}{'vlakken':>9}{'knop s':>8}{'lengte %':>9}{'gat %':>7}{'bult %':>7}{'prik %':>7}{'heel':>6}  let op"]
    slecht = 0
    for n in modellen:
        r = lees(f"{UIT}/{blender}{soort}__{n}.json")
        if not r:
            regels.append(f"{n:10}  nog niet gedraaid")
            slecht = 1
            continue
        kijk, fout = let_op(r)
        slecht |= bool(fout)
        s = f"{n:10}{r.get('vlakken', 0):>9}"
        if r.get("klaar") and r["rits"]:
            s += (f"{r['tijden']['knop']:>8}{r['lengte_pct']:>9}{r['gat_pct']:>7}{r['bult_pct']:>7}{r['vulling_door_huid_pct']:>7}"
                  f"{'ja' if r['origineel_terug'] else 'NEE':>6}")
        regels.append(s + "  " + "; ".join(fout + kijk))
    regels.append("Een gat of bult kan ook het bandje van de rits zijn. Altijd zelf kijken op het plaatjesblad.")
    print("\n".join(regels))
    with open(f"{UIT}/tabel-{blender}{soort}.txt", "w", encoding="utf-8") as h:
        h.write("\n".join(regels) + "\n")
    blad(blender, modellen, soort)
    return int(slecht)


def buiten():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("wat", nargs="?", choices=("alles", "droog", "tabel"), default="alles")
    p.add_argument("--blender", choices=("4.2", "5.3", "beide"), default="beide")
    p.add_argument("--alleen", default=",".join(TIEN))
    p.add_argument("--opnieuw", action="store_true")
    p.add_argument("--tijd", type=int, default=600)
    p.add_argument("--motor", choices=("eevee", "cycles"), default="eevee")
    p.add_argument("--binnen", choices=("COPY", "BALLS", "NONE"), default="COPY")
    a = p.parse_args()
    modellen = a.alleen.split(",")
    if set(modellen) - set(MODELLEN):
        print("FOUT: modellen zijn:", ", ".join(MODELLEN))
        return 2
    os.makedirs(UIT, exist_ok=True)
    soort = "" if a.binnen == "COPY" else "-" + a.binnen.lower()
    versies = ("5.3", "4.2") if a.blender == "beide" else (a.blender,)
    if a.wat == "tabel":
        return max([tabel(v, modellen, soort) for v in versies])
    thuis = os.path.expanduser("~").replace("\\", "/")
    exe = {v: f"{thuis}/tools/blender/blender-{ {'4.2': '4.2.23', '5.3': '5.3.0'}[v] }-windows-x64/blender.exe" for v in versies}
    zip_ = bouw()
    mis = [x for x in [*exe.values(), zip_, *(MODELLEN[n][1] for n in modellen)] if not os.path.isfile(x)]
    if mis:
        print("FOUT: niet gevonden:", *mis, sep="\n  ")
        return 2
    if a.wat == "droog":
        with zipfile.ZipFile(zip_) as h:
            print("Zip:", zip_, h.namelist())
        print(f"GOED: {len(modellen)} modellen, {len(modellen) * len(versies)} starts klaar")
        return 0
    nep = os.environ.get("E28_NEP")                              # alleen om de buitenkant te toetsen zonder Blender
    if not nep and "blender.exe" in subprocess.run(["tasklist", "/fi", "imagename eq blender.exe"], capture_output=True, text=True).stdout.lower():
        print("FOUT: er draait al een Blender, wacht tot die klaar is")
        return 3
    slot = UIT + "/nep-slot" if nep else f"{thuis}/dortus-lokaal/blender-slot"
    try:
        os.mkdir(slot)
    except FileExistsError:
        print(f"FOUT: Blender-slot is bezet: {slot}")
        return 3
    try:
        for v in versies:
            huis = f"{UIT}/profiel/{v}"
            os.makedirs(huis, exist_ok=True)
            env = {k: w for k, w in os.environ.items() if not k.startswith("BLENDER_")}
            env.update(BLENDER_USER_RESOURCES=huis, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
            for n in modellen:
                uit = f"{UIT}/{v}{soort}__{n}"
                oud = lees(uit + ".json") or {}
                if not a.opnieuw and (oud.get("klaar") or oud.get("te_lang")):
                    continue
                for x in [uit + ".json"] + [f"{uit}-{b}.png" for b in BEELDEN]:
                    if os.path.isfile(x):
                        os.remove(x)
                begin = time.time()
                opdracht = [sys.executable, nep] if nep else [exe[v], "-b", "--factory-startup", "--python", os.path.abspath(__file__)]
                with open(uit + ".log", "w", encoding="utf-8") as log:
                    try:
                        subprocess.run([*opdracht, "--", n, zip_, uit, a.motor, a.binnen], env=env, stdin=subprocess.DEVNULL,
                                       stdout=log, stderr=subprocess.STDOUT, timeout=a.tijd)
                    except subprocess.TimeoutExpired:
                        r = dict(lees(uit + ".json") or {"model": n}, klaar=False, te_lang=True, fout=f"TE LANG: na {a.tijd} s gestopt")
                        with open(uit + ".json", "w", encoding="utf-8") as h:
                            json.dump(r, h)
                r = lees(uit + ".json")
                if not r:                                        # Blender zelf omgevallen voor de eerste regel
                    r = {"model": n, "klaar": False, "fout": "Blender stopte vanzelf, zie " + uit + ".log"}
                    with open(uit + ".json", "w", encoding="utf-8") as h:
                        json.dump(r, h)
                print(f"{v} {n}: {time.time() - begin:.0f} s, {'af' if r.get('klaar') else 'MISLUKT, zie ' + uit + '.log'}", flush=True)
    finally:
        os.rmdir(slot)
    return max([tabel(v, modellen, soort) for v in versies])


if __name__ == "__main__":
    if "--" in sys.argv:
        binnen()
    else:
        sys.exit(buiten())
