"""Shorts reeks C (17 dec 2026), afgeleid van ruw-voor-codex/bron/opname.py, plus clips rood, heup, delen, botten.
blender --window-geometry 0 0 586 1042 figuur.blend --python opname_c.py -- <uitmap> rood:5.5,heup:5 d
Origineel: één clip als echte schermafdrukken van het Blender 5.3-venster.
blender --window-geometry 0 0 586 1042 <x.blend> --python opname.py -- <uitmap> <clip> <letter> [duur_s]
Clips: avatar, paneel-a, paneel-b, exploded, pose, kogel, scharnier.
Per beeld (30 bps): stand van de scène op tijd t, venster opnieuw tekenen, bpy.ops.screen.screenshot (zelfde werkwijze
als commercie/filmpjes/informatief-1b/opname.py). Wat je ziet is Blender zelf: menubalk, kop van de viewport,
gereedschapsbalk, raster, Solid-grijs, oranje selectie, het N-paneel van Click Joints Pro.
De pose gebruikt alleen de gewrichten die Figure from rig plaatste, binnen hun bereik (heupen hooguit 30 graden,
ruim onder de 38 graden die voor Avatar F gemeten zijn)."""
import bpy, json, math, os, sys
from mathutils import Euler, Matrix, Quaternion, Vector

a = sys.argv[sys.argv.index("--") + 1:]
UIT, LETTER = a[0], a[2]
# Shorts reeks C (17 dec 2026): meerdere clips in één Blender-sessie, "naam:duur,naam:duur" (geheugen: één keer laden)
CLIPS = [(c.split(":")[0], float(c.split(":")[1])) for c in a[1].split(",")]
CLIP, DUUR = CLIPS[0]
os.makedirs(UIT, exist_ok=True)
FPS = 30
N = int(round(DUUR * FPS))
HEUP_MAX = 30.0
WIN = tuple(int(v) for v in os.environ.get("WIN", "586,1042").split(","))
UI = float(os.environ.get("UI", "0.85"))
RENDER = False  # reeks C: altijd een schermafdruk, dan tekent Pro zijn labels, waaier en rood mee
bpy.context.preferences.view.ui_scale = UI
bpy.context.preferences.view.show_splash = False
try:
    bpy.context.preferences.system.viewport_aa = "16"
except Exception:
    pass
if "figuur_uit_rig" not in dir(bpy.ops.click_joints):  # Pro staat in de gebruikersmap, maar nog niet aan
    try:
        bpy.ops.preferences.addon_enable(module="bl_ext.user_default.click_joints")
    except Exception as e:
        print("[opname] addon_enable:", e, flush=True)
    if "figuur_uit_rig" not in dir(bpy.ops.click_joints) and os.environ.get("PRO_ZIP"):
        bpy.ops.extensions.package_install_files(filepath=os.environ["PRO_ZIP"], repo="user_default", enable_on_install=True)
sc = bpy.context.scene
LOG = {"clip": CLIP, "letter": LETTER, "fps": FPS, "beelden": N, "cursor": []}


def log(t):
    print(f"[opname] {t}", flush=True)


def ease(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)


def kies(obs, act=None):
    for o in sc.objects:
        o.select_set(False)
    for o in obs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = act or (obs[0] if obs else None)


RIG = next((o for o in sc.objects if o.type == "ARMATURE"), None)
P = {}
for o in sc.objects:
    if o.type == "MESH" and o.get("cj_figuur") and o.visible_get():
        lid = str(o.get("cj_lid") or o.name.split(" ", 1)[-1])
        P["torso" if lid == "body" else lid] = o
log(f"delen: {sorted(P)}")


def bbox_w(obs):
    ws = [o.matrix_world @ Vector(c) for o in obs for c in o.bound_box]
    lo = Vector([min(v[i] for v in ws) for i in range(3)]); hi = Vector([max(v[i] for v in ws) for i in range(3)])
    return lo, hi


def midden(o, M=None):
    M = M or o.matrix_world
    return sum((M @ Vector(c) for c in o.bound_box), Vector()) / 8


