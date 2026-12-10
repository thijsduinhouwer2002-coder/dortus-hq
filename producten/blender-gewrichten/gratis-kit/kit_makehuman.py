"""Gratis printbare, poseerbare figuur met de GRATIS Click Joints (0.1.8), op de MakeHuman-basis (CC0 1.0).

Alleen knoppen uit de gratis zip: Make watertight, Place joint (Ball, Auto, 3D cursor), Export. Geen Pro-code.
Model: commercie/filmpjes/studio/modellen/makehuman-base.obj (groep body; de joint-kubusjes geven de gewrichtspunten).

Gebruik (twee fasen, hooguit één Blender tegelijk):
  blender -b --factory-startup --python kit_makehuman.py -- bouw  <gratis zip> <base.obj> <uitmap>
  blender -b --factory-startup --python kit_makehuman.py -- beeld <uitmap> <beeldmap>
Fase bouw: zip installeren, figuur laden en schalen (CJ_HOOGTE, standaard 250 mm), Make watertight, gewrichten één
voor één, meten, STL per deel naar <uitmap>/parts, uitslag <uitmap>/parts/measurements.json, <uitmap>/figuur.blend.
Fase beeld: renders (heel in een pose binnen het gemeten bereik, en uit elkaar) als JPG in <beeldmap>.
Uitslag in het log: regels [cj-mh].
"""
import json
import math
import os
import sys

import bmesh
import bpy
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

HOOGTE = float(os.environ.get("CJ_HOOGTE", "300"))
VOXEL = float(os.environ.get("CJ_VOXEL", "0.8"))
SPELING = float(os.environ.get("CJ_SPELING", "0.2"))
MIN_BEREIK = float(os.environ.get("CJ_MIN_BEREIK", "10"))  # graden; minder telt niet als gewricht

# (naam, punt, punt waar de as heen wijst, soort). As van romp naar het lid: de romp houdt de kogel, het lid de kom.
GEWRICHTEN = [
    ("neck", "neck", "head", "KOGEL"),
    ("shoulder_L", "l-shoulder", "l-elbow", "KOGEL"),
    ("shoulder_R", "r-shoulder", "r-elbow", "KOGEL"),
    ("elbow_L", "l-elbow", "l-hand", "KOGEL"),
    ("elbow_R", "r-elbow", "r-hand", "KOGEL"),
    ("hip_L", "l-upper-leg", "l-knee", "KOGEL"),
    ("hip_R", "r-upper-leg", "r-knee", "KOGEL"),
    ("knee_L", "l-knee", "l-ankle", "KOGEL"),
    ("knee_R", "r-knee", "r-ankle", "KOGEL"),
]
# Waar op het lid (deel van punt naar as-punt) we het proberen, in volgorde. Op het schouder-, heup- en nekpunt zelf
# snijdt het vlak loodrecht op het lid door de romp (bolnaad over de hele schouder): daar beginnen we verder het lid in.
SCHUIF = {"neck": (0.15, 0.2, 0.1), "shoulder": (0.45, 0.52, 0.6, 0.38), "hip": (0.3, 0.38, 0.46, 0.22),
          "elbow": (0.0, 0.15), "knee": (0.0, 0.06, -0.06, 0.12)}


def log(t):
    print(f"[cj-mh] {t}", flush=True)


def actief(ob):
    bpy.context.view_layer.update()
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob


def staat(ob):
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    open_ = sum(1 for e in bm.edges if len(e.link_faces) != 2)
    # losse stukken tellen
    gezien, stukken = set(), 0
    for v in bm.verts:
        if v.index in gezien:
            continue
        stukken += 1
        stapel = [v]
        gezien.add(v.index)
        while stapel:
            w = stapel.pop()
            for e in w.link_edges:
                o = e.other_vert(w)
                if o.index not in gezien:
                    gezien.add(o.index)
                    stapel.append(o)
    bm.free()
    return open_, stukken


