"""Leverscript proef A (#932): VRoid-avatar (.vrm) in, printkit uit. Draait headless met Click Joints Pro.

Gebruik (via maak_kit.sh): blender -b --factory-startup --python maak_kit.py -- <pro.zip> <avatar.vrm> <hoogte_cm> <werkmap>
Schrijft in <werkmap>: parts/*.stl (mm), fit_test/*.stl, exploded.jpg (1600 px breed), README.txt en uitslag.json.
Werkwijze zoals de toets met haar (e2e/toetsen_vroid_haar.py): glTF-import met Bone Dir "Temperance", alle meshes
samen, schalen naar de hoogte, Make watertight, Figure from rig, export per deel, Fit test strip (ball en hinge)."""
import importlib
import json
import math
import os
import re
import sys
import time

import bpy
from mathutils import Vector

UITSLAG = {"gewrichten": [], "overgeslagen": None, "delen": 0, "open": [], "fouten": []}


def log(t):
    print(f"[cj-kit] {t}", flush=True)


def mod(naam):
    return importlib.import_module(f"bl_ext.user_default.click_joints.{naam}")


def kies(obs, actief=None):
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    for o in obs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = actief or (obs[0] if obs else None)


def avatar(vrm, hoogte_mm):
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    us = bpy.context.scene.unit_settings
    us.system, us.scale_length, us.length_unit = "METRIC", 0.001, "MILLIMETERS"
    bpy.ops.import_scene.gltf(filepath=vrm, bone_heuristic="TEMPERANCE")
    for o in list(bpy.context.scene.objects):
        if o.name.startswith("Icosphere"):  # hulpbol van de VRM-import, geen deel van de avatar
            bpy.data.objects.remove(o)
    rigs = [o for o in bpy.context.scene.objects if o.type == "ARMATURE"]
    if not rigs:
        raise RuntimeError("no armature in this file")
    rig = rigs[0]
    meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"]
    body = bpy.data.objects.get("Body") or max(meshes, key=lambda o: len(o.data.polygons))
    bpy.context.view_layer.update()
    # Hoogte gemeten op het lichaam (Body), zoals de toets met haar (9 van 9 op 300 mm). Met haar en al
    # gemeten zat het lichaam een paar mm lager en sloeg de nek over (GEZIEN AvatarSample_D, 5 dec).
    rig.scale = rig.scale * (hoogte_mm / body.dimensions.z)
    bpy.context.view_layer.update()
    kies(list(bpy.context.scene.objects), rig)
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    kies(meshes, body)
    bpy.ops.object.join()
    body = bpy.context.view_layer.objects.active
    bpy.ops.click_joints.maak_gesloten()
    body = bpy.context.view_layer.objects.active
    if not any(m.type == "ARMATURE" for m in body.modifiers):
        body.modifiers.new("Armature", "ARMATURE").object = rig
    inst = bpy.context.scene.click_joints
    inst.speling_mm, inst.as_bron, inst.uit_elkaar, inst.kogel_auto = 0.2, "CURSOR", False, True
    kies([body])
    log(f"avatar {body.name}: hoogte {body.dimensions.z:.1f} mm, {len(body.data.polygons)} vlakken na Make watertight")
    return body.name


def figuur(naam):
    try:
        r = bpy.ops.click_joints.figuur_uit_rig()
    except RuntimeError as e:
        r = f"error {str(e).strip()[:300]}"
        UITSLAG["fouten"].append(r)
    fig, ges = mod("betaald.figuur"), mod("gesloten")
    alle = fig.figuur_gewrichten(bpy.context.scene.objects, naam)
    delen = [o for o in bpy.context.scene.objects if o.get("cj_figuur") == naam and o.visible_get() and o.type == "MESH"]
    over = next((o.get("cj_rig_overgeslagen") for o in delen if o.get("cj_rig_overgeslagen")), None)
    UITSLAG["gewrichten"] = [fig.regel(x).replace(" · preset", "") for x in alle]
    # "place it by hand" is raad voor wie Blender heeft; de klant van de kit heeft dat niet
    UITSLAG["overgeslagen"] = re.sub(r",? place it by hand[^)]*", "", str(over)) if over else None
    # #953: een gelijmde heup is geen overgeslagen gewricht maar een eigen deel met een vlakke naad
    lijm = [x for x in (UITSLAG["overgeslagen"] or "").split("; ") if "glued seam" in x]
    UITSLAG["gelijmd"] = [x.split(" (")[0].strip() for x in lijm]
    rest = [x for x in (UITSLAG["overgeslagen"] or "").split("; ") if x.strip() and "glued seam" not in x]
    UITSLAG["overgeslagen"] = "; ".join(rest) or None
    rig = next((o for o in bpy.context.scene.objects if o.type == "ARMATURE"), None)
    samen = mod("betaald.heup_lijm").beide_dijen(bpy.context, rig, delen) if rig else None
    UITSLAG["dijen_samen"] = samen.name if samen else None  # Daan #942: twee leden in één deel nooit leveren
    UITSLAG["delen"] = len(delen)
    # #1073 (furry-avatar): wat niet beweegt zonder dat het "overgeslagen" is, in klantentaal in README.txt
    vast = []
    if rig and any("tail" in b.name.lower() for b in rig.data.bones):
        vast.append("The tail is part of the body: it doesn't move.")
    if rig and any(x.startswith(("Left knee", "Right knee")) and "0–60°" in x for x in UITSLAG["gewrichten"]):
        vast.append("The knees bend 0 to 60 degrees. The lower leg and the foot below it are one part: "
                    "the ankle doesn't move.")
    UITSLAG["vast"] = vast
    UITSLAG["open"] = [o.name for o in delen if not ges.is_gesloten(o)[0]]
    weg = max([int(o.get("cj_snippers_weg", 0)) for o in bpy.data.objects] or [0])
    UITSLAG["snippers_weg"] = weg
    UITSLAG["verlies"] = [o.name for o in delen if o.get("cj_verlies")]
    log(f"figuur: {r}, {len(alle)} gewrichten, {len(delen)} delen, overgeslagen {over}, open {UITSLAG['open']}")
    for x in UITSLAG["gewrichten"]:
        log(f"  {x}")
    return delen


