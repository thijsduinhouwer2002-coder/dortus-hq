"""Previews voor de gratis Click Joints op Blender Extensions (Beeldmaker, 30 nov 2026, issue #636).

Figuur: de robot van Dortus (commercie/filmpjes/studio/figuur_robot.py, eigen werk) als één gesloten mesh
(robot_prep40.py van de Regisseur, met Make watertight van de gratis add-on). De knie maakt de echte knop
Place joint van de gratis Click Joints (zip uit producten/blender-gewrichten/uitgave/), 3D-cursor in de knie,
as langs de Z van de cursor, Auto-maat aan, speling 0,20 mm. Niets is nagetekend: kogel en kom zijn de vormen van
de add-on, alleen het materiaal "Click Joints Good fit" krijgt de goudkleur van onze robotstudio.
Buigen gaat met de echte pose van de add-on (scene.click_joints.pose_graden, richting); rood bij te ver is het
materiaal dat de add-on zelf op de botsende vlakken zet. De gradenboog komt uit gradenboog.vorm van de add-on
(dezelfde punten die hij in de viewport tekent) en gaat als pixels naar previews.json; tekst.py tekent hem.

    blender -b --factory-startup robot220.blend --python previews.py -- <gratis-zip> <uitmap> [samples] [schaal%]
Uit: pv-vol-render.png, pv-knie-render.png, pv-boog-render.png, pv-rood-render.png en previews.json.
Kies met PV_SHOTS=vol,knie,boog,rood.

Opzet camera bij buigen: de add-on kantelt deel B (het hele lijf) om de kogel en laat het onderbeen staan. Voor het
beeld draait de camera mee met die kanteling (zelfde stand van de delen ten opzichte van elkaar), zodat het lijf
rechtop blijft en je het onderbeen ziet buigen, zoals bij een knie.
"""
import importlib
import json
import math
import os
import sys
import time

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Matrix, Quaternion, Vector

HIER = os.path.dirname(os.path.abspath(__file__))
args = sys.argv[sys.argv.index("--") + 1:]
ZIP, UIT = args[0], args[1]
SAMPLES = int(args[2]) if len(args) > 2 else 64
SCHAAL = int(args[3]) if len(args) > 3 else 100
SHOTS = os.environ.get("PV_SHOTS", "vol,knie,boog,rood").split(",")
KNIE = Vector((18.5, -1.0, 57.0))
RICHTING = int(os.environ.get("PV_RICHTING", "1"))   # (0,1,0): proef 30 nov, zo gaat het onderbeen naar achteren
os.makedirs(UIT, exist_ok=True)
meting = {"figuur": "robot van Dortus (figuur_robot.py, eigen werk)", "zip": os.path.basename(ZIP)}


def log(*a):
    print("[pv]", *a, flush=True)


