"""Hoofdbeeld kitdienst 'No Blender? We make the kit.' (#1022, Beeldmaker, ma 7 dec 2026).

Werkt op het .blend van ontwerp/pro-avatar-kit-d/bron/kit_blend.py (precies levering/maak_kit.py: Pro uit main,
Temperance, Make watertight, Figure from rig, 30 cm). Kleur en goud: letterlijk de code van
ontwerp/avatar-kit-dienst/bron/kit_render.py (#944, gezicht in lagen na Daan #949). Twee renders, doorzichtig:

    KD_ALLEEN=avatar  de avatar zoals de klant hem stuurt (eigen texturen), staand
    KD_ALLEEN=kit     de 10 delen van de kit plat neergelegd als een bouwdoos (ruggelings, voorkant boven), plus de
                      Fit test-delen uit release printkit-d-30cm (map met STL's als 4e argument)

    python3 kitdienst_render.py -- <pro-zip> <kit.blend> <uitmap> <fit-map> [samples] [schaal%]

Alleen de plek en de draaiing van elk deel veranderen (zoals je ze op tafel legt), de vorm is die van Pro.
Schrijft <soort>.png en <soort>.json (met per deel het vak in beeld, voor de namen in de opmaak). Render, geen foto.
"""
import glob
import json
import math
import os
import sys

import bpy
from mathutils import Matrix, Vector

argv = sys.argv[sys.argv.index("--") + 1:]
ZIP, BLEND, UIT, FIT = argv[0], argv[1], argv[2], argv[3]
SAMPLES = argv[4] if len(argv) > 4 else "64"
SCHAAL = argv[5] if len(argv) > 5 else "100"
SOORT = os.environ.get("KD_ALLEEN", "kit")
HIER = os.path.dirname(os.path.abspath(__file__))
ONTW = os.path.abspath(os.path.join(HIER, "..", ".."))
os.makedirs(UIT, exist_ok=True)

# kit_render.py van #944 tot en met de kleur, met deze argumenten (zelfde M, objs, bron, meting, goud)
KR = os.path.join(ONTW, "avatar-kit-dienst", "bron", "kit_render.py")
_src = open(KR, encoding="utf-8").read()
_src = _src[:_src.index("# ------------------------------------------------------------------ pose met de schuif")]
_oud = sys.argv
sys.argv = ["x", "--", ZIP, BLEND, UIT, SAMPLES, SCHAAL]
exec(compile(_src, KR, "exec"), globals())  # noqa: S102 (eigen code uit de repo)
sys.argv = _oud

inst = bpy.context.scene.click_joints
try:
    bpy.context.window_manager.cj_scharnier_boog = False
    inst.toon_bereik = False
except Exception:  # noqa: BLE001
    pass
inst.uit_elkaar = False
M["U"]().zet_alle(bpy.context.scene)
bpy.context.view_layer.update()
sc = bpy.context.scene


def wereld_kopie(o, naam):
    """Losse kopie zonder ouder en zonder delta's, met de vorm in wereldmaat (de echte plek van het deel)."""
    c = o.copy()
    c.data = o.data.copy()
    for k in list(c.keys()):
        del c[k]
    sc.collection.objects.link(c)
    mw = o.matrix_world.copy()
    c.parent = None
    c.delta_location = (0, 0, 0)
    c.delta_rotation_euler = (0, 0, 0)
    c.delta_rotation_quaternion = (1, 0, 0, 0)
    c.delta_scale = (1, 1, 1)
    c.data.transform(mw)
    c.matrix_world = Matrix.Identity(4)
    c.name = naam
    return c


def doos(lijst):
    bpy.context.view_layer.update()
    pts = [o.matrix_world @ Vector(c) for o in lijst for c in o.bound_box]
    return (Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts))),
            Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts))))


def zet(o, plek_min):
    """Schuif het object zodat de linkeronderhoek (min x, min y) op plek_min ligt en het op de vloer (z=0) rust."""
    lo, _hi = doos([o])
    o.matrix_world = Matrix.Translation(Vector((plek_min.x - lo.x, plek_min.y - lo.y, -lo.z))) @ o.matrix_world