def schrijf_stl(obs, map_):
    os.makedirs(map_, exist_ok=True)
    uit_elkaar = mod("uit_elkaar")
    geschreven = []
    with uit_elkaar.echte_plek(obs):  # opengewerkt beeld uit: het bestand krijgt de echte plek
        for o in obs:
            bpy.context.view_layer.update()
            kies([o])
            pad = os.path.join(map_, bpy.path.clean_name(o.name) + ".stl")
            bpy.ops.wm.stl_export(filepath=pad, export_selected_objects=True, global_scale=1.0,
                                  use_scene_unit=False, ascii_format=False, apply_modifiers=True)
            geschreven.append(os.path.basename(pad))
    return geschreven


def beeld(delen, pad):
    """Opengewerkt vooraanzicht (Exploded view van de add-on), delen in kleur, 1600 px breed, jpg."""
    sc = bpy.context.scene
    sc.click_joints.uit_elkaar = True
    mod("uit_elkaar").zet_alle(sc)
    bpy.context.view_layer.update()
    for o in sc.objects:
        o.hide_render = o not in delen
    kleur = [(0.85, 0.55, 0.35, 1), (0.35, 0.6, 0.85, 1), (0.55, 0.8, 0.4, 1), (0.9, 0.8, 0.3, 1), (0.8, 0.4, 0.65, 1)]
    for i, o in enumerate(delen):
        o.color = kleur[i % len(kleur)]
    lo = Vector([min((o.matrix_world @ Vector(c))[i] for o in delen for c in o.bound_box) for i in range(3)])
    hi = Vector([max((o.matrix_world @ Vector(c))[i] for o in delen for c in o.bound_box) for i in range(3)])
    sc.render.engine = "BLENDER_WORKBENCH"
    sc.display.shading.color_type = "OBJECT"
    sc.display.shading.light = "STUDIO"
    sc.display.shading.show_cavity = True
    sc.render.resolution_x, sc.render.resolution_y = 1600, 1600
    sc.render.image_settings.file_format = "JPEG"
    sc.render.image_settings.quality = 90
    cam = bpy.data.objects.new("cj_kit_cam", bpy.data.cameras.new("cj_kit_cam"))
    sc.collection.objects.link(cam)
    sc.camera = cam
    cam.data.type, cam.data.clip_end = "ORTHO", 100000
    grootte = max(hi.x - lo.x, hi.z - lo.z)
    cam.data.ortho_scale = grootte * 1.12
    mid = (lo + hi) / 2
    cam.location = mid + Vector((0, 1, 0)) * (grootte * 5 + (hi.y - lo.y))  # VRoid kijkt na import naar +Y
    cam.rotation_euler = (math.radians(90), 0, math.radians(180))
    sc.render.filepath = pad
    bpy.ops.render.render(write_still=True)
    sc.click_joints.uit_elkaar = False
    mod("uit_elkaar").zet_alle(sc)


