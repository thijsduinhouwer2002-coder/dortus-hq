"""Heldenfilm Click Joints Pro, bovenaan de winkelpagina (29 nov 2026, hoofdchat, issue #418).

Thijs 29 nov 11:21: "dat filmpje moet echt top top kwaliteit zijn". Zelfde robot, studio en goud als het GESLAAGDE
hoofdbeeld (ontwerp/pro-hoofdbeeld-robot). De gewrichten maakt de echte knop Figure from rig van Click Joints Pro;
niets is nagetekend. Deze fase zet alles klaar en schrijft elke beweging als keyframe in film.blend; renderen kan
daarna in stukken (ook verspreid over meerdere machines), zonder add-on.

    blender -b --factory-startup --python film.py -- <pro-zip> <uitmap> [samples]
    blender -b <uitmap>/film.blend -o /pad/f_#### -F PNG -s 0 -e 334 -a

Tijdlijn (30 beelden per seconde, beeld 0 tot 334 gerenderd; 335 tot 389 is de eindkaart in tekst_film.py):
  0-67    heldenpose, heel, gewrichten antraciet, camera draait langzaam      "Your rigged figure."
  68      klik op Figure from rig: de gewrichten lichten goud op, daarna uit elkaar   "One click."
  74-184  uit elkaar (uit 0 -> 24 mm), camera draait om het figuur heen        "9 joints."
  185-269 weer in elkaar, camera schuin opzij, been naar voren en de knie tot zijn eindstop
  270-334 terug naar de heldenpose van het hoofdbeeld                          "Rig in. Joints out."
"""
import json
import math
import os
import sys

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Matrix, Vector

HIER = os.path.dirname(os.path.abspath(__file__))
HB = os.path.abspath(os.path.join(HIER, "..", "..", "pro-hoofdbeeld-robot", "bron", "hoofdbeeld.py"))
args = sys.argv[sys.argv.index("--") + 1:]
UIT = args[1]
SAMPLES = int(args[2]) if len(args) > 2 else 48

# instellingen van het GESLAAGDE heldenbeeld (LEESMIJ hoofdbeeld-robot), maar op 1920x1080
for k, v in {"HB_W": "1920", "HB_H": "1080", "HB_UIT": "0", "HB_LICHT": "2.6", "HB_VUL": "0.80",
             "HB_DRAAI": "-22", "HB_KANTEL": "7", "HB_SHIFT": "-0.2"}.items():
    os.environ.setdefault(k, v)

# hoofdbeeld.py roept onderaan main() aan; hier alleen de functies (figuur, studio, goud), zonder die laatste regel
_bron = open(HB).read()
_bron = _bron[:_bron.rstrip().rfind("main()")]
G = {"__file__": HB, "__name__": "hoofdbeeld_film"}
exec(compile(_bron, HB, "exec"), G)
R, S, meting = G["R"], G["S"], G["meting"]

FPS = 30
EIND = 334            # laatste gerenderde beeld
UIT_MM = float(os.environ.get("FILM_UIT", "24"))
KNIE = os.environ.get("FILM_KNIE", "Left knee")


def log(*a):
    print("[film]", *a, flush=True)


def glad(t):   # ease in-out (cubisch)
    t = min(1.0, max(0.0, t))
    return 4 * t ** 3 if t < 0.5 else 1 - (-2 * t + 2) ** 3 / 2


def uit_glad(t):   # ease out
    t = min(1.0, max(0.0, t))
    return 1 - (1 - t) ** 3


def stuk(f, a, b, fn=glad):
    return fn((f - a) / float(b - a))


def lerp(a, b, t):
    return a + (b - a) * t


def meng(pa, pb, t):
    """Pose tussen pa en pb. Scharnier: getal. Kogel: lijst (as, graden); per as gemengd."""
    uit = {}
    for n in set(pa) | set(pb):
        a, b = pa.get(n), pb.get(n)
        if isinstance(a, (int, float)) or isinstance(b, (int, float)):
            uit[n] = lerp(float(a or 0), float(b or 0), t)
            continue
        da = {tuple(x): g for x, g in (a or [])}
        db = {tuple(x): g for x, g in (b or [])}
        assen = list(dict.fromkeys(list(da) + list(db)))
        uit[n] = [(x, lerp(da.get(x, 0.0), db.get(x, 0.0), t)) for x in assen]
    return uit