# ---------------------------------------------------------------- gewrichten (zoals recept/figuur_kern.py)
J, BOOM, VOLG, RUST = {}, {}, [], {}
if P:
    RUST = {d: o.matrix_world.copy() for d, o in P.items()}

    def V(o, k): return Vector(o[k])

    def scharnier(d):
        o = P[d]
        p, ax, b = V(o, "cj_scharnier_punt"), V(o, "cj_as").normalized(), V(o, "cj_buigkant").normalized()
        return {"p": p, "ax": ax.cross(b).normalized(), "max": float(o.get("cj_bereik_graden", 0)), "deel": d}

    def kogel(d):
        o = P[d]
        return {"p": V(o, "cj_centrum"), "as": V(o, "cj_as").normalized(), "max": float(o.get("cj_hoek", 30)), "deel": d}

    def gewricht(d):
        o = P.get(d)
        if o is None:
            return None
        if "cj_scharnier_punt" in o and "cj_buigkant" in o:
            return scharnier(d)
        if "cj_centrum" in o:
            return kogel(d)
        return None

    BOOM["torso"] = (None, None)
    plan = [("head", "torso", "neck")]
    for k in ("left", "right"):
        plan += [(f"{k} upper arm", "torso", f"{k} shoulder"), (f"{k} forearm", f"{k} upper arm", f"{k} elbow"),
                 (f"{k} thigh", "torso", f"{k} hip"), (f"{k} shin", f"{k} thigh", f"{k} knee"),
                 (f"{k} hand", f"{k} forearm", f"{k} wrist"), (f"{k} foot", f"{k} shin", f"{k} ankle")]
    VOLG = ["torso"]
    for d, ouder, gw in plan:
        if d in P and ouder in P:
            g = gewricht(d)
            if g:
                J[gw] = g
                BOOM[d] = (ouder, gw)
                VOLG.append(d)
    for d in P:
        if d not in BOOM:
            BOOM[d] = ("torso", None) if d != "torso" else (None, None)
            if d not in VOLG:
                VOLG.append(d)
    for k, j in J.items():
        log(f"gewricht {k}: {'scharnier' if 'ax' in j else 'kogel'} max {j['max']:.1f}")


def rond(p, R):
    return Matrix.Translation(p) @ R.to_4x4() @ Matrix.Translation(-p)


def lokaal(gw, pose):
    j = J[gw]
    if "ax" in j:
        lim = j["max"] - 1.0
        if CLIP == "rood" and gw.endswith("knee"):  # alleen hier bewust voorbij de grens: Pro kleurt het deel rood
            lim = 170.0
        if gw.endswith("hip"):
            lim = min(lim, HEUP_MAX)
        g = max(0.0, min(pose.get(gw, 0.0), lim))
        return rond(j["p"], Matrix.Rotation(math.radians(g), 3, j["ax"]))
    tw, op, voor = pose.get(gw, (0.0, 0.0, 0.0))
    ax = j["as"]
    up = ax.cross(Vector((0, 0, 1)))
    if up.length < 0.1:
        k1, k2 = Vector((0, 1, 0)), Vector((1, 0, 0))
    else:
        k1, k2 = up.normalized(), ax.cross(Vector((0, 1, 0))).normalized()
    tot = math.hypot(op, voor); lim = j["max"] - 1.0
    if tot > lim:
        op, voor = op * lim / tot, voor * lim / tot
    R = Matrix.Rotation(math.radians(op), 3, k1) @ Matrix.Rotation(math.radians(voor), 3, k2) @ Matrix.Rotation(math.radians(tw), 3, ax)
    return rond(j["p"], R)


def richting_uit(d):
    ouder, gw = BOOM[d]
    if ouder is None:
        return Vector()
    p = J[gw]["p"] if gw in J else midden(P[ouder], RUST[ouder])
    v = midden(P[d], RUST[d]) - p
    if d == "head":
        v = Vector((0, 0, 1))
    return v.normalized() if v.length > 1e-6 else Vector((0, 0, 1))


def zet(pose, uit=0.0, alleen=None, uit_mm=22.0):
    """pose: graden per gewricht; uit: 0..1 opengewerkt, elk deel schuift uit_mm van zijn ouder (opgeteld langs de keten)."""
    W, OFF = {}, {}
    for d in VOLG:
        ouder, gw = BOOM[d]
        L = lokaal(gw, pose) if gw in J else Matrix.Identity(4)
        W[d] = (W[ouder] if ouder else Matrix.Identity(4)) @ L
        e = Vector()
        if ouder is not None and (alleen is None or d in alleen):
            e = (W[ouder].to_3x3() @ richting_uit(d)) * (uit_mm * uit)
        OFF[d] = (OFF[ouder] if ouder else Vector()) + e
    for d in VOLG:
        P[d].matrix_world = Matrix.Translation(OFF[d]) @ W[d] @ RUST[d]


