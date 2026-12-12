"""Sneeuwbal (12 dec 2026): "jouw personage als figuur". Een model van een klant in, één deelbaar beeld uit.

Gebruik (via figuur_beeld.sh): blender -b --factory-startup --python figuur_beeld.py -- <pro.zip> <model> <uitmap> [hoogte_mm]
Model: .vrm (VRoid), .fbx (Mixamo en andere), .glb/.gltf of .blend, met een armature.
Stappen: dezelfde als levering/pro_demo.py (importeren, meshes van de rig samen, schalen, Make watertight, Figure from
rig), daarna een poseerbeeld: ellebogen en knieën half gebogen binnen hun gemeten bereik, het hoofd iets gedraaid binnen
het bereik van de nekkogel, elk deel in een eigen kleur, zodat je ziet waar de gewrichten zitten.
Schrijft in <uitmap>:
- figuur-1080x1350.png: het beeld om te delen, met "Render" in beeld en klein "Made with Click Joints Pro";
- figuur-draai.mp4: een korte draaiclip (4 s) van dezelfde pose, met dezelfde tekst;
- overgeslagen.txt en uitslag.json: welke gewrichten geplaatst en welke overgeslagen, met de reden van Pro;
- figuur.blend.
Geen klantbestanden in de repo: <uitmap> staat in dortus-uitgaven/klanten/<voornaam>/.
Eerlijk: het beeld is een render van de delen die Pro maakte, geen foto van een print.
"""
import math
import os
import sys

import bpy
from mathutils import Matrix, Vector

HIER = os.path.dirname(os.path.abspath(__file__))
_DEMO = os.path.join(HIER, "..", "levering", "pro_demo.py")
D = {"__name__": "pro_demo", "__file__": _DEMO}
exec(compile(open(_DEMO, encoding="utf-8").read().replace("\nmain()\n", "\n"), _DEMO, "exec"), D)
UITSLAG, log = D["UITSLAG"], D["log"]
sys.path.insert(0, HIER)
import kleding  # noqa: E402
import kleur_over  # noqa: E402

BREED, HOOG = 1080, 1350
ACHTERGROND = (0.95, 0.94, 0.92)
INKT = (0.12, 0.12, 0.14, 1)
HOOFD_DRAAI = 15.0   # graden; nooit meer dan het gemeten bereik van de nek min 3
ELLEBOOG = 70.0      # graden; nooit meer dan de helft van het gemeten bereik van het scharnier
SCHOUDER_MARGE = 3.0  # graden onder het gemeten bereik van de schouderkogel blijven
VLOER_HELDER = 6.5   # gemeten 12 dec: een witte vloer komt in studiolicht en deze hoek als ±0,13 lineair in beeld
MIN_GEWRICHTEN = 6   # minder geplaatst: geen deelbeeld, alleen het eerlijke lijstje (keuring 12 dec, moet 3)

KETEN = {"upper arm": ("upper arm", "forearm", "hand"), "forearm": ("forearm", "hand"),
         "thigh": ("thigh", "shin", "foot"), "shin": ("shin", "foot"), "head": ("head",)}


def _lid(o):
    return str(o.get("cj_lid", ""))


def _keten(delen, lid):
    """Het deel met dit lid plus alles wat eraan vastzit naar buiten toe (zelfde kant), op naam van het lid."""
    kant, _, soort = lid.partition(" ") if lid.startswith(("left ", "right ")) else ("", "", lid)
    verder = KETEN.get(soort, (soort,))
    return [o for o in delen if _lid(o) in {(kant + " " + x).strip() for x in verder}]


def _draai(delen, c, as_, graden):
    m = Matrix.Translation(c) @ Matrix.Rotation(math.radians(graden), 4, as_.normalized()) @ Matrix.Translation(-c)
    for o in delen:
        o.matrix_world = m @ o.matrix_world


