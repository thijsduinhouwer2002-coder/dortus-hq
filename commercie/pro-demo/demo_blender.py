"""Pro demo in Blender: model inlezen, Click Joints Pro (Figure from rig) erop, drie beelden en een notitie.

Wordt aangeroepen door maak.py, niet los. Klantmodellen komen nooit in de repo: alles wat dit script schrijft gaat
naar de werkmap die maak.py meegeeft (buiten de repo).

    blender -b --factory-startup --python demo_blender.py -- <model> <pro-zip> <werkmap> <hoogte_mm>

Stappen zoals de gids (dortus.com/click-joints/docs/#first-figure) en e2e/toetsen_reis_vroid.py: importeren
(.vrm zonder VRM-add-on als glTF met Bone Dir "Temperance"), alles schalen tot de figuur <hoogte_mm> hoog is,
het lijf kiezen, Check mesh, Make watertight, Figure from rig.
Schrijft in <werkmap>: 01-your-model.png, 02-joints-front.png, 03-joints-side.png, notitie.txt, uitslag.json,
demo.blend. Regels in het log beginnen met [pro-demo]; "PRO BEGIN" en "PRO EIND" omsluiten Figure from rig.
"""
import json
import math
import os
import shutil
import sys
import time

import bpy
from mathutils import Matrix, Vector

ORANJE = (1.0, 0.42, 0.02, 1.0)
GRIJS = (0.78, 0.78, 0.76, 1.0)
EIGEN = "bl_ext.user_default.click_joints"


def log(t):
    print(f"[pro-demo] {t}", flush=True)


def spoel():
    """Blender schrijft reports via C met een eigen buffer: eerst leegmaken, zodat ze tussen de markeringen landen."""
    import ctypes
    try:
        (ctypes.CDLL("ucrtbase") if sys.platform == "win32" else ctypes.CDLL(None)).fflush(None)
    except (OSError, AttributeError):
        pass


def vrm_addon():
    """Operator van de VRM-add-on (VRM Add-on for Blender), of None als die er niet is."""
    import addon_utils
    for mod in addon_utils.modules():
        naam = mod.__name__
        if naam.endswith("vrm") or naam.endswith("io_scene_vrm") or "vrm_addon" in naam:
            try:
                addon_utils.enable(naam, default_set=True)
            except Exception:  # noqa: BLE001
                continue
    try:  # hasattr op bpy.ops is altijd waar; get_rna_type faalt als de operator er niet is
        bpy.ops.import_scene.vrm.get_rna_type()
    except (KeyError, AttributeError, RuntimeError):
        return None
    return bpy.ops.import_scene.vrm


def importeer(model, werk, uitslag):
    ext = os.path.splitext(model)[1].lower()
    if ext == ".blend":
        bpy.ops.wm.open_mainfile(filepath=model)
        uitslag["import"] = ".blend geopend"
        return
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    if ext == ".fbx":
        bpy.ops.import_scene.fbx(filepath=model)
        uitslag["import"] = "FBX (standaard import)"
    elif ext in (".glb", ".gltf"):
        bpy.ops.import_scene.gltf(filepath=model, bone_heuristic="TEMPERANCE")
        uitslag["import"] = "glTF, Bone Dir Temperance"
    elif ext == ".vrm":
        op = vrm_addon()
        if op is not None:
            op(filepath=model)
            uitslag["import"] = "VRM via de VRM-add-on"
        else:
            glb = os.path.join(werk, "model_als_glb.glb")
            shutil.copyfile(model, glb)
            bpy.ops.import_scene.gltf(filepath=glb, bone_heuristic="TEMPERANCE")
            uitslag["import"] = ("VRM-add-on NIET gevonden: .vrm als .glb ingelezen (glTF, Bone Dir Temperance), "
                                 "zoals de gids het zegt; materialen kunnen anders ogen dan in VRoid")
            uitslag["meldingen"].append("VRM-add-on ontbreekt, .vrm via de glTF-route ingelezen")
    elif ext == ".obj":
        bpy.ops.wm.obj_import(filepath=model)
        uitslag["import"] = "OBJ (heeft nooit een rig)"
    else:
        raise SystemExit(f"onbekende bestandssoort {ext}")


def rig_van(ob):
    for m in ob.modifiers:
        if m.type == "ARMATURE" and m.object is not None:
            return m.object
    if ob.parent is not None and ob.parent.type == "ARMATURE":
        return ob.parent
    return None


