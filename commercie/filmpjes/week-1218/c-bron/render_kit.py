"""Shorts C3 en C5 in de huisstijl (17 dec 2026): Workbench-render zonder UI, doorzichtig, daarna op de gradiënt.
blender -b --factory-startup --python render_kit.py -- <scene> <uitmap> <clip:duur,...> [proef]
scene kit: de tien STL's uit de release printkit-d-30cm (KIT=map), elk deel een eigen filamentkleur, sokkel.
scene fit: de Fit test strip van Pro 1.2.30 (FIT_BLEND=beide.blend), elke kop een eigen kleur.
Clips kit: kantel, nekuit. Clips fit: strip. Met 'proef' alleen een paar losse beelden per clip."""
import bpy, math, os, sys, json
import numpy as np
from mathutils import Euler, Matrix, Vector

a = sys.argv[sys.argv.index("--") + 1:]
SCENE, UIT = a[0], a[1]
CLIPS = [(c.split(":")[0], float(c.split(":")[1])) for c in a[2].split(",")]
PROEF = len(a) > 3 and a[3] == "proef"
FPS = 30
sc = bpy.context.scene
LOG = {"scene": SCENE, "clips": a[2]}


def log(t):
    print(f"[kit] {t}", flush=True)


def ease(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)


def _srgb(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c) + (1.0,)


KLEUR = {"wit": _srgb("F2EFE9"), "teal": _srgb("2EC4B6"), "oranje": _srgb("FF8C42"), "paars": _srgb("9B8CFF"),
         "roze": _srgb("FF6F91"), "geel": _srgb("FFD166")}
MATS = {}
# STUDIO=1: herbruikbare studioscène (Codex 17 dec): EEVEE met schaduw, sokkel op een snijmat, donkere achtergrond
STUDIO = os.environ.get("STUDIO") == "1"


def pbr(m, c, rough=0.5, emit=0.0):
    m.diffuse_color = c
    m.roughness = rough
    if STUDIO:
        m.use_nodes = True
        b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
        b.inputs["Base Color"].default_value = c
        b.inputs["Roughness"].default_value = rough
        if emit:
            b.inputs["Emission Color"].default_value = c
            b.inputs["Emission Strength"].default_value = emit
    return m


def mat(k):
    if k not in MATS:
        m = bpy.data.materials.new(f"Filament {k}")
        pbr(m, KLEUR[k] if isinstance(k, str) else k, 0.45)
        MATS[k] = m
    return MATS[k]


def kleur(o, k):
    o.data.materials.clear()
    o.data.materials.append(mat(k))


def bbox_w(obs):
    ws = [o.matrix_world @ Vector(c) for o in obs for c in o.bound_box]
    return (Vector([min(v[i] for v in ws) for i in range(3)]), Vector([max(v[i] for v in ws) for i in range(3)]))


def sokkel(obs, r_fac=0.17, groot=None):
    lo, hi = bbox_w(obs)
    g = groot or max(hi - lo)
    r = g * r_fac
    bpy.ops.mesh.primitive_cylinder_add(vertices=128, radius=r, depth=g * 0.035,
                                        location=((lo.x + hi.x) / 2, (lo.y + hi.y) / 2, lo.z - g * 0.0185))
    s = bpy.context.active_object
    ms = pbr(bpy.data.materials.new("Sokkel"), (0.035, 0.05, 0.08, 1), 0.3)
    s.data.materials.append(ms)
    bpy.ops.mesh.primitive_cylinder_add(vertices=128, radius=r * 1.015, depth=g * 0.006,
                                        location=s.location - Vector((0, 0, g * 0.012)))
    bpy.context.active_object.data.materials.append(mat("teal"))


# ---------------------------------------------------------------- scène
P = {}
GLAD = os.environ.get("GLAD") == "1"  # C5/C3 studio: gladde schaduw op hoek, geen facetten


def glad(obs):
    if not GLAD:
        return
    for o in obs:
        for p in o.data.polygons:
            p.use_smooth = True
        try:
            bpy.ops.object.select_all(action="DESELECT")
            o.select_set(True); bpy.context.view_layer.objects.active = o
            bpy.ops.object.shade_smooth_by_angle(angle=math.radians(40))
        except Exception as e:  # noqa: BLE001
            log(f"glad {o.name}: {e}")


