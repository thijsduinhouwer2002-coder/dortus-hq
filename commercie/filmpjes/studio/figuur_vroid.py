"""Regisseur 67 (#864, 4 dec 2026): de CC0 VRoid-avatar AvatarSample_D als figuur voor een opname.
Zelfde stappen als de proef van de hoofdchat (producten/blender-gewrichten/proeven/vroid/proef_vroid.py):
glTF-import met Bone Dir = Temperance, alle delen 300 mm hoog, samen tot één mesh, Make watertight van Click Joints Pro,
rig als Armature-modifier. De .vrm staat niet in de repo (16 MB): CJ_GLB wijst naar de hernoemde .glb.
    curl -L -o d.zip https://opengameart.org/sites/default/files/avatarsample_d_0.zip
Geeft (rig, figuur, None) zoals figuur_laden.laad_figuur."""
import os

import bmesh
import bpy

GLB = os.environ.get("CJ_GLB", "/tmp/vroid/avatar_d.glb")
BRON = None   # mesh van vóór Make watertight (met de materialen per vlak), om de kleuren terug te zetten


def log(t):
    print(f"KORT vroid {t}", flush=True)


def _actief(ob):
    bpy.context.view_layer.update()
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob


def open_randen(ob):
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    n = sum(1 for e in bm.edges if len(e.link_faces) < 2)
    bm.free()
    return n


def laad_vroid(hoogte_mm=300.0):
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    us = bpy.context.scene.unit_settings
    us.system, us.scale_length, us.length_unit = "METRIC", 0.001, "MILLIMETERS"
    bpy.ops.import_scene.gltf(filepath=GLB, bone_heuristic="TEMPERANCE")
    for o in list(bpy.context.scene.objects):
        if o.name.startswith("Icosphere"):
            bpy.data.objects.remove(o)
    rig = next(o for o in bpy.context.scene.objects if o.type == "ARMATURE")
    body = bpy.data.objects["Body"]
    rig.scale = rig.scale * (hoogte_mm / body.dimensions.z)
    if os.environ.get("CJ_VROID_DRAAI", "1") == "1":
        # Een VRM kijkt na de import naar +Y. Pro neemt -Y als voorkant (Blenders vooraanzicht); zonder draai buigt de
        # knie naar voren (GEZIEN, opname 1 van regisseur-67). Dus eerst 180 graden om Z, zoals je een model naar het
        # vooraanzicht draait.
        import math
        rig.rotation_euler.z += math.pi
    bpy.context.view_layer.update()
    for o in bpy.context.scene.objects:
        o.select_set(True)
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    for o in bpy.context.scene.objects:
        o.select_set(o.type == "MESH")
    bpy.context.view_layer.objects.active = body
    bpy.ops.object.join()
    body = bpy.context.view_layer.objects.active
    bpy.context.view_layer.update()
    f2 = hoogte_mm / body.dimensions.z   # Body alleen was lager dan avatar met haar: nu de hele figuur op maat
    if abs(f2 - 1.0) > 0.002:
        z0 = min((body.matrix_world @ v.co).z for v in body.data.vertices)
        for o in (rig, body):
            o.select_set(True)
        if body.parent is rig:
            rig.scale = rig.scale * f2
        else:
            rig.scale = rig.scale * f2
            body.scale = body.scale * f2
        bpy.context.view_layer.update()
        bpy.context.view_layer.objects.active = rig
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
        bpy.context.view_layer.update()
        log(f"op maat: factor {f2:.4f}, onderkant was {z0:.2f}")
    log(f"avatar {body.name}: {body.dimensions.z:.1f} mm hoog, open randen {open_randen(body)}, botten {len(rig.data.bones)}")
    if os.environ.get("CJ_DICHT", "1") == "1" and open_randen(body):
        _actief(body)
        try:
            bpy.ops.click_joints.maak_gesloten()
        except RuntimeError as e:
            log(f"MAKE WATERTIGHT fout {str(e)[:200]}")
        nieuw = bpy.context.view_layer.objects.active
        if nieuw is not body:
            log(f"watertight: {nieuw.name}, open randen {open_randen(nieuw)}")
            oud = body
            body = nieuw
            global BRON
            BRON = (oud.data.copy(), oud.matrix_world.copy(), [m for m in oud.data.materials])
            bpy.data.objects.remove(oud)
    if os.environ.get("CJ_VROID_KNIEGRENS", "0") == "1":
        # Tijdelijk (#864, tot Bram de buigkant van knieën zonder grens repareert): een kniegrens in de rig, zoals een
        # rig met grenzen die heeft. Pro leest hem (grens_x) en buigt de knie dan naar achter in plaats van naar voren.
        import math
        for kant in ("L", "R"):
            pb = rig.pose.bones.get(f"J_Bip_{kant}_LowerLeg")
            if pb is not None:
                c = pb.constraints.new("LIMIT_ROTATION")
                c.use_limit_x, c.owner_space = True, "LOCAL"
                c.min_x, c.max_x = math.radians(-135.0), 0.0
        log("kniegrens 0 tot 135 graden (naar achter) in de rig gezet")
    if not any(m.type == "ARMATURE" for m in body.modifiers):
        body.modifiers.new("Armature", "ARMATURE").object = rig
    _actief(body)
    return rig, body, None