def fit_test(map_):
    """Fit test strip van de add-on (ball en hinge, ieder vijf spelingen; sinds 14 dec ook drie kogels met een
    klikopening van 96, 98 en 100%), als STL in fit_test/."""
    sc = bpy.context.scene
    geschreven = []
    for soort, woord in (("KOGEL", "ball"), ("SCHARNIER", "hinge"), ("OPENING", "ball_opening")):
        voor = set(sc.objects)
        try:
            bpy.ops.click_joints.testkaart(soort=soort)
        except RuntimeError as e:
            UITSLAG["fouten"].append(f"fit test {soort}: {str(e).strip()[:200]}")
        nieuw = [o for o in sc.objects if o not in voor and o.type == "MESH" and o.visible_get()]
        for o in nieuw:  # "Fit 0.20 A" wordt "fit_ball_0.20_A"; de tweede set kreeg anders .001-namen
            m = re.match(r"Fit (?:opening )?(\d\.\d\d) ([AB])", o.name)
            if m:
                o.name = f"fit_{woord}_{m.group(1)}_{m.group(2)}"
        geschreven += schrijf_stl(nieuw, map_)
    return geschreven


# Daan #942 moet 1: hoe de kit in elkaar gaat. Alleen wat waar is voor onze vormen (architectuur.md): de kom heeft
# een rand met een opening van 0,98 keer de kogel (was 0,85 tot 14 dec); het scharnier is een tong met knokkel en aan beide kanten een
# neusje, tussen twee wangen met elk een kuiltje, en de wangen veren opzij door de zaagsnede. Nooit zeggen dat het
# klikt of dat wij het printten (CLAUDE.md regel 5).
def in_elkaar(gewrichten):
    """Alleen de soorten gewrichten die echt in deze kit zitten, met hun namen."""
    def namen(soort):
        return [g.split(" · ")[0] for g in gewrichten if f" · {soort}" in g]
    kogel, scharnier = namen("Ball"), namen("Hinge")
    r = ["Putting it together", "-------------------", "Look at exploded.jpg first: it shows where every part goes."]
    if kogel:
        r += [f"Ball joints: {', '.join(kogel).lower()}.",
              "  One part has a ball on a short neck, the other has a round socket.",
              "  The opening of the socket is a little narrower than the ball (98% of the ball), so it takes",
              "  some even pressure to push the ball past the rim. That narrow rim is what keeps the ball in.",
              "  Line the ball up straight with the opening and press; don't twist it in at an angle."]
    if scharnier:
        r += [f"Hinges: {', '.join(scharnier).lower()}.",
              "  One part has a flat tongue with a rounded end and a small bump on each side; the other part",
              "  has a slot between two side walls, with a small dip in each wall.",
              "  Turn the parts so the limb bends the right way, then push the tongue straight into the slot.",
              "  The side walls have a cut behind them so they can spread a little; the bumps then sit in the dips",
              "  and the tongue turns on them."]
    lijm = UITSLAG.get("gelijmd") or []
    if lijm:  # #953: vlakke naad, geen gewricht
        r += [f"Glued seams: {', '.join(lijm).lower()}.",
              "  These two parts meet on a flat cut and do not move. Glue them together (super glue or",
              "  plastic glue) with the flat faces lined up, before you put the other joints together."]
    r += ["Order: start at the body and work out to the hands and feet; the head goes on last.",
          "Too tight? Don't force it: a part can break. Print the fit test (see above) and compare. If a",
          "  looser clearance fits better on your printer, reply to our email and we'll make the kit again",
          "  with more clearance.",
          ""]
    return r

# Daan #942 moet 2: redenen bij "Skipped" in klantentaal, zonder advies dat alleen in Blender kan.
LID = {"neck": "neck", "shoulder": "upper arm", "hip": "thigh", "elbow": "lower arm", "knee": "lower leg"}
VAST = {"neck": "the head is part of the body", "shoulder": "the upper arm is part of the body",
        "hip": "the thigh is part of the body", "elbow": "the lower arm is part of the upper arm",
        "knee": "the lower leg is part of the thigh"}


def klantreden(regel, hoogte_cm):
    """'Right shoulder (no room on this 19 mm bone ...)' wordt 'Right shoulder: the upper arm is too thin at
    30 cm for a ball joint, so the upper arm is part of the body.'"""
    m = re.match(r"\s*([^(]+?)\s*\((.*)\)\s*$", regel)
    naam, reden = (m.group(1), m.group(2)) if m else (regel.strip(), "")
    kern = naam.split()[-1].lower() if naam else ""
    lid, vast = LID.get(kern, "part"), VAST.get(kern, "these two parts are one piece")
    h = f"{hoogte_cm:g} cm"
    soort = "ball joint" if kern in ("neck", "shoulder") else "joint"
    if "no room on this" in reden or "too close to another joint" in reden:
        waarom = f"the {lid} is too thin at {h} for a {soort}"
    elif "tiny ball" in reden:
        waarom = f"there is too little room inside the {lid} at {h} for a {soort}"
    elif "no clean spot" in reden and kern == "neck":
        waarom = "the neck is too short or sits too far inside the head for a ball joint"
    elif "no clean spot" in reden and kern == "hip":
        waarom = "the thighs sit too close together for a joint"
    elif "no clean spot" in reden:
        waarom = f"the {lid} sits too close to the body for a ball joint"
    else:
        waarom = f"there was no clean place for a joint here at {h}"
    return f"{naam}: {waarom}, so {vast}."