HELD = R.HELD
HEUP = KNIE.replace("knee", "hip")
# been naar voren (kogel van de heup, binnen zijn bereik) en de knie verder dan de stop gevraagd: de add-on houdt hem op
# zijn eindstop, zo zie je de stop echt
KNIE_POSE = dict(HELD, **{KNIE: 150.0, HEUP: [((0, 1, 0), -9.0), ((1, 0, 0), -20.0)]})


def staat(f):
    """(pose, uit_mm, goud 0..1, gloed) voor beeld f. Klik op beeld 68: goud, en meteen uit elkaar."""
    goud = stuk(f, 68, 78)
    gloed = math.sin(math.pi * stuk(f, 68, 96, lambda t: t)) if 68 <= f <= 96 else 0.0
    if f < 74:
        return HELD, 0.0, goud, gloed
    if f < 185:
        return HELD, UIT_MM * stuk(f, 74, 112), goud, gloed
    if f < 270:
        u = UIT_MM * (1 - stuk(f, 185, 212))
        k = stuk(f, 205, 245)
        return meng(HELD, KNIE_POSE, k), u, goud, gloed
    return meng(KNIE_POSE, HELD, stuk(f, 270, 305)), 0.0, goud, gloed


def camera_staat(f):
    """(draai, kantel, afstand x, doelhoogte als deel van h, shift_x)."""
    if f < 74:
        return lerp(-32, -22, f / 74.0), 7, lerp(1.04, 1.0, f / 74.0), 0.5, -0.2
    if f < 185:
        t, u = stuk(f, 74, 185), stuk(f, 74, 112)
        return lerp(-22, 30, t), lerp(7, 10, t), lerp(1.0, 1.24, u), lerp(0.5, 0.6, u), -0.2
    if f < 270:
        t = stuk(f, 185, 235)
        return lerp(30, 58, t), lerp(10, 6, t), lerp(1.24, 0.88, t), lerp(0.6, 0.44, t), lerp(-0.2, -0.15, t)
    t = stuk(f, 270, 322)
    return lerp(58, -22, t), lerp(6, 7, t), lerp(0.88, 1.0, t), lerp(0.44, 0.5, t), lerp(-0.15, -0.2, t)


