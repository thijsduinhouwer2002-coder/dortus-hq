"""E, 300 mm. Twee keer in afzonderlijke lege processen op vertrouwde broncode.
blender -b --factory-startup --python-exit-code 1 -P toets_e_gesloten.py -- producten/blender-gewrichten/levering/maak_kit.py E.glb
Voeg bij de controle als laatste argument --zonder-schil toe.
Geen ZIP-installatie, gewrichten, opslag of export. Gebruik --direct voor avatar() zonder de tussenmetingen en spiegelcontrole.
Voor de Pro-controle voeg --pro-map MAP toe met een vertrouwde uitgepakte MAP/click_joints.
"""
import ast
import hashlib
from pathlib import Path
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
finally:
    click_joints.unregister()
