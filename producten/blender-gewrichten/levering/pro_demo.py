"""Pro demo (demostraat, 11 dec 2026): het model van een klant in, drie beelden en een gewrichtenlijst uit.

Gebruik (via pro_demo.sh): blender -b --factory-startup --python pro_demo.py -- <pro.zip> <model> <hoogte_mm> <uitmap>
Model: .fbx, .glb, .gltf, .vrm (als glTF met Bone Dir "Temperance") of .blend. Er moet een armature in zitten.
Stappen: importeren, alle meshes van de rig samen, schalen naar <hoogte_mm> (gemeten over alle meshes van de rig),
ALTIJD Make watertight (les MakeHuman-demo 11 dec: Check mesh noemde de mesh dicht en Figure from rig gaf
daarna 7 en 0 gewrichten, na Make watertight 8 en 6), Figure from rig, losse stukken per deel tellen
(les Mixamo-proef 10 dec: een los onderbeen in de romp zonder melding), drie renders en een lijst.
Schrijft in <uitmap>: 01-front.png, 02-exploded.png, 03-joints.png, joints.txt (Engels, voor het antwoord),
uitslag.json en figuur.blend. Geen klantbestanden in de repo: <uitmap> staat buiten de repo."""
import importlib
import json
import math
import os
import re
import shutil
import sys
import tempfile
import time

import bmesh
import bpy
from mathutils import Vector

UITSLAG = {"gewrichten": [], "overgeslagen": [], "los": [], "fouten": [], "delen": 0}
KLEUR = [(0.90, 0.45, 0.30, 1), (0.30, 0.60, 0.85, 1), (0.95, 0.78, 0.30, 1), (0.45, 0.75, 0.45, 1),
         (0.75, 0.45, 0.80, 1), (0.95, 0.55, 0.65, 1), (0.40, 0.80, 0.80, 1), (0.85, 0.65, 0.45, 1),
         (0.60, 0.60, 0.95, 1), (0.70, 0.85, 0.40, 1), (0.95, 0.60, 0.25, 1), (0.55, 0.45, 0.70, 1)]


def log(t):
    print(f"[cj-demo] {t}", flush=True)


def mod(naam):
    return importlib.import_module(f"bl_ext.user_default.click_joints.{naam}")


def kies(obs, actief=None):
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    for o in obs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = actief or (obs[0] if obs else None)


def importeer(pad):
    ext = os.path.splitext(pad)[1].lower()
    if ext == ".blend":
        bpy.ops.wm.open_mainfile(filepath=pad)
        return
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    if ext == ".fbx":
        bpy.ops.import_scene.fbx(filepath=pad)
    elif ext in (".glb", ".gltf", ".vrm"):
        if ext == ".vrm":  # VRM is glTF: kopie als .glb, zoals de stappen op BOOTH en Superhive
            tijdelijk = tempfile.mkdtemp()
            kopie = os.path.join(tijdelijk, "model.glb")
            shutil.copyfile(pad, kopie)
            try:
                bpy.ops.import_scene.gltf(filepath=kopie, bone_heuristic="TEMPERANCE")
            finally:
                shutil.rmtree(tijdelijk, ignore_errors=True)  # geen kopie van het klantmodel laten staan
        else:
            bpy.ops.import_scene.gltf(filepath=pad, bone_heuristic="TEMPERANCE")
        for o in list(bpy.context.scene.objects):
            if o.name.startswith("Icosphere"):  # hulpbol van de VRM-import
                bpy.data.objects.remove(o)
    else:
        raise RuntimeError(f"unknown file type {ext}")


def van_rig(o, rig):
    return o.type == "MESH" and (o.parent == rig or any(m.type == "ARMATURE" and m.object == rig for m in o.modifiers))