def main():
    naam, delen = G["figuur"]()
    R.kleur_herstel(delen)
    S.plastic(delen, gewricht="contrast", gewricht_kleur=R.GEWRICHT)
    G["goud_gewrichten"](delen)
    buig = G["buig"]
    scharnier = lambda n, g: buig(n, g)  # noqa: E731
    meting["pose_held"] = R.poseer(delen, HELD, uit=0.0, scharnier=scharnier)
    bpy.context.view_layer.update()
    for o in bpy.context.scene.objects:   # alleen de delen van de add-on in beeld
        if o.type in ("MESH", "CURVE", "FONT", "EMPTY") and o not in delen:
            o.hide_render = True
            o.hide_set(True)
    cam = G["scene"](delen)
    for n in ("hb_wand", "hb_vloer"):   # de camera draait tot 58 graden opzij: wand en vloer groter, geen rand in beeld
        bpy.data.objects[n].scale = (4, 4, 4)
    bpy.context.view_layer.update()
    lo, hi = (Vector(v) for v in meting["kader"])
    mid, h = (lo + hi) / 2, hi.z - lo.z
    afst0 = (cam.location - mid).length
    a, _b = G["paar"](KNIE)
    meting["knie"] = {"naam": KNIE, "stop": float(a.get("cj_bereik_graden", 0) or 0) if a else None}
    log("gewrichten", len(meting.get("gewrichten", [])), "knie", meting["knie"])

    sc = bpy.context.scene
    sc.frame_start, sc.frame_end = 0, EIND
    sc.render.fps = FPS
    sc.cycles.samples = SAMPLES
    sc.cycles.adaptive_threshold = 0.02
    sc.cycles.seed = 7
    sc.cycles.use_animated_seed = False
    sc.cycles.denoiser = "OPENIMAGEDENOISE"
    sc.render.use_motion_blur = True
    sc.render.motion_blur_shutter = 0.45
    sc.render.resolution_percentage = 100

    # goud: van antraciet (zoals de buizen) naar goud, met een korte gloed bij de klik
    gm = bpy.data.materials["hb_goud"]
    bsdf = next(n for n in gm.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    goud_kl = tuple(bsdf.inputs["Base Color"].default_value)
    grijs = tuple(S.srgb(R.GEWRICHT))
    metaal = bsdf.inputs["Metallic"].default_value
    bsdf.inputs["Emission Color"].default_value = goud_kl

    gl = bpy.data.objects["hb_gloed"]
    knie_plek = G["AS_PLEK"].get(KNIE)
    knie_scherm = {}
    # rechtervoet blijft op de vloer (poseer zet het laagste punt op 0; als de teen van het gebogen been even lager
    # komt dan de voet, sprong het hele figuur een beeld omhoog: ronde 1, beeld 206, 211 en 291)
    import numpy as np
    voet = R._deel_b("Right knee")
    co = np.empty(len(voet.data.vertices) * 3)
    voet.data.vertices.foreach_get("co", co)
    co = co.reshape(-1, 3)
    kop = R._deel_b("Neck")
    kop_scherm = {}
    for o in delen:
        o.rotation_mode = "QUATERNION"
    vorige = {}
    knie_graden = []
    for f in range(0, EIND + 1):
        pose, uit, goud, gloed = staat(f)
        gebruikt = R.poseer(delen, pose, uit=uit, scharnier=scharnier)
        M = np.array(voet.matrix_world)
        rz = float((co @ M[2, :3]).min() + M[2, 3])
        if abs(rz) > 1e-6:
            for o in delen:
                o.matrix_world = Matrix.Translation((0, 0, -rz)) @ o.matrix_world
            bpy.context.view_layer.update()
        if f in (100, 250, 269):   # 250 en 269: knie op de stop
            knie_graden.append((f, gebruikt.get(KNIE)))
        for o in delen:
            q = o.matrix_world.to_quaternion()
            if o.name in vorige and q.dot(vorige[o.name]) < 0:
                q.negate()
            vorige[o.name] = q.copy()
            o.location = o.matrix_world.to_translation()
            o.rotation_quaternion = q
            o.keyframe_insert("location", frame=f)
            o.keyframe_insert("rotation_quaternion", frame=f)
        draai, kantel, af, dz, shift = camera_staat(f)
        dr, ka = math.radians(draai), math.radians(kantel)
        doel = Vector((mid.x, mid.y, lo.z + dz * h))
        richting = Vector((math.sin(dr) * math.cos(ka), -math.cos(dr) * math.cos(ka), math.sin(ka)))
        cam.location = doel + richting * afst0 * af
        cam.rotation_euler = (doel - cam.location).to_track_quat("-Z", "Y").to_euler()
        cam.data.shift_x = shift
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_euler", frame=f)
        cam.data.keyframe_insert("shift_x", frame=f)
        bpy.context.view_layer.update()
        straal = (mid - cam.location).normalized()   # gloed op de wand steeds recht achter het figuur
        raak = cam.location + straal * ((1250 - cam.location.y) / straal.y)
        gl.location = (raak.x, 1250, mid.z + 0.35 * h)
        gl.keyframe_insert("location", frame=f)
        p = world_to_camera_view(sc, cam, kop.matrix_world.to_translation())
        kop_scherm[f] = [round(p.x * 1920, 2), round((1 - p.y) * 1080, 2)]
        if knie_plek and 200 <= f <= 270:   # waar de knie in beeld staat, voor het label in tekst_film.py
            drager = bpy.data.objects[knie_plek[0]]
            p = world_to_camera_view(sc, cam, drager.matrix_world @ knie_plek[1])
            knie_scherm[f] = [round(p.x * sc.render.resolution_x, 1), round((1 - p.y) * sc.render.resolution_y, 1)]
        bsdf.inputs["Base Color"].default_value = tuple(lerp(grijs[i], goud_kl[i], goud) for i in range(4))
        bsdf.inputs["Metallic"].default_value = metaal * goud
        bsdf.inputs["Emission Strength"].default_value = 3.0 * gloed
        for k in ("Base Color", "Metallic", "Emission Strength"):
            bsdf.inputs[k].keyframe_insert("default_value", frame=f)
        if f % 50 == 0:
            log("beeld", f)
    meting["knie_graden"] = knie_graden
    meting["knie_scherm"] = knie_scherm
    meting["kop_scherm"] = kop_scherm
    sc.frame_set(0)
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGB"
    sc.render.filepath = "//frames/f_"
    meting["fps"], meting["eind"], meting["uit_film_mm"] = FPS, EIND, UIT_MM
    json.dump(meting, open(os.path.join(UIT, "film.json"), "w"), indent=1, ensure_ascii=False, default=str)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(UIT, "film.blend"))
    log("klaar", os.path.join(UIT, "film.blend"))


main()
