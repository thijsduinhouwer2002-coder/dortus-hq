"""Toets #900: MET haar (Hair001). 1.2.16 (5 dec, GEZIEN 5.3.0 lokaal): 9 van 9, 10 delen, piek 2,99 GB, 199 s; ervoor
gedood bij 5,8 GB in de Exact-UNION van de eerste kogel (betaald/omhulsel.MAX_UNION_EXACT).
Daan #914 moet 2: de eerste snede (linkerelleboog) meldde "changed the mesh away from the joint" en de halve romp werd
glad. Oorzaak: 717 snippers van de rok na Make watertight; Pro haalt ze nu na de remesh weg (betaald/naden.py). Eis:
geen enkel deel met cj_verlies (5 dec, GEZIEN 5.3.0 lokaal: 9 van 9, 10 delen, piek 3,3 GB, 355 s op 2 kernen). Basis is toets 1.2.15 (#881): heupen op een echte VRoid-avatar, AvatarSample_D (CC0, opengameart), 300 mm.

(a) Rekentoets snede_reik_kant: elk deel van een scharnier draagt alleen de reik van zijn eigen stopvlak, nooit meer
    dan de volle snede_reik en nooit minder dan reik(m). Zonder meting per kant blijft het de volle snede_reik.
(b) De avatar zoals een klant hem binnenhaalt: glTF-import met Bone Dir "Temperance", met haar (Hair001), op
    300 mm, Make watertight, dan Figure from rig. Eist: beide heupen als scharnier met een gemeten bereik boven 0,
    de 7 andere gewrichten (ellebogen, knieën, nek, schouders) blijven, niets overgeslagen, alle delen gesloten.
    Voor 1.2.15 strandde elke heupplek op "keep 59 mm apart": de knie telde zijn lange stopvlak in het onderbeen ook
    in de dij (40 mm), terwijl het vlak in de dij 33 mm reikt; onder het kruis is 58 mm dij.
    1.2.15 (run 3): beide heupen minstens 50 graden (eerst 60 links, 28 rechts; nu de plek met het grootste bereik).
    Streng vanaf Blender 5.3 (daar gemeten: 9 van 9, 10 delen). Ouder: alleen in het log.
Gebruik: blender -b --factory-startup --python e2e/toetsen_vroid_haar.py -- <betaalde zip> <AvatarSample_D.vrm> [uit.blend]
"""
import importlib
import math
import re
import sys

import bpy

FOUT = []


def log(t):
    print(f"[cj-vroid-haar] {t}", flush=True)


def check(ok, t):
    log(("OK   " if ok else "FOUT ") + t)
    if not ok:
        FOUT.append(t)


def mod(naam):
    return importlib.import_module(f"bl_ext.user_default.click_joints.{naam}")


def reken():
    vorm = mod("betaald.scharnier_vorm")
    m = {"t_vlak": 35.8, "alfa": math.radians(67.3), "rn": 4.5, "lip": 10.1, "s": 0.2,
         "t_reik": 45.4, "t_reik_a": 35.8, "t_reik_b": 45.4}
    volle, r = vorm.snede_reik(m), vorm.reik(m)
    a, b = vorm.snede_reik_kant(m, "A"), vorm.snede_reik_kant(m, "B")
    log(f"reken: reik {r:.2f} volle {volle:.2f} A {a:.2f} B {b:.2f}")
    check(abs(b - volle) < 1e-6, "reken: de lange kant (B) houdt de volle snede_reik")
    check(abs(a - r) < 0.05 and a < volle - 5, "reken: de korte kant (A) krijgt alleen zijn eigen stopvlak")
    zonder = dict(m)
    zonder.pop("t_reik_a")
    check(abs(vorm.snede_reik_kant(zonder, "A") - volle) < 1e-6, "reken: zonder meting per kant de volle snede_reik")
    kort = dict(m, t_reik_a=1.0)
    check(abs(vorm.snede_reik_kant(kort, "A") - r) < 1e-6, "reken: nooit minder dan reik(m)")


def avatar(vrm):
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    us = bpy.context.scene.unit_settings
    us.system, us.scale_length, us.length_unit = "METRIC", 0.001, "MILLIMETERS"
    bpy.ops.import_scene.gltf(filepath=vrm, bone_heuristic="TEMPERANCE")
    for o in list(bpy.context.scene.objects):
        if o.name.startswith(("Icosphere",)):
            bpy.data.objects.remove(o)
    rig = next(o for o in bpy.context.scene.objects if o.type == "ARMATURE")
    body = bpy.data.objects["Body"]
    rig.scale = rig.scale * (300.0 / body.dimensions.z)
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
    bpy.ops.click_joints.maak_gesloten()
    body = bpy.context.view_layer.objects.active
    if not any(m.type == "ARMATURE" for m in body.modifiers):
        body.modifiers.new("Armature", "ARMATURE").object = rig
    inst = bpy.context.scene.click_joints
    inst.speling_mm, inst.as_bron, inst.uit_elkaar, inst.kogel_auto = 0.2, "CURSOR", False, True
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    body.select_set(True)
    bpy.context.view_layer.objects.active = body
    log(f"avatar {body.name}: hoogte {body.dimensions.z:.1f} mm")
    return body.name


