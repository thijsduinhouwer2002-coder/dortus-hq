"""F1: een figuur zonder oude gewichten binden met de knop en alles vastleggen, of vergelijken met een eerdere versie.
  <blender> -b --factory-startup --python-exit-code 1 -P gelijk.py -- <map met click_bind> <figuur.glb> <uit.npz> [vergelijk]
Zonder "vergelijk" schrijft hij uit.npz. Met "vergelijk" moet alles precies gelijk zijn aan wat erin staat: elk gewicht van elk
punt, groepen en hun volgorde, modifiers, ouder, plaats, aantal meshes en de melding (zonder de tijd). Laatste regel: F1 GELIJK ... OK of FOUT."""
import json
import os
import re
import sys

import bpy
import numpy as np

sys.dont_write_bytecode = True
CB, GLB, UIT, *REST = sys.argv[sys.argv.index("--") + 1:]
sys.path.insert(0, os.path.abspath(CB))
import click_bind  # noqa: E402

click_bind.register()
# 0.2.6 kent "way"; met OWN hoort hij punt voor punt 0.2.5 te geven
EIGEN = {"way": "OWN"} if "way" in bpy.ops.object.click_bind.get_rna_type().properties else {}
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o)
bpy.ops.import_scene.gltf(filepath=GLB, bone_heuristic="TEMPERANCE")
arm = max((o for o in bpy.context.scene.objects if o.type == "ARMATURE"), key=lambda a: len(a.data.bones))
objs = sorted((o for o in bpy.context.scene.objects if o.type == "MESH" and any(m.type == "ARMATURE" for m in o.modifiers)), key=lambda o: o.name)
for o in objs:  # geen oude gewichten, wel de gewone modifier van de import
    o.vertex_groups.clear()
bpy.context.view_layer.update()
bpy.ops.object.select_all(action="DESELECT")
for o in (arm, *objs):
    o.select_set(True)
bpy.context.view_layer.objects.active = arm
meshes = len(bpy.data.meshes)


def foto():
    W, staat = [], []
    for o in objs:
        w = np.zeros((len(o.data.vertices), len(o.vertex_groups)), dtype=np.float32)
        for v in o.data.vertices:
            for g in v.groups:
                w[v.index, g.group] = g.weight
        W.append(w)
        staat.append([o.name, [g.name for g in o.vertex_groups], [[m.type, m.object.name if m.type == "ARMATURE" and m.object else ""] for m in o.modifiers],
                      o.parent.name, o.parent_type, [round(x, 6) for r in o.matrix_world for x in r]])
    tekst = re.sub(r" in [\d.]+ s", "", bpy.context.window_manager.get("click_bind_last", ""))
    return W, [staat, len(bpy.data.meshes) - meshes, tekst]


r = bpy.ops.object.click_bind(**EIGEN)
W, staat = foto()
punten, kop = sum(len(w) for w in W), f"F1 GELIJK {bpy.app.version_string} {os.path.basename(GLB)}"
if r != {"FINISHED"} or not punten or not all(w.any() for w in W):
    print(kop, "FOUT: niet gebonden", r, flush=True)
    raise SystemExit(1)
if not REST:
    np.savez(UIT, staat=json.dumps(staat), **{f"w{i}": w for i, w in enumerate(W)})
    print(kop, "vastgelegd,", punten, "punten", staat[2][:200], flush=True)
    raise SystemExit(0)
fout = []
with np.load(UIT) as oud:
    if json.loads(str(oud["staat"])) != staat:
        fout.append(f"groepen, modifiers, ouder, meshes of melding anders: {str(oud['staat'])[-300:]} en {json.dumps(staat)[-300:]}")
    O = [oud[f"w{i}"] for i in range(len(W))]
if [w.shape for w in O] != [w.shape for w in W]:
    fout.append("andere aantallen punten of groepen")
else:
    anders = sum(int((a != b).any(axis=1).sum()) for a, b in zip(O, W))
    if anders:
        fout.append(f"{anders} punten anders, grootste verschil {max(float(np.abs(a - b).max()) for a, b in zip(O, W)):.2g}")
bpy.ops.object.click_bind(**EIGEN)  # nog een keer: zelfde uitkomst, geen kopie van ons eigen werk
W2, staat2 = foto()
if staat2[1] or any(not np.array_equal(a, b) for a, b in zip(W, W2)):
    fout.append(f"tweede keer binden: {staat2[1]} meshes erbij of andere gewichten")
# zoals een koper die het eerst met Ctrl+P probeerde: de oude gewichten mogen de uitkomst niet veranderen, en ze zijn bewaard
for o in objs:
    o.vertex_groups.clear()
bpy.ops.object.parent_set(type="ARMATURE_AUTO")
had = [any(g.weight > 0 for v in o.data.vertices for g in v.groups) for o in objs]
bpy.ops.object.click_bind(**EIGEN)
W3, staat3 = foto()
anders = socket = 0
for a, b, s1, s3 in zip(W, W3, staat[0], staat3[0]):
    n1, n3 = {n: i for i, n in enumerate(s1[1])}, {n: i for i, n in enumerate(s3[1])}
    over = [i for n, i in n3.items() if n not in n1]  # groepen van overgeslagen botten: alleen hele losse stukken aan een socket
    vast = (b[:, over] > 0).any(axis=1) if over else np.zeros(len(b), dtype=bool)
    d = np.max([np.abs(a[:, i] - (b[:, n3[n]] if n in n3 else 0)) for n, i in n1.items()], axis=0)
    anders += int((d[~vast] > 1e-6).sum())
    socket += int(vast.sum())
if anders:
    fout.append(f"na Ctrl+P {anders} punten anders dan zonder")
if staat3[1] != sum(had):
    fout.append(f"na Ctrl+P {staat3[1]} kopieen, {sum(had)} verwacht")
ctrl_p = f"; eerst Ctrl+P: zelfde uitkomst, {staat3[1]} kopieen, {socket} punten aan een socket gelaten"
print(kop, "FOUT: " + "; ".join(fout) if fout else f"OK: {punten} punten precies gelijk, {sum(w.shape[1] for w in W)} groepen, {len(W)} meshes" + ctrl_p, flush=True)
sys.exit(bool(fout))
