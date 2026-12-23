"""Voor de demo in de browser: elk voorbeeldmodel dicht, met per punt de getallen waarmee een shader de rits opent.

python glb.py <uitmap>
Ook de tandjes en de schuiver zitten erin als losse meshes, elk met de stand per tand in instances.json.
"""
import json
import os
import sys

import bpy
import numpy as np

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HIER, os.path.dirname(HIER)]
import modellen as M  # noqa: E402
import zipper_anything as za  # noqa: E402
from film import op_model  # noqa: E402
from zipper_anything import make, nodes, shell  # noqa: E402

UIT = sys.argv[1]
os.makedirs(UIT, exist_ok=True)


def lees(me, naam):
    a = me.attributes[naam]
    n = len(a.data)
    if a.data_type == "FLOAT_VECTOR":
        w = np.empty(n * 3, np.float32)
        a.data.foreach_get("vector", w)
        return w.reshape(-1, 3)
    w = np.empty(n, np.int32 if a.data_type == "INT" else np.float32)
    a.data.foreach_get("value", w)
    return w


def uitvoer(naam, objs):
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs:
        o.hide_set(False)
        o.select_set(True)
    bpy.ops.export_scene.gltf(filepath=os.path.join(UIT, naam + ".glb"), use_selection=True, export_attributes=True,
                              export_apply=False, export_yup=False)


for naam in ("eend", "tas", "jas"):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    if not hasattr(bpy.types.Scene, "zipper_anything"):
        za.register()
    if naam == "eend":
        ob, los = M.badeend()
        lijn = op_model(ob, None, (0, 1, 0), [(0, -5, z) for z in np.linspace(.70, -.62, 100)])
        look = dict(inside="NONE", metal="SILVER", slider="RING", width=1.4, scale=.8)
    else:
        ob, lijn, los = getattr(M, naam)()
        look = dict(inside="NONE", scale=.7) if naam == "tas" else \
            dict(inside="NONE", ends="OPEN", teeth="PLASTIC", metal="SILVER", slider="LONG", scale=.65)
    n = make.zip_up(bpy.context, ob, look, lijn)
    mod, me = nodes.modifier(n), n.data
    data = {k: lees(me, v[0]) for k, v in shell.NAMES.items()}
    teeth, slider = nodes.read(mod, "Teeth"), nodes.read(mod, "Slider")
    uit = {"length": nodes.read(mod, "Length"), "v_length": nodes.read(mod, "V Length"),
           "size": nodes.read(mod, "Tooth Size")}
    co = np.empty(len(me.vertices) * 3, np.float32)
    me.vertices.foreach_get("co", co)
    co = co.reshape(-1, 3)
    for soort, deel in ((shell.TOOTH, "teeth"), (shell.PATH, "path")):
        m = data["kind"] == soort
        uit[deel] = {"co": np.round(co[m], 5).tolist(), **{k: np.round(v[m], 5).tolist() for k, v in data.items() if k != "kind"}}
    with open(os.path.join(UIT, naam + ".json"), "w") as f:
        json.dump(uit, f)
    # gltf neemt alleen namen mee die met een lage streep beginnen
    for k, (oud, _soort) in shell.NAMES.items():
        me.attributes[oud].name = "_UZ_" + k.upper()
    n.modifiers.remove(mod)
    n.name = "zipped"
    n.parent = None
    for o in (teeth, slider):
        if o.name not in bpy.context.collection.objects:
            bpy.context.collection.objects.link(o)
    los2 = []
    for o in los:
        los2.append(o)
    uitvoer(naam, [n] + los2)
    uitvoer(naam + "_hardware", [teeth, slider])
sys.stdout.flush()
os._exit(0)