def leesmij(pad, vrm, hoogte_cm, stl, fit):
    regels = [
        "Your poseable print kit",
        "=======================",
        "",
        f"Made from: {os.path.basename(vrm)}",
        f"Height: {hoogte_cm:g} cm (measured on the body; hair can add a little)",
        "Made with Click Joints Pro (Dortus). Files are in millimetres.",
        "",
        "Joints",
        "------",
    ]
    regels += [f"- {g}" for g in UITSLAG["gewrichten"]] or ["- none"]
    for g in UITSLAG.get("gelijmd") or []:
        regels.append(f"- {g} · glued seam (no room for a moving joint at {hoogte_cm:g} cm, so the thigh is its "
                      f"own part with a flat seam: glue this joint)")
    over = [f"- {klantreden(x, hoogte_cm)}" for x in (UITSLAG["overgeslagen"] or "").split("; ") if x.strip()]
    regels += ["", "Skipped, and why", "----------------"] + (over or ["Nothing was skipped."])
    if UITSLAG.get("vast"):
        regels += ["", "Parts that don't move", "---------------------"] + [f"- {x}" for x in UITSLAG["vast"]]
    if UITSLAG.get("snippers_weg"):  # Daan #942 C3: geen eng getal
        regels.append("Some very thin loose bits of hair and clothing were left out because they are too thin "
                      "to print. exploded.jpg shows exactly what is in the kit.")
    regels += [
        "",
        "Print the fit test first",
        "------------------------",
        "fit_test/ has five ball joints and five hinges, each with its clearance in mm on top (0.10 to 0.30),",
        "and three ball joints with a different socket opening (96%, 98% and 100% of the ball, on top).",
        "Print them with the same printer and settings as the figure. The figure uses 0.20 mm and 98%.",
        "Too tight to push in? Use the opening that fits on your strip: in Click Joints Pro that is the",
        "Opening slider under Joint (or reply to our email and we'll make the kit again with that opening).",
        "If 0.20 is too tight or too loose on your printer, reply to our email and we'll make the kit again",
        "with the clearance that works for you.",
        "",
        *in_elkaar(UITSLAG["gewrichten"]),
        "Files",
        "-----",
        f"parts/ ({len(stl)} files): one STL per part of the figure:",
        *[f"  {n}" for n in sorted(stl)],
        f"fit_test/ ({len(fit)} files)",
        "exploded.jpg: the figure pulled apart, so you see every part before you print.",
        "",
        "We don't print or ship anything, and we can't promise how a part prints on your printer.",
        "Questions: reply to the email this kit came with.",
    ]
    with open(pad, "w", encoding="utf-8") as f:
        f.write("\n".join(regels) + "\n")


def main():
    argv = sys.argv[sys.argv.index("--") + 1:]
    zip_pad, vrm, hoogte_cm, werk = argv[0], argv[1], float(argv[2]), argv[3]
    begin = time.time()
    os.makedirs(werk, exist_ok=True)
    bpy.ops.extensions.package_install_files(filepath=zip_pad, repo="user_default", enable_on_install=True)
    naam = avatar(vrm, hoogte_cm * 10.0)
    delen = figuur(naam)
    stl = schrijf_stl(delen, os.path.join(werk, "parts"))
    beeld(delen, os.path.join(werk, "exploded.jpg"))
    fit = fit_test(os.path.join(werk, "fit_test"))
    leesmij(os.path.join(werk, "README.txt"), vrm, hoogte_cm, stl, fit)
    UITSLAG.update({"stl": len(stl), "fit_test": len(fit), "seconden": round(time.time() - begin),
                    "blender": bpy.app.version_string})
    with open(os.path.join(werk, "uitslag.json"), "w", encoding="utf-8") as f:
        json.dump(UITSLAG, f, indent=1, ensure_ascii=False)
    ok = (UITSLAG["delen"] > 1 and not UITSLAG["open"] and not UITSLAG["fouten"] and len(fit) >= 2
          and not UITSLAG["dijen_samen"])
    if UITSLAG["dijen_samen"]:
        log(f"beide dijen in één deel: {UITSLAG['dijen_samen']} (nooit leveren, Daan #942)")
    log(f"{'KLAAR' if ok else 'MISLUKT'} {len(stl)} delen, {len(fit)} fit test, {UITSLAG['seconden']} s")


main()