def poseer(delen):
    """Een staande pose, alleen in beeld en altijd binnen het gemeten bereik van elk gewricht: ellebogen naar voren
    gebogen, armen omlaag zover de schouderkogel toelaat, hoofd iets gedraaid. Benen recht, voeten op de vloer.
    Volgorde van buiten naar binnen, zodat elk gewricht nog op zijn eigen plek staat als het draait.
    Geeft per gewricht de hoek in graden (voor uitslag.json)."""
    uit = {}
    for o in delen:  # ellebogen: om de as van het scharnier, de kant op die Pro als "naar voren" meet
        if o.get("cj_soort") == "SCHARNIER" and o.get("cj_deel") == "B" and _lid(o).endswith("forearm") \
                and "cj_scharnier_punt" in o and "cj_buigkant" in o:
            g = min(ELLEBOOG, 0.5 * float(o.get("cj_bereik_graden") or 0))
            if g > 0:
                _draai(_keten(delen, _lid(o)), Vector(o["cj_scharnier_punt"]),
                       Vector(o["cj_as"]).cross(Vector(o["cj_buigkant"])), g)
                uit[_lid(o)] = round(g, 1)
    for o in delen:  # schouders: de arm naar beneden, hooguit het gemeten bereik min de marge
        if o.get("cj_soort") == "KOGEL" and o.get("cj_deel") == "B" and _lid(o).endswith("upper arm") and "cj_centrum" in o:
            arm = _keten(delen, _lid(o))
            c = Vector(o["cj_centrum"])
            ws = [d.matrix_world @ Vector(h) for d in arm for h in d.bound_box]
            richting = (sum(ws, Vector()) / len(ws) - c)
            omlaag = Vector((0, 0, -1))
            as_ = richting.cross(omlaag)
            g = min(float(o.get("cj_grens_graden") or 0) - SCHOUDER_MARGE, math.degrees(richting.angle(omlaag, 0)))
            if g > 0 and as_.length > 1e-9:
                _draai(arm, c, as_, g)
                uit[_lid(o)] = round(g, 1)
    for o in delen:  # hoofd: om de as van de nekkogel
        if o.get("cj_soort") == "KOGEL" and o.get("cj_deel") == "B" and _lid(o) == "head" and "cj_centrum" in o and "cj_as" in o:
            g = min(HOOFD_DRAAI, float(o.get("cj_grens_graden") or 0) - 3)
            if g > 0:
                _draai([o], Vector(o["cj_centrum"]), Vector(o["cj_as"]), g)
                uit["head"] = round(g, 1)
    bpy.context.view_layer.update()
    return uit


def _breedte(cam):
    """Breedte van het beeld in scène-eenheden. Blender legt ortho_scale op de langste zijde, hier de hoogte."""
    return cam.data.ortho_scale * min(BREED, HOOG) / max(BREED, HOOG)


def tekst(cam, inhoud, x, y, maat, kleur):
    """Tekst vast voor de orthografische camera; x, y en maat in delen van de beeldbreedte vanaf het midden."""
    cu = bpy.data.curves.new("cj_tekst", "FONT")
    cu.body = inhoud
    cu.size = maat * _breedte(cam)
    cu.align_x, cu.align_y = "LEFT", "CENTER"
    ob = bpy.data.objects.new("cj_tekst", cu)
    bpy.context.scene.collection.objects.link(ob)
    ob.parent = cam
    ob.location = (x * _breedte(cam), y * _breedte(cam), -5 * cam.data.clip_start)
    return kleur_over.effen(ob, kleur)