def kies_lijf(sc):
    """Het lijf: de zichtbare mesh op een rig met de meeste punten (VRoid: Body). Zonder rig: de grootste mesh."""
    meshes = [o for o in sc.objects if o.type == "MESH" and o.visible_get()]
    met_rig = [o for o in meshes if rig_van(o) is not None]
    kandidaten = met_rig or meshes
    if not kandidaten:
        return None
    alle = [o.matrix_world @ Vector(c) for o in kandidaten for c in o.bound_box]
    hoogte = max(p.z for p in alle) - min(p.z for p in alle) or 1.0
    def score(o):  # haar heeft vaak de meeste punten, maar alleen het lijf loopt van kop tot voet
        hoeken = [o.matrix_world @ Vector(c) for c in o.bound_box]
        return (round(10 * (max(p.z for p in hoeken) - min(p.z for p in hoeken)) / hoogte), len(o.data.vertices))
    return max(kandidaten, key=score)


def grenzen(objs):
    """Wereld-bbox van de geëvalueerde (geposeerde) meshes."""
    dg = bpy.context.evaluated_depsgraph_get()
    lo, hi = Vector((1e30,) * 3), Vector((-1e30,) * 3)
    for o in objs:
        oe = o.evaluated_get(dg)
        me = oe.to_mesh()
        try:
            mw = oe.matrix_world
            for v in me.vertices:
                p = mw @ v.co
                lo = Vector(map(min, lo, p))
                hi = Vector(map(max, hi, p))
        finally:
            oe.to_mesh_clear()
    return lo, hi


def zichtbare_meshes(sc):
    return [o for o in sc.objects if o.type == "MESH" and o.visible_get() and not o.hide_render]


def schaal(sc, hoogte_mm, uitslag):
    lo, hi = grenzen(zichtbare_meshes(sc))
    per_m = sc.unit_settings.scale_length or 1.0
    h_bu = hi.z - lo.z
    uitslag["hoogte_binnen_mm"] = round(h_bu * per_m * 1000, 1)
    doel_bu = hoogte_mm / 1000.0 / per_m
    f = doel_bu / h_bu if h_bu > 0 else 1.0
    S = Matrix.Scale(f, 4)
    for o in [o for o in sc.objects if o.parent is None]:
        o.matrix_world = S @ o.matrix_world
    bpy.context.view_layer.update()
    lo, hi = grenzen(zichtbare_meshes(sc))
    uitslag["schaalfactor"] = round(f, 5)
    uitslag["hoogte_mm"] = round((hi.z - lo.z) * per_m * 1000, 1)
    uitslag["eenheid"] = f"scene scale_length {per_m}, lengte-eenheid {sc.unit_settings.length_unit}"
    log(f"hoogte binnen {uitslag['hoogte_binnen_mm']} mm, factor {f:.5f}, nu {uitslag['hoogte_mm']} mm")


def voorkant(sc, lijf):
    """-1 als de figuur naar -Y kijkt (Blender-vooraanzicht), +1 naar +Y. Uit de voetbotten: de teen wijst naar voren."""
    arm = rig_van(lijf) if lijf else None
    if arm is not None:
        som = 0.0
        for pb in arm.pose.bones:
            n = pb.name.lower()
            if "foot" in n or "toe" in n or "ankle" in n:
                kop, staart = arm.matrix_world @ pb.head, arm.matrix_world @ pb.tail
                som += staart.y - kop.y
        if abs(som) > 1e-6:
            return -1 if som < 0 else 1
    return -1


def camera(sc, objs, kant, richting):
    lo, hi = grenzen(objs)
    mid = (lo + hi) / 2
    maat = hi - lo
    cam = bpy.data.objects.get("pd_camera")
    if cam is None:
        cam = bpy.data.objects.new("pd_camera", bpy.data.cameras.new("pd_camera"))
        sc.collection.objects.link(cam)
    cam.data.type = "ORTHO"
    afstand = max(maat) * 3 + 1
    if kant == "voor":
        breedte = maat.x
        cam.location = mid + Vector((0, richting * afstand, 0))
        cam.rotation_euler = (math.radians(90), 0, 0 if richting < 0 else math.radians(180))
    else:  # zij: van rechts van de figuur gezien
        breedte = maat.y
        x = richting  # figuur kijkt naar -Y: zijn rechterkant ligt aan -X
        cam.location = mid + Vector((x * afstand, 0, 0))
        cam.rotation_euler = (math.radians(90), 0, math.radians(-90 if x < 0 else 90))
    r = sc.render
    groot = max(r.resolution_x, r.resolution_y)  # ortho_scale is de maat van de langste beeldzijde
    cam.data.ortho_scale = max(maat.z * 1.08 * groot / r.resolution_y, breedte * 1.08 * groot / r.resolution_x)
    cam.data.clip_start = 0.001
    cam.data.clip_end = afstand * 4
    sc.camera = cam


