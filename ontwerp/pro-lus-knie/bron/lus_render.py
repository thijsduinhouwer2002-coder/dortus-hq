"""Lus knie tot de stop (#841, Beeldmaker 4 dec 2026): kopie van ontwerp/pro-bewijsbeeld/bron/bewijs_render.py met één
camera voor alle beeldjes (LUS_CAM_BEWAAR schrijft hem, LUS_CAM_LAAD leest hem) en het buigvlak van de boog uit het
referentiebeeld, zodat de boog ook bij 0° klopt. Per beeldje alleen de linkerknie anders (BW_KNIE).

Origineel: Bewijsbeeld Click Joints Pro (#788, Beeldmaker 3 dec 2026): één heel figuur in elkaar in een pose, en hetzelfde
figuur uit elkaar.

De houten tekenpop (commercie/filmpjes/studio/figuur_tekenpop.py, zelf gemaakt), de echte knop Figure from rig van
Click Joints Pro (zip van main), poseren met de Bend-schuif en de kogels van de add-on (nooit verder dan het bereik
dat de add-on mat). Bij de linkerknie de gradenboog van de add-on zelf (scharnier_boog.vorm: zelfde boog, streepjes
en grens als in het paneel) als dunne buis in 3D. Achtergrond doorzichtig zonder wand, de opmaak zet er de
achtergrond, titel en tekst bij (opmaak.py). Renders, geen foto van een print.

    blender -b --factory-startup --python bewijs_render.py -- <pro-zip> <uitmap> b <heel|uit> [samples] [schaal%]

Schrijft b-<shot>.png en b-<shot>.json (gewrichten, delen, pose en graden zoals de add-on ze meldde, en waar de
boog en zijn getallen in het beeld vallen, als fractie van breedte en hoogte).
"""
import importlib
import json
import math
import os
import sys

import bpy
from mathutils import Matrix, Vector

HIER = os.path.dirname(os.path.abspath(__file__))
STUDIO = os.path.abspath(os.path.join(HIER, "..", "..", "..", "commercie", "filmpjes", "studio"))
os.environ.setdefault("STUDIO_DIR", STUDIO)
sys.path.insert(0, STUDIO)
import figuur_laden as FL  # noqa: E402
import figuur_robot as R  # noqa: E402
import figuur_tekenpop as T  # noqa: E402

FIGUUR = os.environ.get("BW_FIGUUR", "tekenpop")   # "mens": MakeHuman base (CC0 1.0), aangekleed (ronde 2)
if FIGUUR == "mens":
    os.environ.setdefault("CJ_HALS", "rond")

PRO = os.path.abspath(os.path.join(HIER, "..", "..", "click-joints-pro-v2", "bron", "pro_beelden.py"))
M = {"__name__": "pro_beelden", "__file__": PRO}
_bron = open(PRO, encoding="utf-8").read()
assert "\nmain()\n" in _bron
exec(compile(_bron.replace("\nmain()\n", "\n"), PRO, "exec"), M)   # noqa: S102 (eigen code uit de repo)
SHOT, UIT, STIJL = M["SHOT"], M["UIT"], M["STIJL"]
meting = M["meting"]
meting["figuur"] = ("MakeHuman base mesh (CC0 1.0, commercie/filmpjes/studio/modellen/makehuman-base-LICENTIE.md), "
                   "aangekleed door figuur_laden.py") if FIGUUR == "mens" else "tekenpop (zelf gemaakt)"
VOOR, ACHTER = Vector((0, -1, 0)), Vector((0, 1, 0))
# Rennen: rechterarm tot de eindstop van de elleboog, linkerbeen naar achteren met de knie ver gebogen.
SCHARNIER = {"Right elbow": 140.0, "Left elbow": 55.0,
             "Left knee": float(os.environ.get("BW_KNIE", "95")), "Right knee": 18.0}
KOGEL = {"Right shoulder": (30.0, VOOR), "Left shoulder": (30.0, ACHTER), "Left hip": (25.0, ACHTER),
         "Right hip": (25.0, VOOR), "Neck": (6.0, VOOR)}