meting["soort"] = SOORT
for o in sc.objects:
    if o.type == "MESH":
        o.hide_render = True

if SOORT == "avatar":
    # ------------------------------------------------------------------ de avatar zoals hij binnenkomt
    bron.hide_set(False)
    bron.hide_viewport = False
    bron.hide_render = False
    for i, m in enumerate(bron.data.materials):   # zelfde omzetting als kit_render.py: textuur op een gewoon materiaal
        img = None
        if m and m.use_nodes:
            img = next((n.image for n in m.node_tree.nodes if n.type == "TEX_IMAGE" and n.image), None)
        r = beeld_van(m)
        nm = bpy.data.materials.new("av_" + (m.name if m else str(i)))
        nm.use_nodes = True
        t = nm.node_tree
        pb = next(n for n in t.nodes if n.type == "BSDF_PRINCIPLED")
        pb.inputs["Roughness"].default_value = 0.6
        if img is not None:
            tx = t.nodes.new("ShaderNodeTexImage")
            tx.image = img
            t.links.new(tx.outputs["Color"], pb.inputs["Base Color"])
            t.links.new(tx.outputs["Alpha"], pb.inputs["Alpha"])
        elif r is not None:
            pb.inputs["Base Color"].default_value = r[1]
        bron.data.materials[i] = nm
    alle = [bron]
    M["studio"](M["laagste"](alle))
    hoek, hv = float(os.environ.get("KD_HOEK", "200")), float(os.environ.get("KD_HV", "6"))
    bx, by = int(os.environ.get("KD_BX", "900")), int(os.environ.get("KD_BY", "1400"))