def voorbereiden(hoogte_mm):
    sc = bpy.context.scene
    us = sc.unit_settings
    us.system, us.scale_length, us.length_unit = "METRIC", 0.001, "MILLIMETERS"
    rigs = [o for o in sc.objects if o.type == "ARMATURE"]
    if not rigs:
        raise RuntimeError("no armature in this file: Figure from rig needs a rig")
    rig = max(rigs, key=lambda r: len(r.data.bones))
    meshes = [o for o in sc.objects if van_rig(o, rig)]
    if not meshes:
        raise RuntimeError("no mesh on the rig")
    for o in list(sc.objects):
        if o.type == "MESH" and o not in meshes:
            bpy.data.objects.remove(o)  # rekwisieten en hulpvormen zonder rig doen niet mee
    bpy.context.view_layer.update()
    lijf = max(meshes, key=lambda o: len(o.data.polygons))
    # hoogte in wereldmaat over alle meshes van de rig samen (FBX zet de schaal vaak op het rig-object;
    # bij VRoid is het grootste mesh soms het gezicht, dus niet één mesh meten)
    ws = [o.matrix_world @ Vector(c) for o in meshes for c in o.bound_box]
    h = max(v.z for v in ws) - min(v.z for v in ws)
    rig.scale = rig.scale * (hoogte_mm / max(h, 1e-9))
    bpy.context.view_layer.update()
    kies([rig] + meshes, rig)
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    kies(meshes, lijf)
    if len(meshes) > 1:
        bpy.ops.object.join()
    lijf = bpy.context.view_layer.objects.active
    log(f"model: {len(meshes)} meshes samen, {len(lijf.data.polygons)} vlakken, hoogte {lijf.dimensions.z:.1f} mm, rig {rig.name} ({len(rig.data.bones)} botten)")
    UITSLAG["vlakken_voor"] = len(lijf.data.polygons)
    try:
        UITSLAG["check_mesh"] = str(bpy.ops.click_joints.controleer())
    except Exception as e:  # noqa: BLE001
        UITSLAG["check_mesh"] = f"error {e}"
    UITSLAG["check_zegt_dicht"] = bool(lijf.get("cj_gesloten"))
    t = time.time()
    bpy.ops.click_joints.maak_gesloten()
    lijf = bpy.context.view_layer.objects.active
    if not any(m.type == "ARMATURE" for m in lijf.modifiers):
        lijf.modifiers.new("Armature", "ARMATURE").object = rig
    log(f"Make watertight: {len(lijf.data.polygons)} vlakken, {time.time() - t:.0f} s")
    inst = sc.click_joints
    inst.speling_mm, inst.uit_elkaar, inst.kogel_auto = 0.2, False, True
    kies([lijf])
    return rig, lijf


def eilanden(o):
    """Losse stukken in een deel, alleen stukken van minstens 15% van de langste maat (geen snippers)."""
    bm = bmesh.new()
    bm.from_mesh(o.data)
    bm.verts.ensure_lookup_table()
    gezien, stukken = set(), []
    for v in bm.verts:
        if v.index in gezien:
            continue
        st, pts = [v], []
        while st:
            x = st.pop()
            if x.index in gezien:
                continue
            gezien.add(x.index)
            pts.append(x.co.copy())
            st.extend(e.other_vert(x) for e in x.link_edges)
        lo = Vector([min(p[i] for p in pts) for i in range(3)])
        hi = Vector([max(p[i] for p in pts) for i in range(3)])
        stukken.append(max(hi - lo))
    bm.free()
    if not stukken:
        return 0
    groot = max(stukken)
    return sum(1 for s in stukken if s >= 0.15 * groot)