def label(cam, inhoud, x, y, maat, voor, achter):
    """Tekst met een vlakje erachter (het "Render"-label)."""
    t = tekst(cam, inhoud, x, y, maat, voor)
    bpy.context.view_layer.update()  # dimensions van het tekstmesh
    w = t.dimensions.x
    h = maat * _breedte(cam)
    me = bpy.data.meshes.new("cj_label")
    p = 0.35 * h
    me.from_pydata([(-p, -0.75 * h, 0), (w + p, -0.75 * h, 0), (w + p, 0.75 * h, 0), (-p, 0.75 * h, 0)], [], [(0, 1, 2, 3)])
    vlak = bpy.data.objects.new("cj_label", me)
    bpy.context.scene.collection.objects.link(vlak)
    vlak.parent = cam
    vlak.location = (t.location.x, t.location.y - 0.05 * h, t.location.z - 0.1 * cam.data.clip_start)
    kleur_over.effen(vlak, achter)
    return t, vlak


def opstelling(delen, rig, gekleurd):
    """Camera, licht en tekst voor 1080 x 1350. Geeft de camera en het middelpunt van de figuur."""
    sc = bpy.context.scene
    v = D["kijkrichting"](rig)
    richting = Vector((0.7, -v.y, -0.15)).normalized()  # ±35 graden van voren, iets van boven: zo zie je de gebogen elleboog
    ws = [o.matrix_world @ Vector(c) for o in delen for c in o.bound_box]
    lo = Vector([min(p[i] for p in ws) for i in range(3)])
    hi = Vector([max(p[i] for p in ws) for i in range(3)])
    grootte = max(hi - lo)
    midden = (lo + hi) / 2
    vloer = bpy.data.objects.new("cj_vloer", bpy.data.meshes.new("cj_vloer"))
    r = grootte * 8
    vloer.data.from_pydata([(-r, -r, 0), (r, -r, 0), (r, r, 0), (-r, r, 0)], [], [(0, 1, 2, 3)])
    sc.collection.objects.link(vloer)
    vloer.location = (midden.x, midden.y, lo.z)
    # vlak licht toont de eigen kleuren zoals in VRoid (toon); een model zonder textuur heeft studiolicht nodig voor de vorm.
    # Het studiolicht maakt een vlakke vloer donker, dat halen we op met VLOER_HELDER.
    licht = os.environ.get("CJ_LICHT") or ("FLAT" if gekleurd else "STUDIO")
    kleur_over.effen(vloer, ACHTERGROND, 1.0 if licht == "FLAT" else VLOER_HELDER)  # het studiolicht maakt een vlakke vloer donker: dat ophalen
    sc.render.engine = "BLENDER_WORKBENCH"
    sc.render.resolution_x, sc.render.resolution_y = BREED, HOOG
    sc.render.film_transparent = False
    sh = sc.display.shading
    # kleuren van het personage (kleur_over, "cj_kleur"); elk deel krijgt een donkere omtrek, zo zie je de gewrichten
    sh.light, sh.color_type, sh.show_cavity, sh.show_shadows = licht, "VERTEX", True, licht != "FLAT"
    sh.shadow_intensity = 0.35
    sc.display.light_direction = (-0.35, -0.45, 0.82)
    sh.show_object_outline, sh.object_outline_color = True, (0.06, 0.06, 0.08)
    # alleen de holtes donkerder; lichte randen geven strepen op het voxelraster van Make watertight
    sh.cavity_type, sh.cavity_ridge_factor, sh.cavity_valley_factor = "WORLD", 0.0, 1.0
    w = sc.world or bpy.data.worlds.new("w")
    sc.world = w
    w.color = ACHTERGROND
    sh.background_type = "WORLD"
    sc.view_settings.view_transform = "Standard"
    cam = bpy.data.objects.new("cj_sneeuwbal_cam", bpy.data.cameras.new("cj_sneeuwbal_cam"))
    sc.collection.objects.link(cam)
    sc.camera = cam
    cam.data.type = "ORTHO"
    hoog, breed = (hi - lo).z, max((hi - lo).x, (hi - lo).y)
    # ortho_scale is de hoogte van het beeld (de langste zijde); figuur ±78% van de hoogte, armen passen in de breedte
    cam.data.ortho_scale = max(hoog * 1.28, breed * 1.18 * HOOG / BREED)
    cam.data.clip_start, cam.data.clip_end = grootte * 0.01, grootte * 40
    cam.data.shift_y = -0.03
    cam.location = midden - richting * grootte * 6
    cam.rotation_euler = richting.to_track_quat("-Z", "Y").to_euler()
    for o in sc.objects:
        if o.type == "MESH" and o.parent is not cam:
            o.hide_render = o not in delen and o is not vloer
    boven = 0.5 * HOOG / BREED
    label(cam, "Render", -0.44, boven - 0.085, 0.032, (1, 1, 1, 1), INKT)
    tekst(cam, "Made with Click Joints Pro  \u00b7  dortus.com/click-joints", -0.44, -boven + 0.045, 0.026,
          (0.32, 0.32, 0.35, 1))
    return cam, midden