def bvh_van(ob):
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    bm.transform(ob.matrix_world)
    t = BVHTree.FromBMesh(bm)
    bm.free()
    return t


def binnen(bvh, p):
    """Ligt punt p binnen de gesloten mesh? Pariteit van stralen in drie richtingen (meerderheid)."""
    stemmen = 0
    for r in (Vector((0.31, 0.17, 0.93)), Vector((-0.5, 0.8, 0.33)), Vector((0.7, -0.6, -0.39))):
        r.normalize()
        n, q = 0, p.copy()
        for _ in range(200):
            hit = bvh.ray_cast(q, r)
            if hit[0] is None:
                break
            n += 1
            q = hit[0] + r * 1e-4
        stemmen += n % 2
    return stemmen >= 2


def delen_nu():
    return [o for o in bpy.context.view_layer.objects if o is not None and o.type == "MESH" and o.visible_get()]


def midden(o):
    vs = [o.matrix_world @ v.co for v in o.data.vertices]
    return sum(vs, Vector()) / len(vs)


def bouw(zip_pad, obj_pad, uit):
    parts = os.path.join(uit, "parts")
    os.makedirs(parts, exist_ok=True)
    for f in os.listdir(parts):
        if f.endswith(".stl"):
            os.remove(os.path.join(parts, f))
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.extensions.package_install_files(filepath=zip_pad, repo="user_default", enable_on_install=True)
    ops = dir(bpy.ops.click_joints)
    log(f"Blender {bpy.app.version_string}; gratis knoppen: {sorted(ops)}")
    assert "figuur_uit_rig" not in ops and "plaats" in ops, "dit is niet de gratis zip"
    sc = bpy.context.scene
    us = sc.unit_settings
    us.system, us.scale_length, us.length_unit = "METRIC", 0.001, "MILLIMETERS"

    bpy.ops.wm.obj_import(filepath=obj_pad, use_split_groups=True, use_split_objects=True)
    body = next(o for o in bpy.data.objects if o.name == "body")
    pj = {o.name[len("joint-"):]: midden(o) for o in bpy.data.objects if o.name.startswith("joint-")}
    for o in list(bpy.data.objects):
        if o is not body:
            bpy.data.objects.remove(o)
    actief(body)
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    vs = [v.co for v in body.data.vertices]
    lo = Vector((min(v.x for v in vs), min(v.y for v in vs), min(v.z for v in vs)))
    hi = Vector((max(v.x for v in vs), max(v.y for v in vs), max(v.z for v in vs)))
    f = HOOGTE / (hi.z - lo.z)

    def zet(c):
        return Vector(((c.x - (lo.x + hi.x) / 2) * f, (c.y - (lo.y + hi.y) / 2) * f, (c.z - lo.z) * f))

    for v in body.data.vertices:
        v.co = zet(v.co)
    body.data.update()
    body.name = body.data.name = "MakeHuman"
    punten = {k: zet(c) for k, c in pj.items()}
    bpy.context.view_layer.update()
    o_, s_ = staat(body)
    log(f"geladen: hoogte {body.dimensions.z:.1f} mm, breedte {body.dimensions.x:.1f} mm, diepte {body.dimensions.y:.1f} mm, "
        f"foute randen {o_}, stukken {s_}, schaal x{f:.5f}")

    inst = sc.click_joints
    inst.voxel_mm = VOXEL
    # Altijd Make watertight: de MakeHuman-basis is wel dicht, maar snijdt zichzelf (mond, oogleden); zonder remesh
    # gaf de romp na de sneden 26 losse stukken en gaven schouders 0 graden bereik (run 3, 10 dec).
    if True:
        actief(body)
        bpy.ops.click_joints.maak_gesloten()
        body = bpy.context.view_layer.objects.active
        o_, s_ = staat(body)
        log(f"Make watertight (voxel {VOXEL} mm): {body.name}, {len(body.data.polygons)} vlakken, foute randen {o_}, stukken {s_}")
        if s_ > 1:  # binnenschillen (ogen, mond) weg: alleen het grootste stuk houden
            bm = bmesh.new()
            bm.from_mesh(body.data)
            bm.verts.ensure_lookup_table()
            groepen, gezien = [], set()
            for v in bm.verts:
                if v.index in gezien:
                    continue
                g, stapel = [v], [v]
                gezien.add(v.index)
                while stapel:
                    w = stapel.pop()
                    for e in w.link_edges:
                        x = e.other_vert(w)
                        if x.index not in gezien:
                            gezien.add(x.index)
                            g.append(x)
                            stapel.append(x)
                groepen.append(g)
            groepen.sort(key=len, reverse=True)
            weg = [v for g in groepen[1:] for v in g]
            bmesh.ops.delete(bm, geom=weg, context="VERTS")
            bm.to_mesh(body.data)
            bm.free()
            body.data.update()
            o_, s_ = staat(body)
            log(f"losse binnenstukken weg ({len(groepen) - 1}): foute randen {o_}, stukken {s_}")

    inst.speling_mm, inst.as_bron, inst.uit_elkaar, inst.kogel_auto, inst.soort = SPELING, "CURSOR", False, True, "KOGEL"
    uitslag = []
    for naam, p0, p1, soort in GEWRICHTEN:
        a, b = punten[p0], punten[p1]
        as_ = (b - a).normalized()
        rij = {"joint": naam, "type": "ball" if soort == "KOGEL" else "pin"}
        for schuif in SCHUIF[naam.split("_")[0]]:
            p = a + (b - a) * schuif
            kandidaten = [o for o in delen_nu() if binnen(bvh_van(o), p)]
            if not kandidaten:
                rij["skipped"] = "joint point not inside any part"
                log(f"{naam}: punt op {schuif:.2f} ligt in geen enkel deel")
                continue
            bron = kandidaten[0]
            voor = set(o.name for o in bpy.data.objects)
            sc.cursor.matrix = Matrix.Translation(p) @ as_.to_track_quat("Z", "Y").to_matrix().to_4x4()
            inst.soort = soort
            inst.kogel_auto = True
            actief(bron)
            try:
                r = bpy.ops.click_joints.plaats()
                melding = str(r)
            except RuntimeError as e:
                r, melding = {"FOUT"}, str(e).strip()[:200]
            nieuw = [bpy.data.objects[n] for n in set(o.name for o in bpy.data.objects) - voor]
            dl = [o for o in nieuw if o.get("cj_deel")]
            teken = [o for o in nieuw if o.name.endswith("_joint_too_thin")]
            for t in teken:
                bpy.data.objects.remove(t)
            if len(dl) == 2 and min(dl[0].get("cj_buig_graden", [0]) or [0]) < MIN_BEREIK:
                # Gewricht dat niet buigt (delen raken elkaar meteen): terugdraaien en verder het lid in proberen.
                melding = f"bends only {min(dl[0].get('cj_buig_graden', [0]) or [0]):.0f} degrees, undone"
                for o in dl:
                    bpy.data.objects.remove(o)
                bron.hide_set(False)
                dl = []
            if len(dl) == 2:
                A = next(o for o in dl if o["cj_deel"] == "A")
                u = 1.0
                rij.update({
                    "placed_at_fraction_of_limb": schuif,
                    "fit": {"groen": "Good fit", "oranje": "Tight", "rood": "Too thin"}.get(A["cj_passing"], A["cj_passing"]),
                    "ball_diameter_mm": round(2 * A["cj_kogel_r"] / u, 2),
                    "thinnest_wall_mm": round(A["cj_wand_mm"], 2),
                    "clearance_set_mm": round(A["cj_speling_mm"], 3),
                    "clearance_measured_mm": A.get("cj_speling_gemeten_mm"),
                    "bend_range_deg_8_directions": [round(x, 1) for x in A.get("cj_buig_graden", [])],
                    "parts_watertight_after_cut": [staat(o)[0] == 0 for o in dl],
                    "centre_mm": [round(x, 2) for x in A["cj_centrum"]], "axis": [round(x, 4) for x in A["cj_as"]],
                })
                rij.pop("skipped", None)
                rij["_A"], rij["_B"] = A.name, next(o for o in dl if o["cj_deel"] == "B").name
                log(f"{naam}: geplaatst op {schuif:.2f} van het lid; {rij['fit']}, kogel {rij['ball_diameter_mm']} mm, "
                    f"wand {rij['thinnest_wall_mm']} mm, speling {rij['clearance_measured_mm']} mm, bereik {rij['bend_range_deg_8_directions']}")
                break
            rij["skipped"] = f"at {schuif:.2f} of the limb: {melding}" + (" (too thin)" if teken else "")
            log(f"{naam}: niet op {schuif:.2f}: {melding} {'(te dun)' if teken else ''}")
        uitslag.append(rij)

    # Delen een naam geven naar wat erin zit
    plekken = {
        "head": punten["head"], "torso": punten["spine-1"],
        "arm_L": punten["l-elbow"], "arm_R": punten["r-elbow"],
        "thigh_L": (punten["l-upper-leg"] + punten["l-knee"]) / 2, "thigh_R": (punten["r-upper-leg"] + punten["r-knee"]) / 2,
        "shin_foot_L": punten["l-ankle"], "shin_foot_R": punten["r-ankle"],
    }
    eind = delen_nu()
    namen = {}
    for o in eind:
        t = bvh_van(o)
        hier = [k for k, p in plekken.items() if binnen(t, p)]
        nm = "_".join(hier) if hier else o.name
        namen[o.name] = nm
    for o in eind:
        o.name = namen[o.name]
    for rij in uitslag:
        for k in ("_A", "_B"):
            if k in rij:
                obj = bpy.data.objects.get(rij[k])
                rij["part_ball" if k == "_A" else "part_socket"] = obj.name if obj and obj.visible_get() else None
                rij.pop(k)
    delen = []
    for o in eind:
        o_, s_ = staat(o)
        delen.append({"part": o.name, "watertight_manifold": o_ == 0, "bad_edges": o_, "shells": s_,
                      "triangles": sum(len(p.vertices) - 2 for p in o.data.polygons),
                      "size_mm": [round(x, 1) for x in o.dimensions]})
        log(f"deel {o.name}: dicht {o_ == 0} (foute randen {o_}), stukken {s_}, maat {tuple(round(x, 1) for x in o.dimensions)}")
    sc.click_joints.exportmap = parts
    sc.click_joints.formaat = "STL"
    if any(o.get("cj_deel") for o in eind):
        bpy.ops.click_joints.exporteer()
    # een deel zonder cj_deel (als er niets gesneden is) los schrijven
    for o in eind:
        if not o.get("cj_deel"):
            actief(o)
            bpy.ops.wm.stl_export(filepath=os.path.join(parts, bpy.path.clean_name(o.name) + ".stl"),
                                  export_selected_objects=True, global_scale=1.0, use_scene_unit=False)
    uitkomst = {
        "model": "MakeHuman base mesh (makehuman/data/3dobjs/base.obj, CC0 1.0)",
        "addon": "Click Joints 0.1.8 (free), Blender " + bpy.app.version_string,
        "height_mm": round(HOOGTE, 1), "watertight_voxel_mm": VOXEL, "clearance_mm": SPELING,
        "joints": uitslag, "parts": delen,
        "note": "Values measured by the add-on in Blender (wall, clearance, bend range per 45 degree direction). Not a print result.",
    }
    with open(os.path.join(parts, "measurements.json"), "w", encoding="utf-8") as fh:
        json.dump(uitkomst, fh, indent=1)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(uit, "figuur.blend"))
    log(f"KLAAR bouw: {len(eind)} delen, {sum(1 for r in uitslag if 'skipped' not in r)} gewrichten")