def render_instellen(sc):
    r = sc.render
    r.engine = "BLENDER_WORKBENCH"
    r.resolution_x, r.resolution_y, r.resolution_percentage = 1200, 1600, 100
    r.film_transparent = False
    r.image_settings.file_format = "PNG"
    sh = sc.display.shading
    sh.light = "STUDIO"
    sh.show_cavity = True
    sh.cavity_type = "WORLD"
    sh.show_object_outline = False
    sh.background_type = "VIEWPORT"
    sh.background_color = (0.93, 0.93, 0.92)
    if hasattr(sc.display, "render_aa"):
        sc.display.render_aa = "16"
    # Label "Render" in de hoek (regel 5: een render heet een render). Alleen de notitie, geen datum of naam.
    for naam in dir(r):
        if naam.startswith("use_stamp_") and isinstance(getattr(r, naam), bool):
            try:
                setattr(r, naam, False)
            except (AttributeError, TypeError):
                pass
    r.use_stamp = True
    r.use_stamp_note = True
    r.stamp_note_text = "Render"
    r.use_stamp_labels = False
    r.stamp_font_size = 36
    r.stamp_foreground = (1, 1, 1, 1)
    r.stamp_background = (0.1, 0.1, 0.1, 0.75)


def heeft_textuur(objs):
    for o in objs:
        for s in o.material_slots:
            m = s.material
            if m and m.use_nodes and any(n.type == "TEX_IMAGE" and n.image for n in m.node_tree.nodes):
                return True
    return False


def toon_alleen(sc, objs):
    houd = set(objs)
    for o in sc.objects:
        if o.type in ("MESH", "CURVE", "SURFACE", "META", "FONT", "GPENCIL", "GREASEPENCIL", "POINTCLOUD", "VOLUME",
                      "CURVES"):
            o.hide_render = o not in houd


def maak_render(sc, pad):
    sc.render.filepath = pad
    bpy.ops.render.render(write_still=True)
    log(f"beeld {os.path.basename(pad)}")


def mat(naam, kleur):
    m = bpy.data.materials.get(naam) or bpy.data.materials.new(naam)
    m.diffuse_color = kleur
    return m


def kleur_gewrichten(delen, straal):
    """Delen grijs; oranje alleen de passingvlakken van Click Joints (kogel, kom, pen, ring, sleuf) binnen straal van
    een snijpunt. Pro kleurt na de voxel-remesh soms grote driehoeken tot ver van het gewricht (strepen over de romp,
    GEZIEN 15 dec op AvatarSample_D); die blijven grijs. Pas na het bewaren van demo.blend."""
    import numpy as np
    oranje, grijs = mat("pd_oranje", ORANJE), mat("pd_grijs", GRIJS)
    punten = [Vector(o["cj_snijpunt"]) for o in delen if o.get("cj_snijpunt") is not None]
    n = 0
    for o in delen:
        me = o.data
        cj = [s.material is not None and s.material.name.startswith("Click Joints") for s in o.material_slots]
        for s in o.material_slots:
            s.material = grijs
        if not o.material_slots:
            me.materials.append(grijs)
        me.materials.append(oranje)
        nr = len(o.material_slots) - 1
        if not punten or not any(cj):
            continue
        mw = o.matrix_world
        delta = Vector(o.delta_location)
        pts = np.array([tuple(p) for p in punten])
        for f in me.polygons:
            if f.material_index < len(cj) and cj[f.material_index]:
                w = (mw @ f.center) - delta
                if np.min(np.linalg.norm(pts - np.array(tuple(w)), axis=1)) <= straal:
                    f.material_index = nr
                    n += 1
            elif f.material_index >= len(cj):
                f.material_index = 0
    return n