def beeld(pad):
    sc = bpy.context.scene
    if hasattr(sc.render.image_settings, "media_type"):
        sc.render.image_settings.media_type = "IMAGE"
    sc.render.image_settings.file_format = "PNG"
    sc.render.filepath = pad
    bpy.ops.render.render(write_still=True)
    log(f"beeld {os.path.basename(pad)}")


def clip(cam, midden, pad, seconden=4, fps=24):
    """Draaiclip: de camera draait één keer om de figuur (om de verticale as door het midden). De tekst hangt aan de
    camera en staat dus stil in beeld. Per beeld een sleutel, zodat er niets tussen de sleutels kan afwijken."""
    sc = bpy.context.scene
    n = seconden * fps
    sc.frame_start, sc.frame_end, sc.render.fps = 1, n, fps
    begin = cam.matrix_world.copy()
    for f in range(1, n + 1):
        rot = Matrix.Translation(midden) @ Matrix.Rotation(2 * math.pi * (f - 1) / n, 4, "Z") @ Matrix.Translation(-midden)
        cam.matrix_world = rot @ begin
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_euler", frame=f)
    cam.matrix_world = begin
    if hasattr(sc.render.image_settings, "media_type"):
        sc.render.image_settings.media_type = "VIDEO"  # Blender 5: video staat los van de beeldformaten
    sc.render.image_settings.file_format = "FFMPEG"
    sc.render.ffmpeg.format, sc.render.ffmpeg.codec = "MPEG4", "H264"
    sc.render.ffmpeg.constant_rate_factor = "HIGH"
    sc.render.filepath = pad
    bpy.ops.render.render(animation=True)
    log(f"clip {os.path.basename(pad)} ({n} beelden)")


def overgeslagen_txt(pad):
    r = [f"Placed ({len(UITSLAG['gewrichten'])}):"] + [f"- {x}" for x in UITSLAG["gewrichten"]]
    r += ["", f"Skipped, with the reason Click Joints Pro gives ({len(UITSLAG['overgeslagen'])}):"]
    r += [f"- {x}" for x in UITSLAG["overgeslagen"]] or ["- none"]
    if UITSLAG["los"]:
        r += ["", "Parts with a loose piece inside (check before you send):"] + [f"- {x}" for x in UITSLAG["los"]]
    with open(pad, "w", encoding="utf-8") as f:
        f.write("\n".join(r) + "\n")


def pro_versie(zip_pad):
    import re
    import zipfile
    with zipfile.ZipFile(zip_pad) as z:
        naam = next(n for n in z.namelist() if n.endswith("blender_manifest.toml"))
        m = re.search(r'^version\s*=\s*"([^"]+)"', z.read(naam).decode("utf-8"), re.M)
    return m.group(1) if m else "?"


def _schrijf(uit):
    import json
    overgeslagen_txt(os.path.join(uit, "overgeslagen.txt"))
    with open(os.path.join(uit, "uitslag.json"), "w", encoding="utf-8") as f:
        json.dump(UITSLAG, f, indent=1, ensure_ascii=False)