def twist_naar(sch, el, doel):
    if sch not in J or el not in J or "ax" not in J[el]:
        return 0
    j, e = J[sch], J[el]
    d = J[el]["deel"]
    m = midden(P[d], RUST[d])
    m2 = rond(e["p"], Matrix.Rotation(math.radians(5), 3, e["ax"])) @ m
    b0 = (m2 - m).normalized()
    best, bw = 0, -9
    for tw in range(-180, 181, 5):
        b = Matrix.Rotation(math.radians(tw), 3, j["as"]) @ b0
        if b.dot(doel) > bw:
            best, bw = tw, b.dot(doel)
    return best


UP, DOWN, VOOR = Vector((0, 0, 1)), Vector((0, 0, -1)), Vector((0, -1, 0))


def pose_doel():
    return {"right shoulder": (twist_naar("right shoulder", "right elbow", UP), 20, 0), "right elbow": 95,
            "left shoulder": (twist_naar("left shoulder", "left elbow", DOWN), -16, 8), "left elbow": 85,
            "left hip": 28, "left knee": 50, "right knee": 8, "neck": (0, 10, 6)}


def meng(a_, b_, t):
    out = {}
    for k in set(a_) | set(b_):
        va, vb = a_.get(k), b_.get(k)
        if isinstance(va, tuple) or isinstance(vb, tuple):
            va = va or (0, 0, 0); vb = vb or (0, 0, 0)
            out[k] = tuple(x + (y - x) * t for x, y in zip(va, vb))
        else:
            out[k] = (va or 0.0) + ((vb or 0.0) - (va or 0.0)) * t
    return out


# Fit test strip uit een tweede .blend erbij (FIT_BLEND), ver naast de figuur, alleen zichtbaar in de fit-clips
FIT_K, FIT_S = [], []
if os.environ.get("FIT_BLEND"):
    with bpy.data.libraries.load(os.environ["FIT_BLEND"]) as (src, dst):
        dst.objects = [n for n in src.objects if n.startswith("Fit")]
    col = bpy.data.collections.new("Fit test (opname)")
    sc.collection.children.link(col)
    for o in dst.objects:
        if o is None:
            continue
        col.objects.link(o)
        o.location.x += 3000.0
        (FIT_S if o.name.endswith(".001") else FIT_K).append(o)
    bpy.context.view_layer.update()
    log(f"fit: {len(FIT_K)} kogel, {len(FIT_S)} scharnier")


def fit_zichtbaar(aan):
    for o in FIT_K + FIT_S:
        o.hide_viewport = not aan
    for o in P.values():
        o.hide_viewport = aan


# ---------------------------------------------------------------- beeld
def zoek():
    w = bpy.context.window_manager.windows[0]
    for ar in w.screen.areas:
        if ar.type == "VIEW_3D":
            return w, ar
    return w, None


def figuur_maat():
    obs = list(P.values()) if P else [o for o in sc.objects if o.type == "MESH" and o.visible_get()]
    lo, hi = bbox_w(obs)
    return (lo + hi) / 2, max(hi - lo)


C0, GROOT = figuur_maat()
AZ0 = 0.0  # linkerbotten op +x: de figuur kijkt naar -y (vooraanzicht); anders 180 graden erbij
if RIG:
    import re
    xs = [b.head_local.x for b in RIG.data.bones if re.search(r"(_l_|left|\.l$|_l$)", b.name.lower())]
    if xs and sum(xs) / len(xs) < 0:
        AZ0 = 180.0
    if any(b.name.startswith("J_Bip") for b in RIG.data.bones):
        for b in RIG.pose.bones:  # Blender 5: zichtbaarheid zit op de pose-botten
            weg = not b.name.startswith("J_Bip")
            try:
                b.hide = weg
            except Exception:
                RIG.data.bones[b.name].hide = weg