BOOG_KNIE = "Left knee"
# Ronde 3 (Daan #794 moet 3): de camera staat aan de linkerkant van het figuur, dus de linkerarm gaat naar voren tot de
# eindstop en de rechterarm naar achteren (rennen: linkerbeen achter, linkerarm voor). De gradenboog tekent de opmaak
# als vlakke 2D-laag (moet 1); de render geeft alleen heup, knie en enkel in beeldfracties.
R3 = os.environ.get("BW_R3") == "1"
if R3:
    SCHARNIER = {"Left elbow": 140.0, "Right elbow": 55.0,
                 "Left knee": float(os.environ.get("BW_KNIE", "95")), "Right knee": 18.0}
    # schouders omlaag: de bovenarm komt dichter langs het lijf, zodat de gebogen elleboog van opzij plat in beeld ligt
    KOGEL = {"Left shoulder": (20.0, Vector((0, -0.4, -1))), "Right shoulder": (20.0, Vector((0, 0.4, -1))),
             "Left hip": (20.0, ACHTER),
             "Right hip": (20.0, VOOR), "Neck": (6.0, VOOR)}   # kogels nooit verder dan de ±20° van de add-on
OMLAAG = Vector((0, 0, -1))
# Ronde 3 (Daan #794 moet 4): uit elkaar met de armen zo ver omlaag als de schouderkogel toelaat, recht van voren
KOGEL_UIT = {"Left shoulder": (20.0, OMLAAG), "Right shoulder": (20.0, OMLAAG)}


def log(*a):
    print("[bewijs]", *a, flush=True)


def figuur():
    if "figuur_uit_rig" not in dir(bpy.ops.click_joints):
        bpy.ops.extensions.package_install_files(filepath=M["ZIP"], repo="user_default", enable_on_install=True)
    arm, ob, _p = FL.laad_figuur(FIGUUR, M["H"])
    return arm, ob