def main():
    argv = sys.argv[sys.argv.index("--") + 1:]
    zip_pad, model, uit = argv[0], argv[1], argv[2]
    hoogte_mm = float(argv[3]) if len(argv) > 3 else 300.0
    os.makedirs(uit, exist_ok=True)
    bpy.ops.extensions.package_install_files(filepath=zip_pad, repo="user_default", enable_on_install=True)
    vorige = os.path.join(uit, "uitslag.json")
    if os.path.basename(model) == "figuur.blend" and os.path.exists(vorige):
        # alleen het beeld opnieuw, van een eerdere run (Figure from rig duurt minuten)
        import json
        bpy.ops.wm.open_mainfile(filepath=model)
        UITSLAG.update(json.load(open(vorige, encoding="utf-8")))
        UITSLAG["fouten"] = []  # alleen fouten van deze run (keuring 12 dec, A3)
        rig = next(o for o in bpy.context.scene.objects if o.type == "ARMATURE")
        delen = [o for o in bpy.context.scene.objects if o.get("cj_deel") and o.visible_get() and o.type == "MESH"]
    else:
        D["importeer"](model)
        rig, lijf = D["voorbereiden"](hoogte_mm)
        delen = D["figuur"](lijf)
        UITSLAG["model"] = os.path.basename(model)
    if len(delen) < 2:
        overgeslagen_txt(os.path.join(uit, "overgeslagen.txt"))
        log("MISLUKT: geen gewrichten, geen beeld")
        return
    if os.path.basename(model) != "figuur.blend":
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(uit, "figuur.blend"))
    UITSLAG["pro_versie"] = pro_versie(zip_pad)
    log(f"Click Joints Pro {UITSLAG['pro_versie']}")
    # kledingcontrole vóór de pose: de delen staan dan nog op de plek van het oude mesh
    bron_ob = kleur_over.zoek_bron(delen)
    weg = kleding.ontbrekend(bron_ob, delen, bpy.context.evaluated_depsgraph_get()) if bron_ob is not None else []
    UITSLAG["kleding_weg"] = weg
    UITSLAG["gekleurde_punten"] = kleur_over.kleur_delen(delen)
    log(f"kleur van het personage op {UITSLAG['gekleurde_punten']} punten")
    UITSLAG["pose_graden"] = poseer(delen)
    cam, midden = opstelling(delen, rig, UITSLAG["gekleurde_punten"] > 0)
    deelbaar = len(UITSLAG["gewrichten"]) >= MIN_GEWRICHTEN
    if not deelbaar:
        log(f"GEEN DEELBEELD: {len(UITSLAG['gewrichten'])} gewrichten geplaatst, minder dan {MIN_GEWRICHTEN}. "
            "Stuur alleen het eerlijke lijstje (overgeslagen.txt); het beeld is om zelf te kijken.")
    if weg:
        deelbaar = False
        log("GEEN DEELBEELD: kleding ontbreekt in de delen (ook in de STL's): "
            + ", ".join(f"{n} ({int(v * 100)}% weg)" for n, v, _s in weg)
            + ". Nooit sturen: het figuur is naakter dan de klant het maakte.")
    naam = "figuur-1080x1350.png" if deelbaar else "alleen-intern-niet-sturen.png"
    beeld(os.path.join(uit, naam))
    if not deelbaar:
        UITSLAG["deelbaar"] = False
        _schrijf(uit)
        return
    UITSLAG["deelbaar"] = True
    try:
        clip(cam, midden, os.path.join(uit, "figuur-draai.mp4"))
    except Exception as e:  # noqa: BLE001  de clip is een extra; het beeld staat er al
        log(f"clip mislukt: {e}")
        UITSLAG["fouten"].append(f"clip: {e}")
    _schrijf(uit)
    log(f"KLAAR: {len(UITSLAG['gewrichten'])} gewrichten, {len(UITSLAG['overgeslagen'])} overgeslagen"
        + "".join(f"\n  overgeslagen: {x}" for x in UITSLAG["overgeslagen"]))


main()