# ---------------------------------------------------------------- huisstijl (hoofdchat 17 dec: gelijk aan Cleave)
# Elk deel een eigen filamentkleur, donkere gradiënt, een sokkel onder de voeten, geen Blender-UI.
# Het rode materiaal van Pro (voorbij de eindstop) blijft staan. Gebruik: STIJL=1.
STIJL = os.environ.get("STIJL") == "1"


def _srgb(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c) + (1.0,)


KLEUR = {"wit": _srgb("F2EFE9"), "teal": _srgb("2EC4B6"), "oranje": _srgb("FF8C42"), "paars": _srgb("9B8CFF"),
         "roze": _srgb("FF6F91"), "geel": _srgb("FFD166")}
REEKS = {"head": "geel", "torso": "teal", "left upper arm": "oranje", "right upper arm": "oranje", "left forearm": "paars",
         "right forearm": "paars", "left thigh": "roze", "right thigh": "roze", "left shin": "oranje", "right shin": "oranje"}


def huisstijl():
    mats = {}
    for k, c in KLEUR.items():
        m = bpy.data.materials.new(f"Filament {k}")
        m.diffuse_color = c
        m.roughness = 0.35
        m.metallic = 0.0
        mats[k] = m
    for d, o in P.items():
        k = REEKS.get(d, "wit")
        for slot in o.material_slots:
            if slot.material is None or "rood" not in slot.material.name.lower():
                slot.link = "OBJECT"
                slot.material = mats[k]
        if not o.material_slots:
            o.data.materials.append(mats[k])
    lo, hi = bbox_w(list(P.values()))
    r = GROOT * 0.17
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=r, depth=GROOT * 0.035,
                                        location=((lo.x + hi.x) / 2, (lo.y + hi.y) / 2, lo.z - GROOT * 0.0185))
    sok = bpy.context.active_object
    sok.name = "Sokkel (opname)"
    ms = bpy.data.materials.new("Sokkel"); ms.diffuse_color = (0.035, 0.05, 0.08, 1); ms.roughness = 0.3
    sok.data.materials.append(ms)
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=r * 1.015, depth=GROOT * 0.006,
                                        location=sok.location - Vector((0, 0, GROOT * 0.012)))
    rand = bpy.context.active_object
    mr = bpy.data.materials.new("Sokkelrand"); mr.diffuse_color = KLEUR["teal"]; rand.data.materials.append(mr)
    th = bpy.context.preferences.themes[0].view_3d.space.gradients
    th.background_type = "LINEAR"
    th.high_gradient = (0.16, 0.10, 0.30)  # paars boven
    th.gradient = (0.03, 0.05, 0.10)  # donkerblauw onder
    kies([])
    log("huisstijl aan")


def stijl_beeld(sp):
    sp.shading.type = "SOLID"
    sp.shading.light = os.environ.get("STIJL_LICHT", "MATCAP")
    if sp.shading.light == "MATCAP":
        sp.shading.studio_light = os.environ.get("STIJL_MATCAP", "basic_side.exr")
    sp.shading.color_type = "MATERIAL"
    sp.shading.background_type = "THEME"
    sp.shading.show_specular_highlight = True
    sp.shading.show_shadows = False
    sp.shading.show_cavity = False
    ov = sp.overlay
    for k in ("show_floor", "show_axis_x", "show_axis_y", "show_axis_z", "show_cursor", "show_text", "show_stats",
              "show_object_origins", "show_outline_selected", "show_relationship_lines", "show_extras",
              "show_annotation", "show_ortho_grid"):
        if hasattr(ov, k):
            setattr(ov, k, False)
    for k in ("show_region_toolbar", "show_region_header", "show_region_tool_header", "show_region_ui",
              "show_region_hud", "show_gizmo"):
        if hasattr(sp, k):
            setattr(sp, k, False)


if STIJL and P:
    huisstijl()
ARM_G = float(os.environ.get("ARM_G", "50"))
ARM_AS = os.environ.get("ARM_AS", "x")
log(f"AZ0 {AZ0}, maat {GROOT:.0f}")


def kijk(r3, doel, afstand, az, el):
    r3.view_rotation = Euler((math.radians(el), 0, math.radians(az + AZ0))).to_quaternion()
    r3.view_location = doel
    r3.view_distance = afstand


