"""E, 300 mm. Twee keer in afzonderlijke lege processen op vertrouwde broncode.
blender -b --factory-startup --python-exit-code 1 -P toets_e_gesloten.py -- producten/blender-gewrichten/levering/maak_kit.py E.glb
Voeg bij de controle als laatste argument --zonder-schil toe.
Geen ZIP-installatie, opslag of export. Standaard geen gewrichten. Gebruik --direct voor avatar() zonder de tussenmetingen en spiegelcontrole.
Voor de Pro-controle voeg --pro-map MAP toe met een vertrouwde uitgepakte MAP/click_joints.
Met --direct --pro-map MAP --rig-log E2-log.txt toets je ook de botkoppen vóór het snijden.
--huid bij --rig-log meet de kortste afstand tot het oppervlak, geen wanddikte of passing.
--elleboog met --rig-log meet op Linux alleen het eerste scharnier van E, zonder export.
"""
import ast
import hashlib
from pathlib import Path
import re
import runpy
import sys

import bpy
import numpy as np


def log_mesh(me):
    xyz = np.empty((len(me.vertices), 3), dtype="<f4")
    me.vertices.foreach_get("co", xyz.ravel())
    indices = np.empty(len(me.loops), dtype="<i4")
    me.loops.foreach_get("vertex_index", indices)
    start = np.empty(len(me.polygons), dtype="<i4")
    me.polygons.foreach_get("loop_start", start)
    for naam, reeks in (("posities", xyz), ("hoekpunten", indices), ("vlakstart", start),
                        ("gesorteerde posities", xyz[np.lexsort(xyz.T)])):
        print(naam, hashlib.sha256(reeks.tobytes()).hexdigest())


kit = Path(sys.argv[sys.argv.index("--") + 1]).resolve()
map_cj = kit.parents[1]
pro = "--pro-map" in sys.argv
if pro:
    i = sys.argv.index("--pro-map")
    map_cj = Path(sys.argv[i + 1]).resolve()
    del sys.argv[i:i + 2]
sys.path.insert(0, str(map_cj))
import click_joints

if Path(click_joints.__file__).resolve() != map_cj / "click_joints" / "__init__.py":
    raise RuntimeError("Andere module geladen")
if pro and not hasattr(click_joints, "_betaald"):
    raise RuntimeError("Pro-registratie ontbreekt")
print("Pro-registratie", hasattr(click_joints, "_betaald"))
print("Schil", click_joints.gesloten.SCHIL_VOXELS,
      hashlib.sha256(Path(click_joints.gesloten.__file__).read_bytes()).hexdigest())

# Alleen als afzonderlijke diagnose, nooit in de productcode.
if "--zonder-schil" in sys.argv:
    sys.argv.remove("--zonder-schil")
    click_joints.gesloten.schil_erbij = lambda *args: print("Controle zonder schil")

