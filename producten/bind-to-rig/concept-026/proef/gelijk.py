"""F1: een figuur zonder oude gewichten binden met de knop en alles vastleggen, of vergelijken met een eerdere versie.
  <blender> -b --factory-startup --python-exit-code 1 -P gelijk.py -- <map met click_bind> <figuur.glb> <uit.npz> [vergelijk]
Zonder "vergelijk" bindt hij een keer en schrijft uit.npz. Met "vergelijk", alles bit voor bit:
1. binden geeft hetzelfde als wat erin staat: elk gewicht van elk punt, groepen en hun volgorde, modifiers, ouder, plaats, aantal
   meshes en de melding (zonder de tijd);
2. nog een keer binden geeft hetzelfde als 1, zonder kopie;
3. zoals een koper: eerst Ctrl+P, dan binden geeft hetzelfde als op dezelfde plek binden zonder oude gewichten, op hele losse stukken aan
   een socket na, en het oude werk is bewaard. Ctrl+P schuift een gedraaid figuur zelf een afrondfout op; hoeveel dat tegenover 1
   scheelt, staat erachter.
Laatste regel: F1 GELIJK ... OK of FOUT."""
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


def verschil(oud, nieuw):
    """(punten anders, grootste verschil, punten aan een socket), op groepsnaam."""
    anders, meest, socket = 0, 0.0, 0
    for a, b, so, sn in zip(oud[0], nieuw[0], oud[1][0], nieuw[1][0]):
        no, nn = ({n: i for i, n in enumerate(s[1])} for s in (so, sn))
        extra = [nn[n] for n in nn if n in OVER]  # groepen van overgeslagen botten: alleen hele losse stukken aan een socket
        vast = (b[:, extra] > 0).any(axis=1) if extra else np.zeros(len(b), dtype=bool)
        nul = np.zeros(len(b), dtype=np.float32)
        d = np.max([np.abs((a[:, no[n]] if n in no else nul) - (b[:, nn[n]] if n in nn else nul)) for n in {*no, *nn} - OVER], axis=0)[~vast]
        anders, socket = anders + int((d > 0).sum()), socket + int(vast.sum())
        meest = max(meest, float(d.max(initial=0)))
    return anders, meest, socket


hulp = sys.modules["click_bind.hulp"]
OVER = set(hulp.overslaan(arm))
r = bpy.ops.object.click_bind(**EIGEN)
een = foto()
punten, kop = sum(len(w) for w in een[0]), f"F1 GELIJK {bpy.app.version_string} {os.path.basename(GLB)}"
if r != {"FINISHED"} or not punten or not all(w.any() for w in een[0]):
    print(kop, "FOUT: niet gebonden", r, flush=True)
    raise SystemExit(1)
if not REST:
    np.savez(UIT, staat=json.dumps(een[1]), **{f"w{i}": w for i, w in enumerate(een[0])})
    print(kop, "vastgelegd,", punten, "punten", een[1][2][:200], flush=True)
    raise SystemExit(0)
fout = []


def stap(naam, oud, nieuw, kopieen, socket_mag=False):
    a, m, s = verschil(oud, nieuw)
    if a or (s and not socket_mag):
        fout.append(f"{naam}: {a} punten anders, grootste verschil {m:.2g}, {s} punten aan een socket")
    if nieuw[1][1] != kopieen:
        fout.append(f"{naam}: {nieuw[1][1]} kopieen, {kopieen} verwacht")
    return s


with np.load(UIT) as f:
    vroeger = [f[f"w{i}"] for i in range(len(objs))], json.loads(str(f["staat"]))
if vroeger[1] != een[1]:
    fout.append(f"groepen, modifiers, ouder, meshes of melding anders: {json.dumps(vroeger[1])[-300:]} en {json.dumps(een[1])[-300:]}")
stap("binden tegenover 0.2.4", vroeger, een, 0)
bpy.ops.object.click_bind(**EIGEN)
stap("nog een keer binden", een, foto(), 0)
for o in objs:
    o.vertex_groups.clear()
bpy.ops.object.parent_set(type="ARMATURE_AUTO", keep_transform=True)
had = sum(any(g.weight > 0 for v in o.data.vertices for g in v.groups) for o in objs)
bpy.ops.object.click_bind(**EIGEN)
drie = foto()
for o in objs:
    o.vertex_groups.clear()
bpy.ops.object.click_bind(**EIGEN)
socket = stap("na Ctrl+P tegenover zonder oude gewichten", foto(), drie, had, True)
a, m, _s = verschil(een, drie)
eigen = f"; Ctrl+P van Blender zelf scheelt {a} punten, hooguit {m:.2g}"
print(kop, "FOUT: " + "; ".join(fout) + eigen if fout else
      f"OK: {punten} punten gelijk aan 0.2.4, bij nog een keer en na Ctrl+P, {len(objs)} meshes, {had} kopieen, {socket} punten aan een socket gelaten" + eigen, flush=True)
sys.exit(bool(fout))