def stand(t, sp, r3, n):
    u = t / DUUR
    if CLIP == "avatar":
        kijk(r3, C0 + Vector((0, 0, -4)), GROOT * 1.2, -28 + 56 * ease(u), 82)
        if RIG and n == 0:
            kies([RIG])
        if RIG:  # de rig werkt: armen zakken van T-pose naar A-pose, de mesh volgt
            g = math.radians(ARM_G) * ease((t - 0.4) / 1.6)
            for naam, teken in (("J_Bip_L_UpperArm", 1), ("J_Bip_R_UpperArm", -1)):
                pb = RIG.pose.bones.get(naam)
                if pb:
                    pb.rotation_mode = "XYZ"
                    pb.rotation_euler = Euler((0, 0, 0))
                    setattr(pb.rotation_euler, ARM_AS, teken * g)
    elif CLIP in ("paneel-a", "paneel"):
        kijk(r3, C0, GROOT * 2.6 - GROOT * 0.04 * u, 0, 84)
        r3.view_location = C0 + r3.view_rotation @ Vector((GROOT * 0.68, 0, 0))
    elif CLIP == "paneel-b":
        kijk(r3, C0, GROOT * 2.56 - GROOT * 0.04 * u, 0, 84)
        r3.view_location = C0 + r3.view_rotation @ Vector((GROOT * 0.68, 0, 0))
        if n == 0:
            kies(list(P.values()), P.get("torso"))
    elif CLIP == "exploded":
        if n == 0:
            kies([])  # niets actief: anders tekent Pro zijn gewrichtteken op de ruststand
        zet({}, uit=ease((t - 0.25) / 1.4), uit_mm=26.0)
        kijk(r3, C0, GROOT * 1.75, -20 + 40 * ease(u), 82)
    elif CLIP == "pose":
        if n == 0:
            kies([])
        zet(meng({}, pose_doel(), ease((t - 0.3) / 1.8)))
        kijk(r3, C0, GROOT * 1.25, -55 + 30 * ease(u), 83)
    elif CLIP == "kogel":
        k = "left shoulder" if "left shoulder" in J else next(x for x in J if "ax" not in J[x])
        d = J[k]["deel"]
        s = ease((t - 0.3) / 0.8) - ease((t - DUUR + 1.1) / 0.8)
        zet({}, uit=s, alleen={d}, uit_mm=GROOT * 0.04)
        if n == 0:
            kies([P[d]])
        kijk(r3, J[k]["p"] + Vector((GROOT * 0.02, 0, 0)), GROOT * 0.33, -60 + 50 * ease(u), 75)
    elif CLIP == "scharnier":
        k = "left knee" if "left knee" in J else next(x for x in J if "ax" in J[x])
        g = min(70.0, J[k]["max"] - 2.0)
        b = ease((t - 0.3) / 1.0) - ease((t - DUUR + 1.2) / 1.0)
        zet({k: g * b})
        if n == 0:
            kies([P[J[k]["deel"]]])
        kijk(r3, J[k]["p"] + Vector((0, 0, -GROOT * 0.03)), GROOT * 0.42, 90 + 25 * ease(u), 86)
    elif CLIP == "rood":
        k = "left knee"
        g = 150.0 * ease((t - 0.2) / 1.6) - 40.0 * ease((t - 3.0) / 1.2)
        if n == 0:
            zet({})
            kies([P[J[k]["deel"]]])
        # de echte Bend-schuif van Pro (stap 3 van het paneel): voorbij de eindstop kleurt Pro de raakvlakken rood
        bpy.context.window_manager.cj_scharnier_pose = g
        kijk(r3, J[k]["p"] + Vector((0, 0, -GROOT * 0.02)), GROOT * 0.46, 90 + 12 * ease(u), 86)
    elif CLIP == "heup":
        k = "left hip"
        if n == 0 and "left knee" in J:  # Bend van de knie uit de vorige clip terug op 0
            kies([P[J["left knee"]["deel"]]])
            bpy.context.window_manager.cj_scharnier_pose = 0.0
        g = (J[k]["max"] - 6.0) * (ease((t - 1.4) / 1.3) - ease((t - DUUR + 1.0) / 0.9))
        zet({k: g})
        if n == 0:
            kies([P[J[k]["deel"]]])
        heup = (J["left hip"]["p"] + J["right hip"]["p"]) / 2
        kijk(r3, heup + Vector((0, 0, -GROOT * 0.08)), GROOT * (0.5 + 0.14 * ease((t - 1.0) / 1.5)), 0 + 70 * ease((t - 0.9) / 1.6), 90)
    elif CLIP == "delen":
        zet({}, uit=ease((t - 0.2) / 1.2), uit_mm=26.0)
        groepen = [["head"], ["torso"], ["left upper arm", "right upper arm"], ["left forearm", "right forearm"],
                   ["left thigh", "right thigh"], ["left shin", "right shin"]]
        i = int((t - 1.6) / 0.85)
        kies([P[d] for d in groepen[i] if d in P] if 0 <= i < len(groepen) else [])
        kijk(r3, C0 + Vector((0, 0, GROOT * 0.02)), GROOT * 1.22, -12 + 24 * ease(u), 85)
    elif CLIP == "botten":
        if n == 0:
            kies([])
        zet({}, uit=ease((t - 1.2) / 1.6), uit_mm=24.0)
        kijk(r3, C0 + Vector((0, 0, GROOT * 0.12)), GROOT * 0.95, -25 + 40 * ease(u), 84)
    elif CLIP == "nek":
        g = 18.0 * math.sin(2 * math.pi * (t - 0.3) / 2.6) * ease((t - 0.2) / 0.5)
        v = 10.0 * math.sin(2 * math.pi * (t - 0.3) / 3.4) * ease((t - 0.2) / 0.5)
        zet({"neck": (0.0, g, v)})
        if n == 0 and "head" in P:
            kies([P["head"]])
        kijk(r3, J["neck"]["p"] + Vector((0, 0, GROOT * 0.04)), GROOT * 0.36, 15 + 20 * ease(u), 84)
    elif CLIP == "draai":  # huisstijl C7: delen schuiven snel uit elkaar, camera draait langzaam in driekwart
        if n == 0:
            kies([])
        zet({}, uit=0.15 + 0.85 * ease((t - 0.3) / 0.9), uit_mm=GROOT * 0.06)
        kijk(r3, C0 + Vector((0, 0, -GROOT * 0.02)), GROOT * 1.02, 32 + 30 * ease(u), 80)
    elif CLIP == "schouder":  # kogel van de schouder tussen romp en bovenarm, opengewerkt, zonder label
        if n == 0:
            kies([])
        zet({}, uit=1.0, uit_mm=GROOT * 0.06)
        k = "left shoulder" if "left shoulder" in J else next(x for x in J if "ax" not in J[x])
        kijk(r3, J[k]["p"] + Vector((GROOT * 0.03, 0, 0)), GROOT * 0.34, 35 + 25 * ease(u), 76)
    elif CLIP == "nekuit":  # hoofd los van de nek: de kogel op de nek, de kom in het hoofd
        if n == 0:
            kies([])
        zet({}, uit=ease((t - 0.5) / 1.5), alleen=["head"], uit_mm=GROOT * 0.12)
        kijk(r3, J["neck"]["p"] + Vector((0, 0, GROOT * 0.05)), GROOT * 0.42, 20 + 25 * ease(u), 72)
    elif CLIP in ("fitpan", "fitscharnier"):
        obs = FIT_K if CLIP == "fitpan" else FIT_S
        lo, hi = bbox_w(obs)
        m = (lo + hi) / 2
        if n == 0:
            fit_zichtbaar(True); kies([])
        x = lo.x + 10 + (hi.x - lo.x - 20) * ease(u)
        kijk(r3, Vector((x, m.y, hi.z - 6)), 70, 15 - AZ0, 40)
    LOG["beeld"] = {"doel": list(r3.view_location), "afstand": r3.view_distance}