KLEUR = [   # (stukje van de materiaalnaam, kleur): huid, haar, kleding, schoenen; de rest een zachte kleur
    (("eyehighlight", "eyewhite"), (0.97, 0.97, 0.97, 1.0)),   # r3: ogen per laag (_ogen): glans en oogwit wit
    (("eyeiris",), (0.30, 0.13, 0.08, 1.0)),                     # iris warm bruin
    (("eyeline", "eyelash", "facebrow", "facemouth"), (0.08, 0.05, 0.05, 1.0)),
    (("skin", "face", "body_00", "eye"), (0.96, 0.80, 0.70, 1.0)),
    (("hair",), (0.36, 0.20, 0.12, 1.0)),
    (("shoe", "boots"), (0.10, 0.10, 0.12, 1.0)),
    (("bottom", "skirt", "pants"), (0.11, 0.18, 0.40, 1.0)),
    (("tops", "cloth", "shirt", "accessory"), (0.95, 0.95, 0.97, 1.0)),
]


OOG = ("EyeWhite", "EyeIris", "EyeHighlight", "Face_00_SKIN", "FaceEyeline", "FaceEyelash", "FaceBrow")   # van achter naar voor (mond niet: dat plaatje heeft ook de open monden)
OOG_D = 0.8   # mm: hoe ver een laag van het vlak van de gesloten mesh mag liggen
OOG_D_HUID = 0.35   # de huid ligt over de randen van oogwit en iris: dichtbij, anders worden de ogen te klein


def _pixels(mat):
    """RGBA-plaatje van de basiskleur van een glTF-materiaal als (breedte, hoogte, lijst) of None."""
    if mat is None or not mat.use_nodes:
        return None
    for n in mat.node_tree.nodes:
        if n.type == "TEX_IMAGE" and n.image is not None:
            im = n.image
            w, h = im.size
            if w and h:
                return w, h, im.pixels[:]
    return None