# ---------- beelden ----------
BOOM = {  # gewricht: (ouderdeel, kinddeel) op naam; ellebogen passen niet in de gratis versie op deze maat
    "neck": ("torso", "head"), "shoulder_L": ("torso", "arm_L"), "shoulder_R": ("torso", "arm_R"),
    "hip_L": ("torso", "thigh_L"), "hip_R": ("torso", "thigh_R"), "knee_L": ("thigh_L", "shin_foot_L"),
    "knee_R": ("thigh_R", "shin_foot_R"),
}
# pose: (gewricht, buig-as in wereld, hoek in graden als deel van het kleinste gemeten bereik)
POSE = [
    ("neck", Vector((0, 1, 0)), 0.7), ("shoulder_L", Vector((1, 0, 0)), 0.8), ("shoulder_R", Vector((1, 0, 0)), -0.8),
    ("hip_L", Vector((1, 0, 0)), 0.8), ("knee_L", Vector((1, 0, 0)), -0.8), ("hip_R", Vector((0, 1, 0)), -0.5),
]


def beeld(uit, beeldmap, soort):
    os.makedirs(beeldmap, exist_ok=True)
    bpy.ops.wm.open_mainfile(filepath=os.path.join(uit, "figuur.blend"))
    meting = json.load(open(os.path.join(uit, "parts", "measurements.json"), encoding="utf-8"))
    sc = bpy.context.scene
    delen = [o for o in sc.objects if o is not None and o.type == "MESH" and o.visible_get()]
    for o in sc.objects:
        if o.type == "MESH" and not o.visible_get():
            o.hide_render = True
    mat = bpy.data.materials.new("plastic")
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (0.78, 0.76, 0.72, 1)
    bsdf.inputs["Roughness"].default_value = 0.45
    for o in delen:
        o.data.materials.clear()
        o.data.materials.append(mat)
        for p in o.data.polygons:
            p.material_index = 0
            p.use_smooth = True
        o.modifiers.clear()
    bpy.context.view_layer.update()

    def zoek(stuk):
        kand = [o for o in delen if (stuk + "_") in (o.name + "_")]
        return kand[0] if kand else None

    j = {r["joint"]: r for r in meting["joints"] if "skipped" not in r}
    # lege objecten per gewricht, in een boom
    lege = {}
    for naam, (ouder, kind) in BOOM.items():
        if naam not in j:
            continue
        e = bpy.data.objects.new("pivot_" + naam, None)
        sc.collection.objects.link(e)
        e.location = Vector(j[naam]["centre_mm"])
        lege[naam] = e
    bpy.context.view_layer.update()  # anders is matrix_world van de nieuwe lege objecten nog de eenheidsmatrix
    for naam, (ouder, kind) in BOOM.items():
        if naam not in lege:
            continue
        ouder_gewricht = next((g for g, (o2, k2) in BOOM.items() if k2 == ouder and g in lege), None)
        if ouder_gewricht:
            e = lege[naam]
            mw = e.matrix_world.copy()
            e.parent = lege[ouder_gewricht]
            e.matrix_parent_inverse = lege[ouder_gewricht].matrix_world.inverted()
        kd = zoek(kind)
        if kd:
            kd.parent = lege[naam]
            kd.matrix_parent_inverse = lege[naam].matrix_world.inverted()
    bpy.context.view_layer.update()

    world = bpy.data.worlds.new("w")
    sc.world = world
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs[0].default_value = (0.55, 0.56, 0.57, 1)
    world.node_tree.nodes["Background"].inputs[1].default_value = 0.6
    sc.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items] else "BLENDER_EEVEE"
    sc.view_settings.view_transform = "Standard"
    for naam, energie, rot in (("key", 2.2, (math.radians(50), 0, math.radians(30))), ("fill", 1.2, (math.radians(60), 0, math.radians(-120)))):
        ld = bpy.data.lights.new(naam, "SUN")
        ld.energy = energie
        ld.angle = math.radians(8)
        lo = bpy.data.objects.new(naam, ld)
        sc.collection.objects.link(lo)
        lo.rotation_euler = rot
    try:
        sc.eevee.use_shadows = True
    except AttributeError:
        pass
    # vloer
    bpy.ops.mesh.primitive_plane_add(size=4000, location=(0, 0, 0))
    vloer = bpy.context.active_object
    vm = bpy.data.materials.new("vloer")
    vm.use_nodes = True
    vm.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.45, 0.46, 0.47, 1)
    vm.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.9
    vloer.data.materials.append(vm)
    cam_d = bpy.data.cameras.new("cam")
    cam = bpy.data.objects.new("cam", cam_d)
    sc.collection.objects.link(cam)
    sc.camera = cam
    sc.render.image_settings.file_format = "JPEG"
    sc.render.image_settings.quality = 88

    def kader(naam):
        bpy.context.view_layer.update()
        pts = [o.matrix_world @ Vector(c) for o in delen for c in o.bound_box]
        lo = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
        hi = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
        vloer.location.z = lo.z - 0.2
        c = (lo + hi) / 2
        richting = Vector((0.45, -1.0, 0.18)).normalized()
        for w, h, suf in ((1920, 1080, "1920x1080"), (1200, 1200, "1200x1200")):
            sc.render.resolution_x, sc.render.resolution_y = w, h
            cam_d.lens = 85
            cam_d.sensor_fit = "AUTO"
            # afstand zodat het geheel past
            if w > h:
                grootte = max(hi.z - lo.z, (hi.x - lo.x) * h / w)
            else:
                grootte = max(hi.z - lo.z, hi.x - lo.x)
            fov = 2 * math.atan(36 / 2 / 85) * (h / w if w > h else 1.0)
            d = grootte * 1.18 / 2 / math.tan(fov / 2)
            cam.location = c + richting * d
            cam.rotation_euler = (-richting).to_track_quat("-Z", "Y").to_euler()
            cam_d.clip_start, cam_d.clip_end = 1, 20000
            sc.render.filepath = os.path.join(beeldmap, f"makehuman-{naam}-{suf}.jpg")
            bpy.ops.render.render(write_still=True)
            log(f"beeld {sc.render.filepath}")

    if soort == "posed":  # (a) heel, in een pose binnen het gemeten bereik
        gebruikt = []
        for naam, as_w, deel in POSE:
            if naam not in lege:
                continue
            bereik = j[naam]["bend_range_deg_8_directions"]
            hoek = deel * min(bereik) if bereik else 0
            e = lege[naam]
            bpy.context.view_layer.update()
            mw = e.matrix_world.copy()
            piv = mw.translation.copy()
            e.matrix_world = Matrix.Translation(piv) @ Matrix.Rotation(math.radians(hoek), 4, as_w) @ Matrix.Translation(-piv) @ mw
            gebruikt.append({"joint": naam, "deg": round(hoek, 1), "min_measured_range_deg": round(min(bereik), 1) if bereik else None})
        log(f"pose: {gebruikt}")
        with open(os.path.join(uit, "pose_in_render.json"), "w") as fh:
            json.dump(gebruikt, fh, indent=1)
        kader("posed")
        return
    # (b) uit elkaar: elk deel weg van de romp langs de lijn romp-deel
    romp = zoek("torso")
    cr = midden(romp) if romp else Vector((0, 0, HOOGTE / 2))
    for o in delen:
        if o is romp:
            continue
        v = midden(o) - cr
        o.location = v * 0.28
    kader("exploded")
    log("KLAAR beeld")


def main():
    args = sys.argv[sys.argv.index("--") + 1:]
    if args[0] == "bouw":
        bouw(args[1], args[2], args[3])
    else:
        for soort in ("posed", "exploded"):
            beeld(args[1], args[2], soort)


main()