state = {"n": 0, "fase": -1}
TAB = (573, 337)   # tab "Click Joints" rechts in het N-paneel (schermafdruk-coördinaten, 586x1042)
BTN = tuple(int(v) for v in os.environ["BTN"].split(",")) if os.environ.get("BTN") else None
START = (230, 700)


def vensters():
    import ctypes
    from ctypes import wintypes
    u, k = ctypes.windll.user32, ctypes.windll.kernel32
    pid, gevonden = k.GetCurrentProcessId(), []
    CB = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)

    def cb(h, _):
        p = wintypes.DWORD()
        u.GetWindowThreadProcessId(h, ctypes.byref(p))
        if p.value == pid and u.IsWindowVisible(h):
            gevonden.append(h)
        return True
    u.EnumWindows(CB(cb), 0)
    return gevonden


def muis(x, y, klik=False):
    """Echte Windows-muis op het Blender-venster (hover en klik doet Blender zelf)."""
    import ctypes
    from ctypes import wintypes
    u = ctypes.windll.user32
    hs = vensters()
    if not hs:
        return
    h = hs[0]
    p = wintypes.POINT(int(x), int(y)); u.ClientToScreen(h, ctypes.byref(p))
    if klik:  # Alt even indrukken: dan mag Windows dit venster naar voren halen
        u.keybd_event(0x12, 0, 0, 0); u.SetForegroundWindow(h); u.keybd_event(0x12, 0, 2, 0)
    u.SetCursorPos(p.x, p.y)
    u.mouse_event(1, 0, 0, 0, 0)
    if klik:
        u.mouse_event(2, 0, 0, 0, 0); u.mouse_event(4, 0, 0, 0, 0)


