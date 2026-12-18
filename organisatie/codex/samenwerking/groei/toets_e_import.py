"""Meet E tot vlak vóór Make watertight, in een leeg Blender-proces.
blender -b --factory-startup --python-exit-code 1 -P toets_e_import.py -- maak_kit.py E.glb
Gebruik een vertrouwde checkout en AvatarSample_E als glb. Geen add-on nodig.
"""
import ast
import hashlib
import sys
from pathlib import Path

import bpy

kit, model = map(Path, sys.argv[sys.argv.index("--") + 1:])
if hashlib.sha256(model.read_bytes()).hexdigest() != (
        "aea824cc43a95dd022a57d460ed901534a45fc2ac195f26ffc4d0d5beb0d7911"):
    raise ValueError("Ander invoerbestand dan E")


metingen = []


def meet(stap):
    bpy.context.view_layer.update()
    meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"]
    waarden = [o.matrix_world.to_3x3().determinant() for o in meshes]
    print(stap, len(meshes), "bereik", min(waarden), max(waarden),
          "vlakken", sum(len(o.data.polygons) for o in meshes))
    metingen.append((stap, len(meshes)))
    if not all(v > 0 for v in waarden):
        raise AssertionError("Niet-positieve determinant")


def laad():
    boom = ast.parse(kit.read_text(encoding="utf-8"))
    functies = {f.name: f for f in boom.body if isinstance(f, ast.FunctionDef)}
    avatar = functies["avatar"]
    regels = []
    for regel in avatar.body:
        tekst = ast.unparse(regel)
        if tekst == "bpy.ops.click_joints.maak_gesloten()":
            break
        if tekst.startswith("rig.scale ="):
            regels.append(ast.parse("meet('import')").body[0])
        regels.append(regel)
        if tekst.startswith("bpy.ops.object.transform_apply("):
            regels.append(ast.parse("meet('schaal')").body[0])
        if tekst == "bpy.ops.object.join()":
            regels.append(ast.parse("meet('samen')").body[0])
    else:
        raise RuntimeError("Stop vóór Make watertight ontbreekt")
    avatar.body = regels
    omgeving = {"bpy": bpy, "meet": meet}
    for f in (functies["kies"], avatar):
        exec(ast.unparse(f), omgeving)
    return omgeving["avatar"]


laad()(str(model.resolve()), 300)
if metingen != [("import", 3), ("schaal", 3), ("samen", 1)]:
    raise AssertionError(metingen)

# Negatieve controle in geheugen, zonder de avatar op te slaan.
body = bpy.context.view_layer.objects.active
oud = body.scale.copy()
try:
    body.scale.x *= -1
    meet("controle")
except AssertionError as fout:
    if str(fout) != "Niet-positieve determinant":
        raise
    print("Spiegeling herkend")
else:
    raise AssertionError("Spiegeling gemist")
finally:
    body.scale = oud
    bpy.context.view_layer.update()