def srgb(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple((x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4) for x in c) + (1.0,)


def mat(naam, kleur, rough=0.4, metal=0.0, coat=0.0):
    m = bpy.data.materials.get(naam) or bpy.data.materials.new(naam)
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    o = nt.nodes.new("ShaderNodeOutputMaterial")
    b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    nt.links.new(b.outputs[0], o.inputs["Surface"])
    b.inputs["Base Color"].default_value = srgb(kleur)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if coat:
        b.inputs["Coat Weight"].default_value = coat
    return m


def plaats():
    bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
    sc = bpy.context.scene
    inst = sc.click_joints
    inst.as_bron, inst.uit_elkaar, inst.kogel_auto, inst.speling_mm = "CURSOR", False, True, 0.2
    sc.cursor.location = KNIE
    sc.cursor.rotation_euler = (0, 0, 0)
    r = sc.objects["Robot"]
    bpy.context.view_layer.objects.active = r
    r.select_set(True)
    t0 = time.time()
    uit = bpy.ops.click_joints.plaats()
    meting["place_joint"] = {"uitslag": list(uit), "s": round(time.time() - t0, 1)}
    a = next(o for o in sc.objects if o.get("cj_deel") == "A")
    b = next(o for o in sc.objects if o.get("cj_deel") == "B")
    pn = importlib.import_module("bl_ext.user_default.click_joints.paneel")
    try:
        bends = pn.buig_graden(a)
    except Exception as e:  # noqa: BLE001
        bends = f"fout {e}"
    meting["gewricht"] = {"passing": a.get("cj_passing"), "wand_mm": a.get("cj_wand_mm"),
                          "kogel_mm": round(2 * float(a.get("cj_kogel_r")), 2), "speling_mm": round(float(a.get("cj_speling_mm")), 2),
                          "grens": a.get("cj_grens_graden"), "hoek": a.get("cj_hoek"),
                          "buig": list(a.get("cj_buig_graden") or []), "bends": bends,
                          "delen": [a.name, b.name], "maat_A": [round(d, 1) for d in a.dimensions]}
    log("gewricht", meting["gewricht"])
    goud = mat("pv_goud", "FFB938", rough=0.28, metal=0.55, coat=0.3)
    for o in (a, b):
        for i, m in enumerate(o.data.materials):
            if m is not None and m.name.startswith("Click Joints Good"):
                o.data.materials[i] = goud
    return a, b


def pose(graden, uit=False):
    sc = bpy.context.scene
    inst = sc.click_joints
    inst.uit_elkaar = uit
    inst.pose_richting = str(RICHTING)
    inst.pose_graden = graden
    bpy.context.view_layer.update()


def studio(delen):
    sc = bpy.context.scene
    lo = Vector((min((o.matrix_world @ Vector(c))[i] for o in delen for c in o.bound_box) for i in range(3)))
    hi = Vector((max((o.matrix_world @ Vector(c))[i] for o in delen for c in o.bound_box) for i in range(3)))
    bpy.ops.mesh.primitive_plane_add(size=6000, location=(0, 0, lo.z))
    vloer = bpy.context.active_object
    vloer.name = "pv_vloer"
    vloer.data.materials.append(mat("pv_vloer", "1A1220", rough=0.32, coat=0.4))
    bpy.ops.mesh.primitive_plane_add(size=6000, location=(0, 1400, 1000), rotation=(math.radians(90), 0, 0))
    wand = bpy.context.active_object
    wand.name = "pv_wand"
    wand.data.materials.append(mat("pv_wand", "120B17", rough=0.9))
    w = sc.world or bpy.data.worlds.new("pv_wereld")
    sc.world = w
    w.use_nodes = True
    bg = next(n for n in w.node_tree.nodes if n.type == "BACKGROUND")
    bg.inputs[0].default_value = srgb("140C1A")
    sc.render.engine = "CYCLES"
    sc.cycles.samples = SAMPLES
    sc.cycles.use_denoising = True
    sc.render.resolution_x, sc.render.resolution_y = 1920, 1080
    sc.render.resolution_percentage = SCHAAL
    sc.view_settings.view_transform = "AgX"
    try:
        sc.view_settings.look = "AgX - Medium High Contrast"
    except Exception:  # noqa: BLE001
        pass
    return lo, hi


LAMPEN = []


def lamp(naam, plek, doel, maat, kracht, kleur):
    sc = bpy.context.scene
    ld = bpy.data.lights.new(naam, "AREA")
    ld.shape = "DISK"
    ld.size = maat
    ld.energy = kracht
    ld.color = tuple(srgb(kleur)[:3])
    o = bpy.data.objects.new(naam, ld)
    sc.collection.objects.link(o)
    o.location = plek
    o.rotation_euler = (doel - Vector(plek)).to_track_quat("-Z", "Y").to_euler()
    o.visible_glossy = False
    LAMPEN.append(o)
    return o


def lampen_weg():
    for o in LAMPEN:
        bpy.data.objects.remove(o)
    LAMPEN.clear()


def camera():
    sc = bpy.context.scene
    cam = sc.camera
    if cam is None:
        cd = bpy.data.cameras.new("pv_cam")
        cd.clip_start, cd.clip_end = 5, 20000
        cam = bpy.data.objects.new("pv_cam", cd)
        sc.collection.objects.link(cam)
        sc.camera = cam
    return cam


def kijk(cam, plek, doel, lens, shift=(0.0, 0.0), M=None):
    cam.data.lens = lens
    cam.data.sensor_width = 36
    cam.data.shift_x, cam.data.shift_y = shift
    m = Matrix.Translation(plek) @ (Vector(doel) - Vector(plek)).to_track_quat("-Z", "Y").to_matrix().to_4x4()
    if M is not None:
        m = M @ m
    cam.matrix_world = m
    bpy.context.view_layer.update()


def px(cam, w):
    sc = bpy.context.scene
    q = world_to_camera_view(sc, cam, Vector(w))
    return [round(q.x * 1920, 1), round((1 - q.y) * 1080, 1)]


def boog_px(cam, a, graden, M):
    gb = importlib.import_module("bl_ext.user_default.click_joints.gradenboog")
    v = gb.vorm(a, RICHTING, graden)
    if v is None:
        return None

    def p(x):
        return px(cam, M @ Vector(x)) if x is not None else None
    return {"getal": v["getal"], "tekst": v["tekst"], "voorbij": v["voorbij"], "voorbij_tekst": v["voorbij_tekst"],
            "centrum": p(v["centrum"]), "as_eind": p(v["as_eind"]), "grens_eind": p(v["grens_eind"]),
            "label": p(v["label"]), "pose_eind": p(v["pose_eind"]), "boog": [p(x) for x in v["boog"]],
            "rood_vlak": [p(x) for x in v["rood_vlak"]], "streepjes": [[g, p(x0), p(x1)] for g, x0, x1 in v["streepjes"]]}


def boog_dij_px(cam, a, graden):
    """Ronde 2 (Daan #650 moet 1): dezelfde meting als gradenboog.vorm (getal, grens, pose, rood, tekst komen
    uit vorm zelf), maar getekend vanaf het bovenbeen in plaats van vanaf het stilstaande onderbeen. Nul is het
    verlengde van het bovenbeen door de knie (gestrekt been), de boog loopt naar het onderbeen, de pose-lijn ligt
    langs het onderbeen. Punt bij hoek psi: 2c - _punt(c, as, r, R, pose - psi), met _punt uit de add-on."""
    gb = importlib.import_module("bl_ext.user_default.click_joints.gradenboog")
    v = gb.vorm(a, RICHTING, graden)
    if v is None:
        return None
    c, as_, r = v["centrum"], v["as"], v["richting"]
    R = gb.STRAAL * a["cj_kogel_r"] * float(os.environ.get("PV_BOOG_SCHAAL", "1"))   # groter: leesbaar op 480 breed
    n = v["getal"]

    def q(psi, f=1.0):
        return px(cam, 2 * c - gb._punt(c, as_, r, R * f, graden - psi))
    rood = []
    if v["voorbij"]:
        st = max(1, int(math.ceil(graden - n)))
        rood = [q(n + (graden - n) * i / st) for i in range(st + 1)]
    return {"getal": n, "tekst": v["tekst"], "voorbij": v["voorbij"], "voorbij_tekst": v["voorbij_tekst"],
            "centrum": px(cam, c), "as_eind": q(0), "grens_eind": q(n), "label": q(n, 1.22 if not v["voorbij"] else 1.22),
            "pose_eind": q(graden, gb.POSE_LANG) if graden > 0 else None, "boog": [q(i) for i in range(n + 1)],
            "rood_vlak": rood, "streepjes": [[g, q(g), q(g, 1.1)] for g in range(0, n + 1, gb.STREEP)],
            "getekend_vanaf": "bovenbeen", "schaal": float(os.environ.get("PV_BOOG_SCHAAL", "1"))}


def rode_vlakken_px(cam, delen):
    """Middelpunten van de vlakken die de add-on rood zette (materiaal met 'rood' of 'Red' in de naam)."""
    uit = []
    for o in delen:
        mw = o.matrix_world
        namen = [(m.name if m else "") for m in o.data.materials]
        for pg in o.data.polygons:
            nm = namen[pg.material_index] if pg.material_index < len(namen) else ""
            if "ood" in nm or "Red" in nm or "red" in nm or "Too" in nm:
                uit.append(px(cam, mw @ pg.center))
    return uit


def render(naam):
    sc = bpy.context.scene
    sc.render.filepath = os.path.join(UIT, f"pv-{naam}-render.png")
    t0 = time.time()
    bpy.ops.render.render(write_still=True)
    meting.setdefault("render_s", {})[naam] = round(time.time() - t0, 1)
    log("render", naam, meting["render_s"][naam])


def main():
    a, b = plaats()
    sc = bpy.context.scene
    for o in sc.objects:
        if o.type == "MESH" and o not in (a, b):
            o.hide_render = True
    lo, hi = studio([a, b])
    for o in sc.objects:
        if o.name.startswith("pv_"):
            o.hide_render = False
    cam = camera()
    c = Vector(a["cj_centrum"])
    meting["centrum"] = list(c)
    as_ = Vector(a["cj_as"]).normalized()
    rich = importlib.import_module("bl_ext.user_default.click_joints.uit_elkaar").richtingen(as_)[RICHTING]

    def M_van(g):
        q = Quaternion(as_.cross(rich), math.radians(g))
        return Matrix.Translation(c) @ q.to_matrix().to_4x4() @ Matrix.Translation(-c)

    # Lichtset van de robotstudio (hoofdbeeld robot): warm key links voor, koel vullen, goud en blauw van achter
    mid = (lo + hi) / 2

    if "vol" in SHOTS:
        # Heel figuur, Exploded view aan: lijf 1,5 kogeldiameter langs de as omhoog, kogel en kom in beeld
        pose(0.0, uit=True)
        f = (hi.z - lo.z) / 230
        lamp("k", mid + Vector((-420, -520, 380)) * f, mid, 380 * f, 2.6e6 * f * f * 5, "FFF3E2")
        lamp("v", mid + Vector((520, -380, 60)) * f, mid, 500 * f, 0.7e6 * f * f * 5, "C9D8FF")
        lamp("rg", mid + Vector((-360, 420, 160)) * f, mid, 160 * f, 2.2e6 * f * f * 5, "FFB547")
        lamp("rb", mid + Vector((380, 380, 220)) * f, mid, 160 * f, 2.0e6 * f * f * 5, "5FA8FF")
        lamp("kn", c + Vector((140, -200, 40)), c, 60, 2.0e5, "FFF3E2")
        dr = math.radians(float(os.environ.get("PV_VOL_DRAAI", "-28")))
        kt = math.radians(8)
        doel = Vector((mid.x, mid.y, mid.z + 8))
        rn = Vector((math.sin(dr) * math.cos(kt), -math.cos(dr) * math.cos(kt), math.sin(kt)))
        kijk(cam, doel + rn * float(os.environ.get("PV_VOL_AFST", "900")), doel, 70, (float(os.environ.get("PV_VOL_SHIFT", "0.17")), 0.0))
        meting["vol_knie_px"] = px(cam, c + as_ * 9.75)
        render("vol")
        lampen_weg()

    # Knie van opzij (camera langs de normaal van het buigvlak), lijf rechtop door de camera mee te draaien
    normaal = as_.cross(rich).normalized()
    zij = float(os.environ.get("PV_ZIJ", "1"))
    afst = float(os.environ.get("PV_AFST", "520"))
    lens = float(os.environ.get("PV_LENS", "85"))
    sx = float(os.environ.get("PV_SHIFT", "0.16"))
    doel = c + Vector((0, 0, float(os.environ.get("PV_DOEL_Z", "-4"))))
    schuin = math.radians(float(os.environ.get("PV_SCHUIN", "12")))   # iets van voren, zodat de knie ook diepte heeft
    rn = (normaal * zij * math.cos(schuin) + Vector((0, -1, 0)) * math.sin(schuin)).normalized()
    rn = (rn + Vector((0, 0, 0.12))).normalized()

    def knie_lampen(M):
        def w(v):
            return M @ (c + v)
        lamp("k", w(rn * 260 + Vector((0, -160, 180))), M @ c, 160, float(os.environ.get("PV_LICHT","3")) * 3.0e5, "FFF3E2")
        lamp("v", w(rn * 200 + Vector((0, 220, -40))), M @ c, 220, float(os.environ.get("PV_LICHT","3")) * 0.9e5, "C9D8FF")
        lamp("rg", w(-rn * 220 + Vector((0, 120, 120))), M @ c, 90, float(os.environ.get("PV_LICHT","3")) * 4.0e5, "FFB547")
        lamp("rb", w(-rn * 220 + Vector((0, -140, 60))), M @ c, 90, float(os.environ.get("PV_LICHT","3")) * 3.0e5, "5FA8FF")

    if "knie" in SHOTS:
        sc.objects["pv_vloer"].hide_render = True
        pose(0.0, uit=True)
        knie_lampen(Matrix())
        kijk(cam, doel + rn * afst, doel, lens, (sx, 0.0))
        meting["knie_px"] = {"centrum": px(cam, c), "kogel": px(cam, c + as_ * 19.5)}
        render("knie")
        lampen_weg()
    for naam, g in (("boog", float(os.environ.get("PV_BOOG", "20"))), ("rood", float(os.environ.get("PV_ROOD", "25")))):
        if naam not in SHOTS:
            continue
        pose(g, uit=False)
        sc.objects["pv_vloer"].hide_render = True   # de camera draait mee met het lijf, een scheve vloer leidt af
        rood = len(b.get("cj_rood_vlakken", [])) // 2 + len(a.get("cj_rood_vlakken", [])) // 2
        M = M_van(g)
        Mi = M.inverted()
        knie_lampen(M)
        kijk(cam, doel + rn * afst, doel, lens, (sx, 0.0), M=M)
        # de vorm van de boog hoort bij deel A (onderbeen); de camera draaide mee met B, dus de boog in beeld met Mi?
        # Nee: punten blijven in wereldcoördinaten, de camera kijkt er gewoon naar.
        meting[naam] = {"pose": round(float(b.get("cj_pose_graden", 0)), 1), "richting": RICHTING, "rode_vlakken": rood,
                        "boog": boog_px(cam, a, g, Matrix()),
                        "boog_dij": boog_dij_px(cam, a, g),
                        "rood_px": rode_vlakken_px(cam, (a, b)),
                        "materialen": sorted({m.name for o in (a, b) for m in o.data.materials if m}),
                        "voet_px": px(cam, M @ Vector((KNIE.x, KNIE.y, lo.z)) if False else Vector((KNIE.x, KNIE.y, lo.z))),
                        "heup_px": px(cam, M @ Vector((KNIE.x, KNIE.y, KNIE.z + 45)))}
        log(naam, meting[naam]["pose"], "rood", rood, meting[naam]["boog"]["tekst"] if meting[naam]["boog"] else None)
        render(naam)
        lampen_weg()
    if "zoom" in SHOTS:
        # Ronde 2 (Daan #650 moet 3): uitvergroting van de vlakken die de add-on rood zette, zelfde pose als "rood".
        g = float(os.environ.get("PV_ROOD", "25"))
        pose(g, uit=os.environ.get("PV_ZOOM_UIT") == "1")
        M = M_van(g)
        pts, nrm = [], Vector()
        for o in (a, b):
            namen = [(m.name if m else "") for m in o.data.materials]
            for pg in o.data.polygons:
                if "Too" in (namen[pg.material_index] if pg.material_index < len(namen) else ""):
                    pts.append(o.matrix_world @ pg.center)
                    nrm += o.matrix_world.to_3x3() @ pg.normal
        mid_r = sum(pts, Vector()) / len(pts)
        nrm.normalize()
        w = (nrm * float(os.environ.get("PV_ZOOM_N", "1")) + (M.to_3x3() @ rn) * float(os.environ.get("PV_ZOOM_ZIJ", "0.6"))).normalized()
        knie_lampen(M)
        lamp("zk", mid_r + w * 120 + Vector((0, 0, 60)), mid_r, 60, float(os.environ.get("PV_LICHT", "3")) * 0.6e5, "FFF3E2")
        kijk(cam, mid_r + w * float(os.environ.get("PV_ZOOM_AFST", "160")), mid_r, 85, M=None)
        meting["zoom"] = {"rode_vlakken": len(pts), "midden_px": px(cam, mid_r), "normaal": list(nrm), "uit_elkaar": os.environ.get("PV_ZOOM_UIT") == "1"}
        vt = sc.view_settings.view_transform
        sc.view_settings.view_transform = "Standard"   # rood zoals in de viewport (AgX maakt het felle rood roze)
        render("zoom")
        sc.view_settings.view_transform = vt
        lampen_weg()
    json.dump(meting, open(os.path.join(UIT, "previews.json"), "w"), indent=1, default=str)
    if os.environ.get("PV_BEWAAR"):
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(UIT, "previews.blend"))
    log("klaar")


main()