click_joints.register()
try:
    if "--direct" in sys.argv:
        model = Path(sys.argv[sys.argv.index("--") + 2]).resolve()
        if hashlib.sha256(model.read_bytes()).hexdigest() != (
                "aea824cc43a95dd022a57d460ed901534a45fc2ac195f26ffc4d0d5beb0d7911"):
            raise ValueError("Ander invoerbestand dan E")
        # Alleen de gebruikte functies laden. Geen main(), installatie of export.
        code = ast.parse(kit.read_text(encoding="utf-8"))
        code.body = [fn for fn in code.body if isinstance(fn, ast.FunctionDef)
                     and fn.name in {"log", "kies", "avatar"}]
        omgeving = {"bpy": bpy}
        exec(compile(code, str(kit), "exec"), omgeving)
        naam = omgeving["avatar"](str(model), 300.0)
        ob = bpy.data.objects[naam]
    else:
        runpy.run_path(str(Path(__file__).with_name("toets_e_import.py")))
        bron = bpy.context.active_object
        if bpy.ops.click_joints.maak_gesloten() != {"FINISHED"}:
            raise RuntimeError("Make watertight mislukt")
        ob = bpy.context.active_object
        if ob == bron:
            raise AssertionError("Bron nog actief")
    if not ob.get("cj_gesloten"):
        raise AssertionError("Geen nieuwe gesloten kopie")
    bpy.context.view_layer.update()
    det = ob.matrix_world.to_3x3().determinant()
    print("Na sluiten", det, len(ob.data.polygons), ob["cj_voxel"])
    log_mesh(ob.data)
    if not det > 0:
        raise AssertionError("Niet-positieve determinant na sluiten")
    if "--rig-log" in sys.argv:
        if not pro or "--direct" not in sys.argv or bpy.context.active_object != ob:
            raise ValueError("Rigcontrole vereist --direct met Pro en een actieve gesloten kopie")
        from click_joints.betaald import rig
        from click_joints.eigenschappen import eenheid_per_mm

        log = Path(sys.argv[sys.argv.index("--rig-log") + 1]).read_text(encoding="utf-8")
        regels = re.findall(r"^\[cj-diag\] (.+?): bot (\S+) kop \(([^)]+)\)", log, re.M)
        verwacht = {(naam, bot): tuple(map(float, xyz.split(","))) for naam, bot, xyz in regels}
        arm = rig.zoek_armature(ob)
        if arm is None:
            raise AssertionError("Geen rig op gesloten kopie")
        lijst = rig.gewrichten(arm)
        if not (len(regels) == len(verwacht) == len(lijst) == 9 and
                {(naam, bot) for bot, _, naam in lijst} == set(verwacht)):
            raise AssertionError(f"Afwijkende botselectie {lijst} versus {list(verwacht)}")
        schaal = eenheid_per_mm(bpy.context.scene)
        huid = "--huid" in sys.argv
        if huid:
            bvh = rig.bvh_van(ob, bpy.context.evaluated_depsgraph_get())
        for bot, _, naam in lijst:
            kop = arm.matrix_world @ arm.pose.bones[bot].head
            mm = tuple(round(x / schaal, 2) for x in kop)
            print(naam, bot, mm)
            if mm != verwacht[naam, bot]:
                raise AssertionError(f"{naam} verwacht {verwacht[naam, bot]}, gevonden {mm}")
            if huid:
                # Blender 5.3 BVHTree.find_nearest geeft de afstand in wereldunits bij deze BVH.
                afstand = bvh.find_nearest(kop)[3]
                if afstand is None or not afstand > 0 or not rig._binnen_bvh(bvh, kop):
                    raise AssertionError(f"{naam} niet aantoonbaar binnen de gesloten kopie")
                print(f"Huid {naam} {afstand / schaal:.3f} mm")
    if "--elleboog" in sys.argv:
        if "--rig-log" not in sys.argv or "--huid" in sys.argv or "--zonder-schil" in sys.argv:
            raise ValueError("Gebruik --rig-log zonder huidmeting of schilwijziging")
        from click_joints.betaald import figuur

        def piek():
            # https://man7.org/linux/man-pages/man5/proc_pid_status.5.html
            return next(r for r in Path("/proc/self/status").read_text().splitlines()
                        if r.startswith("VmHWM:"))

        selectie = [r for r in lijst if r[2] == "Left elbow"]
        if len(selectie) != 1:
            raise AssertionError(selectie)
        print("Voor elleboog", piek(), flush=True)
        ob_naam = ob.name
        origineel = rig.gewrichten
        try:
            rig.gewrichten = lambda armature, meer=False: selectie.copy()
            resultaat = bpy.ops.click_joints.figuur_uit_rig()
        finally:
            rig.gewrichten = origineel
        scene = bpy.context.scene.objects
        regels = [figuur.regel(x) for x in figuur.figuur_gewrichten(scene, ob_naam)]
        delen = [o for o in scene if o.get("cj_figuur") == ob_naam and o.visible_get() and o.type == "MESH"]
        print("Na elleboog", piek(), resultaat, regels, len(delen), flush=True)
        if (resultaat != {"FINISHED"} or len(delen) != 2 or len(regels) != 1
                or not regels[0].startswith("Left elbow · Hinge")):
            raise AssertionError("Eerste scharnier niet bevestigd")
finally:
    click_joints.unregister()