def _ogen(o, bm, mats, idx, plek, gewricht):
    """r3 (#864): de ogen zagen er leeg uit. Iris, oogwit, lijn en glans zijn in een VRoid losse lagen met een plaatje
    met doorzichtige delen; het dichtstbijzijnde vlak pakte daardoor huid of een doorzichtig stuk. Nu per laag het
    plaatje zelf lezen op het punt dat het dichtst bij het vlak ligt, en de bovenste laag die daar niet doorzichtig is,
    bepaalt de kleur (oogwit, iris, glans, lijn). Alleen in het hoofd (boven 80 procent van de hoogte)."""
    from mathutils.bvhtree import BVHTree
    from mathutils.geometry import barycentric_transform
    namen = [m.name for m in mats]
    uv = bm.loops.layers.uv.active
    if uv is None:
        log("ogen: geen uv")
        return
    w = o.matrix_world
    zs = [(w @ v.co).z for v in o.data.vertices]
    zmin, zmax = min(zs), max(zs)
    hoofd = zmin + 0.8 * (zmax - zmin) if zmax - zmin > 100 else -1e9
    lagen = []
    for stuk in OOG:
        mi = next((k for k, n in enumerate(namen) if stuk in n), None)
        if mi is None:
            continue
        pix = _pixels(mats[mi])
        fs = [f for f in bm.faces if idx[f.index] == mi]
        if not fs or pix is None:
            continue
        b2 = bmesh.new()
        for f in fs:
            b2.faces.new([b2.verts.new(v.co) for v in f.verts])
        b2.faces.ensure_lookup_table()
        lagen.append((stuk, BVHTree.FromBMesh(b2), b2, fs, pix, plek[namen[mi]]))
    teller = {}
    iris_rgb = []
    laag_plek = {plek[n] for n in namen if any(st in n for st in OOG + ("FaceMouth", "EyeExtra")) and "SKIN" not in n}
    huid = plek[next(n for n in namen if "Face_00_SKIN" in n or "Body_00_SKIN" in n)]
    for f in o.data.polygons:
        if f.material_index in gewricht:
            continue
        c = w @ f.center
        if c.z < hoofd:
            continue
        keus = None
        for stuk, boom, b2, fs, (pw, ph, px), p in lagen:
            hit = boom.find_nearest(c, OOG_D_HUID if stuk == "Face_00_SKIN" else OOG_D)
            if hit[0] is None:
                continue
            bf = fs[hit[2]]
            ls = bf.loops
            # driehoek uit de vlakken: de eerste drie hoeken volstaan voor quads die vlak liggen
            a, b, cc = (lp.vert.co for lp in ls[:3])
            ua, ub, uc = (lp[uv].uv.to_3d() for lp in ls[:3])
            t = barycentric_transform(hit[0], a, b, cc, ua, ub, uc)
            x = min(pw - 1, max(0, int((t.x % 1.0) * pw)))
            y = min(ph - 1, max(0, int((t.y % 1.0) * ph)))
            k = 4 * (y * pw + x)
            if px[k + 3] > 0.5:
                keus = (stuk, p, px[k:k + 3])
        if keus is None and f.material_index in laag_plek:
            f.material_index = huid   # dichtstbijzijnd vlak was een doorzichtig stuk van een laag: gewoon huid
            teller["huid"] = teller.get("huid", 0) + 1
        if keus is not None:
            f.material_index = keus[1]
            teller[keus[0]] = teller.get(keus[0], 0) + 1
            if keus[0] == "EyeIris":
                iris_rgb.append(keus[2])
    for laag in lagen:
        laag[2].free()
    if iris_rgb:
        global IRIS
        IRIS = tuple(sorted(r[i] for r in iris_rgb)[len(iris_rgb) // 2] for i in range(3))
    log(f"ogen {o.name}: {teller}, iris {tuple(round(x, 2) for x in IRIS) if IRIS else None}")


IRIS = None


def kleuren(delen):
    """Per materiaal een effen kleur, zoals een print in een paar kleuren filament. Gewrichten (Click Joints) blijven
    zoals de add-on ze zet. Logt de materiaalnamen zodat je ziet wat waarheen ging."""
    if BRON is not None:
        from mathutils.bvhtree import BVHTree
        me, mw, mats = BRON
        bm = bmesh.new()
        bm.from_mesh(me)
        bm.transform(mw)
        bm.faces.ensure_lookup_table()
        idx = [f.material_index for f in bm.faces]
        boom = BVHTree.FromBMesh(bm)
        for o in delen:
            eigen = [m for m in o.data.materials]
            gewricht = {i for i, m in enumerate(eigen) if m is not None and m.name.startswith("Click Joints")}
            plek = {}
            for m in mats:
                if m.name not in [x.name for x in o.data.materials if x]:
                    o.data.materials.append(m)
                plek[m.name] = [x.name if x else "" for x in o.data.materials].index(m.name)
            w = o.matrix_world
            for f in o.data.polygons:
                if f.material_index in gewricht:
                    continue
                hit = boom.find_nearest(w @ f.center)
                if hit[2] is not None:
                    f.material_index = plek[mats[idx[hit[2]]].name]
            if os.environ.get("CJ_VROID_OGEN", "1") == "1":
                _ogen(o, bm, mats, idx, plek, gewricht)
        bm.free()
    gezien = {}
    for o in delen:
        for m in o.data.materials:
            if m is None or m.name in gezien or m.name.startswith("Click Joints"):
                continue
            n = m.name.lower()
            kl = next((k for woorden, k in KLEUR if any(w in n for w in woorden)), (0.85, 0.55, 0.45, 1.0))
            if "eyeiris" in n and IRIS is not None:   # r3: kleur uit het plaatje van de iris (sRGB naar lineair)
                kl = tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in IRIS) + (1.0,)
            m.diffuse_color = kl
            gezien[m.name] = kl
    log(f"kleuren: {', '.join(f'{k}={tuple(round(x, 2) for x in v[:3])}' for k, v in gezien.items())}")
    # regisseur-67 r2: lichte strepen over benen en shirt waren de randen van de lage-polymesh: glad tot 35 graden
    if os.environ.get("CJ_VROID_GLAD", "1") == "1":
        import math
        for o in delen:
            try:
                o.data.shade_smooth()
                o.data.set_sharp_from_angle(angle=math.radians(35))
            except Exception as f:  # noqa: BLE001
                log(f"glad {o.name}: {f}")
