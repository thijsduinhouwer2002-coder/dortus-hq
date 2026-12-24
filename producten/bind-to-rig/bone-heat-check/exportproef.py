"""Exportproef voor de Bone Heat-check: klopt de uitleg "zo maak je het bestand" en klopt het vinkje?

Draaien (geen venster, geen andere Blender open):
  blender -b --factory-startup --python-exit-code 1 -P exportproef.py -- <map met modellen> <uitvoermap>
Daarna: node exportproef-check.js <uitvoermap>

Twee figuren: Knight (Ctrl+P gaf eerder de fout) en CesiumMan (Ctrl+P lukte). Elk in twee standen: "ruw", zoals
Blender het bestand inleest, en "samen", na M > By Distance. Per stand twee .glb's, met mesh en skelet geselecteerd:
  <figuur>-<stand>-gekoppeld.glb   na Ctrl+P With Automatic Weights, zonder Ctrl+Z
  <figuur>-<stand>-ctrlz.glb       na Ctrl+Z. Ongedaan maken werkt niet zonder venster, dus dit is de toestand van vlak
                                   voor het koppelen; dat Ctrl+Z precies die teruggeeft is een aanname.
Bronbestanden blijven ongemoeid. uitslag.json bewaart wat Blender zelf deed.
"""
import contextlib
import io
import json
import os
import sys

import bpy

if not bpy.app.background:
    raise SystemExit("Alleen met -b draaien: het script maakt de scene leeg.")
ARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
if len(ARGS) != 2:
    raise SystemExit("Geef na -- de map met modellen en de uitvoermap.")
BRON, UIT = map(os.path.abspath, ARGS)
FIGUREN = ("Knight", "CesiumMan")
FOUT = "Bone Heat Weighting"


def leeg():
    for soort in (bpy.data.objects, bpy.data.meshes, bpy.data.armatures, bpy.data.actions):
        for x in list(soort):
            soort.remove(x)


def kies(actief, rest):
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    for o in rest:
        o.select_set(True)
    actief.select_set(True)
    bpy.context.view_layer.objects.active = actief


def laden(naam):
    """Inlezen en alles weghalen wat de maker aan koppeling en gewichten had."""
    leeg()
    bpy.ops.import_scene.gltf(filepath=os.path.join(BRON, naam + ".glb"), bone_heuristic="TEMPERANCE")
    arm = max((o for o in bpy.data.objects if o.type == "ARMATURE"), key=lambda a: len(a.data.bones))
    meshes = [o for o in bpy.data.objects if o.type == "MESH"
              and any(m.type == "ARMATURE" and m.object == arm for m in o.modifiers)]
    if not meshes:
        raise RuntimeError(f"{naam}: geen mesh aan het skelet")
    arm.animation_data_clear()
    arm.hide_set(False)
    for b in arm.pose.bones:
        b.matrix_basis.identity()
    for o in meshes:
        mw = o.matrix_world.copy()
        o.parent = None
        o.matrix_world = mw
        o.modifiers.clear()
        o.vertex_groups.clear()
    bpy.context.view_layer.update()
    return arm, meshes


def samenvoegen(meshes):
    voor = sum(len(o.data.vertices) for o in meshes)
    kies(meshes[0], meshes)
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.mesh.remove_doubles(threshold=0.0001)
    bpy.ops.object.mode_set(mode="OBJECT")
    return voor - sum(len(o.data.vertices) for o in meshes)


def ctrl_p(arm, meshes):
    """Ctrl+P, With Automatic Weights. Geeft hoe vaak Blender de Bone Heat-fout meldt."""
    kies(arm, meshes)
    vang, extra = io.StringIO(), ""
    with contextlib.redirect_stdout(vang):
        try:
            bpy.ops.object.parent_set(type="ARMATURE_AUTO")
        except RuntimeError as e:
            extra = str(e)
    if extra and FOUT not in extra:
        raise RuntimeError(extra)
    return (vang.getvalue() + extra).count(FOUT)


def zonder_gewicht(arm, meshes):
    botten, n = {b.name for b in arm.data.bones if b.use_deform}, 0
    for o in meshes:
        goed = {g.index for g in o.vertex_groups if g.name in botten}
        n += sum(1 for v in o.data.vertices if not any(g.group in goed and g.weight > 0 for g in v.groups))
    return n


def schrijf(arm, meshes, naam):
    """File > Export > glTF 2.0 met Selected Objects aan, verder de standaard."""
    kies(arm, meshes)
    bpy.ops.export_scene.gltf(filepath=os.path.join(UIT, naam), export_format="GLB", use_selection=True)
    return naam


os.makedirs(UIT, exist_ok=True)
UITSLAG = {"blender": bpy.app.version_string, "proeven": []}
for figuur in FIGUREN:
    for stand in ("ruw", "samen"):
        arm, meshes = laden(figuur)
        weg = samenvoegen(meshes) if stand == "samen" else 0
        ctrlz = schrijf(arm, meshes, f"{figuur}-{stand}-ctrlz.glb")
        fouten = ctrl_p(arm, meshes)
        r = {"figuur": figuur, "stand": stand, "meshes": len(meshes), "punten": sum(len(o.data.vertices) for o in meshes),
             "weggevallen": weg, "foutmeldingen": fouten, "zonder_gewicht": zonder_gewicht(arm, meshes), "ctrlz": ctrlz,
             "gekoppeld": schrijf(arm, meshes, f"{figuur}-{stand}-gekoppeld.glb")}
        UITSLAG["proeven"].append(r)
        with open(os.path.join(UIT, "uitslag.json"), "w", encoding="utf-8") as f:
            json.dump(UITSLAG, f, indent=1)
        print("EXPORTPROEF", json.dumps(r), flush=True)
print("EXPORTPROEF KLAAR", UIT, flush=True)