def lerp(a_, b_, x):
    x = ease(x)
    return (a_[0] + (b_[0] - a_[0]) * x, a_[1] + (b_[1] - a_[1]) * x)


def paneel_muis(t, n):
    """Geeft (x, y, druk, wacht) voor dit beeld; doet de echte klikken."""
    state["tab"] = True
    if BTN is None:
        return TAB[0], TAB[1], 0, 0.0
    if t < 1.75:
        x, y = lerp(START, BTN, (t - 0.2) / 1.4); muis(x, y); return x, y, 0, 0.0
    if not state.get("knop"):
        state["knop"] = True; state["knip"] = n
        if os.environ.get("ECHT_KLIK") == "1":  # Figure from rig echt in dit venster (duurt minuten; bij weinig geheugen te traag)
            muis(*BTN, klik=True); return BTN[0], BTN[1], 1, 1.0
        muis(*BTN); return BTN[0], BTN[1], 1, 0.0
    if t < 1.9:
        return BTN[0], BTN[1], 1, 0.0
    eind = (BTN[0] - 70, BTN[1] + 260)
    x, y = lerp(BTN, eind, (t - 1.9) / 1.2); muis(x, y); return x, y, 0, 0.0


def _tik():
    global CLIP, DUUR, N, RENDER
    w, ar = zoek()
    if state["fase"] == -1:
        # Windows houdt het venster minstens 640 breed; staand 9:16 vraagt 586x1042, dus het eigen venster bijstellen
        if (w.width, w.height) == WIN:
            state["fase"] = 0
            return 0.1
        import ctypes
        u = ctypes.windll.user32
        for h in vensters():
            u.SetWindowPos(h, 0, -9, 0, WIN[0] + 18, WIN[1] + 47, 0x0004 | 0x0010)
        state["poging"] = state.get("poging", 0) + 1
        if state["poging"] > 6:
            state["fase"] = 0
        return 1.0
    if state["fase"] == 0:
        log(f"venster {w.width}x{w.height}")
        LOG["venster"] = [w.width, w.height]
        if (w.width, w.height) != WIN:
            log(f"FOUT venster niet {WIN}")
            bpy.ops.wm.quit_blender(); return None
        with bpy.context.temp_override(window=w, area=ar, region=[r for r in ar.regions if r.type == "WINDOW"][0]):
            bpy.ops.screen.screen_full_area(use_hide_panels=STIJL)
        state["fase"] = 1
        return 0.6
    if state["fase"] == 1:
        sp = ar.spaces.active
        sp.shading.type = "SOLID"
        sp.shading.light = "STUDIO"
        sp.shading.color_type = "SINGLE"
        sp.shading.single_color = (0.8, 0.8, 0.8)
        sp.overlay.show_stats = False
        sp.clip_start, sp.clip_end = 0.5, 20000
        sp.show_region_ui = CLIP.startswith("paneel")
        sp.show_region_toolbar = True
        if sp.show_region_ui:
            for r in ar.regions:
                if r.type == "UI":
                    try:
                        r.active_panel_category = "Click Joints"
                    except Exception as e:
                        log(f"tab: {e}")
        if STIJL:
            stijl_beeld(sp)
            w.screen.show_statusbar = False
        if RIG:
            RIG.show_in_front = CLIP in ("avatar", "botten", "draai")
            RIG.hide_viewport = CLIP not in ("avatar", "botten", "draai")
        r3 = sp.region_3d
        r3.view_perspective = "PERSP"
        if CLIP in ("paneel-a", "paneel"):
            body = next((o for o in sc.objects if o.type == "MESH" and o.visible_get() and o.name.endswith("_gesloten")), None)
            if body:
                kies([body])
        state.update(fase=2, sp=sp, r3=r3)
        if CLIP.startswith("paneel"):
            state["fase"] = 1.5
        return 0.5
    if state["fase"] == 1.5:  # tab Click Joints echt aanklikken tot Blender hem toont (voor de opname begint)
        ui = next(r for r in ar.regions if r.type == "UI")
        if ui.active_panel_category == "Click Joints" or state.get("tabpoging", 0) > 16:
            log(f"tab {ui.active_panel_category}")
            muis(*START)
            state["fase"] = 2
            return 0.5
        k = state.get("tabpoging", 0)
        state["tabpoging"] = k + 1
        # tabbladen staan rechts in het N-paneel; zoek de tab Click Joints door van boven naar onder te klikken
        muis(WIN[0] - int(13 * UI / 0.85), int((260 + 22 * k) * UI / 0.85), klik=True)
        return 0.6
    n = state["n"]
    if n >= N:
        json.dump(LOG, open(os.path.join(UIT, CLIP, "opname.json"), "w"), indent=1)
        state["clip_i"] = state.get("clip_i", 0) + 1
        if state["clip_i"] >= len(CLIPS):
            bpy.ops.wm.quit_blender(); return None
        CLIP, DUUR = CLIPS[state["clip_i"]]
        N = int(round(DUUR * FPS))
        RENDER = False
        LOG.update(clip=CLIP, beelden=N)
        if P:
            zet({})
        if FIT_K or FIT_S:
            fit_zichtbaar(CLIP.startswith("fit"))
        state.update(n=0, fase=1)
        return 0.3
    if CLIP == "paneel" and state.get("wacht_beeld") is None:
        x, y, druk, wacht = paneel_muis(n / FPS, n)
        if wacht:  # eerst Blender de klik laten verwerken, dan pas dit beeld vastleggen
            state["wacht_beeld"] = (x, y, druk)
            return wacht
    stand(n / FPS, state["sp"], state["r3"], n)
    if RENDER:
        r = sc.render
        r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, 100
        r.image_settings.file_format = "PNG"
        os.makedirs(os.path.join(UIT, CLIP), exist_ok=True)
        r.filepath = os.path.join(UIT, CLIP, "b%04d.png" % n)
        with bpy.context.temp_override(window=w, area=ar, region=[x for x in ar.regions if x.type == "WINDOW"][0]):
            bpy.ops.render.opengl(write_still=True, view_context=True)
    else:
        with bpy.context.temp_override(window=w):
            bpy.ops.wm.redraw_timer(type="DRAW_WIN_SWAP", iterations=1)
            bpy.ops.screen.screenshot(filepath=os.path.join(UIT, CLIP, "b%04d.png" % n), check_existing=False)
    if CLIP == "paneel-b" and BTN:
        x, y = lerp((BTN[0] - 20, BTN[1] + 70), (BTN[0] - 70, BTN[1] + 260), n / N)
        muis(x, y)
        LOG["cursor"].append([n, round(x), round(y), 0])
    if CLIP == "paneel":
        if state.get("wacht_beeld") is not None:
            x, y, druk = state.pop("wacht_beeld")
            state["wacht_beeld"] = None
        LOG["cursor"].append([n, round(x), round(y), druk])
        LOG["knip"] = state.get("knip")
        if BTN is None and state.get("tab") and n > 30:
            json.dump(LOG, open(os.path.join(UIT, "opname.json"), "w"), indent=1)
            bpy.ops.wm.quit_blender(); return None
    state["n"] = n + 1
    return 0.0


def tik():
    """Vangnet (hoofdchat 17 dec): bij elke fout Blender afsluiten, zodat het blender-slot vrijkomt."""
    try:
        return _tik()
    except Exception:
        import traceback
        traceback.print_exc()
        print("[opname] FOUT, Blender sluit af", flush=True)
        bpy.ops.wm.quit_blender()
        return None


bpy.app.timers.register(tik, first_interval=2.5)