def figuur(lijf):
    t = time.time()
    try:
        r = bpy.ops.click_joints.figuur_uit_rig()
    except RuntimeError as e:
        r = f"error {str(e).strip()[:300]}"
        UITSLAG["fouten"].append(r)
    UITSLAG["seconden_figuur"] = round(time.time() - t)
    fig = mod("betaald.figuur")
    naam = fig.figuur_naam(bpy.context.view_layer.objects.active or lijf)
    alle = fig.figuur_gewrichten(bpy.context.scene.objects, naam)
    delen = [o for o in bpy.context.scene.objects if o.get("cj_figuur") == naam and o.visible_get() and o.type == "MESH"]
    over = next((o.get("cj_rig_overgeslagen") for o in bpy.context.scene.objects if o.get("cj_rig_overgeslagen")), None)
    UITSLAG["gewrichten"] = [fig.regel(x).replace(" · preset", "") for x in alle]
    UITSLAG["overgeslagen"] = [x.strip() for x in str(over).split("; ") if x.strip()] if over else []
    UITSLAG["delen"] = len(delen)
    for o in delen:
        n = eilanden(o)
        if n > 1:
            UITSLAG["los"].append(f"{o.get('cj_lid') or o.name} ({n} pieces)")
    log(f"Figure from rig: {r}, {len(alle)} gewrichten, {len(delen)} delen, {UITSLAG['seconden_figuur']} s")
    for x in UITSLAG["gewrichten"]:
        log(f"  geplaatst: {x}")
    for x in UITSLAG["overgeslagen"]:
        log(f"  overgeslagen: {x}")
    for x in UITSLAG["los"]:
        log(f"  LOS STUK: {x}")
    return delen


def kijkrichting(rig):
    """Van welke kant is de voorkant? Linkerbotten op +x betekent: de figuur kijkt naar -y."""
    xs = [b.head_local.x for b in rig.data.bones
          if re.search(r"(left|(^|[_.:])l([_.]|$)|_l_)", b.name.lower())]
    if not xs:
        return Vector((0, -1, 0))
    return Vector((0, -1, 0)) if sum(xs) / len(xs) > 0 else Vector((0, 1, 0))


def render(delen, pad, richting, schaal=1.12, midden=None, buig=False, los=False):
    sc = bpy.context.scene
    sc.click_joints.uit_elkaar = los
    mod("uit_elkaar").zet_alle(sc)
    wm = bpy.context.window_manager
    for o in delen:
        # alleen onderarm en scheen buigen: een gebogen heup draait de scheen niet mee in de weergave
        if o.get("cj_soort") == "SCHARNIER" and o.get("cj_deel") == "B" and str(o.get("cj_lid", "")).endswith(("forearm", "shin")):
            kies([o])
            try:
                wm.cj_scharnier_pose = float(min(45.0, (o.get("cj_bereik_graden") or 45) * 0.5)) if buig else 0.0
            except Exception as e:  # noqa: BLE001
                log(f"buig {o.name}: {e}")
    bpy.context.view_layer.update()
    for o in sc.objects:
        o.hide_render = o not in delen
    ws = [o.matrix_world @ Vector(c) for o in delen for c in o.bound_box]
    lo = Vector([min(v[i] for v in ws) for i in range(3)])
    hi = Vector([max(v[i] for v in ws) for i in range(3)])
    grootte = max(hi - lo)
    c = midden if midden is not None else (lo + hi) / 2
    sc.render.engine = "BLENDER_WORKBENCH"
    sc.render.resolution_x, sc.render.resolution_y = 1400, 1600
    sh = sc.display.shading
    sh.light, sh.color_type, sh.show_cavity, sh.show_shadows = "STUDIO", "OBJECT", True, True
    sh.show_object_outline, sh.object_outline_color = True, (0.1, 0.1, 0.1)
    w = sc.world or bpy.data.worlds.new("w")
    sc.world = w
    w.color = (0.93, 0.93, 0.95)
    sh.background_type = "WORLD"
    sc.view_settings.view_transform = "Standard"
    cam = sc.camera
    if cam is None:
        cam = bpy.data.objects.new("cj_demo_cam", bpy.data.cameras.new("cj_demo_cam"))
        sc.collection.objects.link(cam)
        sc.camera = cam
    cam.data.type, cam.data.clip_end, cam.data.clip_start = "ORTHO", grootte * 40, grootte * 0.01
    cam.data.ortho_scale = grootte * schaal
    cam.location = c - richting.normalized() * grootte * 6
    cam.rotation_euler = richting.to_track_quat("-Z", "Y").to_euler()
    sc.render.filepath = pad
    bpy.ops.render.render(write_still=True)
    log(f"render {os.path.basename(pad)}")