else:
    # ------------------------------------------------------------------ de kit plat op tafel
    delen = {}
    for o in objs:
        kort = o.name.split(".")[0].replace("Body_", "").replace("Body ", "").replace(" ", "_")
        delen[kort] = wereld_kopie(o, "kd_" + kort)
    meting["namen"] = sorted(delen)
    log("delen", meting["namen"])
    # ruggelings neerleggen: de avatar kijkt naar +Y (de camera van #944 staat op 205 graden). Rx(+90) legt de voorkant
    # naar boven (+Z) en het hoofd naar -Y; Rz(180) draait het hoofd naar +Y, van de camera (op -Y) af.
    R = Matrix.Rotation(math.radians(180), 4, "Z") @ Matrix.Rotation(math.radians(90), 4, "X")
    for c in delen.values():
        c.data.transform(R)
        c.data.update()
    GAP = float(os.environ.get("KD_GAP", "14"))

    def g(*namen):
        return [delen[n] for n in namen if n in delen]

    # drie kolommen: kop en romp | armen (liggend, onder elkaar) | benen (staand in beeld, naast elkaar)
    x = 0.0
    kol = []
    # kolom 1: hoofd boven, romp eronder
    y = 0.0
    k1 = g("torso", "head")
    for o in k1:
        zet(o, Vector((x, y, 0)))
        lo, hi = doos([o])
        y = hi.y + GAP * 2.4
    lo, hi = doos(k1)
    x = hi.x + GAP * 1.6
    # kolom 3 eerst bepalen? nee: kolom 2 armen
    y = 0.0
    k2 = g("left_forearm", "left_upper_arm", "right_forearm", "right_upper_arm")
    for o in k2:
        zet(o, Vector((x, y, 0)))
        lo, hi = doos([o])
        y = hi.y + GAP * 2.4
    lo2, hi2 = doos(k2)
    x = hi2.x + GAP * 1.6
    k3 = g("right_thigh", "right_shin", "left_shin", "left_thigh")
    for o in k3:
        zet(o, Vector((x, 0, 0)))
        lo, hi = doos([o])
        x = hi.x + GAP * 2.2
    # armen en kop-romp verticaal midden op de hoogte van de benen
    lo3, hi3 = doos(k3)
    for grp in (k1, k2):
        lo_, hi_ = doos(grp)
        dy = (lo3.y + hi3.y) / 2 - (lo_.y + hi_.y) / 2
        for o in grp:
            o.matrix_world = Matrix.Translation(Vector((0, dy, 0))) @ o.matrix_world
    kit_delen = k1 + k2 + k3

    # Fit test: de echte STL's uit release printkit-d-30cm, in twee rijen onder de kit
    fit = []
    for p in sorted(glob.glob(os.path.join(FIT, "*.stl"))):
        bpy.ops.wm.stl_import(filepath=p)
        o = bpy.context.selected_objects[0]
        o.name = "fit_" + os.path.basename(p)[:-4]
        fit.append(o)
    meting["fit_test"] = len(fit)
    grijs = bpy.data.materials.new("kd_fit")
    grijs.use_nodes = True
    fb = next(n for n in grijs.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    fb.inputs["Base Color"].default_value = (0.62, 0.6, 0.66, 1)
    fb.inputs["Roughness"].default_value = 0.5
    for o in fit:
        o.data.materials.clear()
        o.data.materials.append(goud if os.environ.get("KD_FIT_GOUD") else grijs)
    if fit:
        lo_k, hi_k = doos(kit_delen)
        y = lo_k.y - GAP * 2.5
        x0 = lo_k.x
        rij_h = 0.0
        xx = x0
        per_rij = int(os.environ.get("KD_FIT_RIJ", "10"))
        for i, o in enumerate(fit):
            if i and i % per_rij == 0:
                y -= rij_h + GAP * 0.6
                xx, rij_h = x0, 0.0
            lo, hi = doos([o])
            zet(o, Vector((xx, y - (hi.y - lo.y), 0)))
            xx += (hi.x - lo.x) + GAP * 0.6
            rij_h = max(rij_h, hi.y - lo.y)
        # elke rij apart in het midden onder de kit
        for r0 in range(0, len(fit), per_rij):
            rij = fit[r0:r0 + per_rij]
            lof, hif = doos(rij)
            dx = (lo_k.x + hi_k.x) / 2 - (lof.x + hif.x) / 2
            for o in rij:
                o.matrix_world = Matrix.Translation(Vector((dx, 0, 0))) @ o.matrix_world
    alle = kit_delen + fit
    for o in alle:
        o.hide_render = False
    M["studio"](0.0)
    hoek, hv = float(os.environ.get("KD_HOEK", "0")), float(os.environ.get("KD_HV", "62"))
    bx, by = int(os.environ.get("KD_BX", "1400")), int(os.environ.get("KD_BY", "1200"))

for o in sc.objects:
    if o.name.startswith("studio_wand"):
        o.visible_camera = False
M["render_instellingen"](bx, by)
sc.render.film_transparent = True
sc.render.image_settings.color_mode = "RGBA"
M["kader"](alle, hoek, hv, (0.03, 0.97), 0.47, lens=float(os.environ.get("KD_LENS", "70")), ymid=0.5)

from bpy_extras.object_utils import world_to_camera_view  # noqa: E402


def vak(lijst):
    pts = [world_to_camera_view(sc, sc.camera, o.matrix_world @ Vector(c)) for o in lijst for c in o.bound_box]
    return [round(min(p.x for p in pts), 4), round(1 - max(p.y for p in pts), 4),
            round(max(p.x for p in pts), 4), round(1 - min(p.y for p in pts), 4)]


meting["vak"] = vak(alle)
if SOORT == "kit":
    meting["vak_deel"] = {k: vak([o]) for k, o in delen.items()}
    meting["vak_fit"] = vak(fit) if fit else None
sc.render.filepath = os.path.join(UIT, f"{SOORT}.png")
bpy.ops.render.render(write_still=True)
json.dump(meting, open(os.path.join(UIT, f"{SOORT}.json"), "w"), indent=1, ensure_ascii=False, default=str)
log("KLAAR", sc.render.filepath)