def main():
    argv = sys.argv[sys.argv.index("--") + 1:]
    model, zip_pad, werk, hoogte_mm = argv[0], argv[1], argv[2], float(argv[3])
    uitslag = {"model": os.path.basename(model), "blender": bpy.app.version_string, "pro_zip": os.path.basename(zip_pad),
               "doel_mm": hoogte_mm, "meldingen": [], "geplaatst": [], "overgeslagen": [], "beelden": []}
    t0 = time.time()
    importeer(model, werk, uitslag)
    bpy.ops.extensions.package_install_files(filepath=zip_pad, repo="user_default", enable_on_install=True)
    sc = bpy.context.scene
    lijf = kies_lijf(sc)
    if lijf is None:
        uitslag["meldingen"].append("Geen mesh in het bestand")
        schrijf(werk, uitslag)
        return
    arm = rig_van(lijf)
    uitslag["lijf"] = lijf.name
    uitslag["rig"] = arm.name if arm else None
    uitslag["botten"] = len(arm.data.bones) if arm else 0
    uitslag["meshes"] = [o.name for o in zichtbare_meshes(sc)]
    schaal(sc, hoogte_mm, uitslag)
    richting = voorkant(sc, lijf)
    uitslag["kijkt_naar"] = "-Y" if richting < 0 else "+Y"
    render_instellen(sc)

    # Beeld 1: het model zoals het binnenkwam (geschaald), eigen kleuren.
    voor = zichtbare_meshes(sc)
    toon_alleen(sc, voor)
    sc.display.shading.color_type = "TEXTURE" if heeft_textuur(voor) else "MATERIAL"
    camera(sc, voor, "voor", richting)
    maak_render(sc, os.path.join(werk, "01-your-model.png"))
    uitslag["beelden"].append("01-your-model.png")

    # Pro: Check mesh, Make watertight, Figure from rig (zoals de gids).
    for o in sc.objects:
        o.select_set(False)
    lijf.select_set(True)
    bpy.context.view_layer.objects.active = lijf
    if bpy.ops.click_joints.zet_om_mm.poll():
        bpy.ops.click_joints.zet_om_mm()
        uitslag["meldingen"].append("Convert to mm gebruikt")
    bpy.ops.click_joints.controleer()
    uitslag["watertight_bron"] = bool(lijf.get("cj_gesloten"))
    if bpy.ops.click_joints.maak_gesloten.poll():
        bpy.ops.click_joints.maak_gesloten()
    dicht = bpy.context.view_layer.objects.active
    if dicht is not None and dicht.get("cj_voxel"):  # werkelijke voxel (Pro maakt hem groter bij een groot model)
        uitslag["voxel_mm"] = round(float(dicht["cj_voxel"]) * (sc.unit_settings.scale_length or 1.0) * 1000, 2)
    spoel()
    log("PRO BEGIN")
    t = time.time()
    try:
        uit = bpy.ops.click_joints.figuur_uit_rig()
    except RuntimeError as e:
        uit = {f"fout {e}"}
    spoel()
    log("PRO EIND")
    uitslag["pro_uit"] = sorted(uit)
    uitslag["pro_seconden"] = round(time.time() - t)
    fig = sys.modules[EIGEN + ".betaald.figuur"]
    delen = [o for o in sc.objects if o.type == "MESH" and o.visible_get() and o.get("cj_deel")]
    naam = fig.figuur_naam(delen[0]) if delen else None
    alle = fig.figuur_gewrichten(sc.objects, naam) if naam else []
    over = next((o.get("cj_rig_overgeslagen") for o in sc.objects if o.get("cj_rig_overgeslagen")), "")
    for rec in alle:
        soort, g = rec.get("soort"), rec.get("graden")
        uitslag["geplaatst"].append({"naam": rec.get("naam"), "soort": fig.SOORT_TEKST.get(soort, soort),
                                     "bereik": fig.bereik_tekst(soort, g), "herkomst": rec.get("herkomst"),
                                     "regel": fig.regel(rec)})
    for stuk in [s.strip() for s in over.split("; ") if s.strip()]:
        if " (" in stuk and stuk.endswith(")"):
            wie, waarom = stuk.split(" (", 1)
            uitslag["overgeslagen"].append({"naam": wie, "waarom": waarom[:-1]})
        else:
            uitslag["overgeslagen"].append({"naam": stuk, "waarom": ""})
    uitslag["delen"] = sorted(o.name for o in delen)
    log(f"Figure from rig {uit}: {len(alle)} gewrichten, {len(delen)} delen, {uitslag['pro_seconden']} s")
    for x in uitslag["geplaatst"]:
        log(f"  geplaatst {x['regel']}")
    for x in uitslag["overgeslagen"]:
        log(f"  overgeslagen {x['naam']}: {x['waarom']}")
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(werk, "demo.blend"))

    # Beeld 2 en 3: de delen grijs, de gewrichten oranje (voor en zij). Niets geplaatst: het model in grijs.
    toon = delen or [o for o in zichtbare_meshes(sc) if o.visible_get()]
    toon_alleen(sc, toon)
    lo, hi = grenzen(toon)
    uitslag["oranje_vlakken"] = kleur_gewrichten(toon, 0.05 * (hi.z - lo.z)) if delen else 0
    if not delen:
        for o in toon:
            for s in o.material_slots:
                s.material = mat("pd_grijs", GRIJS)
    sc.display.shading.color_type = "MATERIAL"
    camera(sc, toon, "voor", richting)
    maak_render(sc, os.path.join(werk, "02-joints-front.png"))
    camera(sc, toon, "zij", richting)
    maak_render(sc, os.path.join(werk, "03-joints-side.png"))
    uitslag["beelden"] += ["02-joints-front.png", "03-joints-side.png"]
    uitslag["seconden_totaal"] = round(time.time() - t0)
    schrijf(werk, uitslag)
    log("KLAAR")


def schrijf(werk, u):
    with open(os.path.join(werk, "uitslag.json"), "w", encoding="utf-8") as f:
        json.dump(u, f, indent=2, ensure_ascii=False)


main()