def figuur(naam):
    try:
        r = bpy.ops.click_joints.figuur_uit_rig()
    except RuntimeError as e:
        r = {f"fout {e}"}
    fig, ges = mod("betaald.figuur"), mod("gesloten")
    alle = fig.figuur_gewrichten(bpy.context.scene.objects, naam)
    per = {x["naam"]: x for x in alle}
    delen = [o for o in bpy.context.scene.objects if o.get("cj_figuur") == naam and o.visible_get() and o.type == "MESH"]
    over = next((o.get("cj_rig_overgeslagen") for o in delen if o.get("cj_rig_overgeslagen")), None)
    log(f"figuur: {r}, {len(alle)} gewrichten, {len(delen)} delen, overgeslagen {over}")
    for x in alle:
        log(f"  {fig.regel(x)}")
    streng = bpy.app.version >= (5, 3, 0)
    zacht = check if streng else (lambda ok, t: log(("OK   " if ok else "NIET ") + t + " (alleen log, Blender < 5.3)"))
    for heup in ("Left hip", "Right hip"):
        x = per.get(heup)
        regel = fig.regel(x) if x else "ontbreekt"
        m = re.search(r"Hinge · 0–(\d+)°", regel)
        zacht(m is not None and int(m.group(1)) > 0, f"{heup} als scharnier met gemeten bereik ({regel})")
        # 1.2.15 (run 3): niet de eerste plek die lukt maar de plek met het grootste bereik; rechts gaf eerst 0 tot 28
        zacht(m is not None and int(m.group(1)) >= 50, f"{heup} buigt minstens 50 graden ({regel})")
    for naam_g in ("Left elbow", "Right elbow", "Left knee", "Right knee", "Neck", "Left shoulder", "Right shoulder"):
        zacht(naam_g in per, f"{naam_g} blijft")
    zacht(not over, f"niets overgeslagen ({over})")
    verlies = [o.name for o in delen if o.get("cj_verlies")]
    zacht(not verlies, f"geen snede veranderde de figuur ver van het gewricht (cj_verlies: {verlies})")
    # Daan #921 kan: de rok valt niet meer zonder melding weg. Make watertight telt de snippers, Figure from rig meldt ze.
    # R9 (Pro 1.2.25, 12 dec): de rok valt niet meer weg maar krijgt dikte (betaald/dun.py), en de melding zegt dat.
    weg = max([int(o.get("cj_snippers_weg", 0)) for o in bpy.data.objects] or [0])
    rig = mod("betaald.rig")
    check("loose bits thinner than the voxel left out" in rig.snipper_tekst(max(weg, 2)) and not rig.snipper_tekst(0),
          f"snippertekst ({weg} snippers)")
    kopie = next((o for o in bpy.data.objects if o.get("cj_bron") and "cj_vellen_dik" in o), None)
    dik = int(kopie.get("cj_vellen_dik", 0)) if kopie else -1
    tekst = mod("betaald.dun").tekst(kopie) if kopie else ""
    check(dik > 0 and tekst.startswith("Thin clothing kept"), f"rok gehouden en gemeld ({dik} vellen: {tekst[:70]})")
    snip = rig.snipper_tekst(max(weg, 2), kleding_dik=dik > 0)
    check("skirt" not in snip, f"snippertekst noemt geen rok als de rok bleef ({snip[:80]})")
    open_ = [o.name for o in delen if not ges.is_gesloten(o)[0]]
    zacht(len(delen) >= 10 and not open_, f"{len(delen)} delen, open {open_}")


def main():
    argv = sys.argv[sys.argv.index("--") + 1:]
    zip_pad, vrm = argv[0], argv[1]
    bpy.ops.extensions.package_install_files(filepath=zip_pad, repo="user_default", enable_on_install=True)
    reken()
    naam = avatar(vrm)
    figuur(naam)
    if len(argv) > 2:  # optioneel: .blend bewaren voor het voor-en-na-beeld (e2e/kijk_vroid_haar.py)
        bpy.ops.wm.save_as_mainfile(filepath=argv[2])
    log(f"KLAAR {len(FOUT)} FOUT")


main()