def joints_txt(pad, hoogte_mm, model):
    regels = [f"Click Joints Pro demo: {os.path.basename(model)}, scaled to {hoogte_mm / 10:.0f} cm, "
              f"Blender {bpy.app.version_string}, Make watertight then Figure from rig.", ""]
    regels.append(f"Placed by Figure from rig ({len(UITSLAG['gewrichten'])}):")
    regels += [f"- {x}" for x in UITSLAG["gewrichten"]] or ["- none"]
    regels += ["", f"Skipped, with the reason Pro gives ({len(UITSLAG['overgeslagen'])}):"]
    regels += [f"- {x}" for x in UITSLAG["overgeslagen"]] or ["- none"]
    if UITSLAG["los"]:
        regels += ["", "Check before you send: these parts have a loose piece inside (not reported by Pro):"]
        regels += [f"- {x}" for x in UITSLAG["los"]]
    with open(pad, "w", encoding="utf-8") as f:
        f.write("\n".join(regels) + "\n")


def main():
    argv = sys.argv[sys.argv.index("--") + 1:]
    zip_pad, model, hoogte_mm, uit = argv[0], argv[1], float(argv[2]), argv[3]
    os.makedirs(uit, exist_ok=True)
    begin = time.time()
    bpy.ops.extensions.package_install_files(filepath=zip_pad, repo="user_default", enable_on_install=True)
    vorige = os.path.join(uit, "uitslag.json")
    if os.path.basename(model) == "figuur.blend" and os.path.exists(vorige):
        # alleen de beelden opnieuw, van een eerdere run (Figure from rig duurt minuten)
        bpy.ops.wm.open_mainfile(filepath=model)
        UITSLAG.update(json.load(open(vorige, encoding="utf-8")))
        rig = next(o for o in bpy.context.scene.objects if o.type == "ARMATURE")
        delen = [o for o in bpy.context.scene.objects if o.get("cj_deel") and o.visible_get() and o.type == "MESH"]
        model = UITSLAG.get("model", model)
    else:
        importeer(model)
        rig, lijf = voorbereiden(hoogte_mm)
        delen = figuur(lijf)
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(uit, "figuur.blend"))
    if len(delen) > 1:
        for i, o in enumerate(sorted(delen, key=lambda o: -max((o.matrix_world @ Vector(c)).z for c in o.bound_box))):
            o.color = KLEUR[i % len(KLEUR)]
        v = kijkrichting(rig)
        voor = Vector((0.35, -v.y, -0.2))  # kijkrichting van de camera: naar de voorkant, iets schuin en van boven
        render(delen, os.path.join(uit, "01-front.png"), voor)
        render(delen, os.path.join(uit, "02-exploded.png"), Vector((0, -v.y, 0)), schaal=1.2, los=True)
        zij = Vector((1.0, -0.3 * v.y, -0.12))  # bijna van opzij, hele figuur: daar zie je ellebogen en knieën buigen
        render(delen, os.path.join(uit, "03-joints.png"), zij, schaal=1.15, buig=True)
    joints_txt(os.path.join(uit, "joints.txt"), hoogte_mm, model)
    UITSLAG.update({"seconden": UITSLAG.get("seconden") or round(time.time() - begin), "blender": bpy.app.version_string,
                    "hoogte_mm": hoogte_mm, "model": os.path.basename(model)})
    with open(os.path.join(uit, "uitslag.json"), "w", encoding="utf-8") as f:
        json.dump(UITSLAG, f, indent=1, ensure_ascii=False)
    ok = UITSLAG["delen"] > 1 and not UITSLAG["fouten"]
    log(f"{'KLAAR' if ok else 'MISLUKT'}: {len(UITSLAG['gewrichten'])} gewrichten, {len(UITSLAG['overgeslagen'])} overgeslagen, "
        f"{len(UITSLAG['los'])} delen met los stuk, {UITSLAG['seconden']} s")


main()