def goud_gewrichten(delen):
    """Mens: de vlakken die de add-on aan een gewricht maakte (donker of zonder kleur) dicht bij dat gewricht goud,
    zoals ontwerp/pro-hoofdbeeld-robot/bron/hoofdbeeld.py. Alleen kleur, geen vorm. In rusthouding."""
    goud = bpy.data.materials.new("bw_goud")
    goud.use_nodes = True
    b = next(n for n in goud.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = (1.0, 0.48, 0.04, 1)
    b.inputs["Roughness"].default_value = 0.28
    b.inputs["Metallic"].default_value = 0.55
    zones = {}
    for o in bpy.context.scene.objects:
        n = o.get("cj_naam")
        if not n or n in zones or not o.get("cj_figuur"):
            continue
        if o.get("cj_soort") == "KOGEL" and "cj_centrum" in o:
            zones[n] = (Vector(o["cj_centrum"]), float(o["cj_kogel_r"]) * 1.25)
        elif o.get("cj_soort") == "SCHARNIER" and "cj_scharnier_punt" in o:
            zones[n] = (Vector(o["cj_scharnier_punt"]),
                        max(float(o.get("cj_breedte", 8)) * 0.85, float(o.get("cj_knokkel_r", 2)) * 4.5))
    teller = 0
    for o in delen:
        # de kleuren die de add-on op het gewricht zet (Click Joints Good fit en co.) worden goud
        for i, m in enumerate(o.data.materials):
            if m is not None and m.name.startswith("Click Joints"):
                o.data.materials[i] = goud
        mats = list(o.data.materials)
        donker = {i for i, m in enumerate(mats) if m is None or m.name in ("toy_donker", "studio_gewricht")
                  or m.name.startswith("Click Joints")}
        o.data.materials.append(goud)
        gi = len(o.data.materials) - 1
        mw = o.matrix_world
        for p in o.data.polygons:
            if p.material_index in donker and any((mw @ p.center - c).length < r for c, r in zones.values()):
                p.material_index = gi
                teller += 1
    meting["goud_vlakken"] = teller


def mat_licht(naam, kleur, kracht):
    m = bpy.data.materials.new(naam)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    e = nt.nodes.new("ShaderNodeEmission")
    e.inputs[0].default_value = (*kleur, 1)
    e.inputs[1].default_value = kracht
    o = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(e.outputs[0], o.inputs[0])
    return m


def buis(naam, punten, dikte, mat):
    cd = bpy.data.curves.new(naam, "CURVE")
    cd.dimensions = "3D"
    cd.bevel_depth = dikte
    cd.bevel_resolution = 4
    sp = cd.splines.new("POLY")
    sp.points.add(len(punten) - 1)
    for p, q in zip(sp.points, punten):
        p.co = (q.x, q.y, q.z, 1)
    ob = bpy.data.objects.new(naam, cd)
    bpy.context.scene.collection.objects.link(ob)
    ob.data.materials.append(mat)
    ob.visible_shadow = False
    return ob


def gradenboog(knie, pose, drager=os.environ.get("BW_DRAGER", "Left knee")):
    """De boog van de add-on (scharnier_boog.vorm) om de knie, meebewogen met de heup (HEEL van pose_en_uiteen)."""
    sb = importlib.import_module("bl_ext.user_default.click_joints.betaald.scharnier_boog")
    a, b = M["paar"](knie)
    v = sb.vorm(a, b, pose)
    # het zichtbare dijbeen (deel B van de heup) draagt de knie: zijn verplaatsing van rust naar pose geldt ook voor de boog
    dij = M["stukken_b"](M["zichtbaar"](a.get("cj_figuur")))[drager]
    mw = M["HEEL"].get(dij.name)
    meting["boog_drager"] = dij.name
    t0 = (lambda p: mw @ p) if mw is not None else (lambda p: p)
    # De boog draait in de pose-weergave de ene of de andere kant op (links of gespiegeld). Kies de kant waarbij de
    # pose-lijn langs het echte dijbeen in het beeld valt; de hoek tussen die twee staat in de json.
    c0 = v["centrum"]
    d0 = (v["label_0"] - c0).normalized()
    zij = Vector(v["normaal"]).normalized().cross(d0)
    dijb = M["stukken_b"](M["zichtbaar"](a.get("cj_figuur")))["Left hip"]
    dij_mid = sum((dijb.matrix_world @ Vector(h) for h in dijb.bound_box), Vector()) / 8

    def maak_t(sp):
        if not sp:
            return t0
        return lambda p: t0(p - 2 * (p - c0).dot(zij) * zij)
    keus = []
    for sp in (False, True):
        tt = maak_t(sp)
        hoek = math.degrees((tt(v["pose_eind"]) - tt(c0)).angle(dij_mid - tt(c0)))
        keus.append((hoek, sp))
    hoek, sp = min(keus)
    t1 = maak_t(sp)
    # De boog ligt in het vlak door het draaipunt, dus binnen het been. Schuif hem langs de scharnieras naar de camera,
    # net buiten het been (zoals de add-on hem in de weergave over het model tekent).
    nw = (t1(c0 + Vector(v["normaal"])) - t1(c0)).normalized()
    a_ = math.radians(float(os.environ.get("BW_HOEK", "62")))
    if nw.dot(Vector((math.sin(a_), -math.cos(a_), 0))) < 0:
        nw = -nw
    schuif = nw * float(os.environ.get("BW_SCHUIF", "1.25")) * sb.dikte(a, b)
    meting["boog_schuif_mm"] = round(schuif.length, 2)
    t = (lambda p: t1(p) + schuif)
    meting["boog_spiegel"] = sp
    meting["boog_hoek_pose_lijn_tot_dijbeen"] = round(hoek, 1)
    log("boog: hoeken pose-lijn tot dijbeen", [(round(h, 1), s) for h, s in keus])
    R = (v["boog"][0] - v["centrum"]).length
    d = max(0.4, R * 0.034)
    wit = mat_licht("boog_wit", (1.0, 0.97, 0.92), 3.0)
    goud = mat_licht("boog_goud", (1.0, 0.62, 0.12), 2.2)
    buis("boog", [t(p) for p in v["boog"]], d, wit)
    for g, p0, p1 in v["streepjes"]:
        lang = 1.0 if g % 30 else 1.6
        q1 = p0 + (p1 - p0) * lang
        buis(f"streep_{g}", [t(p0), t(q1)], d * (0.7 if g % 30 else 0.9), wit)
    c = t(v["centrum"])
    buis("as_lijn", [c, t(v["as_eind"])], d * 0.8, wit)
    buis("grens_lijn", [c, t(v["grens_eind"])], d * 0.8, wit)
    if v["pose_eind"] is not None:
        buis("pose_lijn", [c, t(v["pose_eind"])], d * 1.9, goud)
    meting["boog"] = {"getal": v["getal"], "pose": pose, "straal_mm": round(R, 2)}
    return {"centrum": c, "label_0": t(v["label_0"]), "label": t(v["label"]),
            "pose_eind": t(v["pose_eind"]) if v["pose_eind"] is not None else None}


def knie_2d(knie="Left knee", heup="Left hip"):
    """Heup, kniescharnier en enkel van het geposeerde linkerbeen (wereldpunten), voor de vlakke gradenboog van de
    opmaak. Knie: het scharnierpunt van de add-on (cj_scharnier_punt) meebewogen met het dijbeen. Heup: het midden van
    de heupkogel. Enkel: midden van de doorsnede van het onderbeen op 12% van zijn lengte boven de zool (rust)."""
    objs = [o for o in bpy.context.scene.objects if o.type == "MESH" and o.get("cj_figuur") and o.visible_get()]
    bs = M["stukken_b"](objs)
    dij, scheen = bs[heup], bs[knie]
    a, b = M["paar"](knie)
    pk = next(Vector(o["cj_scharnier_punt"]) for o in (a, b) if o is not None and "cj_scharnier_punt" in o)
    mdij = M["HEEL"].get(dij.name, Matrix.Identity(4))
    msch = M["HEEL"].get(scheen.name, Matrix.Identity(4))
    k_pose = mdij @ pk
    h_pose = mdij @ Vector(dij["cj_centrum"])
    inv = msch.inverted()
    mw = scheen.matrix_world
    punten = [(inv @ (mw @ v.co), mw @ v.co) for v in scheen.data.vertices]
    zmin = min(r.z for r, _ in punten)
    ze = zmin + (pk.z - zmin) * 0.12
    band = [w for r, w in punten if abs(r.z - ze) < 1.5]
    e_pose = sum(band, Vector()) / len(band)
    # waar de enkel bij 0° (gestrekt, de rust van de add-on) zou staan, met het dijbeen mee: de 0°-lijn van de boog
    e_rust = sum((r for r, _ in punten if abs(r.z - ze) < 1.5), Vector()) / len(band)
    e_nul = mdij @ e_rust
    meting["knie_3d_hoek_nul_pose"] = round(math.degrees((e_nul - k_pose).angle(e_pose - k_pose)), 1)
    hoek3d = math.degrees((k_pose - h_pose).angle(e_pose - k_pose))
    meting["knie_3d_hoek_dij_scheen"] = round(hoek3d, 1)
    # Ronde 5: de boog als echte cirkel in het buigvlak van de knie (middelpunt het scharnier, 0° naar de gestrekte
    # enkel, de pose op 95° van de add-on), daarna met de camera in het beeld gezet. Zo valt de pose-lijn in elke
    # camerahoek precies langs het onderbeen; de opmaak tekent de lijnen vlak, achter het figuur.
    u = (e_nul - k_pose).normalized()
    w = (e_pose - k_pose)
    if CAM_IN.get("normaal"):   # buigvlak uit het referentiebeeld: bij 0° is w gelijk aan u en geeft geen vlak
        v = Vector(CAM_IN["normaal"]).cross(u).normalized()
    else:
        v = (w - w.dot(u) * u).normalized()
    meting["normaal"] = list(u.cross(v).normalized())
    R = float(os.environ.get("BW_BOOG_R", "30"))
    stop = float(a.get("cj_bereik_graden", 120) or 120)

    def q(g, r):
        t = math.radians(g)
        return k_pose + (math.cos(t) * u + math.sin(t) * v) * r
    BOOG3D.clear()
    BOOG3D.update({"boog": [q(g * 0.5, R) for g in range(int(stop * 2) + 1)],
                   "vlak": [k_pose] + [q(g * 0.5, R) for g in range(int(SCHARNIER[knie] * 2) + 1)],
                   "streepjes": [(g, q(g, R), q(g, R * (1.16 if g % 30 == 0 else 1.09))) for g in range(0, int(stop) + 1, 10)],
                   "nul": [k_pose, q(0, R * 1.22)], "stop": [k_pose, q(stop, R * 1.22)],
                   "pose": [k_pose, q(SCHARNIER[knie], R * 1.25)],
                   "lbl_pose": q(SCHARNIER[knie] * 0.5, R * 0.62), "lbl_0": q(-10, R * 1.3), "lbl_stop": q(stop + 12, R * 1.4)})
    meting["boog_r_mm"] = R
    return {"heup": h_pose, "knie": k_pose, "enkel": e_pose, "enkel_nul": e_nul}


BOOG3D = {}


def _buig_voorbij(naam, graden):
    """Zoals buig van pro_beelden, maar zonder de grens: de Bend-schuif van de add-on gaat tot 150°, en voorbij de stop
    zet de add-on zelf de vlakken die elkaar raken rood. Alleen voor de beeldjes voorbij de stop (LUS_VOORBIJ=1)."""
    a, b = M["paar"](naam)
    if b is None:
        return None
    stop = float(a.get("cj_bereik_graden", 0) or 0) if a is not None else 0
    bpy.context.view_layer.objects.active = b
    bpy.context.window_manager.cj_scharnier_pose = round(graden, 1)
    bpy.context.view_layer.update()
    return [round(float(b.get("cj_pose_graden", graden)), 1), stop]


if os.environ.get("LUS_VOORBIJ") == "1":
    M["buig"] = _buig_voorbij
CAM_IN = json.load(open(os.environ["LUS_CAM_LAAD"])) if os.environ.get("LUS_CAM_LAAD") else {}


def schaduwvanger():
    for o in bpy.context.scene.objects:
        if o.name.startswith("studio_wand"):
            o.visible_camera = False   # geen wand in beeld; de opmaak zet de achtergrond en een zachte schaduw
    bpy.context.scene.render.film_transparent = True


def main():
    arm, ob = figuur()
    naam, delen = M["maak_gewrichten"](arm, ob)
    meting["aantal_gewrichten"] = len(meting.get("gewrichten", []))
    if FIGUUR == "mens":
        R.kleur_herstel(delen)
        goud_gewrichten(delen)
    else:
        T.materialen(delen, rand_mm=0.35)
    inst = bpy.context.scene.click_joints
    try:
        bpy.context.window_manager.cj_scharnier_boog = False
        inst.toon_bereik = False
    except Exception:  # noqa: BLE001
        pass
    inst.uit_elkaar = False
    M["U"]().zet_alle(bpy.context.scene)
    objs = M["zichtbaar"](naam)
    if SHOT == "heel":
        meting["pose"] = {n: M["buig"](n, g) for n, g in SCHARNIER.items()}
        meting["kogels"] = M["pose_kogels"](objs, KOGEL)
    elif R3:
        meting["kogels"] = M["pose_kogels"](objs, KOGEL_UIT)
    # Ronde 4 (Gemini r3: "show the actual socket generation", Daan #794 kan-punt): close-up van de linkerknie zoals
    # de add-on hem snijdt, in de Exploded view van de add-on zelf (keer 1), recht van de zijkant-voor.
    keer = {"heel": 0.0, "uit": 2.0, "knie": float(os.environ.get("BW_KNIE_KEER", "0.6"))}[SHOT]
    meting["uit_elkaar_keer"] = keer
    meting["ouders"] = M["pose_en_uiteen"](objs, keer)
    objs = M["zichtbaar"](naam)
    vloer = CAM_IN.get("vloer", M["laagste"](objs))   # vaste vloer en licht voor alle beeldjes
    meting["vloer"] = vloer
    M["studio"](vloer)
    schaduwvanger()
    plek = None
    bx, by = (900, 900) if SHOT == "knie" else (1200, 1500)
    M["render_instellingen"](bx, by)
    bpy.context.scene.render.film_transparent = True
    if SHOT == "heel":
        pose = meting["pose"][BOOG_KNIE][0]
        plek = knie_2d() if R3 else gradenboog(BOOG_KNIE, pose)
        M["kader"](objs, float(os.environ.get("BW_HOEK", "62")), 6, (0.08, 0.92), 0.45, lens=60, ymid=0.5)
        cam = bpy.context.scene.camera
        if CAM_IN.get("matrix"):
            cam.matrix_world = Matrix(CAM_IN["matrix"])
            cam.data.lens, cam.data.shift_x, cam.data.shift_y = CAM_IN["lens"], CAM_IN["shift"][0], CAM_IN["shift"][1]
            bpy.context.view_layer.update()
            meting["camera"] = "geladen uit " + os.environ["LUS_CAM_LAAD"]
        if os.environ.get("LUS_CAM_BEWAAR"):
            json.dump({"matrix": [list(r) for r in cam.matrix_world], "lens": cam.data.lens,
                       "shift": [cam.data.shift_x, cam.data.shift_y], "normaal": meting["normaal"],
                       "vloer": meting["vloer"]},
                      open(os.environ["LUS_CAM_BEWAAR"], "w"), indent=1)
    elif SHOT == "knie":
        c = M["midden_gewricht"](BOOG_KNIE, "Left hip")
        r = float(os.environ.get("BW_KNIE_R", "11"))
        doos = M["doos_om"](c, r)
        meting["knie_doos"] = {"midden": [round(x, 1) for x in c], "r_mm": r}
        M["kader"]([doos], float(os.environ.get("BW_KNIE_HOEK", "35")), 12, (0.1, 0.9), 0.4, lens=60, ymid=0.5)
    else:
        M["kader"](objs, float(os.environ.get("BW_UIT_HOEK", "24")), 8, (0.06, 0.94), 0.45, lens=60, ymid=0.5)
    if plek:
        from bpy_extras.object_utils import world_to_camera_view
        sc = bpy.context.scene
        meting["boog_beeld"] = {k: [round(world_to_camera_view(sc, sc.camera, p).x, 4),
                                    round(1 - world_to_camera_view(sc, sc.camera, p).y, 4)]
                                for k, p in plek.items() if p is not None}
    if BOOG3D:
        from bpy_extras.object_utils import world_to_camera_view
        sc = bpy.context.scene

        def f(p):
            c = world_to_camera_view(sc, sc.camera, p)
            return [round(c.x, 5), round(1 - c.y, 5)]
        out = {}
        for k_, val in BOOG3D.items():
            if k_ == "streepjes":
                out[k_] = [[g, f(a_), f(b_)] for g, a_, b_ in val]
            elif isinstance(val, list):
                out[k_] = [f(p) for p in val]
            else:
                out[k_] = f(val)
        meting["boog_lijnen"] = out
    meting["objecten"] = sorted({(o.get("cj_naam") or o.name) for o in objs})[:40]
    M["render"](SHOT)
    json.dump(meting, open(os.path.join(UIT, f"{STIJL}-{SHOT}.json"), "w"), indent=1, ensure_ascii=False,
              default=str)


main()
