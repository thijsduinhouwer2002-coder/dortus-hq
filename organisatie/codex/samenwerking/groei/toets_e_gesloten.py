"""E, 300 mm. Twee keer in afzonderlijke lege processen op vertrouwde broncode.
blender -b --factory-startup --python-exit-code 1 -P toets_e_gesloten.py -- producten/blender-gewrichten/levering/maak_kit.py E.glb
Voeg bij de controle als laatste argument --zonder-schil toe.
Geen ZIP-installatie, gewrichten, opslag of export. De importproef herstelt de X-schaal.
"""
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
sys.path.insert(0, str(kit.parents[1]))
import click_joints

# Alleen als afzonderlijke diagnose, nooit in de productcode.
if "--zonder-schil" in sys.argv:
    sys.argv.remove("--zonder-schil")
    click_joints.gesloten.schil_erbij = lambda *args: print("Controle zonder schil")

click_joints.register()
try:
    runpy.run_path(str(Path(__file__).with_name("toets_e_import.py")))
    bron = bpy.context.active_object
    if bpy.ops.click_joints.maak_gesloten() != {"FINISHED"}:
        raise RuntimeError("Make watertight mislukt")
    ob = bpy.context.active_object
    if ob == bron or not ob.get("cj_gesloten"):
        raise AssertionError("Geen nieuwe gesloten kopie")
    bpy.context.view_layer.update()
    det = ob.matrix_world.to_3x3().determinant()
    print("Na sluiten", det, len(ob.data.polygons), ob["cj_voxel"])
    log_mesh(ob.data)
    if not det > 0:
        raise AssertionError("Niet-positieve determinant na sluiten")
finally:
    click_joints.unregister()