HC = None  # doorgesneden hoofd (C5): de helft naar de camera weg, zodat je de kom om de kogel ziet
if SCENE in ("kit", "fitkit"):
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    KIT = os.environ["KIT"]
    for f in sorted(os.listdir(KIT)):
        if f.endswith(".stl") and f.startswith("AvatarSample_D_Body_"):
            bpy.ops.wm.stl_import(filepath=os.path.join(KIT, f))
            o = bpy.context.selected_objects[0]
            naam = f[len("AvatarSample_D_Body_"):-4].replace("_", " ")
            o.name = naam
            P[naam] = o
    REEKS = {"head": "geel", "torso": "teal", "left upper arm": "oranje", "right upper arm": "oranje",
             "left forearm": "paars", "right forearm": "paars", "left thigh": "roze", "right thigh": "roze",
             "left shin": "oranje", "right shin": "oranje"}
    for d, o in P.items():
        kleur(o, REEKS.get(d, "wit"))
        for p in o.data.polygons:
            p.use_smooth = False
    log(f"delen {sorted(P)}")
    LO, HI = bbox_w(list(P.values()))
    GROOT = max(HI - LO)
    C0 = (LO + HI) / 2
    sokkel(list(P.values()))
    # kogel op de nek: bol door de bovenste punten van de romp (kleinste kwadraten)
    T = P["torso"]
    vs = np.array([T.matrix_world @ v.co for v in T.data.vertices])
    ztop = vs[:, 2].max()
    hlo, hhi = bbox_w([P["head"]])
    kap = vs[(vs[:, 2] > ztop - 3.0)]
    A_ = np.c_[2 * kap, np.ones(len(kap))]
    b_ = (kap ** 2).sum(1)
    sol = np.linalg.lstsq(A_, b_, rcond=None)[0]
    PIV = Vector(sol[:3])
    R_BAL = math.sqrt(sol[3] + (sol[:3] ** 2).sum())
    LOG.update(groot=GROOT, kogel=list(PIV), straal=R_BAL, ztop=float(ztop), hoofd=[list(hlo), list(hhi)])
    log(f"maat {GROOT:.1f}, kogel {tuple(round(x, 2) for x in PIV)} r {R_BAL:.2f}, hoofd z {hlo.z:.1f}-{hhi.z:.1f}")
    H0 = P["head"].matrix_world.copy()
    RUST = {d: o.matrix_world.copy() for d, o in P.items()}
    MID = {d: (bbox_w([o])[0] + bbox_w([o])[1]) / 2 for d, o in P.items()}
    DIEP = {"torso": 0, "head": 1, "left upper arm": 1, "right upper arm": 1, "left thigh": 1, "right thigh": 1,
            "left forearm": 2, "right forearm": 2, "left shin": 2, "right shin": 2}
    # C7: botten van de VRoid-rig (alleen de hoofdketens) als lichtende staafjes, uit dezelfde D-figuur als de kit
    BOT, KNOOP = [], []
    if os.environ.get("RIG_BLEND"):
        with bpy.data.libraries.load(os.environ["RIG_BLEND"]) as (src, dst):
            dst.objects = [n for n in src.objects if not n.startswith("Hair001")]
            log("rig-blend: " + ", ".join(src.objects[:40]))
        rig = next((o for o in dst.objects if o and o.type == "ARMATURE"), None)
        if rig:
            sc.collection.objects.link(rig)
            for o in dst.objects:
                if o and o is not rig:
                    bpy.data.objects.remove(o)
            bpy.context.view_layer.update()
            KETEN = ["Hips", "Spine", "Chest", "UpperChest", "Neck", "Head", "L_Shoulder", "L_UpperArm", "L_LowerArm",
                     "L_Hand", "R_Shoulder", "R_UpperArm", "R_LowerArm", "R_Hand", "L_UpperLeg", "L_LowerLeg", "L_Foot",
                     "R_UpperLeg", "R_LowerLeg", "R_Foot"]
            KNOPEN = {"Neck": ("torso", "head"), "L_UpperArm": ("torso", "left upper arm"),
                      "R_UpperArm": ("torso", "right upper arm"), "L_LowerArm": ("left upper arm", "left forearm"),
                      "R_LowerArm": ("right upper arm", "right forearm"), "L_UpperLeg": ("torso", "left thigh"),
                      "R_UpperLeg": ("torso", "right thigh"), "L_LowerLeg": ("left thigh", "left shin"),
                      "R_LowerLeg": ("right thigh", "right shin")}
            mb = mat((1.0, 0.93, 0.78, 1.0))
            mk = mat((1.0, 1.0, 1.0, 1.0))
            kort = lambda n: n.replace("J_Bip_C_", "").replace("J_Bip_", "")

            def staaf(h, tl, r):
                v = tl - h
                if v.length < 1e-3:
                    return
                bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=r, depth=v.length, location=(h + tl) / 2)
                c = bpy.context.active_object
                c.rotation_euler = v.to_track_quat("Z", "Y").to_euler()
                c.data.materials.append(mb)
                BOT.append(c)
                bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=8, radius=r * 1.6, location=h)
                bpy.context.active_object.data.materials.append(mb)
                BOT.append(bpy.context.active_object)
            W = rig.matrix_world
            for b in rig.data.bones:
                k = kort(b.name)
                if not (b.name.startswith("J_Bip") and k in KETEN):
                    continue
                kind = [c for c in b.children if c.name.startswith("J_Bip") and kort(c.name) in KETEN]
                if kind:
                    for c in kind:
                        staaf(W @ b.head_local, W @ c.head_local, GROOT * 0.006)
                else:
                    staaf(W @ b.head_local, W @ b.tail_local, GROOT * 0.006)
                if k in KNOPEN:
                    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=GROOT * 0.022, location=W @ b.head_local)
                    s_ = bpy.context.active_object
                    s_.data.materials.append(mk)
                    KNOOP.append((s_, KNOPEN[k], (W @ b.head_local).copy()))
            rig.hide_render = True
            lo, hi = bbox_w(BOT)
            LOG["botten"] = [len(BOT), list(lo), list(hi)]
            log(f"botten {len(BOT)} z {lo.z:.1f}-{hi.z:.1f}, knopen {len(KNOOP)}")
        else:
            log("geen rig gevonden: " + str([o.name for o in dst.objects if o]))
    glad(list(P.values()))
    if os.environ.get("SECTIE") == "2":  # doorsnede: de voorste helft van het hoofd weg, je kijkt in de kom om de kogel
        dg = bpy.context.evaluated_depsgraph_get()
        HC = bpy.data.objects.new("head cut", bpy.data.meshes.new_from_object(P["head"].evaluated_get(dg)))
        sc.collection.objects.link(HC); HC.matrix_world = P["head"].matrix_world.copy()
        bpy.ops.mesh.primitive_cube_add(size=1000, location=(PIV.x, PIV.y + 500, PIV.z))
        mes = bpy.context.active_object
        mes.data.materials.append(pbr(bpy.data.materials.new("Snede"), _srgb("FFE7A0"), 0.6))
        m_ = HC.modifiers.new("snede", "BOOLEAN"); m_.operation = "DIFFERENCE"; m_.object = mes; m_.solver = "EXACT"
        try:
            m_.material_mode = "TRANSFER"
        except Exception:
            pass
        dg = bpy.context.evaluated_depsgraph_get()
        me2 = bpy.data.meshes.new_from_object(HC.evaluated_get(dg))
        HC.modifiers.clear(); HC.data = me2
        bpy.data.objects.remove(mes)
        HC.matrix_world = Matrix.Translation((0, 0, -1e5)) @ H0
        log(f"sectie voor: {len(me2.polygons)} vlakken, {len(me2.materials)} materialen")
    if os.environ.get("SECTIE") == "1":  # half doorzichtig hoofd: je ziet de kogel in de kom zitten
        HC = bpy.data.objects.new("head ghost", P["head"].data.copy()); sc.collection.objects.link(HC)
        mg = pbr(bpy.data.materials.new("Hoofd glas"), KLEUR["geel"], 0.35)
        b_ = next(n for n in mg.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
        b_.inputs["Alpha"].default_value = float(os.environ.get("GLAS", "0.2"))
        try:
            mg.surface_render_method = "BLENDED"
            mg.use_transparency_overlap = False
            mg.use_backface_culling = True
        except Exception as e:  # noqa: BLE001
            log(f"glas: {e}")
        HC.data.materials.clear(); HC.data.materials.append(mg)
        HC.matrix_world = Matrix.Translation((0, 0, -1e5)) @ H0
        log("sectie: hoofd half doorzichtig")
    KLO, KHI = bbox_w([o for o in sc.objects if o.type == "MESH" and o is not HC])

if SCENE in ("fit", "fitkit"):
    if SCENE == "fit":
        for o in list(bpy.data.objects):
            bpy.data.objects.remove(o)
    with bpy.data.libraries.load(os.environ["FIT_BLEND"]) as (src, dst):
        dst.objects = [n for n in src.objects if n.startswith("Fit") and not n.endswith(".001")]
    for o in dst.objects:
        sc.collection.objects.link(o)
    bpy.context.view_layer.update()
    FOBS = [o for o in dst.objects if o]
    if SCENE == "fitkit":  # strip voor de figuur op de mat, gedraaid zodat de getallen naar de camera (+y) kijken
        flo, fhi = bbox_w(FOBS)
        fc = Vector(((flo.x + fhi.x) / 2, (flo.y + fhi.y) / 2, flo.z))
        doel = Vector(((KLO.x + KHI.x) / 2 + float(os.environ.get("STRIP_X", "0")), (KLO.y + KHI.y) / 2 + float(os.environ.get("STRIP_Y", "120")), KLO.z))
        for o in [o for o in FOBS if o.parent not in FOBS]:  # kinderen gaan vanzelf mee
            o.matrix_world = Matrix.Translation(doel) @ Matrix.Rotation(math.pi, 4, "Z") @ Matrix.Translation(-fc) @ o.matrix_world
        bpy.context.view_layer.update()
        glad(FOBS)
    WAARDE = ["0.10", "0.15", "0.20", "0.25", "0.30"]
    KOP = {"0.10": "roze", "0.15": "oranje", "0.20": "geel", "0.25": "paars", "0.30": "teal"}
    FIT = {}
    for w in WAARDE:
        pa, pb = sc.objects[f"Fit {w} A"], sc.objects[f"Fit {w} B"]
        top, voet = (pa, pb) if bbox_w([pa])[1].z > bbox_w([pb])[1].z else (pb, pa)
        kleur(top, KOP[w]); kleur(voet, "wit")
        FIT[w] = (top, voet)
    if SCENE == "fitkit":  # kop op zijn kogel zetten: top van de kom op de top van de kogel plus de speling
        for w, (top, voet) in FIT.items():
            tl, th = bbox_w([top]); vl, vh = bbox_w([voet])
            ct, cv = (tl + th) / 2, (vl + vh) / 2
            def as_top(o, c, onder):
                zs = [(o.matrix_world @ v.co) for v in o.data.vertices]
                zs = [p.z for p in zs if (p.x - c.x) ** 2 + (p.y - c.y) ** 2 < 0.8 ** 2 and p.z < onder]
                return max(zs) if zs else None
            kom = as_top(top, ct, th.z - 3.0)
            bal = as_top(voet, cv, vh.z + 1.0)
            dz = (bal + float(w) - kom) if (kom is not None and bal is not None) else (vh.z - 6.0 - tl.z)
            top.matrix_world = Matrix.Translation((cv.x - ct.x, cv.y - ct.y, dz)) @ top.matrix_world
            log(f"kop {w}: kom {kom}, kogel {bal}, dz {dz:.2f}")
        bpy.context.view_layer.update()
        FLO, FHI = bbox_w(FOBS)
        FC0 = (FLO + FHI) / 2
    else:
        LO, HI = bbox_w(list(sc.objects))
        GROOT = max(HI - LO)
        C0 = (LO + HI) / 2
    LOG.update(fit={w: [t.name, v.name, list(bbox_w([t])[0]), list(bbox_w([t])[1])] for w, (t, v) in FIT.items()})
    if SCENE == "fit" and not STUDIO:  # plaat onder de strip
        bpy.ops.mesh.primitive_cube_add(location=(C0.x, C0.y, LO.z - 1.5))
        pl = bpy.context.active_object
        pl.scale = ((HI.x - LO.x) / 2 + 14, (HI.y - LO.y) / 2 + 14, 1.5)
        ms = bpy.data.materials.new("Plaat"); ms.diffuse_color = (0.035, 0.05, 0.08, 1); pl.data.materials.append(ms)
    TOP0 = {w: t.matrix_world.copy() for w, (t, v) in FIT.items()}
    if SCENE == "fitkit":
        bpy.context.view_layer.update()
    log(f"fit {list(FIT)} groot {GROOT:.1f}")

def offset(d, f):
    """Delen schuiven uit elkaar vanaf de voeten omhoog (schenen blijven op de sokkel), armen naar buiten."""
    a = GROOT * 0.045 * f
    if "shin" in d:
        return Vector()
    if "thigh" in d:  # bij ver uit elkaar ook iets opzij, zodat je beide dijen telt
        zij = 1.0 if MID[d].x > MID["torso"].x else -1.0
        return Vector((zij * GROOT * 0.03 * max(0.0, f - 1.0), 0, a))
    if d == "torso":
        return Vector((0, 0, 2 * a))
    if d == "head":
        return Vector((0, 0, 3 * a))
    zij = 1.0 if MID[d].x > MID["torso"].x else -1.0
    ah = GROOT * 0.045 * min(f, 1.5)  # armen niet verder opzij dan in beeld past
    return Vector((0, 0, 2 * a)) + Vector((zij * ah * (2 if "forearm" in d else 1), 0, 0))


def uit(f, alleen=None):
    for d, o in P.items():
        o.matrix_world = Matrix.Translation(offset(d, f)) @ RUST[d]
    for s_, (ouder, kind), p in KNOOP:
        s_.location = p + (offset(ouder, f) + offset(kind, f)) / 2


BASIS = {}


def zichtbaar(obs, aan):
    """Zonder hide_render (EEVEE rendert na zo'n wissel zwart): verbergen = ver onder de vloer zetten."""
    for o in obs:
        if o in P.values():
            if not aan:
                o.matrix_world = Matrix.Translation((0, 0, -1e5)) @ o.matrix_world
            continue
        if o.name not in BASIS:
            BASIS[o.name] = o.location.z
        if not aan:
            o.location.z = BASIS[o.name] - 1e5
        elif o.location.z < -5e4:
            o.location.z = BASIS[o.name]


# ---------------------------------------------------------------- render
r = sc.render
r.engine = "BLENDER_WORKBENCH"
r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, 100
r.film_transparent = True
r.image_settings.file_format = "PNG"
r.image_settings.color_mode = "RGBA"
sh = sc.display.shading
sh.light = "MATCAP"
sh.studio_light = "basic_side.exr"
sh.color_type = "MATERIAL"
sh.show_specular_highlight = True
sh.show_cavity = SCENE == "fit"
if sh.show_cavity:
    sh.cavity_type = "BOTH"
    sh.cavity_ridge_factor, sh.cavity_valley_factor = 1.0, 1.6
sc.display.render_aa = "8"
if STUDIO:
    r.engine = "BLENDER_EEVEE"
    r.film_transparent = False
    r.image_settings.color_mode = "RGB"
    try:
        sc.eevee.taa_render_samples = int(os.environ.get("SAMPLES", "24"))
    except Exception:
        pass
    sc.view_settings.view_transform = "AgX"
    sc.view_settings.look = "AgX - Medium High Contrast" if "AgX - Medium High Contrast" in [
        i.identifier for i in sc.view_settings.bl_rna.properties["look"].enum_items] else "None"
    wo = bpy.data.worlds.new("Studio"); sc.world = wo
    wo.use_nodes = True
    bg = next(n for n in wo.node_tree.nodes if n.type == "BACKGROUND")
    bg.inputs["Color"].default_value = (0.012, 0.012, 0.03, 1); bg.inputs["Strength"].default_value = 1.0
    alle = [o for o in sc.objects if o.type == "MESH" and o is not HC]
    lo_, hi_ = bbox_w(alle)
    g_ = max(hi_ - lo_)
    cx, cy = (lo_.x + hi_.x) / 2, (lo_.y + hi_.y) / 2
    vy = -1.0 if SCENE in ("kit", "fitkit") else 1.0  # de kit kijkt naar +y: camera, lampen en wand gespiegeld
    # snijmat: groen met een raster van 10 mm en 50 mm
    bpy.ops.mesh.primitive_plane_add(size=g_ * 6, location=(cx, cy, lo_.z - 0.2))
    vl = bpy.context.active_object
    mm = bpy.data.materials.new("Snijmat"); mm.use_nodes = True
    nt = mm.node_tree; N_ = nt.nodes; L_ = nt.links
    b = next(n for n in N_ if n.type == "BSDF_PRINCIPLED")
    b.inputs["Roughness"].default_value = 0.8
    tc = N_.new("ShaderNodeTexCoord"); sp_ = N_.new("ShaderNodeSeparateXYZ"); L_.new(tc.outputs["Object"], sp_.inputs[0])

    def lijn(as_, stap, dik):
        m1 = N_.new("ShaderNodeMath"); m1.operation = "PINGPONG"; m1.inputs[1].default_value = stap / 2
        L_.new(sp_.outputs[as_], m1.inputs[0])
        m2 = N_.new("ShaderNodeMath"); m2.operation = "LESS_THAN"; m2.inputs[1].default_value = dik
        L_.new(m1.outputs[0], m2.inputs[0])
        return m2
    tot = None
    for as_ in ("X", "Y"):
        for stap, dik in ((10.0, 0.25), (50.0, 0.6)):
            l_ = lijn(as_, stap, dik)
            if tot is None:
                tot = l_
            else:
                mx = N_.new("ShaderNodeMath"); mx.operation = "MAXIMUM"
                L_.new(tot.outputs[0], mx.inputs[0]); L_.new(l_.outputs[0], mx.inputs[1]); tot = mx
    mix = N_.new("ShaderNodeMix"); mix.data_type = "RGBA"
    mix.inputs["A"].default_value = _srgb("0E4A43"); mix.inputs["B"].default_value = _srgb("3FA58F")
    L_.new(tot.outputs[0], mix.inputs["Factor"]); L_.new(mix.outputs["Result"], b.inputs["Base Color"])
    vl.data.materials.append(mm)
    # achterwand met zacht licht van boven
    bpy.ops.mesh.primitive_plane_add(size=g_ * 16, location=(cx, cy + vy * g_ * 1.6, lo_.z + g_ * 2), rotation=(math.radians(90), 0, 0))
    wand = bpy.context.active_object
    wand.data.materials.append(pbr(bpy.data.materials.new("Wand"), _srgb("1B1530"), 0.9))

    def lamp(naam, plek, kracht, kleur_, grootte):
        ld = bpy.data.lights.new(naam, "AREA"); ld.energy = kracht; ld.color = kleur_[:3]; ld.size = grootte
        lo = bpy.data.objects.new(naam, ld); sc.collection.objects.link(lo)
        lo.location = plek
        d = Vector((cx, cy, lo_.z + g_ * 0.5)) - Vector(plek)
        lo.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
        try:
            ld.use_shadow = True
        except Exception:
            pass
    lamp("Sleutel", (cx - g_ * 1.2, cy - vy * g_ * 1.4, lo_.z + g_ * 1.9), 6.0e6, (1.0, 0.93, 0.85), g_ * float(os.environ.get("KEY", "0.8")))
    lamp("Rand", (cx + g_ * 1.3, cy + vy * g_ * 1.2, lo_.z + g_ * 1.3), 3.5e6, (0.62, 0.55, 1.0), g_ * 0.6)
    lamp("Vul", (cx + g_ * 1.5, cy - vy * g_ * 1.5, lo_.z + g_ * 0.6), 1.5e6, (0.55, 0.9, 0.85), g_ * 1.0)
cam_d = bpy.data.cameras.new("cam")
cam_d.lens = 60
cam_d.clip_start, cam_d.clip_end = 0.5, 20000
cam = bpy.data.objects.new("cam", cam_d)
sc.collection.objects.link(cam)
sc.camera = cam


AZ0 = 180.0 if SCENE in ("kit", "fitkit") else 0.0  # de kit kijkt naar +y


def kijk(doel, afstand, az, el):
    """az 0: van voren (vanaf -y), positief draait naar haar linkerkant; el 90 horizontaal, <90 van boven."""
    R = Euler((math.radians(el), 0, math.radians(az + AZ0))).to_matrix()
    cam.matrix_world = Matrix.Translation(doel + R @ Vector((0, 0, afstand))) @ R.to_4x4()


def hoofd(rol=0.0, knik=0.0, draai=0.0, op=0.0):
    """Hoofd om het middelpunt van de nekkogel: rol (opzij), knik (voor/achter), draai (om z); op = mm omhoog."""
    R = (Matrix.Rotation(math.radians(draai), 4, "Z") @ Matrix.Rotation(math.radians(knik), 4, "X")
         @ Matrix.Rotation(math.radians(rol), 4, "Y"))
    M = Matrix.Translation(PIV) @ R @ Matrix.Translation(-PIV)
    P["head"].matrix_world = Matrix.Translation((0, 0, op)) @ M @ H0
    if HC:
        HC.matrix_world = Matrix.Translation((0, 0, -1e5)) @ H0


def hoofd_snede(rol=0.0, knik=0.0, draai=0.0, op=0.0):
    """Zelfde beweging, maar met het doorgesneden hoofd; het hele hoofd gaat weg."""
    hoofd(rol, knik, draai, op)
    HC.matrix_world = P["head"].matrix_world.copy()
    P["head"].matrix_world = Matrix.Translation((0, 0, -1e5)) @ H0


LIM = 13.0  # ruim binnen de ±15 graden uit de README van de kit; in beeld en stem geen graden


def stand(clip, t, D):
    u = t / D
    if clip == "kantel":
        # 0-1.6 opzij heen en weer, 1.6-2.5 knikken, 2.5-3.6 draaien, daarna alles samen
        rol = LIM * math.sin(2 * math.pi * t / 1.4) * ease(t / 0.25) * (1 - ease((t - 1.5) / 0.3))
        knik = LIM * math.sin(2 * math.pi * (t - 1.6) / 0.9) * (ease((t - 1.6) / 0.15) - ease((t - 2.4) / 0.2))
        draai = LIM * math.sin(2 * math.pi * (t - 2.5) / 1.1) * ease((t - 2.5) / 0.15)
        if t > 3.6:
            rol = 0.7 * LIM * math.sin(2 * math.pi * (t - 3.6) / 1.8)
            knik = 0.5 * LIM * math.sin(2 * math.pi * (t - 3.6) / 2.4)
        hoofd(rol, knik, draai)
        doel = PIV + Vector((0, 0, GROOT * 0.02))
        kijk(doel + Vector((0, 0, -GROOT * 0.04)), GROOT * (0.95 - 0.2 * ease(u)), -28 + 18 * ease(u), 80)
    elif clip == "nekuit":
        # 0-1.6 hoofd gaat omhoog; 1.6-3.4 kogel van dichtbij; 3.4-5.2 van onder de kom in; 5.2-6.2 terug; dan rondkijken
        op = 36.0 * ease((t - 0.2) / 1.2) + 34.0 * ease((t - 3.3) / 0.7) - 70.0 * ease((t - 5.2) / 0.9)
        rol = draai = knik = 0.0
        if t > 6.0:
            draai = LIM * math.sin(2 * math.pi * (t - 6.0) / 2.2)
            rol = 0.6 * LIM * math.sin(2 * math.pi * (t - 6.0) / 3.0)
        hoofd(rol, knik, draai, op)
        if t < 1.6:
            kijk(PIV + Vector((0, 0, GROOT * 0.07)), GROOT * 0.8, -25 + 5 * ease(t / 1.6), 66)
        elif t < 3.4:
            s = ease((t - 1.6) / 0.9)
            kijk(PIV.lerp(PIV + Vector((0, 0, GROOT * 0.07)), 1 - s), GROOT * (0.8 - 0.55 * s), -20 + 40 * ease((t - 1.6) / 1.8), 66 + 4 * s)
        elif t < 5.2:
            s = ease((t - 3.4) / 0.8)
            bodem = Vector((PIV.x, PIV.y, 238.3 + 74.0))
            kijk(PIV.lerp(bodem, s), GROOT * (0.25 - 0.03 * s), 20 + 15 * ease((t - 3.4) / 1.8), 70 + 58 * s)
        else:
            s = ease((t - 5.2) / 1.3)
            van = Vector((PIV.x, PIV.y, 238.3 + 74.0))
            naar = PIV + Vector((0, 0, -GROOT * 0.12))
            kijk(van.lerp(naar, s), GROOT * (0.22 + 0.68 * s), 35 - 50 * ease((t - 5.2) / 3.0), 128 - 48 * s)
    elif clip == "botten":  # C7: delen schuiven open, kort het skelet (1,4 s), dan komen de delen één voor één los
        if t < 1.9:
            uit(ease((t - 0.2) / 1.2))
        elif t < 3.3:
            uit(0.0)
        else:  # één voor één los: hoofd, armen, dijen
            volg = ["head", "left upper arm", "right upper arm", "left forearm", "right forearm", "torso", "left thigh", "right thigh", "left shin", "right shin"]
            for d, o in P.items():
                k = volg.index(d) if d in volg else 99
                fd = ease((t - 3.5 - 0.32 * k) / 0.45)
                o.matrix_world = Matrix.Translation(offset(d, fd)) @ RUST[d]
            for s_, (ouder, kind), p in KNOOP:
                kd = ease((t - 3.5 - 0.32 * volg.index(kind)) / 0.45)
                s_.location = p + (offset(ouder, kd) + offset(kind, kd)) / 2
        zichtbaar(list(P.values()), not (1.9 <= t < 3.3))
        zichtbaar(BOT, 1.9 <= t < 3.3)
        for k, (ouder, kind), _ in KNOOP:
            zichtbaar([k], t >= 3.5 + 0.32 * (["head", "left upper arm", "right upper arm", "left forearm", "right forearm", "torso", "left thigh", "right thigh", "left shin", "right shin"].index(kind)) + 0.2)
        mid = C0 + Vector((0, 0, GROOT * (0.2 + (0.22 * ease(t / 1.5) if t < 1.8 else 0.0))))  # figuur lager: het hoofd blijft onder de hookkop (tot 1,8 s, daarna snit)
        if t < 7.0:
            kijk(mid, GROOT * (2.6 - 0.15 * ease(t / 7.0)), 40 + 22 * ease(t / 7.0), 78)
        else:
            s = ease((t - 7.0) / 1.3)
            schouder = (MID["left upper arm"] + offset("left upper arm", 1.0)).lerp(MID["torso"] + offset("torso", 1.0), 0.5)
            kijk(mid.lerp(schouder, s), GROOT * (2.55 - 1.75 * s), 62 - 12 * s, 78 - 6 * s)
    elif clip == "schouder":  # kogel op de romp, bovenarm opzij geschoven, camera draait er langzaam omheen
        uit(1.0)
        zichtbaar(BOT + [k for k, _, _ in KNOOP], False)
        d = "left upper arm"
        bal = (MID[d] + offset(d, 1.0)).lerp(MID["torso"] + offset("torso", 1.0), 0.62)
        kijk(bal, GROOT * (0.8 - 0.18 * ease(u)), 48 - 14 * ease(u), 72)
    elif clip == "knie":  # het echte scharnier van de kit: de scheen buigt om de knie (binnen 0-135)
        uit(0.0)
        zichtbaar(BOT + [k for k, _, _ in KNOOP], False)
        kp = next(p for _, (o_, k_), p in KNOOP if k_ == "left shin")
        g = 115.0 * ease((t - 0.2) / 1.1) - 35.0 * ease((t - 1.5) / 0.6)
        sh = P["left shin"]
        sh.matrix_world = Matrix.Translation(kp) @ Matrix.Rotation(math.radians(-g), 4, "X") @ Matrix.Translation(-kp) @ RUST["left shin"]
        kijk(kp + Vector((0, 0, -GROOT * 0.02)), GROOT * (0.95 - 0.08 * ease(u)), 95 + 10 * ease(u), 84)
    elif clip == "delen":  # C7 slot: de tien delen in kleur, uit elkaar, camera draait
        uit(2.2 + 1.0 * ease(u))
        zichtbaar(BOT + [k for k, _, _ in KNOOP], False)
        kijk(C0 + Vector((0, 0, GROOT * 0.12)), GROOT * (3.2 - 0.1 * ease(u)), 48 - 10 * ease(u), 80)
    # ---- C5 in de studio (17 dec): elke clip beweegt van beeld 1 tot het eind
    elif clip == "s5draai":  # hele figuur op de sokkel, camera draait en komt naar het hoofd; hoofd kantelt, knikt, draait
        uit(0.0)
        rol = LIM * math.sin(2 * math.pi * t / 1.3)
        knik = 0.8 * LIM * math.sin(2 * math.pi * (t - 0.3) / 1.7) * ease((t - 1.4) / 0.3)
        draai = LIM * math.sin(2 * math.pi * (t - 2.6) / 1.2) * ease((t - 2.6) / 0.2)
        hoofd(rol * (1 - 0.4 * ease((t - 2.6) / 0.3)), knik, draai)
        s = ease((t - 0.7) / 2.8)
        wijd, dicht = C0 + Vector((0, 0, GROOT * 0.2)), PIV + Vector((0, 0, GROOT * 0.015))
        kijk(wijd.lerp(dicht, s), GROOT * (2.5 - 1.6 * s), -62 + 45 * min(1.0, t / 1.6) + 25 * ease((t - 1.6) / (D - 1.6)), 78 + 2 * s)
    elif clip == "s5los":  # hoofd gaat van de kogel omhoog uit beeld, camera zakt naar de kogel en draait eromheen
        uit(0.0)
        hoofd(0, 0, 0, 95.0 * ease(t / 1.1))
        s = ease((t - 0.5) / 1.5)
        van, naar = PIV + Vector((0, 0, GROOT * 0.05)), PIV + Vector((0, 0, -1.0))
        kijk(van.lerp(naar, s), GROOT * (0.75 - 0.47 * s - 0.05 * u), -20 + 95 * u, 68 + 2 * s + 6 * u)
    elif clip == "s5kom":  # doorgesneden hoofd zakt op de kogel: de kom zit om de kogel heen, dan knikt het
        uit(0.0)
        op = 40.0 * (1 - ease((t - 0.1) / 1.1))
        knik = LIM * math.sin(2 * math.pi * (t - 1.4) / 1.6) * ease((t - 1.4) / 0.3)
        hoofd_snede(0, knik, 0, op)
        kijk(PIV + Vector((0, 0, 16.0 - 8.0 * ease(u))), GROOT * (0.5 - 0.12 * ease(u)), 18 + 30 * ease(u), 74 + 4 * ease(u))
    elif clip == "s5terug":  # heel hoofd weer op de kogel, kijkt rond; camera gaat achteruit
        uit(0.0)
        hoofd(0.6 * LIM * math.sin(2 * math.pi * t / 2.2), 0.0, LIM * math.sin(2 * math.pi * (t + 0.2) / 1.8))
        kijk(PIV + Vector((0, 0, GROOT * (-0.05 - 0.12 * ease(u)))), GROOT * (1.25 + 0.75 * ease(u)), 25 - 35 * ease(u), 80)
    elif clip == "s5delen":  # slot: de tien delen schuiven uit elkaar, camera draait
        hoofd(0, 0, 0)
        uit(2.2 * ease(t / 1.3) + 0.5 * ease(u))
        kijk(C0 + Vector((0, 0, GROOT * (0.2 - 0.06 * ease(u)))), GROOT * (2.4 + 1.0 * ease(t / 1.3)), -10 + 45 * ease(u), 80)
    # ---- C3 in de studio: de strip voor de figuur
    elif clip.startswith("f3"):
        ws = ["0.10", "0.15", "0.20", "0.25", "0.30"]
        mid = {w: (bbox_w([FIT[w][1]])[0] + bbox_w([FIT[w][1]])[1]) / 2 for w in ws}
        topz = max(bbox_w([FIT[w][0]])[1].z for w in ws) if clip != "f3val" else FHI.z
        figuur = Vector(((KLO.x + KHI.x) / 2, (KLO.y + KHI.y) / 2, KLO.z))
        if clip == "f3val":  # hook: koppen vallen een voor een op hun kogel, voor de figuur; camera komt naar de strip
            for k, w in enumerate(ws):
                f = max(0.0, min(1.0, (t - 0.0 - 0.17 * k) / 0.42))
                draai_kop(w, 0.0)
                FIT[w][0].matrix_world = Matrix.Translation((0, 0, 110.0 * (1 - f * f))) @ FIT[w][0].matrix_world
            s = ease((t - 0.9) / (D - 0.9))  # eerst de hele figuur onder de kop, dan snel naar de strip
            van = figuur.lerp(FC0, 0.5) + Vector((0, 0, 205))
            naar = FC0 + Vector((0, 0, 8))
            kijk(van.lerp(naar, s), 860 - 70 * ease(t / 0.9) - 550 * s, -26 + 8 * ease(t / 0.9) + 10 * s, 80 - 6 * s)
        else:
            for w in ws:
                draai_kop(w, 0.0)
            if clip == "f3wijd":  # strip met de figuur erachter, camera draait om de strip
                doel = FC0.lerp(figuur + Vector((0, 0, 90)), 0.35 - 0.2 * ease(u))
                kijk(doel, 420 - 120 * ease(u), -8 + 34 * ease(u), 78 - 4 * ease(u))
            elif clip == "f3boven":  # alle vijf getallen tegelijk, van boven, camera schuift langzaam
                kijk(FC0 + Vector((0, 0, 20)), 500 - 60 * ease(u), -6 + 12 * ease(u), 28)
            elif clip == "f3langs":  # dicht langs de eerste getallen, van boven
                s = ease(t / D) * float(os.environ.get("LANGS", "1.0"))
                x = mid["0.10"].x + (mid["0.30"].x - mid["0.10"].x) * s
                kijk(Vector((x, mid["0.10"].y, topz - 4)), 70, 6 - 6 * s, 36)
            elif clip == "f3draai":  # 0.25 draait op zijn kogel
                draai_kop("0.25", 0.0 if t < 0.3 else 300.0 * ease((t - 0.3) / 2.6))
                kijk(Vector((mid["0.25"].x, mid["0.25"].y, topz - 10)), 86 - 10 * ease(u), -12 + 26 * ease(u), 56)
    elif clip == "strip":
        ws = ["0.10", "0.15", "0.20", "0.25", "0.30"]
        mid = {w: (bbox_w([FIT[w][0]])[0] + bbox_w([FIT[w][0]])[1]) / 2 for w in ws}
        topz = bbox_w([FIT["0.10"][0]])[1].z
        if t < 2.0:  # hook: dichtbij langs 0.10 naar 0.30
            s = ease(t / 2.0)
            x = mid["0.10"].x + (mid["0.30"].x - mid["0.10"].x) * s
            kijk(Vector((x, mid["0.10"].y, topz - 8)), 95, 18, 50)
        elif t < 4.0:  # hele strip, draaien
            s = ease((t - 2.0) / 2.0)
            kijk(C0, GROOT * 1.9 - GROOT * 0.2 * s, -30 + 40 * s, 62)
        elif t < 7.5:  # langs alle vijf getallen, van boven
            s = ease((t - 4.0) / 3.3)
            x = mid["0.10"].x - 4 + (mid["0.30"].x - mid["0.10"].x + 8) * s
            kijk(Vector((x, mid["0.10"].y, topz - 4)), 78, 8, 38)
        else:  # 0.25 draait op zijn kogel
            kijk(Vector((mid["0.25"].x, mid["0.25"].y, topz - 10)), 82 - 8 * ease((t - 7.5) / 2.5), 10 + 10 * ease((t - 7.5) / 2.5), 52)
        hoek = 0.0 if t < 7.7 else 300.0 * ease((t - 7.7) / 2.6)
        draai_kop("0.25", hoek)


ROT_C = {}


def draai_kop(w, hoek):
    top = FIT[w][0]
    M0 = TOP0[w]
    if w not in ROT_C:
        top.matrix_world = M0
        lo, hi = bbox_w([top])
        ROT_C[w] = Vector(((lo.x + hi.x) / 2, (lo.y + hi.y) / 2, 0))
    cx = ROT_C[w]
    top.matrix_world = Matrix.Translation(cx) @ Matrix.Rotation(math.radians(hoek), 4, "Z") @ Matrix.Translation(-cx) @ M0


if os.environ.get("BEWAAR"):  # de scène als .blend, om te hergebruiken (C5, C3)
    bpy.ops.wm.save_as_mainfile(filepath=os.environ["BEWAAR"])
    log(f"bewaard {os.environ['BEWAAR']}")
for clip, D in CLIPS:
    N = int(round(D * FPS))
    os.makedirs(os.path.join(UIT, clip), exist_ok=True)
    reeks = range(0, N, 15) if PROEF else range(N)
    for n in reeks:
        stand(clip, n / FPS, D)
        bpy.context.view_layer.update()
        if PROEF:
            log(f"{clip} {n} cam {tuple(round(x) for x in cam.matrix_world.translation)} hoofd {tuple(round(x) for x in P['head'].matrix_world.translation)} zicht {[o.name for o in sc.objects if o.type == 'LIGHT']}")
        r.filepath = os.path.join(UIT, clip, "b%04d.png" % n)
        if STUDIO and os.environ.get("TWEE") == "1":
            bpy.ops.render.render(write_still=False)  # EEVEE: eerste render na een wijziging kan zwart zijn
        bpy.ops.render.render(write_still=True)
    log(f"{clip}: {len(reeks)} beelden")
json.dump(LOG, open(os.path.join(UIT, f"render-{SCENE}.json"), "w"), indent=1)
log("klaar")
